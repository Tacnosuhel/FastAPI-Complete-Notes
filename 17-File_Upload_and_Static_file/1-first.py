from fastapi import FastAPI , File , UploadFile , HTTPException
from fastapi.staticfiles import StaticFiles
import shutil
import os

app=FastAPI()

UPLOAD_DIR="uploads"

# Step 1 - Ensure "uploads" folder exist or not 
if not os.path.exists(UPLOAD_DIR):
  os.makedirs(UPLOAD_DIR)

# Step 2 - Static file set - up 
# with help of "mount" , attached directory with URL
app.mount("/files",StaticFiles(directory=UPLOAD_DIR),name="files")

# step 3 - Upload file By API
@app.post("/upload")
def upload_file(file:UploadFile=File(...)):
  filename=file.filename or "unknown_file"
  file_path=os.path.join(UPLOAD_DIR,filename) 

  if not filename:
    raise HTTPException(status_code=400,detail="File not Selected")

  with open(file_path,"wb") as buffer:
    shutil.copyfileobj(file.file,buffer)

    return {
      "message":"File Upload Successfully",
      "filename":filename,
      "file_Url":f"http://127.0.0.1:8000/files/{filename}"
    }

@app.get("/files/{filename}")
def get_file(filename:str):
  file_path=os.path.join(UPLOAD_DIR,filename)

  if not os.path.exists(file_path):
    raise HTTPException(status_code=404,detail="File Not Found")

  return {
    "file_url":f"http://127.0.0.1:8000/files/{filename}"
  }

@app.get("/")
def home():
  return {
    "message":"File Upload API Running"
  }