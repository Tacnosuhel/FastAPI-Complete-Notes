from fastapi import FastAPI , Depends

app=FastAPI()

def common_logic():
  return {
    "Messages":"Common Msg Hai"
  }

@app.get("/")
def get_user(data=Depends(common_logic)):
  return data
