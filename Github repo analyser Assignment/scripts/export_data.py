# scripts/export_data.py
import csv
import sys
import os

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from db.models import Repository
from config.settings import DATABASE_URL

# Connect to DB
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
session = Session()

# Query top repos by stars
top_repos = session.query(Repository).order_by(Repository.stars.desc()).limit(5).all()

# Export to CSV
with open("top_repos.csv", "w", newline="") as file:
    writer = csv.writer(file)
    writer.writerow(["Name", "Stars", "Forks", "Commits", "Last Updated"])
    for repo in top_repos:
        writer.writerow([
            repo.name,
            repo.stars,
            repo.forks,
            repo.commit_count,
            repo.last_update.isoformat()
        ])

print("✅ Exported top repositories to top_repos.csv")