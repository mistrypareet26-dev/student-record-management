from .database import Base
from sqlalchemy import Integer, Column, String, Float

    
class Student(Base):
    
    __tablename__ = "students"
    
    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    email = Column(String(100), unique=True, nullable=False)
    name = Column(String(100), nullable=False)
    age = Column(Integer, nullable=False)
    branch = Column(String(100), nullable=False)
    marks = Column(Float, nullable=False)
    
    
    