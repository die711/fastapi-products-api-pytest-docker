from sqlalchemy import Column, Integer, String, Float
from app.database import Base

class Product(Base):
    __tablename__= 'product'
    id = Column(Integer, primary_key=True, index=True,autoincrement=True)
    name = Column(String, nullable=False)
    description = Column(String)
    price = Column(Float, nullable=False)
    quantity = Column(Integer, default=0)
