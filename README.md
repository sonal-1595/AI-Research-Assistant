# 🤖 AI Research Assistant (Multi-PDF Agentic RAG System)

## 🚀 Project Overview

AI Research Assistant is an **Agentic Retrieval Augmented Generation (RAG) system** that helps researchers gather, analyze, summarize, and compare information from multiple research papers.

Users can upload **multiple PDF documents**, ask research questions, and receive **grounded answers with citations**.

This project demonstrates a **production-style GenAI architecture** using:

* FastAPI (Backend APIs)
* Streamlit (User Interface)
* LangGraph (Agent Workflow)
* FAISS Vector Database
* HuggingFace Embeddings
* Multi-Document Retrieval

---

## 🎯 Real Life Problem

Researchers and engineers often need to:

* Read many research papers
* Extract key insights
* Compare approaches
* Generate citations

Manual research is **time-consuming and inefficient**.

This AI assistant automates the research workflow by:

✅ Searching across multiple documents
✅ Summarizing knowledge
✅ Comparing research concepts
✅ Providing document citations

---

## 🧠 System Workflow

### 📥 Document Ingestion Pipeline

1. Upload multiple PDFs
2. Extract text from documents
3. Split text into chunks
4. Generate embeddings
5. Store embeddings in vector database (FAISS)

---

### 🔎 Research Query Pipeline

1. User asks a research question
2. Planner Agent decides task (compare / summarize / research)
3. Hybrid Retriever fetches relevant document chunks
4. Reasoning Agent generates draft answer
5. Reflection Agent improves answer
6. System returns final answer with citations

---

## 🏗️ Architecture

```
User → Streamlit UI → FastAPI Backend → LangGraph Agent Workflow
                                         ↓
                                  Hybrid Retriever
                                         ↓
                                   Vector Database
                                         ↓
                                        LLM
                                         ↓
                                     Citations
```

---

## 📂 Project Structure

```
ai_research_assistant/

backend/
    api/main.py
    ingestion/
        pdf_loader.py
        chunker.py
        indexer.py
    retrieval/
        vector_db.py
        hybrid_retriever.py
    agents/
        planner.py
        researcher.py
        reflector.py
        graph.py
    data/
    vector_db/

frontend/
    streamlit_app.py

data/
vector_db/
requirements.txt
README.md
```

---

## ⚙️ Installation

### 1️⃣ Clone Repository

```
git clone <repo_url>
cd ai_research_assistant
```

### 2️⃣ Create Virtual Environment

```
python -m venv venv
venv\Scripts\activate
```

### 3️⃣ Install Dependencies

```
pip install -r requirements.txt
```

---

## ▶️ Run Application

### Start FastAPI Backend

```
cd backend
```

```
uvicorn api.main:app --reload
```

Backend runs on:

```
http://localhost:8000
```

---

### Start Streamlit Frontend

```
streamlit run frontend/streamlit_app.py
```

Frontend runs on:

```
http://localhost:8501
```

---

## 📤 Upload Documents

* Upload multiple research PDFs
* Click **Index**
* Documents are chunked and stored in vector database

---

## ❓ Ask Research Questions

Example queries:

```
Compare RAG and fine tuning for enterprise AI systems
```

```
Summarize the transformer architecture paper
```

```
What are limitations of retrieval augmented generation?
```

---

## ✅ Expected Output

System returns:

* Structured research answer
* Knowledge comparison
* Citations showing source PDFs

Example:

```
Answer:
RAG combines retrieval with neural generation, enabling dynamic knowledge updates.

Citations:
data/rag_paper.pdf
data/transformer.pdf
```

---

## 🧩 Key GenAI Components Used

* Retrieval Augmented Generation (RAG)
* Multi-Agent Workflow (LangGraph)
* Semantic Embeddings
* Vector Search (FAISS)
* Reflection / Self-Improvement Step
* Multi-PDF Context Grounding

---

## 👨‍💻 Author

AI Research Assistant Project
Built for learning **Agentic RAG + Production GenAI Architecture**

---

