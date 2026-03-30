

from sqlalchemy import Column, Integer, String , Text
from sqlalchemy.sql import func
from app.database import Base

class Category(Base):
    __tablename__ = "categories"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False,unique=True)
    description = Column(Text , nullable=True)