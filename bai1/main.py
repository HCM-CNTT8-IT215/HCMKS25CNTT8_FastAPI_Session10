from fastapi import FastAPI, status
from database import Base, engine, SessionLocal
from models import ProductModel, ProductCreate

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.post("/products", status_code=status.HTTP_201_CREATED)
def create_product(product: ProductCreate):
    db = SessionLocal()
    try:
        new_product = ProductModel(
            sku=product.sku,
            name=product.name,
            price=product.price
        )
        db.add(new_product)
        db.commit()
        db.refresh(new_product)
        return {
            "message": "Product created successfully",
            "data": {
                "id": new_product.id,
                "sku": new_product.sku,
                "name": new_product.name,
                "price": new_product.price
            }
        }
    finally:
        db.close()