from app.tools.edit_interaction import edit_interaction_tool

state = {
    "user_input": "",
    "tool_name": "edit_interaction",
    "success": False,
    "error": None,
    "response": "",
    "extracted_data": {
        "doctor_name": "Dr. John",
        "sentiment": "Negative"
    },
}

result = edit_interaction_tool(state)

print(result)