# 🏏 IPL Multimodal RAG Chatbot

An AI-powered **Indian Premier League (IPL) chatbot** built using Retrieval-Augmented Generation (RAG), LangChain, LangGraph, Groq LLM, Hugging Face embeddings, Qdrant, and Streamlit.

The chatbot allows users to ask questions about IPL-related information using uploaded PDF documents. It retrieves relevant information from the knowledge base and generates context-aware responses. It also supports conversation history and tool-based question handling.

---

## 🚀 Features

- **PDF Document Upload:** Upload IPL-related PDF documents through the Streamlit interface.
- **Retrieval-Augmented Generation (RAG):** Retrieves relevant document chunks to generate grounded answers.
- **Multimodal Document Processing:** Supports PDF processing and extraction using PyMuPDF.
- **Conversation History:** Maintains previous questions and answers to understand follow-up questions.
- **Query Rewriting:** Converts follow-up questions into standalone questions using conversation context.
- **Multi-Query Retrieval:** Generates multiple search queries to improve document retrieval.
- **Document Relevance Checking:** Evaluates retrieved documents before generating answers.
- **LLM Response Generation:** Uses Groq's Llama 3.3 model for response generation.
- **Tool Integration:** Supports additional tools such as calculator, date handling, and web search.
- **Local Vector Database:** Stores and retrieves document embeddings using Qdrant.
- **Docker Support:** Containerizes the application for easier setup and deployment.

---

## 🛠️ Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| Streamlit | User interface |
| LangChain | LLM and retrieval integration |
| LangGraph | Workflow orchestration |
| Groq | LLM inference |
| Llama 3.3 70B | Language model |
| Hugging Face | Text embeddings |
| BAAI/bge-small-en-v1.5 | Embedding model |
| Qdrant | Vector database |
| PyMuPDF | PDF text extraction |
| Tavily | Web search |
| Docker | Application containerization |

---

## 🏗️ System Architecture

The application uses a LangGraph-based workflow to process user questions.

```text
                 USER QUESTION
                       |
                       v
                    ROUTER
                       |
                       v
                  TOOL SELECTOR
                       |
          +------------+------------+
          |            |            |
          v            v            v
       DATABASE    CALCULATOR     WEB SEARCH
          |         DATE TOOL
          v            |            |
       REWRITE         |            |
          |            |            |
          v            |            |
      MULTI-QUERY      |            |
          |            |            |
          v            |            |
       RETRIEVER       |            |
          |            |            |
          v            |            |
     DOCUMENT GRADER   |            |
          |            |            |
          v            |            |
       GENERATE <------+------------+
          |
          v
       VALIDATE
          |
          v
        ANSWER
```

*The exact execution path depends on the question and the selected tool.*

---

## 📂 Project Structure

```text
ipl-rag-chatbot/
│
├── app.py
│
├── graph/
│   ├── graph_builder.py
│   ├── graph_state.py
│   └── nodes.py
│
├── tools/
│   ├── calculator.py
│   ├── web_search.py
│   └── date_tool.py
│
├── uploads/
│   └── IPL PDF documents
│
├── qdrant_db/
│   └── Vector database storage
│
├── requirements.txt
├── Dockerfile
├── docker-compose.yml
├── .dockerignore
├── .env
└── README.md
```

*Adjust the folder names above to match your actual repository structure.*

---

## ⚙️ Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/sravanthi-1057/ipl-rag-chatbot
cd ipl-rag-chatbot
```

### 2. Create a virtual environment

For Python 3.12:

```bash
python3.12 -m venv venv
```

Activate the environment:

**macOS / Linux**

```bash
source venv/bin/activate
```

**Windows**

```bash
venv\Scripts\activate
```

### 3. Install dependencies

```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 4. Configure environment variables

Create a `.env` file in the project root:

```env
GROQ_API_KEY=your_groq_api_key
TAVILY_API_KEY=your_tavily_api_key
```

Add any other environment variables required by your implementation.

You can obtain API keys from:

- [Groq Console](https://console.groq.com/)
- [Tavily](https://tavily.com/)

**Important:** Never upload your `.env` file or expose API keys on GitHub.

### 5. Run the application

```bash
streamlit run app.py
```

Open the application in your browser:

```text
http://localhost:8501
```

---

## 🐳 Docker Setup

The project supports Docker to simplify installation and deployment.

### Prerequisites

- Docker Desktop
- Docker Compose

### 1. Build the Docker image

From the project root directory:

```bash
docker compose build
```

### 2. Start the container

```bash
docker compose up
```

### 3. Open the application

```text
http://localhost:8501
```

### 4. Stop the container

```bash
docker compose down
```

### 5. Run in the background

```bash
docker compose up -d
```

### Docker Configuration

The Dockerfile uses Python 3.12:

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

EXPOSE 8501

CMD ["streamlit", "run", "app.py", "--server.address=0.0.0.0"]
```

Make sure your Docker Compose configuration mounts persistent storage for uploaded PDFs and your local Qdrant database.

---

## 🧠 How It Works

1. The user uploads IPL PDF documents through the Streamlit interface.
2. The application extracts document content and prepares it for retrieval.
3. Hugging Face converts document chunks into vector embeddings.
4. Qdrant stores the embeddings for similarity-based retrieval.
5. The user submits an IPL-related question.
6. LangGraph routes the question to the appropriate processing path.
7. Follow-up questions are rewritten using conversation history.
8. Multi-query retrieval improves the search process.
9. Retrieved documents are checked for relevance.
10. Groq generates an answer using the available context.
11. The application displays the answer and relevant source information.

---

## 🔐 Environment and Security

- Keep API keys in environment variables.
- Do not commit `.env` to GitHub.
- Exclude virtual environments and cache folders from Docker builds.
- Persist uploaded PDFs and vector database data using Docker volumes.
- Avoid storing sensitive credentials inside Docker images.

Recommended `.gitignore`:

```gitignore
venv/
__pycache__/
.env
*.pyc
.DS_Store
.pytest_cache/
```

Recommended `.dockerignore`:

```dockerignore
venv/
__pycache__/
.git/
.env
*.pyc
.pytest_cache/
```

---

## 🔮 Future Enhancements

- Improve retrieval accuracy with advanced reranking.
- Add support for additional document formats.
- Implement user authentication.
- Add chat export functionality.
- Deploy the application to a cloud platform.
- Improve response validation and hallucination detection.
- Add more IPL-specific tools and statistics.
