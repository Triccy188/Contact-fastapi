from pydantic import BaseModel
from typing import List


class PhoneSchema(BaseModel):
    number: str


class ContactCreate(BaseModel):
    name: str
    email: str | None = None
    address: str | None = None
    phones: List[PhoneSchema]


class ContactResponse(ContactCreate):
    id: int

    class Config:
        from_attributes = True
