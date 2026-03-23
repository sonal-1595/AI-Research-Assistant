from langchain_community.chat_models import ChatOpenAI
from retrieval.hybrid_retriever import retrieve

llm = ChatOpenAI()

def researcher(state):

    query = state["query"]
    task = state["task"]

    docs = retrieve(query)

    context = "\n".join([d.page_content for d in docs])

    # ⭐ DIFFERENT PROMPT FOR COMPARE
    if task == "compare":

        prompt = f"""
        You are expert AI research analyst.

        Compare the concepts asked in the query using context.

        VERY IMPORTANT:
        Return answer ONLY in MARKDOWN TABLE format.

        Table columns must be:
        - Aspect
        - Concept 1
        - Concept 2

        Query:
        {query}

        Context:
        {context}
        """

    else:

        prompt = f"""
        Perform research analysis.

        Query:
        {query}

        Context:
        {context}
        """

    res = llm.invoke(prompt)

    state["draft"] = res.content
    state["docs"] = docs

    return state