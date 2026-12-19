from fastapi import FastAPI , Depends

"""
Ek function or Two API , remove the duplicacy 
"""

app=FastAPI()

def default():
  return {
    "message":"User Details",
    "name":"Guest"
  }
@app.get("/profit")
def get_profile(data=Depends(default)):
  return data

@app.get("/dashboard")
def get_dashboard(data=Depends(default)):
  return data
