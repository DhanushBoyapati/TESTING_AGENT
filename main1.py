import json

from level1.graph import build_strategy_agent


def main():

    with open("outputs/level0_output.json","r") as f:
        nfr_matrix = json.load(f)

    strategy_agent = build_strategy_agent()

    result = strategy_agent.invoke(
        {
            "nfr_input": nfr_matrix,
            "raw_response": {},
            "strategy_document": {}
        }
    )

    print(
        json.dumps(
            result["strategy_document"],
            indent=4
        )
    )

    with open(
    "outputs/level1_output.json","w") as f:
        json.dump(
        result["strategy_document"],
        f,
        indent=4
    )
    



if __name__ == "__main__":
    main()