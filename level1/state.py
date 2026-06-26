from typing import TypedDict


class StrategyState(TypedDict):
    nfr_input: dict

    raw_response: dict

    strategy_document: dict