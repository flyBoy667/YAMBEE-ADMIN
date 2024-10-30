from sqlalchemy import Column, Integer, String, Boolean
from sqlalchemy.orm import declarative_base

Base = declarative_base()


class User(Base):
    __tablename__ = 'user'

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, index=True)
    pc_address_mac = Column(String, unique=True, index=True)
    phone_address_mac = Column(String, unique=True, index=True)
    pointed = Column(Boolean, default=False)
    phone_number = Column(String, unique=True, index=True)
    activity = Column(String, index=True)
