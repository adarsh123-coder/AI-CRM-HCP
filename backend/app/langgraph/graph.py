from langgraph.graph import StateGraph, END

from app.langgraph.state import CRMState
from app.langgraph.nodes import ai_node

from app.tools.log_interaction import log_interaction_tool
from app.tools.edit_interaction import edit_interaction_tool
from app.tools.search_interaction import search_interaction_tool
from app.tools.summarize_interactions import summarize_interactions_tool
from app.tools.followup_recommendation import followup_recommendation_tool


def router(state: CRMState):
    tool = state.get("tool_name")

    if tool == "log_interaction":
        return "log_interaction"

    if tool == "edit_interaction":
        return "edit_interaction"

    if tool == "search_interaction":
        return "search_interaction"

    if tool == "summarize_interactions":
        return "summarize_interactions"

    if tool == "followup_recommendation":
        return "followup_recommendation"

    return END


workflow = StateGraph(CRMState)

workflow.add_node("ai", ai_node)

workflow.add_node("log_interaction", log_interaction_tool)
workflow.add_node("edit_interaction", edit_interaction_tool)
workflow.add_node("search_interaction", search_interaction_tool)
workflow.add_node("summarize_interactions", summarize_interactions_tool)
workflow.add_node("followup_recommendation", followup_recommendation_tool)

workflow.set_entry_point("ai")

workflow.add_conditional_edges("ai", router)

workflow.add_edge("log_interaction", END)
workflow.add_edge("edit_interaction", END)
workflow.add_edge("search_interaction", END)
workflow.add_edge("summarize_interactions", END)
workflow.add_edge("followup_recommendation", END)

graph = workflow.compile()