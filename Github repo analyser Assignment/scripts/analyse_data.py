# scripts/analyze_stale_repos.py
from datetime import datetime, timedelta
import sys
import os
import json
import csv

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

# Prepare data
stale_data = [
    {
        "name": repo.name,
        "stars": repo.stars,
        "forks": repo.forks,
        "commit_count": repo.commit_count,
        "last_update": repo.last_update.strftime('%Y-%m-%d')
    }
    for repo in stale_repos
]

# Export to JSON
output_path = os.path.join("data", "stale_repos.json")
with open(output_path, "w") as json_file:
    json.dump(stale_data, json_file, indent=2)
print(f"📁 Saved stale repos to {output_path}")


# Console output
if stale_repos:
    print("⚠️ Stale repositories:")
    for repo in stale_repos:
        print(f"🔸 {repo.name} — Last updated: {repo.last_update.strftime('%Y-%m-%d')}")
else:
    print("✅ No stale repositories found.")