"""
============================================================
Level 3 : Automation Planner Nodes
============================================================

This module contains the LangGraph nodes for the
Automation Planner.

Workflow

Analyze Test Cases
        ↓
Generate Automation Plans
        ↓
Format Output

Author : Dhanush
Project : AgentTest
"""

from __future__ import annotations

import os
from typing import List

from dotenv import load_dotenv

from langchain_openai import ChatOpenAI

from level2.schemas import TestCase

from level3.planner.state import PlannerState

from level3.planner.prompt import (
    SYSTEM_PROMPT,
    build_user_prompt,
)

from level3.planner.schema import (
    AutomationPlan,
    AutomationPlanningDocument,
)

from level3.planner.framework_catalog import (
    FrameworkInfo,
    get_framework_catalog,
    format_catalog_for_prompt,
)

# ==========================================================
# ENVIRONMENT
# ==========================================================

load_dotenv()


# ==========================================================
# LLM
# ==========================================================

def get_llm() -> ChatOpenAI:
    """
    Create and return the LLM instance used by the
    Automation Planner.

    Returns
    -------
    ChatOpenAI
        Configured OpenAI chat model.
    """

    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        raise ValueError(
            "OPENAI_API_KEY not found. "
            "Please configure it in your .env file."
        )

    return ChatOpenAI(
        model="gpt-4.1",
        temperature=0,
        api_key=api_key,
    )


# ==========================================================
# HELPERS
# ==========================================================

def build_framework_catalog(
    frameworks: List[FrameworkInfo],
) -> str:
    """
    Convert the framework catalog into a prompt-friendly
    representation.

    Parameters
    ----------
    frameworks : List[FrameworkInfo]

    Returns
    -------
    str
    """

    return format_catalog_for_prompt(frameworks)


def create_planner_prompt(
    test_case: TestCase,
    frameworks: List[FrameworkInfo],
) -> str:
    """
    Create the final prompt for one Level 2 test case.

    Parameters
    ----------
    test_case : TestCase

    frameworks : List[FrameworkInfo]

    Returns
    -------
    str
    """

    formatted_catalog = build_framework_catalog(
        frameworks
    )

    return build_user_prompt(
        test_case=test_case,
        framework_catalog=formatted_catalog,
    )



# ==========================================================
# NODE 1
# ==========================================================

def analyze_test_cases(state: PlannerState) -> PlannerState:
    """
    Analyze and validate the Level 2 Test Case Document.

    Responsibilities
    ----------------
    1. Validate the Level 2 output.
    2. Load the framework catalog.
    3. Store the catalog in the state.
    4. Reset planner outputs.

    Parameters
    ----------
    state : PlannerState

    Returns
    -------
    PlannerState
        Updated planner state.
    """

    print("\n[1] Analyze Test Cases")

    # ------------------------------------------------------
    # Validate Level 2 Output
    # ------------------------------------------------------

    level2_output = state["level2_output"]

    if level2_output is None:
        raise ValueError(
            "Level 2 output is missing."
        )

    if not level2_output.test_cases:
        raise ValueError(
            "No test cases found in the Level 2 output."
        )

    # ------------------------------------------------------
    # Load Framework Catalog
    # ------------------------------------------------------

    framework_catalog = get_framework_catalog()

    if not framework_catalog:
        raise ValueError(
            "Framework catalog is empty."
        )

    # ------------------------------------------------------
    # Update State
    # ------------------------------------------------------

    state["framework_catalog"] = framework_catalog

    # Reset intermediate state before generation
    state["automation_plans"] = []

    # ------------------------------------------------------
    # Logging
    # ------------------------------------------------------

    print(
        f"Agent Name          : {level2_output.agent_name}"
    )

    print(
        f"Total Test Cases    : {len(level2_output.test_cases)}"
    )

    print(
        f"Frameworks Loaded   : {len(framework_catalog)}"
    )

    print(
        "Automation Planner initialization completed."
    )

    return state


# ==========================================================
# NODE 2
# ==========================================================

