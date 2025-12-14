from sqlalchemy import Column, String, Integer, Boolean
from bakcend.database import Base

class User(Base):
    __tablename__ = "users"

    id = Column(String, primary_key=True)
    email = Column(String, unique=True)
    password_hash = Column(String)


class Note(Base):
    __tablename__ = "notes"

    id = Column(String, primary_key=True)
    user_id = Column(String)
    title = Column(String)
    content = Column(String)
    updated_at = Column(Integer)
    is_deleted = Column(Boolean, default=False)
