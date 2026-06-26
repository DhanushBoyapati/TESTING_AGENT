from langchain_openai import ChatOpenAI

from .schemas import NFRMatrix
from .prompt import (
    SYSTEM_PROMPT,
    build_user_prompt
)



# OpenAI model

llm = ChatOpenAI(
    model="gpt-4o-mini",
    api_key="your_api",
    temperature=0
)



# Structured Output Model

structured_llm = llm.with_structured_output(
    NFRMatrix
)



def analyze_input(state):

    print("\n[1] Analyze Input")

    print("Requirements received")
    print("Architecture received")
    print("Tools received")

    return state



def discover_nfr(state):

    print("\n[2] Discovering NFRs")

    prompt = build_user_prompt(
        state["requirements"],
        state["architecture"],
        state["tools"]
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
        "nfr_matrix": state["raw_response"]
    }