from app.db.database import engine, Base
from app.db.models import Address
from sqlalchemy import inspect

# Create tables
Base.metadata.create_all(bind=engine)

inspector = inspect(engine)

print(inspector.get_table_names())
print(inspector.get_columns('addresses'))