import requests
import os
from dotenv import load_dotenv

load_dotenv()
token = os.getenv("GITHUB_TOKEN")

# url = "https://api.github.com/user"

# headers = {
#     "Authorization": f"Bearer {token}",
#     "Accept": "application/vnd.github+json"
# }

# response = requests.get(
#     url,
#     headers=headers,
#     timeout=10
# )

# if response.status_code == 200:

#     user = response.json()

#     for i,j in user.items():
#         print(i , "=" , j)


#     print("Username:", user["login"])
#     print("Name:", user["name"])
#     print("Bio:", user["bio"])
#     print("Public Repos:", user["public_repos"])
#     print("Followers:", user["followers"])
#     print("Following:", user["following"])
#     print("Avatar:", user["avatar_url"])

# else:
#     print("Error:", response.status_code)
#     print(response.text)


url = "https://api.github.com/user/repos"

headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/vnd.github+json"
}

params = {
    "visibility": "all",
    "affiliation": "owner,collaborator,organization_member",
    "per_page": 100,
    "page": 1
}

all_repos = []

while True:

    response = requests.get(
        url,
        headers=headers,
        params=params,
        timeout=15
    )

    if response.status_code != 200:
        print("Error:", response.status_code)
        print(response.text)
        break

    repos = response.json()

    if not repos:
        break

    all_repos.extend(repos)

    params["page"] += 1

else:
    pass

print("Total repositories:", len(all_repos))

for repo in all_repos:

    print("-------------------------")

    print("Name:", repo["name"])
    print("Description:", repo["description"])
    print("Language:", repo["language"])
    print("Stars:", repo["stargazers_count"])
    print("Visibility:", repo["visibility"])
    print("URL:", repo["html_url"])