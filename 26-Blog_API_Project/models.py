"""
Isme hum define karenge ki database mein tables kaise honge.
"""

from sqlalchemy import Column,String,Integer,Text
from database import Base

# Blog Table
class Blog(Base):
  __tablename__="blogs"

  id=Column(Integer,primary_key=True,index=True)
  title=Column(String(255))
  content=Column(Text)

