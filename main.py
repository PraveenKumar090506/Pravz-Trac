
from fastapi import FastAPI, Depends
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.orm import Session

from models import Product
from database import session, engine
import database_models

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_methods=["*"],
    allow_headers=["*"]
)

database_models.Base.metadata.create_all(bind=engine)

products = [
    Product(id=1, name="Phone", description="A smartphone",
            price=699.99, quantity=50),
    Product(id=2, name="Laptop", description="A powerful laptop",
            price=999.99, quantity=30),
    Product(id=3, name="Pen", description="A blue ink pen",
            price=1.99, quantity=100),
    Product(id=4, name="Table", description="A wooden table",
            price=199.99, quantity=20),
]


def get_db():
    db = session()
    try:
        yield db
    finally:
        db.close()


def init_db():
    db = session()
    try:
        existing_count = db.query(database_models.Product).count()

        if existing_count == 0:
            for product in products:
                db.add(
                    database_models.Product(**product.model_dump())
                )

            db.commit()
            print("Database initialized with sample products.")

    finally:
        db.close()


init_db()


@app.get("/products/")
def get_all_products(db: Session = Depends(get_db)):
    return db.query(database_models.Product).all()


@app.get("/products/{product_id}")
def get_product_by_id(
    product_id: int,
    db: Session = Depends(get_db)
):
    db_product = db.query(database_models.Product).filter(
        database_models.Product.id == product_id
    ).first()

    if db_product:
        return db_product

    return {"error": "Product not found"}


@app.post("/products/")
def add_product(
    product: Product,
    db: Session = Depends(get_db)
):
    db_product = database_models.Product(**product.model_dump())

    db.add(db_product)
    db.commit()
    db.refresh(db_product)

    return db_product


@app.put("/products/{id}")
def update_product(id: int, product: Product, db: Session = Depends(get_db)):

    db_product = db.query(database_models.Product).filter(
        database_models.Product.id == id
    ).first()

    if db_product:
        db_product.name = product.name
        db_product.description = product.description
        db_product.price = product.price
        db_product.quantity = product.quantity

        db.commit()
        db.refresh(db_product)

        return db_product

    return {"error": "No Product Found"}

@app.delete("/products/{id}")
def delete_product(id: int, db: Session = Depends(get_db)):

    db_product = db.query(database_models.Product).filter(
        database_models.Product.id == id
    ).first()

    if db_product:
        db.delete(db_product)
        db.commit()

        return {"message": "Deleted successfully"}

    return {"error": "Product Not Found"}












