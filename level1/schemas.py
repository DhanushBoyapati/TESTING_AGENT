from enum import Enum
from typing import List
from pydantic import BaseModel


class RiskLevel(str, Enum):
    LOW = "Low"
    MEDIUM = "Medium"
    HIGH = "High"


class TestDepth(str, Enum):
    BASIC = "Basic"
    STANDARD = "Standard"
    COMPREHENSIVE = "Comprehensive"


class TestStrategy(BaseModel):
    category: str

    risk_level: RiskLevel

    test_depth: TestDepth

    test_areas: List[str]

    recommended_methods: List[str]

    success_criteria: List[str]

    priority_score: int

    objective: str


class TestingStrategyDocument(BaseModel):
    agent_name: str

    testing_strategies: List[TestStrategy]

    summary: str