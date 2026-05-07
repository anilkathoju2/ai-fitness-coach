from sqlalchemy import Column, Integer, String
from app.database import Base

class Workout(Base):
    __tablename__ = 'workouts'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String)
    duration = Column(Integer)
    calories_burned = Column(Integer)