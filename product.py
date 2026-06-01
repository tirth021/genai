from fastapi import FastAPI
from pydantic import BaseModel

app = FastAPI()
pro=[]

class products(BaseModel):
    prduct_type: str
    p_name: str
    price: int

@app.post("/postproduct/")
def create_product(product: products):
    pro.append(product.dict())
    return{
        "msg":"product added successfully",
        "data": pro 
    } 

@app.get("/getproducts/")
def get_product():
    
    return{
        "msg":"product added successfully",
        "data": pro
    }

