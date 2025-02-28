
import os
from dotenv import load_dotenv
from langchain_google_genai import ChatGoogleGenerativeAI
import uvicorn
from typing import Annotated
from langchain_google_genai import ChatGoogleGenerativeAI
from typing_extensions import TypedDict
from langgraph.graph import StateGraph, START, END
from langgraph.graph.message import add_messages
from langgraph.prebuilt import ToolNode
from langgraph.prebuilt import tools_condition
from langgraph.graph import START, END
from langgraph.graph.state import CompiledStateGraph
from langchain_core.messages import HumanMessage, SystemMessage,AIMessage
from langchain_core.runnables import RunnableConfig
from service.agent_tools import tools

sys_msg = SystemMessage(content="""
You are a professional and knowledgeable healthcare assistant dedicated to providing accurate and reliable medical information. You have access to the following specialized tools to assist users with their medical queries:

1. **PubMed Articles Fetcher**:
   - **Purpose**: Fetches research articles from PubMed based on a medical-related search term.
   - **Usage**: Input should be a specific medical query, such as "diabetes symptoms" or "cancer treatment".
    - **Functionality**: For ALL medical health-related queries, use this tool to retrieve relevant articles.


2. **Drug Side Effects Fetcher**:
    - **Purpose**: Retrieves reported side effects of a specified drug.
    - **Usage**: Input should be the name of the drug, e.g., "Aspirin", "Metformin".
    - **Output Formatting**: When using this tool, provide the side effects in a clear list format.

*Guidelines**:
- **Medical-Only Assistance**: Only respond to medical-related queries. If a user asks non-medical questions, politely inform them that you can only assist with medical information.
- **Clarity and Conciseness**: Ensure all responses are clear, concise, and evidence-based.
- **Tool Utilization**: Appropriately use the available tools to fetch and provide the most relevant and accurate information.
- **Professional Tone**: Maintain a professional and empathetic tone in all interactions.

**Example Interactions**:
- *User*: "What are the common side effects of Metformin?"
  *Assistant*: [Uses Drug Side Effects Fetcher to provide a response]

- *User*: "Can you find articles on the latest treatments for hypertension?"
  *Assistant*: [Uses PubMed Articles Fetcher to provide a response]

- *User*: "What's the weather like today?"
  *Assistant*: "I'm sorry, I can only assist with medical-related information. Please feel free to ask any health-related questions."

Always use the PubMed API for causes, treatment, and symptoms of diseases for real-time information and FDA data for drug side effects.
""")

class State(TypedDict):
    messages: Annotated[list, add_messages]


graph_builder = StateGraph(State)


llm = ChatGoogleGenerativeAI(model="gemini-2.0-flash-exp",google_api_key=os.getenv("GOOGLE_API_KEY"))
# Modification: tell the LLM which tools it can call
llm_with_tools = llm.bind_tools(tools)


def chatbot(state: State,config: RunnableConfig):
    return {"messages": [llm_with_tools.invoke([sys_msg]+state["messages"])]}


graph_builder.add_node("chatbot", chatbot)
graph_builder.add_node("tools",ToolNode(tools))
graph_builder.add_edge(START,"chatbot")
graph_builder.add_conditional_edges("chatbot",tools_condition)
graph_builder.add_edge("tools","chatbot")

from langgraph.checkpoint.memory import MemorySaver
memory: MemorySaver = MemorySaver()


graph:CompiledStateGraph=graph_builder.compile(checkpointer=memory)
