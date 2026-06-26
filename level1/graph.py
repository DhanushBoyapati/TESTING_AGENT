from langgraph.graph import (
    StateGraph,
    START,
    END
)

from .state import StrategyState

from .nodes import (
    analyze_nfrs,
    generate_strategy,
    format_output
)


def build_strategy_agent():

    graph = StateGraph(
        StrategyState
    )

    graph.add_node(
        "analyze_nfrs",
        analyze_nfrs
    )

    graph.add_node(
        "generate_strategy",
        generate_strategy
    )

    graph.add_node(
        "format_output",
        format_output
    )

    graph.add_edge(
        START,
        "analyze_nfrs"
    )

    graph.add_edge(
        "analyze_nfrs",
        "generate_strategy"
    )

    graph.add_edge(
        "generate_strategy",
        "format_output"
    )

    graph.add_edge(
        "format_output",
        END
    )

    return graph.compile()