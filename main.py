from fastapi import FastAPI,Depends
from database import get_db, Base, engine
from sqlalchemy.orm import Session
from models import Contact
from pydantic import BaseModel

app=FastAPI()

Base.metadata.create_all(bind=engine)
#Ye line sabhi tables ko DB me create kar degi jo models.py me defined hain
#“Agar table exist nahi karta, to DB me bana do”

class ContactCreate(BaseModel):
    name:str
    phone:str

@app.post("/contacts/")
def create_contact(contact:ContactCreate, db:Session=Depends(get_db)):
    db_contact=Contact(name=contact.name,phone=contact.phone)
    db.add(db_contact)
    db.commit()
    db.refresh(db_contact)
    return db_contact


@app.get("/contacts/")
def read_contacts(db:Session=Depends(get_db)):
    contacts=db.query(Contact).all()
    return contacts