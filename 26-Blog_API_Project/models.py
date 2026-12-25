"""
Isme hum define karenge ki database mein tables kaise honge.
"""

from sqlalchemy import Column,String,Integer,Text
from sqlalchemy.orm import Mapped, mapped_column
from database import Base

# Blog Table
class Blog(Base):
  __tablename__="blogs"

  id: Mapped[int] = mapped_column(primary_key=True)
  title: Mapped[str] = mapped_column(String(255))
  content: Mapped[str] = mapped_column(Text)