def generate_automation_plans(state: PlannerState) -> PlannerState:
    """
    Generate automation plans for every Level 2 test case.

    Responsibilities
    ----------------
    1. Process one test case at a time.
    2. Build the planner prompt.
    3. Invoke the LLM with structured output.
    4. Collect AutomationPlan objects.
    5. Store the plans in the shared state.

    Parameters
    ----------
    state : PlannerState

    Returns
    -------
    PlannerState
    """

    print("\n[2] Generating Automation Plans")

    # ------------------------------------------------------
    # Load Resources
    # ------------------------------------------------------

    planner_llm = get_llm().with_structured_output(
        AutomationPlan
    )

    framework_catalog = state["framework_catalog"]

    formatted_catalog = format_catalog_for_prompt(
        framework_catalog
    )

    automation_plans: List[AutomationPlan] = []

    test_cases = state["level2_output"].test_cases

    total_cases = len(test_cases)

    # ------------------------------------------------------
    # Process Each Test Case
    # ------------------------------------------------------

    for index, test_case in enumerate(test_cases, start=1):

        print(
            f"\nPlanning [{index}/{total_cases}] : "
            f"{test_case.test_case_id}"
        )

        state["current_test_case"] = test_case

        planner_prompt = build_user_prompt(
            test_case=test_case,
            framework_catalog=formatted_catalog,
        )

        state["planner_prompt"] = planner_prompt

        try:

            automation_plan: AutomationPlan = planner_llm.invoke(
                [
                    (
                        "system",
                        SYSTEM_PROMPT,
                    ),
                    (
                        "user",
                        planner_prompt,
                    ),
                ]
            )

            automation_plans.append(
                automation_plan
            )

            print(
                f"✓ Successfully generated plan for "
                f"{test_case.test_case_id}"
            )

        except Exception as exc:

            print(
                f"✗ Failed to generate plan for "
                f"{test_case.test_case_id}"
            )

            print(exc)

            raise RuntimeError(
                f"Planner failed for "
                f"{test_case.test_case_id}"
            ) from exc

    # ------------------------------------------------------
    # Save Output
    # ------------------------------------------------------

    state["automation_plans"] = automation_plans

    print(
        f"\nGenerated {len(automation_plans)} "
        f"automation plan(s)."
    )

    return state


# ==========================================================
# NODE 3
# ==========================================================

def format_output(state: PlannerState) -> PlannerState:
    """
    Format the final Automation Planning Document.

    Responsibilities
    ----------------
    1. Collect all generated automation plans.
    2. Build the final AutomationPlanningDocument.
    3. Store the document in the shared state.

    Parameters
    ----------
    state : PlannerState

    Returns
    -------
    PlannerState
    """

    print("\n[3] Formatting Output")

    # ------------------------------------------------------
    # Load Required State
    # ------------------------------------------------------

    level2_document = state["level2_output"]

    automation_plans = state["automation_plans"]

    if not automation_plans:
        raise ValueError(
            "No automation plans were generated."
        )

    # ------------------------------------------------------
    # Build Summary Statistics
    # ------------------------------------------------------

    total_test_cases = len(automation_plans)

    total_frameworks = sum(
        len(plan.selected_frameworks)
        for plan in automation_plans
    )

    average_frameworks = (
        total_frameworks / total_test_cases
    )

    summary = (
        f"The Automation Planner analyzed "
        f"{total_test_cases} test case(s) and "
        f"recommended {total_frameworks} framework "
        f"selection(s), averaging "
        f"{average_frameworks:.1f} framework(s) "
        f"per test case."
    )

    # ------------------------------------------------------
    # Build Final Document
    # ------------------------------------------------------

    planning_document = AutomationPlanningDocument(
        agent_name=level2_document.agent_name,
        generated_from="TestCaseDocument",
        planner_version="1.0",
        automation_plans=automation_plans,
        summary=summary,
    )

    # ------------------------------------------------------
    # Save to State
    # ------------------------------------------------------

    state["planning_document"] = planning_document

    print("\nAutomation Planning Completed")

    print(
        f"Generated Plans      : {total_test_cases}"
    )

    print(
        f"Framework Selections : {total_frameworks}"
    )

    return state