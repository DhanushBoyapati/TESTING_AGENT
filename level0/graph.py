from langgraph.graph import (
    StateGraph,
    START,
    END
)

from .state import NFRState

from .nodes import (
    analyze_input,
    discover_nfr,
    format_output
)


def build_nfr_agent():

    graph = StateGraph(NFRState)

    graph.add_node(
        "analyze_input",
        analyze_input
    )

    graph.add_node(
        "discover_nfr",
        discover_nfr
    )

    graph.add_node(
        "format_output",
        format_output
    )



    graph.add_edge(
        START,
        "analyze_input"
    )

    graph.add_edge(
        "analyze_input",
        "discover_nfr"
    )

    graph.add_edge(
        "discover_nfr",
        "format_output"
    )

    graph.add_edge(
        "format_output",
        END
    )



    return graph.compile()