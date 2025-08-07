# scripts/mock_stale_repo.py
from datetime import datetime, timedelta
import sys
import os

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config.settings import DATABASE_URL
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from db.models import Repository

# Setup DB session
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
session = Session()

# Pick one repo and make it stale
repo = session.query(Repository).first()
if repo:
    repo.last_update = datetime.now() - timedelta(days=200)
    session.commit()
    print(f"🕒 Updated '{repo.name}' to be stale (last update: {repo.last_update.strftime('%Y-%m-%d')})")
else:
    print("⚠️ No repositories found.")
