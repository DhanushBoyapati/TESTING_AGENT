from typing import TypedDict


class NFRState(TypedDict):
    requirements: str
    architecture: str
    tools: str

    raw_response: dict
    nfr_matrix: dict