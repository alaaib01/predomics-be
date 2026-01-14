"""
Example Endpoint Tests
"""
import pytest
from fastapi import status


def test_get_items(client):
    """Test getting all items"""
    response = client.get("/api/v1/example/items")
    
    assert response.status_code == status.HTTP_200_OK
    
    data = response.json()
    assert isinstance(data, list)
    assert len(data) > 0


def test_get_item_by_id(client):
    """Test getting a specific item"""
    response = client.get("/api/v1/example/items/1")
    
    assert response.status_code == status.HTTP_200_OK
    
    data = response.json()
    assert data["id"] == 1
    assert "name" in data
    assert "price" in data


def test_get_nonexistent_item(client):
    """Test getting a non-existent item"""
    response = client.get("/api/v1/example/items/9999")
    
    assert response.status_code == status.HTTP_404_NOT_FOUND


def test_create_item(client):
    """Test creating a new item"""
    new_item = {
        "name": "Test Item",
        "description": "Test Description",
        "price": 99.99
    }
    
    response = client.post("/api/v1/example/items", json=new_item)
    
    assert response.status_code == status.HTTP_201_CREATED
    
    data = response.json()
    assert data["name"] == new_item["name"]
    assert data["price"] == new_item["price"]
    assert "id" in data


def test_create_item_invalid_data(client):
    """Test creating an item with invalid data"""
    invalid_item = {
        "name": "",  # Empty name should fail
        "price": -10  # Negative price should fail
    }
    
    response = client.post("/api/v1/example/items", json=invalid_item)
    
    assert response.status_code == status.HTTP_422_UNPROCESSABLE_ENTITY


def test_update_item(client):
    """Test updating an existing item"""
    updated_data = {
        "name": "Updated Item",
        "description": "Updated Description",
        "price": 149.99
    }
    
    response = client.put("/api/v1/example/items/1", json=updated_data)
    
    assert response.status_code == status.HTTP_200_OK
    
    data = response.json()
    assert data["name"] == updated_data["name"]
    assert data["price"] == updated_data["price"]


def test_delete_item(client):
    """Test deleting an item"""
    response = client.delete("/api/v1/example/items/2")
    
    assert response.status_code == status.HTTP_204_NO_CONTENT


def test_pagination(client):
    """Test pagination parameters"""
    response = client.get("/api/v1/example/items?skip=0&limit=1")
    
    assert response.status_code == status.HTTP_200_OK
    
    data = response.json()
    assert len(data) <= 1
