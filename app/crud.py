from sqlalchemy.orm import Session

import models
import schemas


# =========================
# CREATE PRODUCT
# =========================

def create_product(db: Session, product: schemas.ProductCreate):

    db_product = models.Product(
        sku=product.sku,
        name=product.name,
        stock=product.stock
    )

    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    return db_product


# =========================
# GET PRODUCT
# =========================

def get_product(db: Session, sku: str):

    return db.query(models.Product).filter(
        models.Product.sku == sku
    ).first()


# =========================
# CREATE ORDER
# =========================

def create_order(db: Session, order_data: schemas.OrderCreate):

    # CHECK DUPLICATE REQUEST
    existing_order = db.query(models.Order).filter(
        models.Order.idempotency_key == order_data.idempotency_key
    ).first()

    if existing_order:
        return existing_order

    try:

        # LOCK PRODUCT ROWS
        locked_products = []

        for item in order_data.items:

            product = db.query(models.Product).filter(
                models.Product.sku == item.sku
            ).with_for_update().first()

            # PRODUCT NOT FOUND
            if not product:
                raise Exception(f"Product {item.sku} not found")

            # INSUFFICIENT STOCK
            if product.stock < item.quantity:
                raise Exception(f"Insufficient stock for {item.sku}")

            locked_products.append((product, item.quantity))

        # REDUCE STOCK
        for product, qty in locked_products:
            product.stock -= qty

        # CREATE ORDER
        new_order = models.Order(
            idempotency_key=order_data.idempotency_key
        )

        db.add(new_order)

        # GENERATE ORDER ID
        db.flush()

        # CREATE ORDER ITEMS
        for item in order_data.items:

            order_item = models.OrderItem(
                order_id=new_order.id,
                sku=item.sku,
                quantity=item.quantity
            )

            db.add(order_item)

        # SAVE EVERYTHING
        db.commit()

        # REFRESH ORDER
        db.refresh(new_order)

        return new_order

    except Exception as e:

        # ROLLBACK EVERYTHING
        db.rollback()

        raise e


# =========================
# GET ORDER
# =========================

def get_order(db: Session, order_id: int):

    return db.query(models.Order).filter(
        models.Order.id == order_id
    ).first()