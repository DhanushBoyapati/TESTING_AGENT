"""
============================================================
Level 3 : Script Generator Graph
============================================================

This module defines the LangGraph workflow for the
Automation Script Generator.

Workflow

START
    ↓
Generate Projects
    ↓
END

Author : Dhanush
Project : AgentTest
"""

from langgraph.graph import (
    StateGraph,
    START,
    END,
)

from level3.generator.ScriptGeneratorState import (
    ScriptGeneratorState,
)

from level3.generator.script_generator_node import (
    generate_projects,
)


# ==========================================================
# BUILD GRAPH
# ==========================================================

builder = StateGraph(
    ScriptGeneratorState
)

# ==========================================================
# NODES
# ==========================================================

builder.add_node(
    "generate_projects",
    generate_projects,
)

# ==========================================================
# EDGES
# ==========================================================

builder.add_edge(
    START,
    "generate_projects",
)

builder.add_edge(
    "generate_projects",
    END,
)

# ==========================================================
# COMPILE
# ==========================================================

script_generator_graph = builder.compile()