"""
============================================================
Level 3 : Automation Planner Runner
============================================================

Loads the Level 2 Test Case document,
runs the Automation Planner,
and saves the Automation Planning Document.

Author : Dhanush
Project : AgentTest
"""

from __future__ import annotations

import json
from pathlib import Path

from level2.schemas import TestCaseDocument

from level3.planner.state import PlannerState
from level3.planner.graph import planner_graph


# ==========================================================
# CONFIGURATION
# ==========================================================

INPUT_FILE = Path("outputs/level2_output.json")

OUTPUT_FILE = Path("outputs/level3_planner.json")

# Development mode
#
# Process only the first few test cases.
# Set to None to process every test case.
#
MAX_TEST_CASES = 4


# ==========================================================
# HELPER FUNCTIONS
# ==========================================================

def load_level2_document() -> TestCaseDocument:
    """
    Load the Level 2 output document.

    Returns
    -------
    TestCaseDocument
    """

    if not INPUT_FILE.exists():

        raise FileNotFoundError(
            f"Level 2 output not found:\n{INPUT_FILE}"
        )

    with open(
        INPUT_FILE,
        "r",
        encoding="utf-8",
    ) as file:

        data = json.load(file)

    return TestCaseDocument.model_validate(data)


def prepare_input(
    document: TestCaseDocument,
) -> TestCaseDocument:
    """
    Prepare the Level 2 document for the planner.

    During development,
    only the first MAX_TEST_CASES are processed.

    Returns
    -------
    TestCaseDocument
    """

    if MAX_TEST_CASES is None:

        return document

    return TestCaseDocument(

        agent_name=document.agent_name,

        generated_from=document.generated_from,

        test_cases=document.test_cases[:MAX_TEST_CASES],

        # test_type=document.test_type,

        summary=document.summary,
    )

# ==========================================================
# RUNNER
# ==========================================================

def run_planner() -> None:
    """
    Execute the Level 3 Automation Planner.
    """

    print("\n========================================")
    print("AgentTest")
    print("Level 3 - Automation Planner")
    print("========================================")

    # ------------------------------------------------------
    # Load Level 2 Output
    # ------------------------------------------------------

    print("\n[1] Loading Level 2 Output")

    level2_document = load_level2_document()

    level2_document = prepare_input(
        level2_document
    )

    print(
        f"Loaded {len(level2_document.test_cases)} "
        f"test case(s)."
    )

    # ------------------------------------------------------
    # Build Initial State
    # ------------------------------------------------------

    initial_state = {
        "level2_output": level2_document
    }

    # ------------------------------------------------------
    # Execute Planner
    # ------------------------------------------------------

    print("\n[2] Running Automation Planner")

    result = planner_graph.invoke(
        initial_state
    )

    planning_document = result["planning_document"]

    # ------------------------------------------------------
    # Print Output
    # ------------------------------------------------------

    print("\n[3] Automation Planning Completed")

    print(
        planning_document.model_dump_json(
            indent=4
        )
    )

    # ------------------------------------------------------
    # Save Output
    # ------------------------------------------------------

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with open(
        OUTPUT_FILE,
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            planning_document.model_dump(),
            file,
            indent=4,
            ensure_ascii=False,
        )

    print(
        f"\nPlanner output saved to:\n{OUTPUT_FILE}"
    )


# ==========================================================
# ENTRY POINT
# ==========================================================

if __name__ == "__main__":

    try:

        run_planner()

    except KeyboardInterrupt:

        print("\nExecution cancelled by user.")

    except Exception as exc:

        print("\nPlanner execution failed.")

        raise exc