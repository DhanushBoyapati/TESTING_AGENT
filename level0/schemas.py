from pydantic import BaseModel
from typing import List


class NFRItem(BaseModel):
    category: str
    applicable: bool
    reason: str
    priority: str
    in_scope: bool


class NFRMatrix(BaseModel):
    agent_name: str
    nfr_coverage_matrix: List[NFRItem]
    out_of_scope: List[str]
    summary: str



