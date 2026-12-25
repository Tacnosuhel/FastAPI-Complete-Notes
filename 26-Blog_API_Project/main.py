"""
-- API Logic
Isme hum:
- FastAPI endpoints banayenge.
- User se data receive karenge.
- Database se data insert/read/update/delete karenge.
- SQLAlchemy sessions use karenge.
"""

from fastapi import FastAPI , Depends , HTTPException
from sqlalchemy.orm import Session
from database import engine , SessionLocal
import models , schemas

# create table in db if exist then not created
models.Base.metadata.create_all(bind=engine)

app=FastAPI()

# db dependency
def get_db():
  db=SessionLocal()

  try:
    yield db
  finally:
    db.close()

# home Route 
@app.get("/")
def home():
  return {
    "messages":"Blog API Started"
  }
# create blog
@app.post("/blogs",response_model=schemas.BlogResponse)
def create_blog(blog:schemas.BlogCreate,db:Session=Depends(get_db)):
  new_blog=models.Blog(
    title=blog.title,
    content=blog.content
  )
  db.add(new_blog)
  db.commit()
  db.refresh(new_blog)
  return new_blog

# read all blogs
@app.get("/blogs",response_model=list[schemas.BlogResponse])
def get_blogs(db:Session=Depends(get_db)):
  return db.query(models.Blog).all()

# read id based blog
@app.get("/blogs/{id}",response_model=schemas.BlogResponse)
def get_blog(id:int,db:Session=Depends(get_db)):
  blog=db.query(models.Blog).filter(models.Blog.id == id).first()

  if not blog:
    raise HTTPException(status_code=404,detail="Not Found")

  return blog

# Update API
@app.put("/blogs/{id}",response_model=schemas.BlogResponse)
def update_blog(id:int,blog:schemas.BlogCreate,db:Session=Depends(get_db)):
  existing_blog=db.query(models.Blog).filter(models.Blog.id == id).first()

  if not existing_blog:
    raise HTTPException(status_code=404,detail="Not Found")

  existing_blog.title=blog.title
  existing_blog.content=blog.content

  db.commit()

  return existing_blog


# Delete Blog
@app.delete("/blogs/{id}")
def delete_blog(id:int,db:Session=Depends(get_db)):
  blog=db.query(models.Blog).filter(models.Blog.id == id).first()

  if not blog:
    raise HTTPException(status_code=404,detail="Not Found")

  db.delete(blog)
  db.commit()

  return {
    "message":"Blog Deleted Successfully"
  }