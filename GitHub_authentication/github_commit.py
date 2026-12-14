import requests
import os

from dotenv import load_dotenv

load_dotenv()

token = os.getenv("GITHUB_TOKEN")

owner = "ajaynarware2006-collab"
repo_name = "PROBLEM-SOLVING--DSA-"

url = f"https://api.github.com/repos/{owner}/{repo_name}/commits"

headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/vnd.github+json"
}

params = {
    "per_page": 10,
    "page": 1
}

response = requests.get(
    url,
    headers=headers,
    params=params,
    timeout=15
)

if response.status_code == 200:

    commits = response.json()
    print(commits)

    print("Total commits fetched:", len(commits))

    # for commit in commits:

    #     print("-------------------------")

    #     print("SHA:", commit["sha"][:7])

    #     print(
    #         "Message:",
    #         commit["commit"]["message"]
    #     )

    #     print(
    #         "Author:",
    #         commit["commit"]["author"]["name"]
    #     )

    #     print(
    #         "Date:",
    #         commit["commit"]["author"]["date"]
    #     )

else:

    print("Error:", response.status_code)
    print(response.text)