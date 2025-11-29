from sqlalchemy.orm import Session
from app.database import SessionLocal, engine, Base
from app import models, schemas, crud

# Ensure tables exist
Base.metadata.create_all(bind=engine)

def init_db():
    db = SessionLocal()
    try:
        # Check if data exists
        if db.query(models.Product).first():
            print("Database already seeded.")
            return

        print("Seeding database...")
        
        sample_products = [
            schemas.ProductCreate(
                name="Samsung Galaxy S24 Ultra",
                description="Latest flagship phone with AI features",
                price=84990.00,
                stock=50,
                image_url="https://example.com/s24.jpg"
            ),
            schemas.ProductCreate(
                name="Nike Air Force 1 '07",
                description="Classic white sneakers",
                price=5495.00,
                stock=100,
                image_url="https://example.com/af1.jpg"
            ),
            schemas.ProductCreate(
                name="Logitech MX Master 3S",
                description="Performance wireless mouse",
                price=6495.00,
                stock=30,
                image_url="https://example.com/mx3s.jpg"
            ),
            schemas.ProductCreate(
                name="Sony WH-1000XM5",
                description="Noise cancelling headphones",
                price=19999.00,
                stock=25,
                image_url="https://example.com/xm5.jpg"
            ),
            schemas.ProductCreate(
                name="Hydro Flask 32oz Wide Mouth",
                description="Insulated water bottle",
                price=2490.00,
                stock=200,
                image_url="https://example.com/hydro.jpg"
            )
        ]

        for product in sample_products:
            crud.create_product(db, product)
            print(f"Created product: {product.name}")

        print("Database seeding completed!")

    except Exception as e:
        print(f"Error seeding database: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    init_db()
