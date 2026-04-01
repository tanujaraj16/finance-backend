from sqlalchemy import Column, Integer, String
from database import Base

class Transaction(Base):
    __tablename__ = "transactions"

    id = Column(Integer, primary_key=True, index=True)
    amount = Column(Integer)
    type = Column(String)
    category = Column(String)
    date = Column(String)
    note = Column(String)