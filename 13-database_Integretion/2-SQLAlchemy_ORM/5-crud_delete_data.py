from sqlalchemy import create_engine , Column , Integer , String
from sqlalchemy.orm import sessionmaker , Session , declarative_base
from fastapi import FastAPI , Depends , HTTPException
app=FastAPI()

DATABASE_URL="sqlite:///./test.db"
engine=create_engine(DATABASE_URL , connect_args={"check_same_thread":False})

sessionlocal=sessionmaker(bind=engine)
Base=declarative_base()

class Todo(Base):
  __tablename__="todos"
  id=Column(Integer , primary_key=True,index=True)
  title=Column(String)
  completed=Column(String)

Base.metadata.create_all(bind=engine)

def get_db():
  db=sessionlocal()
  try:
    yield db
  finally:
    db.close()

@app.post("/todos")
def create_todos(title:str,db:Session=Depends(get_db)):
  todo=Todo(title=title,completed="False")
  db.add(todo)
  db.commit()
  db.refresh(todo)
  return {
    "messgae":"Todo Created",
    "Data":todo
  }

@app.get("/todos")
def read_all_data(db:Session=Depends(get_db)):
  todos=db.query(Todo).all()

  return {
    "Total Task":len(todos),
    "Details":todos
  }

# fetch data based on id 
@app.get("/todos/{todo_id}")
def todo(todo_id=int , db:Session=Depends(get_db)):
  todo=db.query(Todo).filter(Todo.id == todo_id).first()

  if not todo:
    raise HTTPException(status_code=404,detail="Todo Not Found")

  return {
    "Todo":todo
  }

# Update Based on todo_id
@app.put("/todos/{todo_id}")
def update_todo(todo_id:int, completed:str,
                db:Session=Depends(get_db)):

    todo=db.query(Todo).filter(Todo.id == todo_id).first()

    if not todo:
        raise HTTPException(status_code=404, detail="Todo Not Found")

    todo.completed=completed

    db.commit()
    db.refresh(todo)

    return {
        "message":"Todo Updated",
        "Data":todo
    }

@app.delete("/todos/{todo_id}")
def delete_todo(todo_id:int,db:Session = Depends(get_db)):
  todo=db.query(Todo).filter(Todo.id == todo_id).first()

  if not todo:
    raise HTTPException(status_code=404,detail="Todo Not Found")

  db.delete(todo)
  db.commit()

  return {
    "Message":"Todo Deleted Successfully.."
  }
