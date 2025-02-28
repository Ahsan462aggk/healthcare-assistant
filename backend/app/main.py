from fastapi import FastAPI, HTTPException, Request
from pydantic import BaseModel
from dotenv import load_dotenv
import requests
from fastapi.middleware.cors import CORSMiddleware
import uvicorn
from typing import Annotated
from schemas.agent_schema import AgentQueryRequest, AgentQueryResponse
from service.ai_graph import graph
from langchain_core.messages import HumanMessage, AIMessage, SystemMessage

app = FastAPI()

# Configure CORS settings
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allows all origins, change to specific frontend URL in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.post("/query", response_model=AgentQueryResponse)
async def query_agent(request: AgentQueryRequest):
    try:
        config = {"configurable": {"thread_id": "1"}}
        user_message = request.messages
        human_message = HumanMessage(content=user_message)
        messages = [human_message]

        # Stream the response and collect messages
        all_messages = []
        response_generator = graph.stream(
            {"messages": messages},
            config,
            stream_mode="updates"
        )

        # Process each chunk from the stream
        for chunk in response_generator:
            for node_update in chunk.values():
                if 'messages' in node_update:
                    chunk_messages = node_update['messages']
                    # Filter out system messages if needed
                    all_messages.extend([
                        msg for msg in chunk_messages
                        if not isinstance(msg, SystemMessage)
                    ])

        # Find the last AI message
        assistant_message = next(
            (msg for msg in reversed(all_messages) if isinstance(msg, AIMessage)),
            None
        )

        if not assistant_message:
            raise ValueError("No AI message found in the response.")

        return {"response": assistant_message.content}

    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/")
async def root():
    return {"message": "Welcome to the Medical Assistant API!"}

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)
