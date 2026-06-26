import json
from pathlib import Path

from dotenv import load_dotenv

from level2.graph import build_testcase_agent


load_dotenv()


def main():

    print("\n=== AgentTest ===")
    print("Level 2 - Test Case Generation Agent\n")

    # ----------------------------------------------------
    # Load Level 1 Output
    # ----------------------------------------------------

    input_file = Path("outputs/level1_output.json")

    if not input_file.exists():
        print("Error: outputs/level1_output.json not found.")
        print("Run Level 1 first.")
        return

    with open(input_file, "r", encoding="utf-8") as f:
        strategy_document = json.load(f)

    # ----------------------------------------------------
    # Build Agent
    # ----------------------------------------------------

    agent = build_testcase_agent()

    # ----------------------------------------------------
    # Run Agent
    # ----------------------------------------------------

    result = agent.invoke(
        {
            "strategy_document": strategy_document,
            "raw_response": {},
            "test_case_document": {},
        }
    )

    # ----------------------------------------------------
    # Display Output
    # ----------------------------------------------------

    print("\n=== TEST CASE DOCUMENT ===\n")

    print(
        json.dumps(
            result["test_case_document"],
            indent=4,
            ensure_ascii=False
        )
    )

    # ----------------------------------------------------
    # Save Output
    # ----------------------------------------------------

    output_dir = Path("outputs")
    output_dir.mkdir(exist_ok=True)

    output_file = output_dir / "level2_output.json"

    with open(output_file, "w", encoding="utf-8") as f:
        json.dump(
            result["test_case_document"],
            f,
            indent=4,
            ensure_ascii=False
        )

    print(f"\nLevel 2 output saved to: {output_file}")


if __name__ == "__main__":
    main()