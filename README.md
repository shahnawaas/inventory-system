# Inventory Order Management System

## 🚀 Project Overview

This project is a backend inventory and order management system built using FastAPI and PostgreSQL.

The main focus of the project is:
- transaction safety
- concurrency handling
- preventing overselling
- idempotent order creation

---

# 🛠 Tech Stack

- FastAPI
- PostgreSQL
- SQLAlchemy
- Neon PostgreSQL
- Render Deployment

---

# 🚀 Features

## Product APIs
- Create Product
- Get Product Details

## Order APIs
- Create Order
- Get Order Details

---

# 🔥 Key Backend Concepts Implemented

## Concurrency Handling

Implemented PostgreSQL row-level locking using:

```python
.with_for_update()