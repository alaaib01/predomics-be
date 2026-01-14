"""
Example API Endpoints
This is a template - replace with your actual business logic
"""
from typing import List, Optional
from fastapi import APIRouter, Depends, HTTPException, Query
from pydantic import BaseModel, Field

from app.core.dependencies import get_current_user, get_current_user_optional


router = APIRouter()


# --- Pydantic Models ---

class ExampleItem(BaseModel):
    """Example item model"""
    id: int
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    price: float = Field(..., gt=0)
    
    class Config:
        json_schema_extra = {
            "example": {
                "id": 1,
                "name": "Sample Item",
                "description": "A sample item",
                "price": 29.99
            }
        }


class ExampleItemCreate(BaseModel):
    """Model for creating an item"""
    name: str = Field(..., min_length=1, max_length=100)
    description: Optional[str] = None
    price: float = Field(..., gt=0)


# --- In-memory storage (replace with database) ---
fake_db: List[ExampleItem] = [
    ExampleItem(id=1, name="Item 1", description="First item", price=10.99),
    ExampleItem(id=2, name="Item 2", description="Second item", price=20.99),
]
next_id = 3


# --- Endpoints ---

@router.get("/items", response_model=List[ExampleItem])
async def get_items(
    skip: int = Query(0, ge=0, description="Number of items to skip"),
    limit: int = Query(10, ge=1, le=100, description="Number of items to return"),
    user = Depends(get_current_user_optional)
):
    """
    Get all items with pagination
    """
    return fake_db[skip : skip + limit]


@router.get("/items/{item_id}", response_model=ExampleItem)
async def get_item(
    item_id: int,
    user = Depends(get_current_user_optional)
):
    """
    Get a specific item by ID
    """
    for item in fake_db:
        if item.id == item_id:
            return item
    
    raise HTTPException(status_code=404, detail="Item not found")


@router.post("/items", response_model=ExampleItem, status_code=201)
async def create_item(
    item: ExampleItemCreate,
    user = Depends(get_current_user_optional)
):
    """
    Create a new item
    """
    global next_id
    
    new_item = ExampleItem(
        id=next_id,
        **item.model_dump()
    )
    fake_db.append(new_item)
    next_id += 1
    
    return new_item


@router.put("/items/{item_id}", response_model=ExampleItem)
async def update_item(
    item_id: int,
    item: ExampleItemCreate,
    user = Depends(get_current_user_optional)
):
    """
    Update an existing item
    """
    for idx, existing_item in enumerate(fake_db):
        if existing_item.id == item_id:
            updated_item = ExampleItem(
                id=item_id,
                **item.model_dump()
            )
            fake_db[idx] = updated_item
            return updated_item
    
    raise HTTPException(status_code=404, detail="Item not found")


@router.delete("/items/{item_id}", status_code=204)
async def delete_item(
    item_id: int,
    user = Depends(get_current_user_optional)
):
    """
    Delete an item
    """
    for idx, item in enumerate(fake_db):
        if item.id == item_id:
            fake_db.pop(idx)
            return
    
    raise HTTPException(status_code=404, detail="Item not found")
