from fastapi import FastAPI
from pydantic import BaseModel

app=FastAPI()

class Todo(BaseModel):
  id:int
  tittle:str
  completed:bool

users=[]

@app.post("/todo")
def create_todo(todo:Todo):
  users.append(todo)
  return{"messages":"To Do List Created","User":todo}

@app.get("/todo")
def get_todos():
  return users

# read single data
@app.get("/todo/{todo_id}")
def single_todo(todo_id:int):
  for i in users:
    if i.id==todo_id:
      return i
  return {"Error":"Not Found"}

# Update 
@app.put("/todo/{todo_id}")
def update(todo_id:int,updated_user:Todo):
  for index , todo in enumerate(users):
    if todo.id==todo_id:
      users[index]=updated_user
      return {"messages":"Updated Successful","User":updated_user}

  return {"Error":"Not Found"}

# Delete 
@app.delete("/todo/{todo_id}")
def delete_data(todo_id:int):
  for index , todo in enumerate(users):
    if todo.id==todo_id:
      users.pop(index)
      return {"messages":"Delete Successful","User":users}

  return {"Error":"Not Found"}