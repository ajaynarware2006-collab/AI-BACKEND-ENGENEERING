
import requests
import os
from dotenv import load_dotenv

load_dotenv()

token = os.getenv("GITHUB_TOKEN")

headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/vnd.github+json"
}

# Fetch repositories
repo_url = "https://api.github.com/user/repos"

repo_response = requests.get(
    repo_url,
    headers=headers,
    params={
        "per_page": 100,
        "affiliation": "owner"
    },
    timeout=15
)

repo_response.raise_for_status()

repositories = repo_response.json()

all_commits = []

# Fetch commits from each repository
for repo in repositories:

    owner = repo["owner"]["login"]
    repo_name = repo["name"]

    commit_url = (
        f"https://api.github.com/repos/"
        f"{owner}/{repo_name}/commits"
    )

    response = requests.get(
        commit_url,
        headers=headers,
        params={"per_page": 100, "page": 1},
        timeout=15
    )

    if response.status_code == 200:

        commits = response.json()

        for commit in commits:
            commit["repository_name"] = repo_name
            all_commits.append(commit)

    else:
        print("Failed:", repo_name, response.status_code)

print("Repositories:", len(repositories))
print("Commits fetched:", len(all_commits))


from datetime import datetime, timezone

today = datetime.now(timezone.utc).date()

today_commits = []

for commit in all_commits:

    commit_date = commit["commit"]["author"]["date"]

    parsed_date = datetime.fromisoformat(
        commit_date.replace("Z", "+00:00")
    )

    if parsed_date.date() == today:
        today_commits.append(commit)

print("Today's commits:", len(today_commits))