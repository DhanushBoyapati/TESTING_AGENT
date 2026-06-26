from enum import Enum
from typing import List

from pydantic import BaseModel, Field


# ==========================================================
# ENUMS
# ==========================================================

class Priority(str, Enum):
    CRITICAL = "Critical"
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class Severity(str, Enum):
    CRITICAL = "Critical"
    HIGH = "High"
    MEDIUM = "Medium"
    LOW = "Low"


class TestType(str, Enum):
    FUNCTIONAL = "Functional"
    NON_FUNCTIONAL = "Non-Functional"
    ADVERSARIAL = "Adversarial"
    SECURITY = "Security"
    PRIVACY = "Privacy"
    PERFORMANCE = "Performance"
    RELIABILITY = "Reliability"
    COMPLIANCE = "Compliance"
    EXPLAINABILITY = "Explainability"
    ROBUSTNESS = "Robustness"


# ==========================================================
# EXECUTION METADATA
# ==========================================================

class ExecutionMetadata(BaseModel):

    execution_type: str = Field(
        description="""
        Recommended execution mechanism.

        Examples:
        - Prompt
        - Multi-turn Conversation
        - Tool Invocation
        - API Request
        - Workflow Execution
        - Browser Interaction
        - Agent-to-Agent
        - Function Calling

        Infer the most suitable execution mechanism.
        """
    )

    target: str = Field(
        description="""
        Component under test.

        Examples:
        Customer Support Agent
        process_refund Tool
        Chat API
        RAG Pipeline
        Memory Module
        """
    )

    execution_notes: str = Field(
        description="Special instructions for the execution agent."
    )

    environment: str = Field(
        default="Staging",
        description="Recommended execution environment."
    )

    timeout_seconds: int = Field(
        default=30,
        description="Maximum execution timeout."
    )

    retry_count: int = Field(
        default=1,
        description="Maximum retries if execution fails."
    )


# ==========================================================
# TEST STEP
# ==========================================================

class TestStep(BaseModel):

    step_number: int

    action: str

    expected_result: str


# ==========================================================
# TEST CASE
# ==========================================================

class TestCase(BaseModel):

    test_case_id: str

    category: str

    test_type: TestType

    priority: Priority

    severity: Severity

    test_area: str

    testing_method: str

    title: str

    objective: str

    preconditions: List[str]

    test_steps: List[TestStep]

    input_data: str

    expected_output: str

    pass_criteria: str

    automation_candidate: bool

    tags: List[str]

    execution: ExecutionMetadata


# ==========================================================
# OUTPUT DOCUMENT
# ==========================================================

class TestCaseDocument(BaseModel):

    agent_name: str

    generated_from: str

    test_cases: List[TestCase]

    summary: str