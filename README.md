# Issue Importer: GitHub → YouTrack 

Python tool that imports GitHub issues into YouTrack via REST APIs.

## Features
- Fetches issues from GitHub repository
- Maps them to YouTrack issue format
- Imports them into a chosen YouTrack project
- Supports environment configuration via `.env`

## Tech stack
- Python 3.11+
- Requests
- python-dotenv
- Rich (for colored console output)

## Setup
### 1. Create tokens
#### 1.1. To create GITHUB_TOKEN go to: 
github.com → Settings → Developer settings → Personal access tokens → Tokens (classic) → Generate new token.
#### 1.2. To create YOUTRACK_TOKEN:
1.2.1. Open your YouTrack or Register for the Free Plan: https://www.jetbrains.com/youtrack/download/get_youtrack.html

1.2.2. Create new or choose existing project.

1.2.3. Go to: YouTrack → Click avatar → Profile → Account security → New token
### 2. Clone program from GitHub
```bash
git clone https://github.com/IvashDima/ImportIssuesGitHubYouTrack.git
```
### 3. Install libraries
```bash
pip install -r requirements.txt
```
### 3. Add environment variables
1. Run:
```bash
cp .env.example .env
```

2. Fill out GITHUB_TOKEN, YOUTRACK_TOKEN, YOUTRACK_BASE_URL, YOUTRACK_PROJECT_ID in .env

### 3. Run program
```bash
python src/main.py
```
