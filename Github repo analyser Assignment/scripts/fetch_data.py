# scripts/fetch_data.py
import sys
import os
import requests
from datetime import datetime

# Add the project root to sys.path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

from config.settings import HEADERS, DATABASE_URL
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from db.models import Repository
from db.models import Contributor

# Connect to DB
engine = create_engine(DATABASE_URL)
Session = sessionmaker(bind=engine)
session = Session()  # ✅ This was missing

# List of repos to fetch
repos = [
    ("facebook", "react"),
    ("vercel", "next.js"),
    ("microsoft", "TypeScript"),
    ("django", "django")
]

for owner, repo_name in repos:
    url = f"https://api.github.com/repos/{owner}/{repo_name}"
    response = requests.get(url, headers=HEADERS)
    if response.status_code == 200:
        data = response.json()
        new_repo = Repository(
            name=data["name"],
            stars=data["stargazers_count"],
            forks=data["forks_count"],
            commit_count=data["open_issues_count"],  # Placeholder
            last_update=datetime.fromisoformat(data["updated_at"].replace("Z", ""))
        )
        session.add(new_repo)
        print(f"✅ Added {data['full_name']}")
    
     # Fetch contributors
        contributors_url = f"https://api.github.com/repos/{owner}/{repo_name}/contributors"
        contributors_response = requests.get(contributors_url, headers=HEADERS)

        if contributors_response.status_code == 200:
            contributors_data = contributors_response.json()
            for contributor in contributors_data:
                new_contributor = Contributor(
                    login=contributor["login"],
                    contributions=contributor["contributions"],
                    repository=new_repo
                )
                session.add(new_contributor)
            print(f"👥 Added {len(contributors_data)} contributors for {repo_name}")
        else:
            print(f" Failed to fetch contributors for {owner}/{repo_name}")
    else:
        print(f"❌ Failed for {owner}/{repo_name}")


# Commit all at once
session.commit()
print("✅ All repositories saved to database.")

# # GitHub API call
# url = "https://api.github.com/repos/microsoft/TypeScript"
# response = requests.get(url, headers=HEADERS)

# if response.status_code == 200:
#     data = response.json()
#     print(f"Repo: {data['full_name']}")
#     print(f"Stars: {data['stargazers_count']}")
#     print(f"Forks: {data['forks_count']}")
#     print(f"Last Updated: {data['updated_at']}")

#     # Connect to DB
#     engine = create_engine(DATABASE_URL)
#     Session = sessionmaker(bind=engine)
#     session = Session()

#     # Insert into DB
#     new_repo = Repository(
#         name=data["name"],
#         stars=data["stargazers_count"],
#         forks=data["forks_count"],
#         commit_count=data["open_issues_count"],  # Placeholder
#         last_update=datetime.fromisoformat(data["updated_at"].replace("Z", ""))
#     )
#     session.add(new_repo)
#     session.commit()
#     print("✅ Repo data saved to database.")

# else:
#     print(f"❌ Failed to fetch data: {response.status_code}")