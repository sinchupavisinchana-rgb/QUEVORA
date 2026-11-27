
from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


# Create Queue
class QueueCreate(BaseModel):
    queue_name: str = Field(min_length=2, max_length=150)
    description: str | None = Field(default=None, max_length=500)
    average_service_time: int = Field(default=10, ge=1, le=240)


# Queue Response
class QueueResponse(BaseModel):
    id: int
    business_id: int
    queue_name: str
    description: str | None
    average_service_time: int
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)


# Customer joins a queue
class QueueJoinResponse(BaseModel):
    id: int
    queue_id: int
    user_id: int
    token_number: str
    position: int
    status: str
    joined_at: datetime

    model_config = ConfigDict(from_attributes=True)


# Queue Entry Status
class QueueEntryResponse(BaseModel):
    id: int
    queue_id: int
    user_id: int
    token_number: str
    position: int
    status: str
    joined_at: datetime
    called_at: datetime | None
    completed_at: datetime | None

    model_config = ConfigDict(from_attributes=True)
