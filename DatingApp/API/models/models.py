from sqlalchemy import Column, Integer, String
from uuid import uuid4
from Data.database import Base 

class AppUser(Base):
    __tablename__ = "users"
    id = Column(String, primary_key=True, index=True, default=str(uuid4()))
    display_name = Column(String, nullable=False)
    email = Column(String,nullable=False)
    