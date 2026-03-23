from langchain_community.chat_models import ChatOpenAI

llm = ChatOpenAI()

def reflector(state):

    task = state["task"]

    if task == "compare":

        prompt = f"""
        Improve the comparison table below.

        Keep TABLE FORMAT SAME.

        {state["draft"]}
        """

    else:

        prompt = f"""
        Improve research answer:

        {state["draft"]}
        """

    res = llm.invoke(prompt)

    state["final"] = res.content

    return state