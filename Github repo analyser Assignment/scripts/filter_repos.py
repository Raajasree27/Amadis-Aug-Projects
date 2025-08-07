# scripts/filter_repos.py
from datetime import datetime, timedelta
import sys
import os
import json

# Add project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config.settings import DATABASE_URL
from sqlalchemy import create_engine, func
from sqlalchemy.orm import sessionmaker
from db.models import Repository, Contributor

# Setup DB session
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
session = Session()

# Thresholds
activity_threshold = datetime.now() - timedelta(days=30)
popularity_threshold = 100
contributor_threshold = 3

# Filter: Active Repos
active_repos = session.query(Repository).filter(Repository.last_update >= activity_threshold).all()

# Filter: Popular Repos
popular_repos = session.query(Repository).filter(Repository.stars > popularity_threshold).all()

# Filter: Repos with ≥ 3 contributors
# Assuming Contributor has a foreign key to Repository via repo_id
repo_contributor_counts = (
    session.query(Contributor.repo_id)
    .group_by(Contributor.repo_id)
    .having(func.count(Contributor.id) >= contributor_threshold)
    .all()
)
repo_ids_with_contributors = [r[0] for r in repo_contributor_counts]
contributor_repos = session.query(Repository).filter(Repository.id.in_(repo_ids_with_contributors)).all()

# Helper: Serialize repo data
def serialize(repos):
    return [
        {
            "name": r.name,
            "stars": r.stars,
            "forks": r.forks,
            "commit_count": r.commit_count,
            "last_update": r.last_update.strftime('%Y-%m-%d')
        }
        for r in repos
    ]

# Export to JSON
os.makedirs("data", exist_ok=True)

with open("data/active_repos.json", "w") as f:
    json.dump(serialize(active_repos), f, indent=2)

with open("data/popular_repos.json", "w") as f:
    json.dump(serialize(popular_repos), f, indent=2)

with open("data/contributor_repos.json", "w") as f:
    json.dump(serialize(contributor_repos), f, indent=2)

print("✅ Exported filtered repositories to JSON:")
print("📁 data/active_repos.json")
print("📁 data/popular_repos.json")
print("📁 data/contributor_repos.json")