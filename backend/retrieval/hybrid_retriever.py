from langchain_community.vectorstores import FAISS
from retrieval.vector_db import embedding

def retrieve(query):

    db = FAISS.load_local(
        "vector_db",
        embedding,
        allow_dangerous_deserialization=True
    )

    retriever = db.as_retriever(search_kwargs={"k":6})

    docs = retriever.invoke(query)

    return docs