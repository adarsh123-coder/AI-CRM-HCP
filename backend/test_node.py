from app.langgraph.nodes import ai_node

state = {
    "user_input": "Today I met Dr. Smith and discussed Product X. Sentiment was positive. Shared brochures.",

    "tool_name": None,

    "extracted_data": {},

    "response": "",

    "success": False,

    "error": None
}

result = ai_node(state)

print(result)