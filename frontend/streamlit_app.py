import streamlit as st
import requests

st.title("AI Research Assistant")

files = st.file_uploader(
    "Upload PDFs",
    accept_multiple_files=True
)

if st.button("Index"):

    req_files = [
        ("files", (f.name, f, "application/pdf"))
        for f in files
    ]

    requests.post(
        "http://localhost:8000/upload",
        files=req_files
    )

    st.success("Indexed")

query = st.text_input("Ask Research Question")

if st.button("Research"):

    res = requests.post(
        "http://localhost:8000/research",
        params={"query": query}
    )

    data = res.json()

    st.write(data["answer"])

    st.write("### Citations")

    for c in data["citations"]:
        st.write(c)