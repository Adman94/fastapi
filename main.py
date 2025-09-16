from typing import Union, List

from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()

# In-memory storage for items
items_db = {}

class Item(BaseModel):
    name: str
    price: float
    in_stock: Union[bool, None] = None


@app.get("/")
def read_root():
    return {"Hello": "World"}


@app.get("/items", response_model=List[dict])
def get_all_items():
    """Get all items currently stored"""
    return [{"id": item_id, **item} for item_id, item in items_db.items()]

@app.post("/items")
def create_item(item: Item):
    """Create a new item"""
    # Generate a simple ID based on current number of items
    item_id = len(items_db) + 1
    items_db[item_id] = item.model_dump()
    return {"item_id": item_id, "item": item.model_dump(), "message": "Item created successfully"}

@app.get("/items/{item_id}")
def read_item(item_id: int, q: Union[str, None] = None):
    if item_id in items_db:
        item = items_db[item_id]
        return {"item_id": item_id, "item": item, "q": q}
    return {"error": "Item not found", "item_id": item_id, "q": q}

@app.put("/items/{item_id}")
def update_item(item_id: int, item: Item):
    items_db[item_id] = item.model_dump()
    return {"item_name": item.name, "item_id": item_id, "message": "Item updated successfully"}
