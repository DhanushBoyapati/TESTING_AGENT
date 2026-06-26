from langchain_openai import ChatOpenAI

from .schemas import TestingStrategyDocument
from .prompt import SYSTEM_PROMPT, build_user_prompt

import os
from dotenv import load_dotenv

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0,
    api_key=api_key
)


structured_llm = llm.with_structured_output(
    TestingStrategyDocument
)


def analyze_nfrs(state):
    print("\n[1] Analyze NFR Matrix")

    return state


def generate_strategy(state):
    print("\n[2] Generating Testing Strategy")

    prompt = build_user_prompt(
        state["nfr_input"]
    )

    result = structured_llm.invoke(
        [
            {
                "role": "system",
                "content": SYSTEM_PROMPT
            },
            {
                "role": "user",
                "content": prompt
            }
        ]
    )

    return {
        **state,
        "raw_response": result.model_dump()
    }


def format_output(state):
    print("\n[3] Formatting Output")

    return {
        **state,
        "strategy_document":
        state["raw_response"]
    }