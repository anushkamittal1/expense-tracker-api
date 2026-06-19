from sqlalchemy import Column,Integer,String,ForeignKey,Float, Date
from sqlalchemy.orm import relationship
from .database import Base

class Transaction(Base):
    __tablename__='transactions'

    id=Column(Integer,primary_key=True,index=True)
    amount=Column(Float, nullable=False)
    type=Column(String, nullable=False)
    category=Column(String, nullable=False)
    description=Column(String)
    transaction_date=Column(Date, nullable=False)

    user_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User", back_populates="transactions")

class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    email = Column(String, unique=True, index=True)
    hashed_password = Column(String)
    role = Column(String, default="user")

    transactions = relationship(
        "Transaction",
        back_populates="owner"
    )
