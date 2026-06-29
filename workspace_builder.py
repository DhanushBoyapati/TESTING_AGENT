"""
============================================================
Level 4 : Workspace Builder
============================================================

This module reconstructs the executable automation
workspace from the Level 3 Script Generator output.

Workflow
--------
1. Load Script Generation JSON
2. Validate using ProjectGenerationDocument
3. Create workspace
4. Create one folder for each test case
5. Write every generated file
6. Return workspace path

Author : Dhanush
Project : AgentTest
"""

import json
from pathlib import Path

from level3.generator.ScriptGenerationDocument import (
    ProjectGenerationDocument,
)

# ==========================================================
# PATHS
# ==========================================================

SCRIPT_GENERATOR_OUTPUT = Path(
    "outputs/script_generator_output.json"
)

WORKSPACE_ROOT = Path(
    "level4/workspace"
)


# ==========================================================
# LOAD LEVEL 3 OUTPUT
# ==========================================================

def load_script_generation_document(
) -> ProjectGenerationDocument:
    """
    Load and validate the Level 3 output.

    Returns
    -------
    ProjectGenerationDocument
    """

    if not SCRIPT_GENERATOR_OUTPUT.exists():
        raise FileNotFoundError(
            f"Script Generator output not found:\n"
            f"{SCRIPT_GENERATOR_OUTPUT.resolve()}"
        )

    with SCRIPT_GENERATOR_OUTPUT.open(
        "r",
        encoding="utf-8",
    ) as file:

        data = json.load(file)

    return ProjectGenerationDocument.model_validate(
        data
    )


# ==========================================================
# BUILD WORKSPACE
# ==========================================================

def build_workspace(
    document: ProjectGenerationDocument,
) -> Path:
    """
    Build the execution workspace.

    Parameters
    ----------
    document : ProjectGenerationDocument

    Returns
    -------
    Path
        Workspace directory.
    """

    WORKSPACE_ROOT.mkdir(
        parents=True,
        exist_ok=True,
    )

    print("\nCreating execution workspace...\n")

    for project in document.generated_projects:

        project_folder = (
            WORKSPACE_ROOT /
            project.test_case_id
        )

        project_folder.mkdir(
            parents=True,
            exist_ok=True,
        )

        print(
            f"Created folder : "
            f"{project_folder.name}"
        )

        for generated_file in project.generated_files:

            output_file = (
                project_folder /
                generated_file.file_name
            )

            output_file.parent.mkdir(
                parents=True,
                exist_ok=True,
            )

            output_file.write_text(
                generated_file.content,
                encoding="utf-8",
            )

            print(
                f"   Created : "
                f"{generated_file.file_name}"
            )

    return WORKSPACE_ROOT


# ==========================================================
# MAIN
# ==========================================================

def main() -> None:

    print(
        "\nLoading Script Generator output..."
    )

    document = load_script_generation_document()

    print(
        "Successfully loaded "
        f"{len(document.generated_projects)} "
        "generated project(s).\n"
    )

    workspace = build_workspace(
        document
    )

    print("\nWorkspace created successfully.\n")

    print(
        f"Location:\n{workspace.resolve()}"
    )


if __name__ == "__main__":
    main()