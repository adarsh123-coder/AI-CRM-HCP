from app.langgraph.agent import run_agent


def chat_response(message: str):
    """
    Process chat request and return frontend-friendly response.
    """

    result = run_agent(message)

    extracted = result.get("extracted_data", {})

    updated_form_state = {
        "doctor_name": extracted.get("doctor_name", ""),
        "meeting_date": extracted.get("meeting_date", ""),
        "meeting_time": extracted.get("meeting_time", ""),
        "meeting_type": extracted.get("meeting_type", ""),
        "topics": extracted.get("topics", ""),
        "summary": extracted.get("summary", ""),
        "sentiment": extracted.get("sentiment", ""),
        "materials_shared": extracted.get("materials_shared", ""),
        "follow_up": extracted.get("follow_up", ""),
    }

    return {
        "reply": result.get("response", ""),
        "updated_form_state": updated_form_state,
        "tool_calls": (
            [result.get("tool_name")]
            if result.get("tool_name")
            else []
        ),
        "success": result.get("success", False),
        "error": result.get("error"),
    }