from fastapi import FastAPI
from pydantic import BaseModel
from src.graph import ask_question

app = FastAPI(title = "Baseball Stats API", description = "API for answering baseball statistics questions", version = "1.0.0")

class Item(BaseModel):
    question : str
    answer : str = None
    data_source : str = None

@app.post("/ask")
async def ask(item: Item):
    result = ask_question(item.question, data_source=item.data_source)
    return {"answer": f"Answer: {result['answer']}", 
            "data_source": f"Data Source: {result['data_source']}"}