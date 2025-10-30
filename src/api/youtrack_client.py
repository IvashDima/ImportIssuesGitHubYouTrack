import os
import requests
from dotenv import load_dotenv
import json


load_dotenv()

YOUTRACK_BASE_URL = os.getenv("YOUTRACK_BASE_URL")
YOUTRACK_TOKEN = os.getenv("YOUTRACK_TOKEN")


def create_youtrack_issue(project_id: str, issue_data: dict):
    url = f"{YOUTRACK_BASE_URL}/api/issues?fields=idReadable,summary"
    headers = {
        "Authorization": f"Bearer {YOUTRACK_TOKEN}",
        "Accept": "application/json",
        "Content-Type": "application/json"
    }

    payload = {
        "project": {
            "$type": "Project",
            "id": project_id
        },
        **issue_data
    }
    print(json.dumps(payload, indent=2))

    response = requests.post(url, headers=headers, json=payload)

    if response.status_code not in (200, 201):
        raise Exception(f"YouTrack API error: {response.status_code} {response.text}")

    return response.json()