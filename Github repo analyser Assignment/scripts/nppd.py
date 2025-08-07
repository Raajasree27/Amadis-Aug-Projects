# scripts/analyse_data.py
import pandas as pd
import numpy as np
from datetime import datetime
import os

# Load stale repo data
json_path = os.path.join("data", "stale_repos.json")
df = pd.read_json(json_path)

# Convert last_update to datetime
df['last_update'] = pd.to_datetime(df['last_update'])

# Calculate age in days
df['age_days'] = (datetime.now() - df['last_update']).dt.days
df['age_days'] = df['age_days'].replace(0, np.nan)  # Avoid division by zero

# Calculate growth rate: commits per day
df['growth_rate'] = df['commit_count'] / df['age_days']

# Summary statistics
summary = {
    "average_stars": df['stars'].mean(),
    "average_forks": df['forks'].mean(),
    "average_commits": df['commit_count'].mean(),
    "average_growth_rate": df['growth_rate'].mean(),
    "max_growth_rate": df['growth_rate'].max(),
    "min_growth_rate": df['growth_rate'].min(),
    "std_dev_growth_rate": df['growth_rate'].std()
}

# Display summary
print("📊 Stale Repo Analysis Summary:")
for key, value in summary.items():
    print(f"🔹 {key.replace('_', ' ').title()}: {value:.2f}")

# Optional: Save detailed analysis
df.to_csv("data/stale_repo_analysis.csv", index=False)
print("📁 Saved detailed analysis to data/stale_repo_analysis.csv")