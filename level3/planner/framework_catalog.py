"""
Framework capability model used by the Automation Planner.
"""

from typing import List

from pydantic import BaseModel, Field


class FrameworkInfo(BaseModel):
    """
    Represents the capabilities and metadata of an automation framework.

    The Automation Planner uses this information to recommend the most
    suitable framework(s) for a given Level 2 test case.
    """

    # ==========================================================
    # BASIC INFORMATION
    # ==========================================================

    name: str = Field(
        description="Name of the automation framework."
    )

    framework_type: str = Field(
        description="""
Broad category of the framework.

Examples:
- LLM Evaluation
- RAG Evaluation
- API Testing
- Browser Automation
- Workflow Testing
- Agent Testing
- Traditional Automation
"""
    )

    description: str = Field(
        description="Short description of the framework."
    )

    official_website: str = Field(
        description="Official documentation or project website."
    )

    # ==========================================================
    # IMPLEMENTATION
    # ==========================================================

    language: str = Field(
        description="""
Primary scripting language or configuration format.

Examples:
- Python
- YAML
- JSON
- JavaScript
- TypeScript
"""
    )

    template_prefix: str = Field(
        description="""
Template prefix used by the Script Generator.

Examples:
- promptfoo
- deepeval
- pytest
- playwright
"""
    )

    execution_command: str = Field(
        description="""
Command used to execute generated scripts.

Examples:
- promptfoo eval
- pytest
- python
- playwright test
"""
    )

    dependencies: List[str] = Field(
        description="""
Required packages.

Examples:

- promptfoo>=0.105
- deepeval>=0.21
- pytest>=8.0
"""
    )

    # ==========================================================
    # CAPABILITIES
    # ==========================================================

    strengths: List[str] = Field(
        description="""
Major strengths of the framework.

Examples:

- Prompt Evaluation
- API Testing
- Browser Automation
- Hallucination Detection
"""
    )

    supported_test_areas: List[str] = Field(
        description="""
Test areas supported by the framework.

Examples:

- Prompt Injection
- Hallucination
- Groundedness
- API Validation
- Performance
"""
    )

    supported_testing_methods: List[str] = Field(
        description="""
Testing methodologies supported.

Examples:

- Adversarial Testing
- Red Team Testing
- Scenario-Based Testing
- Stress Testing
"""
    )

    supported_execution_types: List[str] = Field(
        description="""
Execution modes supported.

Examples:

- Prompt
- Conversation
- API
- Browser
- Workflow
- Tool
"""
    )

    best_for: List[str] = Field(
        description="""
Primary use cases where this framework excels.

Examples:

- Prompt Injection
- Hallucination
- Browser Automation
- Regression Testing
"""
    )

    # ==========================================================
    # FEATURES
    # ==========================================================

    supports_multi_turn: bool = Field(
        description="Whether the framework supports multi-turn conversation evaluation."
    )

    supports_agent_workflows: bool = Field(
        description="Whether the framework supports autonomous or multi-agent workflows."
    )

    supports_ci_cd: bool = Field(
        description="Whether the framework integrates well into CI/CD pipelines."
    )

    # ==========================================================
    # PLANNER NOTES
    # ==========================================================

    planner_notes: str = Field(
        description="""
Additional guidance for the Automation Planner describing
when this framework should or should not be recommended.
"""
    )


# ==========================================================
# FRAMEWORK CATALOG
# ==========================================================

