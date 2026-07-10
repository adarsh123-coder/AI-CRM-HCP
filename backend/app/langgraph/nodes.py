from app.core.prompts import SYSTEM_PROMPT
from app.langgraph.state import CRMState
from app.llm.groq_client import llm
from app.llm.parser import parse_llm_response


DEFAULT_FIELDS = {
    "doctor_name": "",
    "hospital": "",
    "specialization": "",

    "meeting_date": "",
    "meeting_time": "",
    "meeting_type": "",

    "topics": "",
    "summary": "",
    "sentiment": "",
    "materials_shared": "",
    "follow_up": "",
}


VALID_SENTIMENTS = {
    "positive": "Positive",
    "neutral": "Neutral",
    "negative": "Negative",
}


VALID_MEETING_TYPES = {
    "in person": "In Person",
    "virtual": "Virtual",
    "phone": "Phone Call",
    "phone call": "Phone Call",
    "email": "Email",
    "conference": "Conference",
}


def normalize_data(data: dict):
    """
    Clean and normalize AI output.
    """

    cleaned = DEFAULT_FIELDS.copy()

    for key in cleaned.keys():
        value = data.get(key, "")

        if value is None:
            value = ""

        cleaned[key] = str(value).strip()

    # Normalize Sentiment
    sentiment = cleaned["sentiment"].lower()

    if sentiment in VALID_SENTIMENTS:
        cleaned["sentiment"] = VALID_SENTIMENTS[sentiment]

    # Normalize Meeting Type
    meeting = cleaned["meeting_type"].lower()

    if meeting in VALID_MEETING_TYPES:
        cleaned["meeting_type"] = VALID_MEETING_TYPES[meeting]

    return cleaned


def ai_node(state: CRMState):
    """
    Main AI node.

    1. Build prompt
    2. Call Groq
    3. Parse JSON
    4. Normalize fields
    5. Store clean state
    """

    prompt = f"""
{SYSTEM_PROMPT}

User:

{state["user_input"]}
"""

    response = llm.invoke(prompt)

    parsed = parse_llm_response(response.content)

    extracted = normalize_data(parsed)

    state["tool_name"] = parsed.get("tool_name")

    state["extracted_data"] = extracted

    # Save raw LLM response for debugging
    state["llm_output"] = response.content

    return state