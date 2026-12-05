"""Check the database connection. Run with: python -m app.check_db"""

from sqlalchemy import text

from app.database import engine

with engine.connect() as connection:
    total = connection.execute(text("SELECT COUNT(*) FROM categories")).scalar_one()

print(f"Connection OK. Categories found: {total}")
