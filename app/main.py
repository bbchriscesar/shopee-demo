from fastapi import FastAPI, Depends
from .database import engine, Base
from .routers import products
from .auth import get_api_key

# Create tables (normally done via migration, but okay for simple demo)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Shopee-like eCommerce API",
    description="A mini e-commerce API with products management.",
    version="1.0.0"
)

app.include_router(products.router, dependencies=[Depends(get_api_key)])

@app.get("/")
def read_root():
    return {"message": "Welcome to the Shopee-like eCommerce API! Go to /docs for Swagger UI."}
