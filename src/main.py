from api.github_client import get_github_issues
from api.youtrack_client import create_youtrack_issue
from mappers.issue_mapper import map_github_to_youtrack
from utils.logger import info, success, error
import os
from dotenv import load_dotenv

load_dotenv()


def run_import():
    owner = input("Enter GitHub owner (e.g., octocat): ")
    repo = input("Enter GitHub repo (e.g., Hello-World): ")

    # owner = os.getenv("OWNER")
    # repo = os.getenv("REPO")

    project_id = os.getenv("YOUTRACK_PROJECT_ID")

    info(f"Fetching issues from GitHub repo {owner}/{repo}...")
    try:
        issues = get_github_issues(owner, repo)
        info(f"Retrieved {len(issues)} issues.")
    except Exception as e:
        error(str(e))
        return

    for issue in issues:
        yt_issue = map_github_to_youtrack(issue)
        try:
            created = create_youtrack_issue(project_id, yt_issue)
            success(f"Imported: {created['idReadable']} — {created['summary']}")
        except Exception as e:
            error(str(e))


if __name__ == "__main__":
    run_import()