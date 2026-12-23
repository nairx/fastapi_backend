from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.responses import JSONResponse

app = FastAPI()

class Product(BaseModel):
    name:str
    price:float

products = {}

@app.get("/api/products")
def get_products():
    return products

@app.get("/api/products/{product_id}")
def get_products(product_id:int):
    return products[product_id]

@app.put("/api/products/{product_id}")
def update_product(product_id:int,product:Product):
    products[product_id]=product
    return products[product_id]

@app.post("/api/products")
def create_product(product:Product):
    product_id = len(products)+1
    products[product_id] = product
    return {
        "id":product_id,
        "product":product
    }

@app.delete("/api/products/{product_id}")
def delete_product(product_id:int):
    del products[product_id]
    return products