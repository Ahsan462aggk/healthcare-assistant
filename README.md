# AI-Powered Healthcare Assistant

An advanced healthcare assistant that combines the power of LangGraph, React Agent, and multiple healthcare APIs to provide accurate medical information and drug-related insights.

## 🌟 Key Features

- **Intelligent Medical Information**: Utilizes PubMed database to retrieve and analyze medical research articles
- **Medication Safety**: Integrates FDA database for comprehensive drug side-effect information
- **Interactive Chat Interface**: Real-time, streaming responses with a modern UI
- **Multi-Tool Architecture**: Combines multiple specialized tools for comprehensive healthcare assistance

## 🔧 System Architecture

### AI and Language Processing
- **LangGraph Integration**: Advanced conversation management and tool orchestration
- **React Agent**: Intelligent agent system for processing and routing healthcare queries
- **Streaming Responses**: Real-time response generation with chunked streaming

### Specialized Tools

1. **PubMed Tool**
   - Searches medical research articles from PubMed database
   - Analyzes and summarizes scientific literature
   - Provides evidence-based medical information
   - Real-time article retrieval and processing

2. **FDA Tool**
   - Retrieves medication side-effect information
   - Accesses FDA database for drug safety data
   - Provides comprehensive medication information
   - Real-time drug information updates

## 🏗️ Technical Stack

### Backend
- **FastAPI**: High-performance API framework
- **LangGraph**: Advanced conversation management
- **Python 3.9+**: Core programming language
- **Poetry**: Dependency management
- **PubMed API**: Medical research database integration
- **FDA API**: Drug information database integration

### Frontend
- **Next.js 14**: React framework
- **TypeScript**: Type-safe development
- **Tailwind CSS**: Modern styling

## 📋 Prerequisites

- Python 3.9 or higher
- Node.js 18.0.0 or higher
- API keys for:
  - NCBI (PubMed)
  - FDA
  - Google API (optional)

## 🚀 Quick Start

1. **Clone the Repository**
```bash
git clone <repository-url>
cd healthcare-assistant
```

2. **Backend Setup**
```bash
cd backend
poetry install
cp .env.example .env
# Add your API keys to .env
poetry run uvicorn app.main:app --reload
```

3. **Frontend Setup**
```bash
cd Frontend
npm install
cp .env.example .env
npm run dev
```

Visit `http://localhost:3000` to start using the application.

## 💡 How It Works

1. **Query Processing**
   - User submits a healthcare-related query
   - React Agent analyzes the query type
   - LangGraph orchestrates tool selection

2. **Tool Selection & Execution**
   - **Medical Information Queries**
     - PubMed tool activated
     - Searches relevant medical articles
     - Synthesizes information from multiple sources
   
   - **Medication Queries**
     - FDA tool activated
     - Retrieves drug safety information
     - Compiles side-effect data

3. **Response Generation**
   - Information synthesis from multiple sources
   - Real-time streaming response
   - Formatted, user-friendly presentation

## 📚 Example Queries

1. **Medical Information**
```
"What are the latest treatments for Type 2 Diabetes?"
→ PubMed tool searches recent research articles
```

2. **Medication Safety**
```
"What are the side effects of Metformin?"
→ FDA tool retrieves comprehensive side-effect data
```

## 🔒 Security

- Secure API key management
- Environment variable protection
- CORS configuration
- Rate limiting implementation

## 🛠️ Development

### Backend Development
- Check `backend/README.md` for detailed backend setup
- API documentation available at `/docs` endpoint
- Tool integration guidelines

### Frontend Development
- Check `Frontend/README.md` for frontend details
- Component structure
- State management patterns

## 📈 Future Enhancements

- Additional healthcare API integrations
- Enhanced AI model capabilities
- Mobile application development
- Multilingual support
- Personalized health recommendations

## 🤝 Contributing

1. Fork the repository
2. Create your feature branch
3. Commit your changes
4. Push to the branch
5. Create a Pull Request

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## 🙏 Acknowledgments

- PubMed for medical research access
- FDA for medication data
- LangGraph community
- Healthcare professionals for domain expertise 