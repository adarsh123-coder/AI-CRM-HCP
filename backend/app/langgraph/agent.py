from app.langgraph.graph import graph


def run_agent(user_input: str):
    """
    Run the LangGraph workflow.
    """

    state = {
        "user_input": user_input,
        "tool_name": None,
        "extracted_data": {},
        "response": "",
        "success": False,
        "error": None,
    }

    result = graph.invoke(state)

    return result