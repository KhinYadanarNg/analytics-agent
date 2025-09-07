from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime

class DataModel(BaseModel):
    id: str
    value: float
    timestamp: datetime

class AnalyticsPrompt(BaseModel):
    prompt: str
    parameters: Optional[dict] = None

class AnalyticsResponse(BaseModel):
    insights: List[str]
    charts: List[str]
    status: str
    timestamp: datetime