from typing import TypedDict, List

class CustomerState(TypedDict):
    customer_name: str
    query: str
    intent: str
    retrieved_docs: List[str]
    approval_required: bool
    approved: bool
    history: str
    response: str