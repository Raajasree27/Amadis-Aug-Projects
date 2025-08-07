# scripts/init_db.py
import sys
import os

# Add project root to sys.path BEFORE importing db.models
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sqlalchemy import create_engine
from db.models import Base

# PostgreSQL connection string
# DATABASE_URL = in the .env

engine = create_engine(DATABASE_URL)

# Create tables
Base.metadata.drop_all(engine)
Base.metadata.create_all(engine)

print("✅ PostgreSQL database and tables created successfully.")