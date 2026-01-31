from sqlalchemy import create_engine
#✅ SQLAlchemy ka function import kar rahe jo database engine (connection) banata hai
from sqlalchemy.orm import sessionmaker, declarative_base
#sessionmaker → DB ke saath baat karne ke liye session banata hai
#declarative_base → Tables ko Python class ke form me banane ke liye base deta hai
DATABASE_URL = "sqlite:///./contacts.db"
#Ye database ka address hai

# sqlite:/// → SQLite DB

# ./app.db → project folder me file banegi
# 👉 Matlab: app.db naam ki DB file ban jaayegi

engine = create_engine(DATABASE_URL, connect_args={"check_same_thread": False})



# engine = actual DB connection object

# check_same_thread=False → SQLite ke liye FastAPI compatible banata hai

SessionLocal = sessionmaker(bind=engine, autoflush=False, autocommit=False)
#Jab bhi hume DB use karna hoga, hum SessionLocal() se session lenge

Base = declarative_base()
#Base class jo humari models (tables) ke liye base banegi

def get_db():
    #Ye function FastAPI ko ek naya DB session dene ke liye banaya gaya hai
    db=SessionLocal()
    try:
        yield db
        #yield ka matlab → jo bhi API ise call karegi usko ye db milega
    finally:
        db.close()
        #Kaam khatam hone ke baad DB session close kar dena chahiye

#“Ye file sirf database se connect hone aur har request ke liye safe session dene ke liye hoti hai.”