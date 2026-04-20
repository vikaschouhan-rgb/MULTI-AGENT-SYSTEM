from typing import TypedDict, List

class AgentState(TypedDict):
    messages: List[str]
    next: str