from fastapi import FastAPI
import random

app = FastAPI()

@app.get("/")
def root():
    return {"message": "Hello world"}

@app.get("/random")
def get_random():
    return {"number": random.randint(1, 100)}