from typing import TypedDict, Optional, Dict, Any


class CRMState(TypedDict):
    # Original user message
    user_input: str

    # Tool selected by AI
    tool_name: Optional[str]

    # Data extracted from the LLM
    extracted_data: Dict[str, Any]

    # Final response shown to user
    response: str

    # Tool execution status
    success: bool

    # Optional error message
    error: Optional[str]