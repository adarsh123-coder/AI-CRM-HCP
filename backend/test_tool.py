from app.tools.log_interaction import log_interaction_tool

state = {
    "user_input": "",
    "tool_name": "log_interaction",
    "success": False,
    "error": None,
    "response": "",
    "extracted_data": {
        "doctor_name": "Dr. Smith",
        "meeting_type": "In Person",
        "topics": "Product X",
        "sentiment": "Positive",
        "materials_shared": "Brochures",
        "summary": "Discussed Product X",
        "follow_up": "Meet next month",
    },
}

result = log_interaction_tool(state)

print(result)