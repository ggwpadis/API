
import requests

BASE_URL = "http://127.0.0.1:8000"


def sample_product():
    return {
        "name": "Wireless Mouse",
        "description": "Computer mouse",
        "price": 1500,
        "in_stock": True
    }


# POSITIVE TESTS

def test_create_product():
    response = requests.post(
        f"{BASE_URL}/products",
        json=sample_product()
    )

    assert response.status_code == 201
    assert response.json()["name"] == "Wireless Mouse"


def test_list_products():
    requests.post(
        f"{BASE_URL}/products",
        json=sample_product()
    )

    response = requests.get(f"{BASE_URL}/products")

    assert response.status_code == 200
    assert isinstance(response.json(), list)


def test_detail_product():
    created = requests.post(
        f"{BASE_URL}/products",
        json=sample_product()
    ).json()

    response = requests.get(
        f"{BASE_URL}/products/{created['id']}"
    )

    assert response.status_code == 200
    assert response.json()["id"] == created["id"]


def test_update_product():
    created = requests.post(
        f"{BASE_URL}/products",
        json=sample_product()
    ).json()

    updated_data = sample_product()
    updated_data["name"] = "Gaming Mouse"
    updated_data["price"] = 2500

    response = requests.put(
        f"{BASE_URL}/products/{created['id']}",
        json=updated_data
    )

    assert response.status_code == 200
    assert response.json()["name"] == "Gaming Mouse"
    assert response.json()["price"] == 2500


def test_delete_product():
    created = requests.post(
        f"{BASE_URL}/products",
        json=sample_product()
    ).json()

    response = requests.delete(
        f"{BASE_URL}/products/{created['id']}"
    )

    assert response.status_code == 204

    detail = requests.get(
        f"{BASE_URL}/products/{created['id']}"
    )

    assert detail.status_code == 404


# NEGATIVE TESTS

def test_create_product_empty_name():
    data = sample_product()
    data["name"] = ""

    response = requests.post(
        f"{BASE_URL}/products",
        json=data
    )

    assert response.status_code == 400


def test_create_product_whitespace_name():
    data = sample_product()
    data["name"] = "   "

    response = requests.post(
        f"{BASE_URL}/products",
        json=data
    )

    assert response.status_code == 400


def test_create_product_invalid_boolean():
    data = sample_product()
    data["in_stock"] = "not a boolean"

    response = requests.post(
        f"{BASE_URL}/products",
        json=data
    )

    assert response.status_code == 422


def test_create_product_invalid_price():
    data = sample_product()
    data["price"] = "invalid"

    response = requests.post(
        f"{BASE_URL}/products",
        json=data
    )

    assert response.status_code == 422


def test_detail_nonexistent_product():
    response = requests.get(
        f"{BASE_URL}/products/999999"
    )

    assert response.status_code == 404


def test_update_nonexistent_product():
    response = requests.put(
        f"{BASE_URL}/products/999999",
        json=sample_product()
    )

    assert response.status_code == 404


def test_delete_nonexistent_product():
    response = requests.delete(
        f"{BASE_URL}/products/999999"
    )

    assert response.status_code == 404


def test_invalid_product_id():
    response = requests.get(
        f"{BASE_URL}/products/not-a-number"
    )

    assert response.status_code == 422


# SERVER ERROR TESTS

def test_internal_server_error_500():
    response = requests.get(
        f"{BASE_URL}/test-errors/500"
    )

    assert response.status_code == 500


def test_bad_gateway_error_502():
    response = requests.get(
        f"{BASE_URL}/test-errors/502"
    )

    assert response.status_code == 502
