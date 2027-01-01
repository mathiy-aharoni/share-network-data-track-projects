# Session 1 Project: Productionizing Your Data Project — Agile Sprint, Poetry & Clean Code

**Module:** Coding Best Practices (Session 1)  
**Estimated Effort:** 3–4 hours  
**Starting Codebase:** Your own Week 5 **FinTrack** app (`PF-105`) **OR** your Session 3 **E-Commerce Data Cleaning Pipeline** (`DS-203`)  
**Topics Practiced:** Agile & Collaboration (SCRUM vs. Kanban, User Stories for Data, Sprint Planning & Demos), Project Architecture (`Poetry`, `pyproject.toml`, `poetry.lock`, why `virtualenv` alone isn't enough, reproducibility), Python Clean Code (PEP 8, Type Hinting including `pd.DataFrame`, Docstrings, `Black`, `isort`)

---

## Scenario

Your prototype works great on your laptop—which is exactly where most junior data projects break down when handed to a real team. Before your code can enter production, your Tech Lead has asked you to **professionalize the repository**: define a real Agile sprint backlog of data user stories, replace ad-hoc `pip`/`venv` installs with reproducible **Poetry** dependency management, and clean up the Python codebase to meet strict **PEP 8**, typing, docstring, `Black`, and `isort` standards.

---

## Jira Ticket

| Field | Value |
|---|---|
| **Ticket ID** | `BP-301` |
| **Epic** | Engineering Standards & Reproducibility |
| **Priority** | High |
| **Assignee** | Student (Share Network Data Track) |
| **Summary** | Refactor an existing course project into a reproducible Poetry package with Agile user stories and automated PEP 8 code quality |

### Description
Convert one of your earlier course projects (either FinTrack or your Pandas cleaning/analytics pipeline) into a structured, reproducible Python package managed by **Poetry**, documented with an Agile sprint plan, and formatted automatically with **Black** and **isort**.

---

## Functional Requirements

1. **Agile Planning & Data User Stories (`SPRINT_PLAN.md`)**
   - In `SPRINT_PLAN.md`, write a brief 1-paragraph justification choosing **SCRUM** or **Kanban** for your data team's workflow (explaining the key difference between the two).
   - Write **4 Data User Stories** for your project following the standard format:
     > *"As a `<role>`, I want `<capability>` so that `<business value>`."*
     - Include **2–3 concrete Acceptance Criteria** per story (e.g., *"As a financial analyst, I want raw order CSVs validated and type-compressed automatically so that downstream dashboards load in under 2 seconds without null errors."*).
   - Outline a **3-minute Sprint Demo script** listing what you would show stakeholders at the end of the sprint.

2. **Reproducible Project Architecture with Poetry**
   - Initialize your project with **Poetry** (`poetry init` or `poetry new`) so it has a clean `src/` layout (or package folder), `pyproject.toml`, and `poetry.lock`:
     ```text
     my-data-project/
     ├── pyproject.toml
     ├── poetry.lock
     ├── README.md
     ├── SPRINT_PLAN.md
     ├── src/
     │   └── my_package/
     │       ├── __init__.py
     │       └── ...
     └── tests/
         └── ...
     ```
   - Separate runtime dependencies (`poetry add pandas ...`) from development tools (`poetry add --group dev black isort pytest`).
   - Add a short section in `README.md` explaining **why `virtualenv` + `requirements.txt` alone isn't enough** (dependency resolution, transitive version pinning via `poetry.lock`, and dev-vs-prod separation) and exact 2-command instructions (`poetry install` + `poetry run ...`) so any classmate can reproduce your run cleanly.

3. **Python Clean Code Overhaul (PEP 8, Typing, Docstrings, `Black`, `isort`)**
   - Move logic out of notebook cells or monolithic scripts into clean, modular `.py` files with descriptive `snake_case` names and no magic numbers.
   - Add **Type Hints** to every function signature—including **`pd.DataFrame` / `pd.Series`** type hints (if using Pandas) or custom class types (if using FinTrack), plus return types (e.g., `def clean_orders(df: pd.DataFrame, min_price: float = 0.0) -> pd.DataFrame:`).
   - Add **Google-style or NumPy-style Docstrings** to every public function and class (summary, `Args:`, `Returns:`, and `Raises:` where applicable).
   - Configure `[tool.black]` and `[tool.isort]` (with `profile = "black"`) inside `pyproject.toml`.
   - Run `poetry run isort .` and `poetry run black .` and verify that `poetry run black --check .` and `poetry run isort --check .` both exit cleanly with **zero changes needed**.

---

## Deliverables

- A clean, Poetry-managed project folder containing:
  - `pyproject.toml` and `poetry.lock`
  - `README.md` (with reproducibility setup instructions)
  - `SPRINT_PLAN.md` (SCRUM vs. Kanban note, 4 User Stories with Acceptance Criteria, Demo outline)
  - Cleanly formatted, typed, and documented Python modules in `src/`

---

## Stretch Goals (Optional)

- **Static Type & Lint Checks:** Add `ruff` or `mypy` as a dev dependency (`poetry add --group dev ruff`) and fix every reported warning.
- **Pre-Commit Hook:** Add a `.pre-commit-config.yaml` that runs `black` and `isort` automatically before every commit.
- **Peer Reproducibility Test:** Trade repos with a classmate—verify you can run their project on your machine using *only* `poetry install` and the command in their `README.md`.
