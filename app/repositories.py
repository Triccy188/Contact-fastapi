from sqlalchemy.orm import Session
from .models import Contact, PhoneNumber


def create_contact(db: Session, data):
    contact = Contact(
        name=data.name,
        email=data.email,
        address=data.address
    )

    for phone in data.phones:
        contact.phones.append(PhoneNumber(number=phone.number))

    db.add(contact)
    db.commit()
    db.refresh(contact)
    return contact


def get_all_contacts(db: Session):
    return db.query(Contact).all()


def get_contact(db: Session, contact_id: int):
    return db.get(Contact, contact_id)


def update_contact(db: Session, contact_id: int, data):
    contact = db.get(Contact, contact_id)

    if not contact:
        return None

    contact.name = data.name
    contact.email = data.email
    contact.address = data.address

    contact.phones.clear()
    for phone in data.phones:
        contact.phones.append(PhoneNumber(number=phone.number))

    db.commit()
    return contact


def delete_contact(db: Session, contact_id: int):
    contact = db.get(Contact, contact_id)

    if not contact:
        return False

    db.delete(contact)
    db.commit()
    return True
