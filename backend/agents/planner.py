# import ipdb
# def planner(state):
#     # ipdb.set_trace()
#     query = state["query"]

#     if "compare" in query.lower():
#         state["task"] = "compare"
#     else:
#         state["task"] = "summary"

#     return state

from langchain_community.chat_models import ChatOpenAI
import json

llm = ChatOpenAI()

def planner(state):

    query = state["query"]

    prompt = f"""
    Classify research task.

    compare / summarize / explain / research

    Return JSON:
    {{
      "task":""
    }}

    Query:
    {query}
    """

    res = llm.invoke(prompt)

    try:
        decision = json.loads(res.content)
        state["task"] = decision["task"]

    except:
        state["task"] = "research"

    return state