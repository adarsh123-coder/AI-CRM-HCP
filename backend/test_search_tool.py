from app.tools.search_interaction import search_interaction_tool

state = {
    "user_input": "",
    "tool_name": "search_interaction",
    "success": False,
    "error": None,
    "response": "",
    "extracted_data": {
        "doctor_name": "Dr. Smith"
    },
}

result = search_interaction_tool(state)

print(result)