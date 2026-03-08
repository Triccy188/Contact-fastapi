from fastapi import APIRouter, HTTPException
from typing import List
from .schemas import ContactCreate, ContactResponse
from .database import SessionLocal 
from .repositories import (
    create_contact,
    get_all_contacts,
    get_contact,
    update_contact,
    delete_contact
)

router = APIRouter()


@router.get("/")
def home():
    return {"message": "Contact API running "}


@router.post("/contacts", response_model=ContactResponse)
def add_contact(data: ContactCreate):
    return create_contact(SessionLocal(), data)


@router.get("/contacts", response_model=List[ContactResponse])
def all_contacts():
    return get_all_contacts(SessionLocal())


@router.get("/contacts/{contact_id}", response_model=ContactResponse)
def one_contact(contact_id: int):
    contact = get_contact(SessionLocal(), contact_id)

    if not contact:
        raise HTTPException(404, "Not found")

    return contact


@router.put("/contacts/{contact_id}", response_model=ContactResponse)
def update_one(contact_id: int, data: ContactCreate):
    contact = update_contact(SessionLocal(), contact_id, data)

    if not contact:
        raise HTTPException(404, "Not found")

    return contact


@router.delete("/contacts/{contact_id}")
def delete_one(contact_id: int):
    success = delete_contact(SessionLocal(), contact_id)

    if not success:
        raise HTTPException(404, "Not found")

    return {"message": "Deleted successfully"}
