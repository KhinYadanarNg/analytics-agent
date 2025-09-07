from pydantic import BaseModel
from typing import Optional

class AnalyticsRequestModel(BaseModel):
    prompt: str
    start_date: Optional[str] = None
    end_date: Optional[str] = None
    filters: Optional[dict] = None

class ChartRequestModel(BaseModel):
    chart_type: str
    data: dict
    title: Optional[str] = None
    x_axis_label: Optional[str] = None
    y_axis_label: Optional[str] = None

class HealthCheckRequestModel(BaseModel):
    service_name: str
    timestamp: Optional[str] = None