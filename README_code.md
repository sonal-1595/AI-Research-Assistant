
# Steps
## 1. Create virtual environment
```bash
python -m venv venv
```

## 2. Activate virtual environment
```bash
venv\Scripts\activate
```
### 2.1. For deactivate virtual environment
```bash
deactivate
```

## 3. Install liberary
```bash
pip install -r requirements.txt
```

## 4. Run backend (FastAPI) at terminal one
```bash
cd backend
uvicorn api.main:app --reload
```

## 5. Run frontend (Streamlit) at terminal two
```bash
streamlit run frontend/streamlit_app.py
```

# Ask below question:
```
Q. Compare RAG and fine tuning for enterprise AI systems
Citations:
data/sample_ai_research_paper.pdf
data/2005.11401v4.pdf

Q. Summarize the transformer architecture paper
Citations:
data/1706.03762v7.pdf
data/2005.11401v4.pdf

Q. What are the limitations of RAG models?
Citations:
data/2005.11401v4.pdf

Q. Explain multimodal RAG systems
Citations:
data/2005.11401v4.pdf

Q. Compare transformer and RAG for enterprise AI research assistant
Citations:
data/sample_ai_research_paper.pdf
data/2005.11401v4.pdf

Q. What is RAG and Vastu?
Citations:
data/2005.11401v4.pdf
data/The-Vastu-Shastra.pdf

Q. What is Vastu?
Citations:
data/The-Vastu-Shastra.pdf

Q. what RAG-Sequence Model?
Citations:
data/2005.11401v4.pdf

Q. what is Encoder and Decoder Stacks?
data/1706.03762v7.pdf
```