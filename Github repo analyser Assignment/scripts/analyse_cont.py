# scripts/analyse_contributors.py
import pandas as pd
import numpy as np
import sys
import os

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

# Query contributor data
contrib_data = (
    session.query(
        Contributor.repo_id,
        func.count(Contributor.id).label("contributor_count"),
        func.sum(Contributor.contributions).label("total_commits")
    )
    .group_by(Contributor.repo_id)
    .all()
)

# Convert to DataFrame
df = pd.DataFrame(contrib_data, columns=["repo_id", "contributor_count", "total_commits"])

# Calculate average commits per contributor
df["avg_commits_per_contributor"] = df["total_commits"] / df["contributor_count"].replace(0, np.nan)

# Optional: Join with repo names
repo_map = {r.id: r.name for r in session.query(Repository).all()}
df["repo_name"] = df["repo_id"].map(repo_map)

# Reorder columns
df = df[["repo_name", "contributor_count", "total_commits", "avg_commits_per_contributor"]]

# Save to CSV
os.makedirs("data", exist_ok=True)
df.to_csv("data/contributor_activity.csv", index=False)
print("📁 Saved contributor activity analysis to data/contributor_activity.csv")