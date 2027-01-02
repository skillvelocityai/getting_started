# Getting Started with Python Homework

This guide walks you through installing the tools you need, getting your own copy of an assignment, and running it with [uv](https://docs.astral.sh/uv/).

- [Course Syllabus](SYLLABUS.md) — full module sequence, units, and learning outcomes
- [Practice Guide](PRACTICE_GUIDE.md) — how to practice and build fluency alongside the assignments

## 1. Install uv

`uv` is the Python package and project manager used by these assignments. It installs Python itself, creates virtual environments, installs dependencies, and runs your code.

### Windows

Open **PowerShell** and run the official installer:

```powershell
powershell -ExecutionPolicy ByPass -c "irm https://astral.sh/uv/install.ps1 | iex"
```

Or install with `winget`:

```powershell
winget install --id astral-sh.uv -e
```

Close and reopen your terminal, then verify:

```powershell
uv --version
```

### macOS

Open **Terminal** and run the official installer:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

Or install with Homebrew:

```bash
brew install uv
```

Close and reopen your terminal, then verify:

```bash
uv --version
```

### Linux

Open a terminal and run the official installer:

```bash
curl -LsSf https://astral.sh/uv/install.sh | sh
```

If you do not have `curl`, use `wget`:

```bash
wget -qO- https://astral.sh/uv/install.sh | sh
```

Close and reopen your terminal (the installer adds `~/.local/bin` to your `PATH`), then verify:

```bash
uv --version
```

If `uv` is not found, add the install directory to your `PATH` or run:

```bash
source "$HOME/.local/bin/env"
```

## 2. Install Git

Git is used to clone your copy of an assignment and submit your changes.

### Windows

Download and run the installer from [git-scm.com/downloads/win](https://git-scm.com/downloads/win), or install with `winget`:

```powershell
winget install --id Git.Git -e --source winget
```

Close and reopen your terminal, then verify:

```powershell
git --version
```

On Windows, use **Git Bash** (installed with Git) or PowerShell for the commands in this guide.

### macOS

The easiest way is to install Apple's Command Line Tools, which include Git:

```bash
xcode-select --install
```

Or install a newer version with Homebrew:

```bash
brew install git
```

You can also download an installer from [git-scm.com/downloads/mac](https://git-scm.com/downloads/mac).

Verify:

```bash
git --version
```

### Linux

Use your distribution's package manager.

Debian / Ubuntu:

```bash
sudo apt update
sudo apt install git -y
```

Fedora:

```bash
sudo dnf install git -y
```

Arch Linux:

```bash
sudo pacman -S git
```

Verify:

```bash
git --version
```

### Configure Git (all platforms)

Tell Git who you are so your commits are attributed to you. Run these once:

```bash
git config --global user.name "Your Name"
git config --global user.email "you@example.com"
```

## 3. Fork and clone an assignment

1. Pick an assignment repository from the [list below](#5-python-homework-repositories).
2. Open the repository on GitHub and click **Fork**, then **Create fork**. This creates your own copy under your GitHub account.
   - If you do not see a **Fork** button (some assignments are marked as template repositories), click **Use this template** → **Create a new repository** instead, and create the repository under your account.
3. Clone **your copy** (not the original) to your computer:

```bash
git clone https://github.com/<your-github-username>/<repo-name>.git
cd <repo-name>
```

For example, if your username is `octocat` and the assignment is `print_input`:

```bash
git clone https://github.com/octocat/print_input.git
cd print_input
```

If you use SSH keys with GitHub, clone with the SSH URL instead:

```bash
git clone git@github.com:<your-github-username>/<repo-name>.git
```

If you have the [GitHub CLI](https://cli.github.com/) installed, you can fork and clone in one command:

```bash
gh repo fork skillvelocityai/<repo-name> --clone
cd <repo-name>
```

## 4. Set up the cloned repository with uv

From inside the cloned repository folder, run:

```bash
uv sync
```

`uv sync` reads `pyproject.toml` and `.python-version`, downloads the required Python version if it is not already installed, creates a virtual environment in `.venv`, and installs the project's dependencies. You do not need to activate the virtual environment manually.

Run the assignment's entry point with `uv run`. The exact command is listed under `[project.scripts]` in that repository's `pyproject.toml`. For example, in `getting_started`:

```bash
uv run getting-started
```

Other useful commands:

```bash
uv run python              # open a Python REPL inside the project environment
uv run python my_script.py # run a script inside the project environment
uv add <package>           # add a dependency and update pyproject.toml / uv.lock
uv remove <package>        # remove a dependency
```

Do your work by editing files under `src/`, then commit and push your changes to your fork:

```bash
git add .
git commit -m "Complete assignment"
git push
```

## 5. Python Homework repositories

Every repository in the `skillvelocityai` GitHub organization tagged with the `python-homework` topic is listed here.

This list is **generated automatically** by the workflow in `.github/workflows/update-homework-list.yml`. It runs whenever changes are pushed to `main` (and once a day), searches GitHub for repositories with the `python-homework` topic, and updates the section between the markers below. To add a repository to this list, add the `python-homework` topic to it on GitHub (repository page → **About** gear → **Topics**).

<!-- PYTHON-HOMEWORK-REPOS:START -->
1. [variables_and_literals](https://github.com/skillvelocityai/variables_and_literals) — skillvelocityai python homework
2. [print_input](https://github.com/skillvelocityai/print_input) — skillvelocityai python homework
3. [if_booleans](https://github.com/skillvelocityai/if_booleans)
4. [lists](https://github.com/skillvelocityai/lists)
5. [tuples](https://github.com/skillvelocityai/tuples)
6. [loops_and_iterations](https://github.com/skillvelocityai/loops_and_iterations)
7. [indexing](https://github.com/skillvelocityai/indexing)
8. [dictionaries_basics](https://github.com/skillvelocityai/dictionaries_basics)
9. [dictionaries_intermediate](https://github.com/skillvelocityai/dictionaries_intermediate)
10. [dictionaries_advanced](https://github.com/skillvelocityai/dictionaries_advanced)
11. [functions_and_scope_basics](https://github.com/skillvelocityai/functions_and_scope_basics)
12. [functions_and_scope_intermediate](https://github.com/skillvelocityai/functions_and_scope_intermediate)
13. [functions_and_scope_advanced](https://github.com/skillvelocityai/functions_and_scope_advanced)
14. [classes_and_objects_basics](https://github.com/skillvelocityai/classes_and_objects_basics)
15. [classes_and_objects_intermediate](https://github.com/skillvelocityai/classes_and_objects_intermediate)
16. [classes_and_objects_advanced](https://github.com/skillvelocityai/classes_and_objects_advanced)
<!-- PYTHON-HOMEWORK-REPOS:END -->
