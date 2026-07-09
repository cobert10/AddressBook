from sqlalchemy import Column, Integer, String, Float, DateTime
from sqlalchemy import func
from .database import Base

class Address (Base):
    __tablename__ = "addresses"
    
    id          = Column(Integer, primary_key=True, index=True)
    street      = Column(String, nullable=False) 
    city        = Column(String, nullable=False)
    state       = Column(String, nullable=True)
    postal_code = Column(String, nullable=True)  
    country     = Column(String, nullable=False)  
    latitude    = Column(Float, nullable=False)
    longitude   = Column(Float, nullable=False)
    created_at  = Column(DateTime(timezone=True), server_default=func.now())
    updated_at  = Column(DateTime(timezone=True), onupdate=func.now())