from pydantic import BaseModel, Field
from typing import List, Dict, Optional

class Observation(BaseModel):
    task_id: str
    description: str
    metadata: Dict[str, str]

class Action(BaseModel):
    category: str
    priority: float = Field(..., ge=0, le=1)
    refund_amount: float = 0.0
    reasoning: str

class Reward(BaseModel):
    score: float
    done: bool
    info: Dict[str, str]