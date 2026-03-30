# database.py
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from sqlalchemy_utils import database_exists, create_database
import database_models  # import your models (Product, Base, etc.)

# Database URL
db_url = "postgresql://postgres:password@localhost:5432/Project1"

# Create engine
engine = create_engine(db_url)

# Check if database exists, if not create it
if not database_exists(engine.url):
    create_database(engine.url)
    print("Database created successfully!")
else:
    print("Database already exists.")

# Create tables from models
database_models.Base.metadata.create_all(bind=engine)

# Session factory
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)