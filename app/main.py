from fastapi import FastAPI

from database import Base, engine
from routes import products, orders

Base.metadata.create_all(bind=engine)

app = FastAPI()

app.include_router(products.router)
app.include_router(orders.router)


@app.get("/")
def home():
    return {"message": "Inventory System Running"}