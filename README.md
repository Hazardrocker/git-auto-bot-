# Git Buster (Tkinter GUI)

A small Python GUI tool that automates common Git tasks (init, add remote, stage, commit, push)
for a selected project folder.

## Features

- Select a project folder (your code).
- Initialize a Git repository there (if not already initialized).
- Add `origin` remote.
- Stage all changes.
- Commit with a message you provide.
- Push to the branch you specify.

All the above can be done in one click using the **Full Auto** button.

## Requirements

- Python 3.8+ installed
- Git installed and available in PATH
- `pip` available

## Setup (first time)

1. Extract this zip somewhere, e.g. `C:\gitbuster_tk`.
2. Open **Command Prompt** in that folder.
3. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

## Run

In the same folder:

```bash
python app.py
```

## Usage (inside the app)

1. Click **Browse** and choose the project folder that you want Git Buster to manage.
2. Enter:
   - **Remote URL** – e.g. your GitHub repo `https://github.com/USER/REPO.git`
   - **Branch** – e.g. `main` or `master`
   - **Commit message** – something meaningful
3. Click **Full Auto (Init → Commit → Push)**

   Git Buster will:
   - Init repo (if not already)
   - Add `origin` remote (if missing)
   - Stage all tracked/untracked files (except items ignored by `.gitignore`)
   - Commit with your message
   - Push to the remote branch you gave

4. Check the **Log** box at the bottom for status / errors.

## Notes

- This tool is **not** a background auto-committer. It does one manual-style pipeline
  each time you click the button, so your commit history stays clean.
- If the repo already exists and has `origin` remote, Git Buster will reuse it.
- If push fails (auth issues, wrong branch, etc.) you'll see the error in the log.
