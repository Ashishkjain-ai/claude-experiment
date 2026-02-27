from backend.database import engine, SessionLocal, Base
from backend.models import Product


SEED_PRODUCTS = [
    {"name": "Wireless Headphones", "price": 79.99, "description": "Bluetooth over-ear headphones with noise cancellation", "stock": 150},
    {"name": "USB-C Hub", "price": 45.00, "description": "7-in-1 USB-C adapter with HDMI, USB 3.0, and SD card reader", "stock": 200},
    {"name": "Mechanical Keyboard", "price": 129.99, "description": "RGB mechanical keyboard with Cherry MX switches", "stock": 75},
    {"name": "Laptop Stand", "price": 34.99, "description": "Adjustable aluminum laptop stand for ergonomic positioning", "stock": 300},
    {"name": "Webcam HD", "price": 59.99, "description": "1080p HD webcam with built-in microphone", "stock": 120},
]


def seed():
    Base.metadata.create_all(bind=engine)
    db = SessionLocal()
    try:
        if db.query(Product).count() == 0:
            for data in SEED_PRODUCTS:
                db.add(Product(**data))
            db.commit()
            print(f"Seeded {len(SEED_PRODUCTS)} products.")
        else:
            print("Database already has products, skipping seed.")
    finally:
        db.close()


if __name__ == "__main__":
    seed()
