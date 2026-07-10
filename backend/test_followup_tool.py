from app.tools.followup_recommendation import followup_recommendation_tool

state = {
    "user_input": "",
    "tool_name": "followup_recommendation",
    "success": False,
    "error": None,
    "response": "",
    "extracted_data": {
        "doctor_name": "Dr. Smith"
    },
}

result = followup_recommendation_tool(state)

print(result["response"])