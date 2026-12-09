from dotenv import load_dotenv
import requests
import os

load_dotenv()


username = os.getenv("GITHUB_USERNAME")

url = f"https://api.github.com/users/{username}/repos"

response = requests.get(url)

if response.status_code == 200:
    repos = response.json()

    print("Total repositories:", len(repos))

    for repo in repos:
        print("-------------------")
        print("Name:", repo["name"])
        print("Description:", repo["description"])
        print("Language:", repo["language"])
        print("Stars:", repo["stargazers_count"])
        print("URL:", repo["html_url"])

else:
    print("Error:", response.status_code)
