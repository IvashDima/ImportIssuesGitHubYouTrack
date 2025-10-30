import os
import requests
from dotenv import load_dotenv

load_dotenv()

GITHUB_API_URL = "https://api.github.com"
GITHUB_URL = "https://github.com"
GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")


def get_github_issues(owner: str, repo: str):
    headers = {
        "Authorization": f"token {GITHUB_TOKEN}",
        "Accept": "application/vnd.github+json"
    }

    url = f"{GITHUB_API_URL}/repos/{owner}/{repo}/issues"
    response = requests.get(url, headers=headers)

    if response.status_code != 200:
        raise Exception(f"GitHub API error: {response.status_code} {response.text}")

    data = response.json()
    issues = []
    for issue in data:
        issues.append({
            "id": issue["id"],
            "number": issue["number"],
            "title": issue["title"],
            "state": issue["state"],
            "body": issue.get("body", ""),
            "user": issue["user"]["login"],
            "url": f"{GITHUB_URL}/{owner}/{repo}/issues"
        })
    return issues