# AI Multi-Agent Customer Support System

[![FastAPI](https://img.shields.io/badge/FastAPI-005571?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![React](https://img.shields.io/badge/React-20232A?style=for-the-badge&logo=react&logoColor=61DAFB)](https://reactjs.org/)
[![Groq](https://img.shields.io/badge/Groq-Llama_3.3-orange?style=for-the-badge)](https://groq.com/)
[![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector_Store-blue?style=for-the-badge)](https://www.trychroma.com/)

An intelligent, autonomous customer support platform powered by a multi-agent orchestration architecture. This system leverages **RAG (Retrieval-Augmented Generation)** and high-performance LLMs to provide accurate, context-aware responses while intelligently escalating complex issues.

## 🚀 Key Features

- **Multi-Agent Orchestration:** Specialized agents for classification, response generation, and escalation logic.
- **RAG Integration:** Uses ChromaDB as a vector store to retrieve relevant knowledge from a FAQ database.
- **Real-time Pipeline Visualization:** A custom frontend dashboard to track the AI's "thought process" through the support pipeline.
- **High Performance:** Powered by Llama 3.3 (70B) via Groq for near-instantaneous inference.
- **Automated Escalation:** Intelligently detects when a query is too complex or confidence is low, flagging it for human intervention.

## 🏗️ Architecture

The system follows a modular agent-based design:

1.  **Classifier Agent:** Analyzes intent and categorizes the ticket (Billing, Tech, etc.).
2.  **Retriever (RAG):** Searches the local vector database for relevant documentation.
3.  **Response Agent:** Synthesizes the retrieved context and user query into a helpful response.
4.  **Escalation Agent:** Evaluates the response quality and query complexity to decide if a human is needed.
5.  **Orchestrator:** The central brain that manages state and data flow between all components.

## 🛠️ Tech Stack

- **Backend:** FastAPI, Python 3.13, Pydantic
- **AI/LLM:** Groq SDK (Llama 3.3 70B), ChromaDB
- **Frontend:** React 19, Vite, Axios
- **Database:** SQLite (Relational), ChromaDB (Vector)

## 🧠 Technical Highlights

- **Dynamic Confidence Scoring:** Implements a custom heuristic to evaluate the reliability of AI responses before serving them to the user.
- **Strict RAG Grounding:** The Response Agent is engineered with prompt-injection defenses and strict grounding rules to prevent hallucinations.
- **Asynchronous Processing:** Leveraging FastAPI's async capabilities for high-concurrency handling of support tickets.
- **Stateful Orchestration:** Designed with a clear separation of concerns, allowing for easy expansion of new specialized agents.

## 📂 Project Structure

```text
├───backend
│   ├───app
│   │   ├───agents          # Specialized AI agents (Classifier, Response, Escalation)
│   │   ├───api             # FastAPI routes and endpoints
│   │   ├───core            # Configuration and settings
│   │   ├───services        # Orchestrator and RAG logic
│   │   └───schemas         # Pydantic models for request/response
│   ├───chroma_db           # Vector database storage
│   └───knowledge_base      # Source documents for RAG
└───frontend
    ├───src
    │   ├───components      # React components (Dashboard, PipelineView)
    │   └───services        # API service layer
    └───public              # Static assets
```

## 🚦 Getting Started

### Prerequisites
- Python 3.10+
- Node.js 18+
- [Groq API Key](https://console.groq.com/)

### Backend Setup
1. Navigate to the backend directory:
   ```bash
   cd backend
   ```
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
4. Create a `.env` file based on `.env.example`:
   ```env
   GROQ_API_KEY=your_key_here
   DB_URL=sqlite:///./test.db
   VECTOR_DB_PATH=./chroma_db
   ```
5. Start the server:
   ```bash
   uvicorn app.main:app --reload
   ```

### Frontend Setup
1. Navigate to the frontend directory:
   ```bash
   cd frontend
   ```
2. Install dependencies:
   ```bash
   npm install
   ```
3. Start the development server:
   ```bash
   npm run dev
   ```

## 📄 License
This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.
