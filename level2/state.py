from typing import TypedDict


class TestCaseState(TypedDict):
    """
    State object shared across all nodes
    in the Level 2 Test Case Generation Agent.
    """

    # Input from Level 1
    strategy_document: dict

    # Raw structured response returned by the LLM
    raw_response: dict

    # Final formatted output
    test_case_document: dict