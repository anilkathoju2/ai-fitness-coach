from sqlalchemy import Column, Integer, String
from app.database import Base

class User(Base):
    __tablename__ = 'users'

    id = Column(Integer, primary_key=True, index=True)
    email = Column(String, unique=True)
    password = Column(String)
    age = Column(Integer)
    weight = Column(Integer)
    height = Column(Integer)
    goal = Column(String)