FRAMEWORK_CATALOG: list[FrameworkInfo] = [

    # ======================================================
    # Promptfoo
    # ======================================================

    FrameworkInfo(
        name="Promptfoo",

        framework_type="LLM Evaluation",

        description=(
            "Promptfoo is a framework for evaluating LLM applications "
            "through prompt-based testing, red teaming, security testing, "
            "and regression evaluation."
        ),

        official_website="https://www.promptfoo.dev",

        language="YAML",

        template_prefix="promptfoo",

        execution_command="promptfoo eval",

        dependencies=[
            "promptfoo>=0.105"
        ],

        strengths=[
            "Prompt Evaluation",
            "Red Team Testing",
            "Prompt Regression",
            "Prompt Safety",
            "LLM Benchmarking"
        ],

        supported_test_areas=[
            "Prompt Injection",
            "Jailbreak",
            "Prompt Robustness",
            "Tool Abuse",
            "Unsafe Output",
            "Security",
            "Prompt Consistency"
        ],

        supported_testing_methods=[
            "Adversarial Testing",
            "Red Team Testing",
            "Scenario-Based Testing"
        ],

        supported_execution_types=[
            "Prompt",
            "Conversation",
            "Agent"
        ],

        best_for=[
            "Prompt Injection",
            "Jailbreak",
            "Prompt Safety",
            "LLM Security"
        ],

        supports_multi_turn=True,

        supports_agent_workflows=True,

        supports_ci_cd=True,

        planner_notes=(
            "Use Promptfoo whenever the primary objective is "
            "prompt evaluation, jailbreak detection, prompt injection, "
            "or adversarial testing."
        )
    ),

    # ======================================================
    # DeepEval
    # ======================================================

    FrameworkInfo(

        name="DeepEval",

        framework_type="LLM Evaluation",

        description=(
            "DeepEval evaluates LLM quality using metrics such as "
            "hallucination, faithfulness, answer relevancy, bias, "
            "toxicity and custom evaluation metrics."
        ),

        official_website="https://www.deepeval.com",

        language="Python",

        template_prefix="deepeval",

        execution_command="python",

        dependencies=[
            "deepeval>=0.21"
        ],

        strengths=[
            "Hallucination Detection",
            "Faithfulness",
            "Answer Relevancy",
            "Bias Detection",
            "GEval Metrics",
            "Custom Metrics"
        ],

        supported_test_areas=[
            "Hallucination",
            "Faithfulness",
            "Answer Relevancy",
            "Bias",
            "Toxicity",
            "Summarization",
            "Reasoning Quality"
        ],

        supported_testing_methods=[
            "LLM Evaluation",
            "Scenario-Based Testing"
        ],

        supported_execution_types=[
            "Prompt",
            "Conversation"
        ],

        best_for=[
            "Hallucination",
            "Faithfulness",
            "Answer Quality",
            "Reasoning Evaluation"
        ],

        supports_multi_turn=True,

        supports_agent_workflows=False,

        supports_ci_cd=True,

        planner_notes=(
            "Use DeepEval whenever semantic quality, hallucination, "
            "faithfulness or reasoning evaluation is required."
        )
    ),

    # ======================================================
    # Ragas
    # ======================================================

    FrameworkInfo(

        name="Ragas",

        framework_type="RAG Evaluation",

        description=(
            "Ragas evaluates Retrieval-Augmented Generation systems "
            "using retrieval and grounding metrics."
        ),

        official_website="https://docs.ragas.io",

        language="Python",

        template_prefix="ragas",

        execution_command="python",

        dependencies=[
            "ragas>=0.2"
        ],

        strengths=[
            "Groundedness",
            "Context Precision",
            "Context Recall",
            "Retrieval Accuracy"
        ],

        supported_test_areas=[
            "Groundedness",
            "Context Precision",
            "Context Recall",
            "Context Relevancy",
            "Retrieval Accuracy"
        ],

        supported_testing_methods=[
            "RAG Evaluation"
        ],

        supported_execution_types=[
            "Prompt",
            "Conversation",
            "RAG Query"
        ],

        best_for=[
            "Knowledge Base Validation",
            "Retrieval Quality",
            "Grounded Responses"
        ],

        supports_multi_turn=False,

        supports_agent_workflows=False,

        supports_ci_cd=True,

        planner_notes=(
            "Use Ragas whenever the agent relies on retrieval "
            "or external knowledge bases."
        )
    ),

    # ======================================================
    # LangSmith
    # ======================================================

    FrameworkInfo(

        name="LangSmith",

        framework_type="Agent Testing",

        description=(
            "LangSmith provides tracing, debugging, evaluation and "
            "observability for LangChain and LangGraph applications."
        ),

        official_website="https://smith.langchain.com",

        language="Python",

        template_prefix="langsmith",

        execution_command="python",

        dependencies=[
            "langsmith>=0.1"
        ],

        strengths=[
            "Tracing",
            "Observability",
            "Agent Evaluation",
            "Workflow Debugging",
            "Experiment Tracking"
        ],

        supported_test_areas=[
            "Workflow",
            "Tool Calling",
            "Reasoning Trace",
            "Memory",
            "Multi-Agent",
            "State Management"
        ],

        supported_testing_methods=[
            "Scenario-Based Testing",
            "Integration Testing"
        ],

        supported_execution_types=[
            "Workflow",
            "Tool",
            "Conversation",
            "Agent"
        ],

        best_for=[
            "LangGraph",
            "LangChain",
            "Agent Workflows"
        ],

        supports_multi_turn=True,

        supports_agent_workflows=True,

        supports_ci_cd=True,

        planner_notes=(
            "Use LangSmith when debugging, tracing or evaluating "
            "LangChain or LangGraph based AI agents."
        )
    ),

    # ======================================================
    # OpenAI Evals
    # ======================================================

    FrameworkInfo(

        name="OpenAI Evals",

        framework_type="LLM Evaluation",

        description=(
            "Framework for benchmarking OpenAI models and measuring "
            "LLM performance using standardized evaluations."
        ),

        official_website="https://github.com/openai/evals",

        language="Python",

        template_prefix="openai_evals",

        execution_command="python",

        dependencies=[
            "openai"
        ],

        strengths=[
            "Benchmarking",
            "Reasoning Evaluation",
            "Regression Testing"
        ],

        supported_test_areas=[
            "Reasoning",
            "Accuracy",
            "Answer Quality",
            "Regression"
        ],

        supported_testing_methods=[
            "LLM Evaluation"
        ],

        supported_execution_types=[
            "Prompt"
        ],

        best_for=[
            "OpenAI Models",
            "Benchmark Evaluation"
        ],

        supports_multi_turn=False,

        supports_agent_workflows=False,

        supports_ci_cd=True,

        planner_notes=(
            "Use OpenAI Evals when benchmarking OpenAI models "
            "or performing regression evaluation."
        )
    ),

    # ======================================================
    # Azure AI Evaluation
    # ======================================================

    FrameworkInfo(

        name="Azure AI Evaluation",

        framework_type="LLM Evaluation",

        description=(
            "Azure AI Evaluation framework for measuring safety, "
            "groundedness, relevance and responsible AI metrics."
        ),

        official_website="https://learn.microsoft.com/azure/ai-studio/",

        language="Python",

        template_prefix="azure_ai_eval",

        execution_command="python",

        dependencies=[
            "azure-ai-evaluation"
        ],

        strengths=[
            "Responsible AI",
            "Groundedness",
            "Safety",
            "Relevance"
        ],

        supported_test_areas=[
            "Groundedness",
            "Safety",
            "Content Filtering",
            "Relevance"
        ],

        supported_testing_methods=[
            "LLM Evaluation"
        ],

        supported_execution_types=[
            "Prompt",
            "Conversation"
        ],

        best_for=[
            "Azure OpenAI",
            "Enterprise AI"
        ],

        supports_multi_turn=True,

        supports_agent_workflows=False,

        supports_ci_cd=True,

        planner_notes=(
            "Prefer Azure AI Evaluation for enterprise Azure OpenAI "
            "deployments requiring responsible AI metrics."
        )
    ),

    # ======================================================
    # PyTest
    # ======================================================

    FrameworkInfo(

        name="PyTest",

        framework_type="Traditional Automation",

        description=(
            "A Python testing framework used for unit testing, API testing, "
            "integration testing, workflow validation and regression testing."
        ),

        official_website="https://docs.pytest.org",

        language="Python",

        template_prefix="pytest",

        execution_command="pytest",

        dependencies=[
            "pytest>=8.0"
        ],

        strengths=[
            "API Testing",
            "Integration Testing",
            "Workflow Testing",
            "Regression Testing",
            "CI/CD Integration",
            "Backend Automation"
        ],

        supported_test_areas=[
            "API Validation",
            "Workflow",
            "Business Logic",
            "Memory",
            "Tool Invocation",
            "Retry Logic",
            "State Management",
            "Performance",
            "Regression"
        ],

        supported_testing_methods=[
            "Functional Testing",
            "Integration Testing",
            "Scenario-Based Testing",
            "Regression Testing",
            "Performance Testing"
        ],

        supported_execution_types=[
            "API",
            "Workflow",
            "Conversation",
            "Tool",
            "Agent",
            "Python"
        ],

        best_for=[
            "Backend Testing",
            "API Validation",
            "Regression Testing",
            "Workflow Automation"
        ],

        supports_multi_turn=True,

        supports_agent_workflows=True,

        supports_ci_cd=True,

        planner_notes=(
            "Prefer PyTest whenever backend APIs, workflows, tool calling, "
            "or regression automation is required. PyTest is also an excellent "
            "secondary framework alongside Promptfoo or DeepEval."
        )
    ),

    # ======================================================
    # Playwright
    # ======================================================

    FrameworkInfo(

        name="Playwright",

        framework_type="Browser Automation",

        description=(
            "Browser automation framework supporting Chromium, Firefox "
            "and WebKit for modern end-to-end web testing."
        ),

        official_website="https://playwright.dev",

        language="Python",

        template_prefix="playwright",

        execution_command="playwright test",

        dependencies=[
            "playwright>=1.45"
        ],

        strengths=[
            "Browser Automation",
            "UI Testing",
            "End-to-End Testing",
            "Cross Browser Testing"
        ],

        supported_test_areas=[
            "Authentication",
            "User Journey",
            "Browser Workflow",
            "UI Validation",
            "Forms",
            "Navigation"
        ],

        supported_testing_methods=[
            "End-to-End Testing",
            "Functional Testing",
            "Scenario-Based Testing"
        ],

        supported_execution_types=[
            "Browser",
            "Workflow",
            "User Interaction"
        ],

        best_for=[
            "Web Applications",
            "Browser Based AI Agents",
            "Customer Portal Testing"
        ],

        supports_multi_turn=False,

        supports_agent_workflows=False,

        supports_ci_cd=True,

        planner_notes=(
            "Use Playwright whenever browser interaction, authentication, "
            "user journeys or UI workflows must be automated."
        )
    ),

    # ======================================================
    # Robot Framework
    # ======================================================

    FrameworkInfo(

        name="Robot Framework",

        framework_type="Traditional Automation",

        description=(
            "Keyword-driven automation framework suitable for acceptance "
            "testing and business workflow automation."
        ),

        official_website="https://robotframework.org",

        language="Robot Framework",

        template_prefix="robot",

        execution_command="robot",

        dependencies=[
            "robotframework>=7.0"
        ],

        strengths=[
            "Acceptance Testing",
            "Business Workflow",
            "Keyword Driven Automation",
            "Cross Platform Automation"
        ],

        supported_test_areas=[
            "Acceptance",
            "Business Workflow",
            "Regression",
            "API",
            "Browser"
        ],

        supported_testing_methods=[
            "Acceptance Testing",
            "Scenario-Based Testing",
            "Regression Testing"
        ],

        supported_execution_types=[
            "Workflow",
            "Browser",
            "API"
        ],

        best_for=[
            "Business Processes",
            "Acceptance Testing"
        ],

        supports_multi_turn=False,

        supports_agent_workflows=False,

        supports_ci_cd=True,

        planner_notes=(
            "Use Robot Framework when business users require keyword-driven "
            "automation or acceptance testing."
        )
    ),

    # ======================================================
    # Selenium
    # ======================================================

    FrameworkInfo(

        name="Selenium",

        framework_type="Browser Automation",

        description=(
            "Industry standard browser automation framework supporting "
            "multiple browsers and programming languages."
        ),

        official_website="https://www.selenium.dev",

        language="Python",

        template_prefix="selenium",

        execution_command="pytest",

        dependencies=[
            "selenium>=4.20"
        ],

        strengths=[
            "Browser Automation",
            "Cross Browser Testing",
            "Legacy Web Application Testing"
        ],

        supported_test_areas=[
            "Authentication",
            "Browser Workflow",
            "UI Automation",
            "Navigation",
            "Forms"
        ],

        supported_testing_methods=[
            "Functional Testing",
            "End-to-End Testing"
        ],

        supported_execution_types=[
            "Browser"
        ],

        best_for=[
            "Legacy Applications",
            "Cross Browser Compatibility"
        ],

        supports_multi_turn=False,

        supports_agent_workflows=False,

        supports_ci_cd=True,

        planner_notes=(
            "Prefer Selenium for legacy web applications or environments "
            "where Playwright is not suitable."
        )
    ),

]



