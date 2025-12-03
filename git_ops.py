import os
from git import Repo, GitCommandError

class GitBusterError(Exception):
    pass


def get_repo(path: str) -> Repo:
    """
    Open an existing repo or initialize a new one.
    """
    path = os.path.abspath(path)

    if not os.path.isdir(path):
        raise GitBusterError(f"Invalid folder: {path}")

    git_path = os.path.join(path, ".git")

    if os.path.isdir(git_path):
        return Repo(path)
    else:
        return Repo.init(path)


def ensure_remote(repo: Repo, remote_url: str) -> None:
    """
    Ensure that 'origin' remote exists. If not, create it.
    """
    remotes = [r.name for r in repo.remotes]

    if "origin" in remotes:
        return  # Already exists
    if not remote_url:
        raise GitBusterError("Remote URL required for new repository.")
    repo.create_remote("origin", remote_url)


def stage_all(repo: Repo) -> None:
    """
    Stage all new/updated files.
    """
    repo.git.add(all=True)


def commit(repo: Repo, message: str) -> None:
    """
    Create a commit with the given message.
    """
    if not message.strip():
        raise GitBusterError("Commit message cannot be empty.")

    # If repository is clean
    if not repo.is_dirty(untracked_files=True):
        raise GitBusterError("No changes to commit.")

    repo.index.commit(message)


def ensure_branch(repo: Repo, branch: str) -> None:
    """
    Ensure that the branch exists. If not, create it.
    """
    if branch in repo.heads:
        repo.git.checkout(branch)
    else:
        # Create a new branch
        repo.git.checkout("-b", branch)


def push(repo: Repo, branch: str) -> None:
    """
    Push code to origin/branch, creating upstream if needed.
    """
    if not branch.strip():
        raise GitBusterError("Branch name cannot be empty.")

    ensure_branch(repo, branch)

    try:
        repo.git.push("--set-upstream", "origin", branch)
    except GitCommandError as e:
        raise GitBusterError(str(e))


def full_pipeline(path: str, remote_url: str, branch: str, message: str):
    """
    Runs full automation:
    1. Init/open repo
    2. Add/verify remote
    3. Stage all
    4. Commit
    5. Push
    """
    logs = []
    repo = get_repo(path)
    logs.append(f"Repo ready: {repo.working_tree_dir}")

    # Remote
    ensure_remote(repo, remote_url)
    logs.append(f"Remote 'origin' OK: {remote_url}")

    # Stage
    logs.append("Staging changes...")
    stage_all(repo)
    logs.append("Staged.")

    # Commit
    logs.append("Creating commit...")
    commit(repo, message)
    logs.append(f"Committed: {message}")

    # Push
    logs.append(f"Preparing to push to branch: {branch}")
    push(repo, branch)
    logs.append("Push successful.")

    return logs
