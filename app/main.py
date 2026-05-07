from fastapi import FastAPI

from app.database import Base, engine
from app.routes import products, orders

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(products.router)
app.include_router(orders.router)


@app.get("/")
def home():
    return {"message": "Inventory System Running"}