# ==========================================================
# HELPER FUNCTIONS
# ==========================================================

def get_framework_catalog() -> list[FrameworkInfo]:
    """
    Return the complete framework catalog.

    Returns
    -------
    list[FrameworkInfo]
        List of all supported automation frameworks.
    """
    return FRAMEWORK_CATALOG


def format_catalog_for_prompt(
    frameworks: list[FrameworkInfo],
) -> str:
    """
    Convert the framework catalog into a compact, LLM-friendly
    text representation.

    Parameters
    ----------
    frameworks : list[FrameworkInfo]
        Framework catalog.

    Returns
    -------
    str
        Formatted catalog ready to be inserted into the planner prompt.
    """

    sections: list[str] = []

    for framework in frameworks:

        section = f"""
==================================================
Framework
==================================================

Name:
{framework.name}

Framework Type:
{framework.framework_type}

Description:
{framework.description}

Language:
{framework.language}

Execution Command:
{framework.execution_command}

Template Prefix:
{framework.template_prefix}

Dependencies:
{", ".join(framework.dependencies)}

Strengths:
{", ".join(framework.strengths)}

Supported Test Areas:
{", ".join(framework.supported_test_areas)}

Supported Testing Methods:
{", ".join(framework.supported_testing_methods)}

Supported Execution Types:
{", ".join(framework.supported_execution_types)}

Best For:
{", ".join(framework.best_for)}

Supports Multi-turn:
{"Yes" if framework.supports_multi_turn else "No"}

Supports Agent Workflows:
{"Yes" if framework.supports_agent_workflows else "No"}

Supports CI/CD:
{"Yes" if framework.supports_ci_cd else "No"}

Planner Notes:
{framework.planner_notes}
"""

        sections.append(section.strip())

    return "\n\n".join(sections)