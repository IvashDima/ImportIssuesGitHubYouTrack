def map_github_to_youtrack(issue: dict):
    desc = f'Imported from GitHub: {issue["url"]}/{issue["number"]}\nAuthor: {issue["user"]}\n\n{issue["body"]}'
    sum = f'{issue["title"]} (GH#{issue["number"]})'
    return {
        "$type": "Issue",
        "summary": sum,
        "description": desc,
        "customFields": [
            {
                "value": {
                    "name": "To Do" if issue["state"] == "open" else "Done",
                    "$type": "StateBundleElement"
                },
                "name": "State",
                "$type": "SingleEnumIssueCustomField"
            }
        ]
    }