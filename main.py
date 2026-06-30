from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field

app = FastAPI(title="API Update Thông Tin Sản Phẩm")

# ---- DỮ LIỆU BAN ĐẦU ----
products = [
    {"id": 1, "code": "SP001", "name": "Keyboard", "price": 500000.0, "stock": 10},
    {"id": 2, "code": "SP002", "name": "Mouse", "price": 300000.0, "stock": 5}
]


class ProductUpdate(BaseModel):
  
    code: str = Field(..., min_length=1, description="Mã sản phẩm mới")
    name: str = Field(..., min_length=1, description="Tên sản phẩm không được để rỗng")
    
   
    price: float = Field(..., gt=0, description="Giá bán phải lớn hơn 0")
    
   
    stock: int = Field(..., ge=0, description="Số lượng tồn kho không được âm")



@app.put("/products/{product_id}", status_code=status.HTTP_200_OK)
def update_product(product_id: int, payload: ProductUpdate):
    

    target_product = next((p for p in products if p["id"] == product_id), None)
    if not target_product:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Product not found"
        )
        
   
    is_code_existed = any(
        p["code"].upper() == payload.code.upper() and p["id"] != product_id
        for p in products
    )
    if is_code_existed:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Product code already exists"
        )
        
   
    target_product["code"] = payload.code.upper() 
    target_product["name"] = payload.name
    target_product["price"] = payload.price
    target_product["stock"] = payload.stock
    
  
    return target_product