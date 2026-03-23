from langchain_community.vectorstores import FAISS
from retrieval.vector_db import embedding

def index_chunks(chunks):

    try:
        db = FAISS.load_local(
            "vector_db",
            embedding,
            allow_dangerous_deserialization=True
        )

        db.add_documents(chunks)

    except:
        db = FAISS.from_documents(chunks, embedding)

    db.save_local("vector_db")