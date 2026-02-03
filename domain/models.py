from pydantic import BaseModel
from datetime import datetime

class Booking(BaseModel):
    id: int
    user_id: int
    provider_id: int
    service_type: str
    scheduled_time: datetime
    status: str = "created"
    created_at: datetime = datetime.now()
    updated_at: datetime = datetime.now()

class ServiceProvider(BaseModel):
    id: int
    name: str
    contact_info: str
    service_type: str
    active: bool
