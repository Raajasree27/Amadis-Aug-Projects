# scripts/log_stale_repos.py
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

# Define staleness threshold (6 months ago)
stale_threshold = datetime.now() - timedelta(days=180)

# Query stale repos
stale_repos = session.query(Repository).filter(Repository.last_update < stale_threshold).all()

# Log to TXT file
with open("stale_repos.txt", "w") as file:
    if stale_repos:
        file.write("Stale Repositories:\n\n")
        for repo in stale_repos:
            file.write(f"{repo.name} — Last updated: {repo.last_update.strftime('%Y-%m-%d')}\n")
        print("📁 Logged stale repositories to stale_repos.txt")
    else:
        file.write("No stale repositories found.\n")
        print("✅ No stale repositories to log.")