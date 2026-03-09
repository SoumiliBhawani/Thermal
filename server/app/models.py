from pydantic import BaseModel
from datetime import datetime

class Metrics(BaseModel):
    device_id: str
    temperature: float
    cpu_usage: float
    thermal_state: str
    timestamp: datetime

class BtResult(BaseModel):
    run_id: str
    device_id: str
    result: str
    start_ts: datetime
    end_ts: datetime
