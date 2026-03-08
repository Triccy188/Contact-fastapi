from fastapi import FastAPI
from .routes import router
from .database import Base, engine

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(router)


# # -------------------------
# # DATABASE SETUP
# # -------------------------
# engine = create_engine("sqlite:///contacts.db", echo=False)
# Base = declarative_base()
# Session = sessionmaker(bind=engine)



# # MODELS (DB)

# class Contact(Base):
#     __tablename__ = "contacts"

#     id = Column(Integer, primary_key=True)
#     name = Column(String, nullable=False, unique=True)
#     email = Column(String)
#     address = Column(String)

#     phones = relationship("PhoneNumber", back_populates="contact", cascade="all, delete")


# class PhoneNumber(Base):
#     __tablename__ = "phone_numbers"

#     id = Column(Integer, primary_key=True)
#     number = Column(String, nullable=False, unique=True)

#     contact_id = Column(Integer, ForeignKey("contacts.id"), nullable=False)
#     contact = relationship("Contact", back_populates="phones")


# Base.metadata.create_all(engine)


# # SCHEMAS (API)

# class PhoneSchema(BaseModel):
#     number: str


# class ContactCreate(BaseModel):
#     name: str
#     email: str | None = None
#     address: str | None = None
#     phones: List[PhoneSchema]


# class ContactResponse(ContactCreate):
#     id: int

#     class Config:
#         from_attributes = True


# # ROUTES

# @app.get("/")
# def home():
#     return {"message": "Contact API running 🚀"}


# # Create contact
# @app.post("/contacts", response_model=ContactResponse)
# def add_contact(contact_data: ContactCreate):
#     session = Session()

#     if session.query(Contact).filter_by(name=contact_data.name).first():
#         raise HTTPException(status_code=400, detail="Contact already exists")

#     contact = Contact(
#         name=contact_data.name,
#         email=contact_data.email,
#         address=contact_data.address
#     )

#     for phone in contact_data.phones:
#         contact.phones.append(PhoneNumber(number=phone.number))

#     session.add(contact)
#     session.commit()
#     session.refresh(contact)

#     return contact


# # Get all contacts
# @app.get("/contacts", response_model=List[ContactResponse])
# def get_contacts():
#     session = Session()
#     return session.query(Contact).all()


# # Get one contact
# @app.get("/contacts/{contact_id}", response_model=ContactResponse)
# def get_contact(contact_id: int):
#     session = Session()
#     contact = session.get(Contact, contact_id)

#     if not contact:
#         raise HTTPException(status_code=404, detail="Contact not found")

#     return contact


# # Update
# @app.put("/contacts/{contact_id}", response_model=ContactResponse)
# def update_contact(contact_id: int, data: ContactCreate):
#     session = Session()
#     contact = session.get(Contact, contact_id)

#     if not contact:
#         raise HTTPException(status_code=404, detail="Contact not found")

#     contact.name = data.name
#     contact.email = data.email
#     contact.address = data.address

#     contact.phones.clear()
#     for phone in data.phones:
#         contact.phones.append(PhoneNumber(number=phone.number))

#     session.commit()
#     return contact


# # Delete
# @app.delete("/contacts/{contact_id}")
# def delete_contact(contact_id: int):
#     session = Session()
#     contact = session.get(Contact, contact_id)

#     if not contact:
#         raise HTTPException(status_code=404, detail="Contact not found")

#     session.delete(contact)
#     session.commit()

#     return {"message": "Deleted successfully"}
