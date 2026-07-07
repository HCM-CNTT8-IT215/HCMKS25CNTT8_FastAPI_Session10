from fastapi import FastAPI, HTTPException, status
from database import Base, engine, SessionLocal
from models import OrderModel

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/orders/{order_id}")
def get_order_detail(order_id: int):
    db = SessionLocal()
    try:
        order = db.query(OrderModel).filter(
            OrderModel.id == order_id
        ).first()
        if order is None:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Order not found"
            )
        return {
            "id": order.id,
            "customer": order.customer_name,
            "total_price": order.total_price
        }
    finally:
        db.close()