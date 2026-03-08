from sqlalchemy import Column, Integer, String, ForeignKey
from sqlalchemy.orm import relationship
from .database import Base


class Contact(Base):
    __tablename__ = "contacts"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False, unique=True)
    email = Column(String)
    address = Column(String)

    phones = relationship(
        "PhoneNumber",
        back_populates="contact",
        cascade="all, delete"
    )


class PhoneNumber(Base):
    __tablename__ = "phone_numbers"

    id = Column(Integer, primary_key=True)
    number = Column(String, nullable=False, unique=True)

    contact_id = Column(Integer, ForeignKey("contacts.id"), nullable=False)
    contact = relationship("Contact", back_populates="phones")
