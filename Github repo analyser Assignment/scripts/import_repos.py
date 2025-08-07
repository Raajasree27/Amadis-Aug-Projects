# scripts/import_repos.py
import sys
import os
import json
from datetime import datetime

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from db.models import Repository, Base

# PostgreSQL connection string
# DATABASE_URL = in the .env

# Load JSON file
with open("data/repos.json", "r") as file:
    repo_data = json.load(file)

# Connect to database
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
session = Session()

# Insert data
for repo in repo_data:
    new_repo = Repository(
        name=repo["name"],
        stars=repo["stars"],
        forks=repo["forks"],
        commit_count=repo["commit_count"],
        last_update=datetime.fromisoformat(repo["last_update"])
    )
    session.add(new_repo)

session.commit()
print("✅ Repo data imported successfully.")