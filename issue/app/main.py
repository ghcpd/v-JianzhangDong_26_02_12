from fastapi import FastAPI
from .models import Item

app = FastAPI()

@app.post("/items")
def create_item(item: Item):
    return {"item": item.model_dump()}
