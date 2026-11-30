
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI(
    title="Online Shop API",
    description="REST API for an online shop",
    version="1.0.0"
)

# Temporary in-memory database
products = {}
current_id = 1


class Product(BaseModel):
    name: str
    description: str = ""
    price: float
    in_stock: bool = True


@app.get("/")
def home():
    return {"message": "Online Shop API is running"}


# CREATE
@app.post("/products", status_code=201)
def create_product(product: Product):
    global current_id

    if not product.name.strip():
        raise HTTPException(
            status_code=400,
            detail="Product name cannot be empty"
        )

    item = {
        "id": current_id,
        **product.model_dump()
    }

    products[current_id] = item
    current_id += 1

    return item


# LIST
@app.get("/products")
def list_products():
    return list(products.values())


# DETAIL
@app.get("/products/{product_id}")
def get_product(product_id: int):
    if product_id not in products:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return products[product_id]


# UPDATE
@app.put("/products/{product_id}")
def update_product(product_id: int, product: Product):
    if product_id not in products:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    if not product.name.strip():
        raise HTTPException(
            status_code=400,
            detail="Product name cannot be empty"
        )

    updated_product = {
        "id": product_id,
        **product.model_dump()
    }

    products[product_id] = updated_product

    return updated_product


# DELETE
@app.delete("/products/{product_id}", status_code=204)
def delete_product(product_id: int):
    if product_id not in products:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    del products[product_id]

    return None


# Error simulation for testing
@app.get("/test-errors/500")
def internal_server_error():
    raise HTTPException(
        status_code=500,
        detail="Internal Server Error"
    )


@app.get("/test-errors/502")
def bad_gateway_error():
    raise HTTPException(
        status_code=502,
        detail="Bad Gateway"
    )
