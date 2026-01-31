from sqlalchemy import Column, Integer, String
from database import Base
# Hum Base ko import kar rahe jo database.py me banaya tha

# Isi se apna table inherit karenge

class Contact(Base):
    __tablename__ = "contacts"
    # Ye table ka naam hai jo DB me banega

    id = Column(Integer, primary_key=True, index=True)
    # Ye column id hai jo primary key hogi aur index bhi banegi

    name = Column(String, index=True)
    # Ye column name hai jo string type ka hoga aur index bhi banega

    email = Column(String, unique=True, index=True)
    # Ye column email hai jo unique hoga aur index bhi banega

    phone = Column(String, unique=True, index=True)
    # Ye column phone hai jo unique hoga aur index bhi banega

    # “Ye file database ko batati hai ki table ka structure kya hoga — kaunse column honge, kis type ke honge.”