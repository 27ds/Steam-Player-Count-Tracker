# Contributing to Steam-Player-Count-Tracker

> [!NOTE]
> This is a school project for learning Git and software engineering.
> This project will not be maintained after the semester, and issues or
> pull requests from external contributors cannot be considered because
> it is a graded assignment. If you like our project, feel free to fork it
> and work on your own fork.

---

## 1. Branching & Commits

Create a dedicated branch from `main` using one of our branch prefixes:

- `feat/` – new features
- `doc/` – documentation changes
- `fix/` – bug fixes
- `test/` – tests
- `build/` – build system or dependency changes
- `enh/` – enhancements to existing functionality
- `ci/` – github actions / pipelines

Use clear, descriptive commit messages and Pull Request titles
(e.g., `feat: add SteamClient player counter`).

## 2. Naming & Documentation Conventions

- **Naming:** Use `snake_case` for file names, variables, and functions
    (e.g., `steam_client.py`, `get_current_player`).
- **Documentation:** Write all project documentation in **Markdown** (`.md`)
    and use **Mermaid** diagrams for architecture, workflows, and sequence visualizations.

## 3. Checks & Tests

Before opening a Pull Request, make sure all relevant checks and tests pass:

- **Formatting:** `backend-format`
- **Linting:** `backend-lint`
- **Type Checking:** `backend-typecheck`
- **Unit Tests:** `backend-unittest`
- **Documentation Checks:** `doku-lint` and `doku-spellchecking`

## 4. Pull Requests

- Link the related issue in your Pull Request description.
- Fill out all sections of the Pull Request template (`Changes`, `Testing`, `Notes`).
- Request a review from at least one teammate before merging into `main`.
