"""
============================================================
Level 3 : Script Generator Main
============================================================

This module executes the Automation Script Generator.

Workflow

1. Load Level 2 Test Case Document
2. Load Automation Planning Document
3. Prepare Planner Document (Development Mode)
4. Invoke the Script Generator Graph
5. Save Generated Automation Projects

Author : Dhanush
Project : AgentTest
"""

import json
from pathlib import Path

from dotenv import load_dotenv

from level2.schemas import TestCaseDocument

from level3.planner.schema import (
    AutomationPlanningDocument,
)

from level3.generator.ScriptGeneratorState import (
    ScriptGeneratorState,
)

from level3.generator.script_generator_graph import (
    script_generator_graph,
)

load_dotenv()

# ==========================================================
# DEVELOPMENT SETTINGS
# ==========================================================

# None -> Process every Automation Plan
# 1    -> Process only one Automation Plan
MAX_PROJECTS = 2

# ==========================================================
# FILE PATHS
# ==========================================================

LEVEL2_OUTPUT = Path("outputs/level2_output.json")

PLANNER_OUTPUT = Path("outputs/level3_planner.json")

OUTPUT_FILE = Path("outputs/script_generator_output.json")

# ==========================================================
# LOAD INPUT DOCUMENTS
# ==========================================================

def load_level2_document() -> TestCaseDocument:
    """
    Load the Level 2 Test Case Document.

    Returns
    -------
    TestCaseDocument
        Validated Level 2 output.
    """

    with LEVEL2_OUTPUT.open(
        "r",
        encoding="utf-8",
    ) as file:

        data = json.load(file)

    return TestCaseDocument.model_validate(data)


def load_planner_document() -> AutomationPlanningDocument:
    """
    Load the Automation Planning Document.

    Returns
    -------
    AutomationPlanningDocument
        Validated Planner output.
    """

    with PLANNER_OUTPUT.open(
        "r",
        encoding="utf-8",
    ) as file:

        data = json.load(file)

    return AutomationPlanningDocument.model_validate(data)

# ==========================================================
# PREPARE PLANNER DOCUMENT
# ==========================================================

def prepare_planner_document(
    document: AutomationPlanningDocument,
) -> AutomationPlanningDocument:
    """
    Prepare the Planner document for the Script Generator.

    During development, only the first
    MAX_PROJECTS automation plans are processed.

    Returns
    -------
    AutomationPlanningDocument
    """

    if MAX_PROJECTS is None:

        return document

    return AutomationPlanningDocument(

        agent_name=document.agent_name,

        generated_from=document.generated_from,

        planner_version=document.planner_version,

        automation_plans=document.automation_plans[
            :MAX_PROJECTS
        ],

        summary=document.summary,
    )
# ==========================================================
# MAIN
# ==========================================================

def main() -> None:
    """
    Execute the Script Generator.
    """

    print("\nLoading Level 2 Test Case Document...")

    level2_document = load_level2_document()

    print("Loading Automation Planning Document...")

    planner_document = prepare_planner_document(
        load_planner_document()
    )

    print("\nGenerating automation project(s)...")

    # ------------------------------------------------------
    # Initial State
    # ------------------------------------------------------

    initial_state: ScriptGeneratorState = {

        # Input Documents
        "level2_document": level2_document,
        "planner_document": planner_document,

        # Current Processing Objects
        "current_test_case": None,
        "current_plan": None,

        # Prompt
        "generator_prompt": "",

        # Intermediate Output
        "generated_projects": [],

        # Final Output
        "project_generation_document": None,
    }

    # ------------------------------------------------------
    # Invoke Graph
    # ------------------------------------------------------

    final_state = script_generator_graph.invoke(
        initial_state
    )

    project_document = final_state.get(
        "project_generation_document"
    )

    if project_document is None:
        raise RuntimeError(
            "Script Generator did not produce a "
            "ProjectGenerationDocument."
        )

    print(
        f"\nSuccessfully generated "
        f"{len(project_document.generated_projects)} "
        f"automation project(s)."
    )

    # ------------------------------------------------------
    # Save Output
    # ------------------------------------------------------

    OUTPUT_FILE.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    with OUTPUT_FILE.open(
        "w",
        encoding="utf-8",
    ) as file:

        json.dump(
            project_document.model_dump(),
            file,
            indent=4,
            ensure_ascii=False,
        )

    print(
        f"\nOutput saved to:\n{OUTPUT_FILE.resolve()}"
    )

# ==========================================================
# ENTRY POINT
# ==========================================================

if __name__ == "__main__":
    main()