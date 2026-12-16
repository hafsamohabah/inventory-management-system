
import pytest
from app import app
from inventory import inventory


@pytest.fixture
def client():
    original_inventory = [item.copy() for item in inventory]

    app.config["TESTING"] = True

    with app.test_client() as test_client:
        yield test_client

    inventory.clear()
    inventory.extend(original_inventory)


def test_get_inventory(client):
    response = client.get("/inventory")

    assert response.status_code == 200
    assert len(response.json) == 4


def test_get_single_product(client):
    response = client.get("/inventory/1")

    assert response.status_code == 200
    assert response.json["name"] == "Organic Milk"


def test_get_missing_product(client):
    response = client.get("/inventory/999")

    assert response.status_code == 404


def test_add_product(client):
    product = {
        "name": "Cheddar Cheese",
        "brand": "Brookside",
        "barcode": "100000000005",
        "price": 350,
        "quantity": 15,
        "category": "Dairy"
    }

    response = client.post("/inventory", json=product)

    assert response.status_code == 201
    assert response.json["name"] == "Cheddar Cheese"


def test_update_product(client):
    response = client.patch(
        "/inventory/1",
        json={"price": 280}
    )

    assert response.status_code == 200
    assert response.json["product"]["price"] == 280


def test_delete_product(client):
    response = client.delete("/inventory/4")

    assert response.status_code == 200

    response = client.get("/inventory/4")
    assert response.status_code == 404


def test_add_product_missing_fields(client):
    product = {
        "name": "Yoghurt",
        "brand": "Brookside"
    }

    response = client.post("/inventory", json=product)

    assert response.status_code == 400
    assert "error" in response.json


def test_update_missing_product(client):
    response = client.patch(
        "/inventory/999",
        json={"price": 300}
    )

    assert response.status_code == 404


def test_search_inventory_by_name(client):
    response = client.get("/inventory/search?name=milk")

    assert response.status_code == 200
    assert len(response.json) > 0
    assert response.json[0]["name"] == "Organic Milk"


def test_search_inventory_without_name(client):
    response = client.get("/inventory/search")

    assert response.status_code == 400
    assert response.json["error"] == "Search name is required"
