"""
============================================================
Level 3 : Automation Planner Graph
============================================================

This module defines the LangGraph workflow for the
Automation Planner.

Workflow

START
   │
   ▼
Analyze Test Cases
   │
   ▼
Generate Automation Plans
   │
   ▼
Format Output
   │
   ▼
END

Author : Dhanush
Project : AgentTest
"""

from langgraph.graph import (
    START,
    END,
    StateGraph,
)

from level3.planner.state import PlannerState

from level3.planner.nodes import (
    analyze_test_cases,
    generate_automation_plans,
    format_output,
)


# ==========================================================
# GRAPH BUILDER
# ==========================================================
from typing import Any

# def build_graph() -> Any:

def build_graph() -> Any:
    """
    Construct the Automation Planner workflow.

    Returns
    -------
    StateGraph
        Configured LangGraph workflow.
    """

    workflow = StateGraph(PlannerState)

    # ------------------------------------------------------
    # Register Nodes
    # ------------------------------------------------------

    workflow.add_node(
        "analyze_test_cases",
        analyze_test_cases,
    )

    workflow.add_node(
        "generate_automation_plans",
        generate_automation_plans,
    )

    workflow.add_node(
        "format_output",
        format_output,
    )

    # ------------------------------------------------------
    # Connect Graph
    # ------------------------------------------------------

    workflow.add_edge(
        START,
        "analyze_test_cases",
    )

    workflow.add_edge(
        "analyze_test_cases",
        "generate_automation_plans",
    )

    workflow.add_edge(
        "generate_automation_plans",
        "format_output",
    )

    workflow.add_edge(
        "format_output",
        END,
    )

    return workflow


# ==========================================================
# COMPILE GRAPH
# ==========================================================

def compile_graph():
    """
    Compile and return the Automation Planner graph.

    Returns
    -------
    Compiled LangGraph workflow.
    """

    workflow = build_graph()

    return workflow.compile()


# ==========================================================
# DEFAULT GRAPH INSTANCE
# ==========================================================

planner_graph = compile_graph()