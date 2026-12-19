"""
Find the Total time taken by API

Hum Har API pr middleware ko run kr skte hai
"""
from fastapi import FastAPI,Request
import time
app=FastAPI()

@app.middleware("http")
async def log_timer(request:Request,call_next):
  start=time.time()

  response=await call_next(request)
  response_time=time.time()-start

  print(f"Path: {request.url.path} | Time: {response_time}")

  return response