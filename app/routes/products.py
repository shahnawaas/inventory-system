from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app import crud, schemas
from app.database import get_db

router = APIRouter()


@router.post("/products")
def create_product(
    product: schemas.ProductCreate,
    db: Session = Depends(get_db)
):
    existing = crud.get_product(db, product.sku)

    if existing:
        raise HTTPException(
            status_code=400,
            detail="SKU already exists"
        )

    return crud.create_product(db, product)


@router.get("/products/{sku}")
def get_product(
    sku: str,
    db: Session = Depends(get_db)
):
    product = crud.get_product(db, sku)

    if not product:
        raise HTTPException(
            status_code=404,
            detail="Product not found"
        )

    return product