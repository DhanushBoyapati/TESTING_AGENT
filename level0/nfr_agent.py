import json
from typing import TypedDict
from langgraph.graph import StateGraph, START, END
from langchain_openai import ChatOpenAI
from prompt import SYSTEM_PROMPT, build_user_prompt

# 1. Define State
class NFRState(TypedDict):
    requirements: str
    architecture: str
    tools: str
    raw_response: str
    nfr_matrix: dict

# 2. Initialize LLM
llm = ChatOpenAI(model="gpt-4o-mini", temperature=0)

# 3. Node 1 — analyze_input
def analyze_input(state: NFRState) -> NFRState:
    print("Analyzing inputs...")
    return state

# 4. Node 2 — discover_nfr
def discover_nfr(state: NFRState) -> NFRState:
    print("Discovering NFRs...")
    
    user_prompt = build_user_prompt(
        state["requirements"],
        state["architecture"],
        state["tools"]
    )
    
    response = llm.invoke([
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user",   "content": user_prompt}
    ])
    
    return {**state, "raw_response": response.content}

# 5. Node 3 — format_output
def format_output(state: NFRState) -> NFRState:
    print("Formatting output...")
    
    try:
        nfr_matrix = json.loads(state["raw_response"])
    except json.JSONDecodeError:
        nfr_matrix = {"error": "Failed to parse JSON", 
                      "raw": state["raw_response"]}
    
    return {**state, "nfr_matrix": nfr_matrix}

# 6. Build Graph
def build_nfr_agent():
    graph = StateGraph(NFRState)
    
    graph.add_node("analyze_input", analyze_input)
    graph.add_node("discover_nfr",  discover_nfr)
    graph.add_node("format_output", format_output)
    
    graph.add_edge(START,          "analyze_input")
    graph.add_edge("analyze_input","discover_nfr")
    graph.add_edge("discover_nfr", "format_output")
    graph.add_edge("format_output", END)
    
    return graph.compile()