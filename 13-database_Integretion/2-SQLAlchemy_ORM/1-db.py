from sqlalchemy import create_engine , Column , Integer , String
from sqlalchemy.orm import sessionmaker , declarative_base , Session
from fastapi import FastAPI , Depends

app=FastAPI()

DATABASE_URL="sqlite:///./test.db"
# with help of engine we connet the DB 
engine=create_engine(DATABASE_URL,connect_args={"check_same_thread":False})

# sessionmaker ki help se humne bta diya ki db m operation kr skte hai 
sessionlocal=sessionmaker(bind=engine)

# base model(class) bnane ki liye base de diya
Base=declarative_base()

# model(class) ko bnana 
class Todo(Base):
  __tablename__="todos"
  id=Column(Integer,primary_key=True)
  title=Column(String)
  completed=Column(String)

# create table in db
Base.metadata.create_all(bind=engine)

# with the help of this every API is access the DB 
def get_db():
  db=sessionlocal()
  try:
    yield db
  finally:
    db.close()

@app.get("/")
def home(db:Session=Depends(get_db)):
  return {
    "messgae":"DB connected Fine"
  }