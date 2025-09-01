from database import Base
from sqlalchemy import Column, Integer, String, Boolean, Float

class Transaction(Base):
    __tablename__ = "transactions"
    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Float)
    description = Column(String(255))
    is_income = Column(Boolean)
    category = Column(String(50))
    date = Column(String(50), nullable=False) 


