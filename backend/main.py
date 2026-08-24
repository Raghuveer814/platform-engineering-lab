from fastapi import FastAPI
from .database import Base, engine, sessionmaker, SessionLocal
from .models import Product

Base.metadata.create_all(bind=engine)

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Welcome to Platform Engineering Lab"}

@app.get("/health")
def health_check():
    return {"status": "UP"}

@app.get("/products/{product_id}")
def get_product(product_id: int):
    db = SessionLocal()

    product = db.query(Product).filter(Product.id == product_id).first()

    db.close()

    if product:
        return {
            "id": product.id,
            "name": product.name,
            "price": product.price
        }

    return {"message": "Product not found"}

@app.post("/products")
def create_product(product: dict):
    db = SessionLocal()

    new_product = Product(
        id=product["id"],
        name=product["name"],
        price=product["price"]
    )

    db.add(new_product)
    db.commit()
    db.refresh(new_product)
    db.close()

    return {
        "id": new_product.id,
        "name": new_product.name,
        "price": new_product.price
    }