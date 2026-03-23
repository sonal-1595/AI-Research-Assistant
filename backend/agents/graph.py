from langgraph.graph import StateGraph

workflow = StateGraph(dict)

from agents.planner import planner
from agents.researcher import researcher
from agents.reflector import reflector

workflow.add_node("planner", planner)
workflow.add_node("researcher", researcher)
workflow.add_node("reflector", reflector)

workflow.set_entry_point("planner")

workflow.add_edge("planner", "researcher")
workflow.add_edge("researcher", "reflector")

app_graph = workflow.compile()