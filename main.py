from fastapi import FastAPI
from pydantic import BaseModel
from src import graph

app = FastAPI()

class Item(BaseModel):
    question : str
    answer : str = None

@app.post("/ask")
async def ask(item: Item):
    result = graph.invoke({"question": item.question})
    return {"answer": result["answer"]}