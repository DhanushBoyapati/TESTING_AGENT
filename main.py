import json

# from dotenv import load_dotenv

from level0.graph import build_nfr_agent

from level0.inputs import (
    REQUIREMENTS,
    ARCHITECTURE,
    TOOLS
)



# load_dotenv()



def main():

    print("\n=== AgentTest ===")
    print("Level 0 - NFR Discovery Agent\n")



    agent = build_nfr_agent()



    result = agent.invoke(
        {
            "requirements": REQUIREMENTS,
            "architecture": ARCHITECTURE,
            "tools": TOOLS,
            "raw_response": {},
            "nfr_matrix": {}
        }
    )



    print("\n=== NFR COVERAGE MATRIX ===\n")

    print(
        json.dumps(
            result["nfr_matrix"],
            indent=2
        )
    )

    with open("outputs/level0_output.json", "w") as f:
        json.dump(
        result["nfr_matrix"],
        f,
        indent=4
    )



if __name__ == "__main__":
    main()