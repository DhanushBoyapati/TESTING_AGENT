from langgraph.graph import (
    StateGraph,
    START,
    END,
)

from .nodes import (
    analyze_strategy,
    generate_test_cases,
    format_output,
)

from .state import TestCaseState


def build_testcase_agent():

    graph = StateGraph(TestCaseState)

    graph.add_node(
        "analyze_strategy",
        analyze_strategy
    )

    graph.add_node(
        "generate_test_cases",
        generate_test_cases
    )

    graph.add_node(
        "format_output",
        format_output
    )

    graph.add_edge(
        START,
        "analyze_strategy"
    )

    graph.add_edge(
        "analyze_strategy",
        "generate_test_cases"
    )

    graph.add_edge(
        "generate_test_cases",
        "format_output"
    )

    graph.add_edge(
        "format_output",
        END
    )

    return graph.compile()