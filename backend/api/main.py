from fastapi import FastAPI, UploadFile, File
from typing import List
import shutil

from ingestion.pdf_loader import load_pdf
from ingestion.chunker import chunk_docs
from ingestion.indexer import index_chunks
from agents.graph import app_graph

app = FastAPI()

@app.post("/upload")

async def upload(files: List[UploadFile] = File(...)):

    for file in files:

        path = f"data/{file.filename}"

        with open(path, "wb") as buffer:
            shutil.copyfileobj(file.file, buffer)

        docs = load_pdf(path)

        chunks = chunk_docs(docs)

        index_chunks(chunks)

    return {"msg": "indexed"}

@app.post("/research")

async def research(query: str):

    result = app_graph.invoke({"query": query})

    citations = list(set(
        d.metadata["source"] for d in result["docs"]
    ))

    return {
        "answer": result["final"],
        "citations": citations
    }