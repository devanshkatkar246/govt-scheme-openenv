from pydantic import BaseModel, ConfigDict
from typing import List, Optional

class Observation(BaseModel):
    model_config = ConfigDict(extra="allow") # Permits Hard-Mode noise variations gracefully

    age: int
    income: int
    category: str
    occupation: str
    state: str
    task: str
    stage: int

class Action(BaseModel):
    schemes: Optional[List[str]] = []
    best: Optional[str] = ""
    reasoning: Optional[str] = ""

class Reward(BaseModel):
    value: float
