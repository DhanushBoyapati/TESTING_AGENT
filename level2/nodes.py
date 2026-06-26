import os

from dotenv import load_dotenv
from langchain_openai import ChatOpenAI

from .prompt import SYSTEM_PROMPT, build_user_prompt
from .schemas import TestCaseDocument
from .state import TestCaseState

load_dotenv()


# ----------------------------------
# Initialize LLM
# ----------------------------------

llm = ChatOpenAI(
    model="gpt-4.1-mini",
    temperature=0,
    api_key=os.getenv("OPENAI_API_KEY")
)

structured_llm = llm.with_structured_output(TestCaseDocument)


# ----------------------------------
# Node 1
# ----------------------------------

def analyze_strategy(state: TestCaseState):

    print("\n[1] Analyze Testing Strategy")

    strategy = state["strategy_document"]

    print(
        f"Agent: {strategy.get('agent_name', 'Unknown')}"
    )

    print(
        f"Strategies Found: {len(strategy.get('testing_strategies', []))}"
    )

    return state


# ----------------------------------
# Node 2
# ----------------------------------

def generate_test_cases(state: TestCaseState):

    print("\n[2] Generating Test Cases")

    user_prompt = build_user_prompt(
        state["strategy_document"]
    )

    response = structured_llm.invoke(
        [
            {
                "role": "system",
                "content": SYSTEM_PROMPT,
            },
            {
                "role": "user",
                "content": user_prompt,
            },
        ]
    )

    return {
        **state,
        "raw_response": response.model_dump()
    }


# ----------------------------------
# Node 3
# ----------------------------------

def format_output(state: TestCaseState):

    print("\n[3] Formatting Output")

    return {
        **state,
        "test_case_document": state["raw_response"]
    }