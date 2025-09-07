from sqlalchemy import Column, String, DateTime, Integer
from database import Base
from datetime import datetime

class Expense(Base):
    __tablename__ = 'expense'

    id = Column(Integer, primary_key=True, autoincrement=True)
    amount = Column(Integer, index=True)
    item = Column(String)
    created_at = Column(DateTime, default=datetime.utcnow)




