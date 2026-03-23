from langchain_community.document_loaders import PyPDFLoader

def load_pdf(path):

    loader = PyPDFLoader(path)

    docs = loader.load()

    for d in docs:
        d.metadata["source"] = path

    return docs