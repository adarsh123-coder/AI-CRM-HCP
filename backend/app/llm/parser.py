import json


def parse_llm_response(response: str):
    """
    Parse JSON returned by the LLM.
    Supports JSON wrapped in ```json ... ```
    """

    response = response.strip()

    # Remove markdown code fences if present
    if response.startswith("```json"):
        response = response.replace("```json", "", 1)

    if response.startswith("```"):
        response = response.replace("```", "", 1)

    if response.endswith("```"):
        response = response[:-3]

    response = response.strip()

    try:
        return json.loads(response)

    except Exception as e:
        return {
            "tool_name": None,
            "error": str(e),
            "response": response
        }