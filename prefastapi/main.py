# https://www.youtube.com/watch?v=VirndPTeRaw
import re
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"Hello": "World"}

@app.get("/item/{item_id}")
def real_root(item_id: int, q: str = None): 
    return {"item_id":item_id,"querry":q}

@app.get("/products/")
def list_products(skip: int = 0, limit: int = 10):
    return {"skip": skip, "limit": limit}
