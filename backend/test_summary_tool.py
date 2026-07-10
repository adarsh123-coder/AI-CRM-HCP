from app.tools.summarize_interactions import summarize_interactions_tool

state = {
    "user_input": "",
    "tool_name": "summarize_interactions",
    "success": False,
    "error": None,
    "response": "",
    "extracted_data": {
        "doctor_name": "Dr. Smith"
    },
}

result = summarize_interactions_tool(state)

print(result["response"])