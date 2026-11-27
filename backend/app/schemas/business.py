
from datetime import datetime

from pydantic import BaseModel, ConfigDict, EmailStr, Field


class BusinessCreate(BaseModel):
    business_name: str = Field(min_length=2, max_length=200)
    description: str | None = None
    category: str = Field(min_length=2, max_length=100)
    email: EmailStr
    phone_number: str = Field(min_length=7, max_length=20)
    address: str = Field(min_length=5)
    city: str = Field(min_length=2, max_length=100)


class BusinessResponse(BaseModel):
    id: int
    owner_id: int
    business_name: str
    description: str | None
    category: str
    email: EmailStr
    phone_number: str
    address: str
    city: str
    is_active: bool
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
