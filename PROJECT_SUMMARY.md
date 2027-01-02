# Project Summary — Python Homework Guide Repository

## Repository Overview

`skillvelocityai/getting_started` is the central guide and course-information repository for the Python homework collection. It provides onboarding instructions, curriculum documentation, practice guidance, and an automatically maintained index of assignment repositories.

- **Repository:** `skillvelocityai/getting_started`
- **Visibility:** Public
- **Template repository:** Enabled
- **Default branch:** `main`
- **Topics:** `python`, `python-programming`, `python-basics`, `programming-exercises`, `course-materials`, `learning-resources`, `education`, `template`

## Repository Contents

| File | Purpose |
|------|---------|
| `README.md` | Setup instructions for uv and Git, fork/clone workflow, assignment execution steps, and the auto-generated homework repository list |
| `SYLLABUS.md` | Course overview, learning outcomes, five-unit structure, and all 16 modules in curriculum order |
| `PRACTICE_GUIDE.md` | Practice loop, weekly routine, drills, mini-projects by unit, eight-week schedule, and debugging guidance |
| `PROJECT_SUMMARY.md` | This summary of the repository setup and maintenance process |
| `.github/workflows/update-homework-list.yml` | GitHub Actions workflow that refreshes the README repository list |
| `.github/scripts/update_homework_list.py` | Script that searches GitHub for `python-homework` repositories, applies curriculum ordering, and updates `README.md` |
| `pyproject.toml`, `.python-version`, `src/` | Minimal Python package setup using `uv` |

## Curriculum Sequence

The README and syllabus list the 16 assignment repositories in this order:

1. `variables_and_literals`
2. `print_input`
3. `if_booleans`
4. `lists`
5. `tuples`
6. `loops_and_iterations`
7. `indexing`
8. `dictionaries_basics`
9. `dictionaries_intermediate`
10. `dictionaries_advanced`
11. `functions_and_scope_basics`
12. `functions_and_scope_intermediate`
13. `functions_and_scope_advanced`
14. `classes_and_objects_basics`
15. `classes_and_objects_intermediate`
16. `classes_and_objects_advanced`

Each assignment repository is public, marked as a template, contains 20 exercises in four groups of five, and carries the `python-homework` topic.

## Automation

The workflow in `.github/workflows/update-homework-list.yml` runs:

- On every push to `main`
- Daily at 06:17 UTC
- On manual `workflow_dispatch`

It executes `.github/scripts/update_homework_list.py`, which searches GitHub for repositories in the organization with the `python-homework` topic and rewrites the numbered list between the `PYTHON-HOMEWORK-REPOS` markers in `README.md`. Known repositories follow the explicit `CURRICULUM_ORDER` list in the script; any unlisted future repositories are appended alphabetically. Changes are committed only when the generated README content differs.

An optional `HOMEWORK_TOKEN` repository secret can be used instead of the default `GITHUB_TOKEN` when private-repository access or higher search rate limits are required.

## Template Usage

Create a new repository from this template with the GitHub **Use this template** button or:

```bash
gh repo create <name> --private --template skillvelocityai/getting_started
```

Then set up a cloned copy with:

```bash
uv sync
uv run getting-started
```

## Verification Status

- Template generation was tested by creating a private repository from `getting_started` and confirming all documentation, workflow, script, and source files were copied intact.
- All 16 assignment repositories are public templates with the `python-homework` topic and appear in the README in the configured curriculum order.
- The repository documentation has been reviewed and cross-linked; `README.md` links to `SYLLABUS.md` and `PRACTICE_GUIDE.md`.
- The local working tree is clean and in sync with `origin/main`.

## Documentation Archive

A snapshot of the project documentation is stored at:

`archive/getting_started-documentation-2027-01-02.zip`

The archive contains `README.md`, `SYLLABUS.md`, `PRACTICE_GUIDE.md`, and `PROJECT_SUMMARY.md`.
