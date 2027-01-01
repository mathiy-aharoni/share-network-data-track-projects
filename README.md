# Share Network — Skill Path Data Track: Weekly Projects

This repository contains **12 weekly solo project briefs** plus **2 collaborative group capstones** mapped 1-to-1 to the **Data Analysis Syllabus** across all 3 course modules:

1. **Python Fundamentals (5 Weeks):** An evolving, Jira-ticket-based application (**FinTrack** — a digital banking & sustainability ledger) that grows from a single-file CLI validator in Week 1 into an object-oriented, JSON/CSV-persistent, fault-tolerant Python application in Week 5.
2. **Group Project 1 (Post-Python Capstone):** A 1–2 week team build (**EcoRide** — Urban Bike-Sharing Operations Platform) integrating all Python Fundamentals concepts collaboratively from scratch.
3. **Data Science Fundamentals (5 Sessions):** Five realistic, dataset-driven analytics and machine learning case studies leveraging the course's core datasets (`chinook.db`, `Premier league data .xlsx`, a multi-table e-commerce dataset, and the Kaggle Titanic dataset).
4. **Coding Best Practices (2 Sessions):** Two production-readiness engineering tickets where students package, clean, and release one of their own previous projects using Agile User Stories, Poetry, PEP 8 (`Black`/`isort`), and GitFlow Pull Requests.
5. **Group Project 2 (Final Course Capstone):** A 2-week end-to-end team consultancy capstone combining SQL, Pandas cleaning, visual storytelling, Scikit-learn ML, ethics auditing, Poetry packaging, and GitFlow Pull Requests.

---

## Course Project Roadmap

### Module 1: Python Fundamentals — *FinTrack Evolving Project*

| Week | Ticket | Project Title | Syllabus Coverage | Brief |
|---|---|---|---|---|
| **Week 1** | `PF-101` | Account Onboarding & Transaction Validator | Variables & I/O, Data Types & Math, Control Flow & Logic | [week_01_fintrack_setup_and_validator.md](./01_python_fundamentals/week_01_fintrack_setup_and_validator.md) |
| **Week 2** | `PF-102` | Interactive Ledger, Batch Simulation & Core Functions | Randomness & Lists/Tuples/Sets, Loops & `range()`, Functions & Scope | [week_02_fintrack_ledger_and_functions.md](./01_python_fundamentals/week_02_fintrack_ledger_and_functions.md) |
| **Week 3** | `PF-103` | Nested Profiles, Analytics Engine & Automated Testing | Dictionaries & Nesting, Functions with Outputs & Docstrings, Debugging & Unit Tests | [week_03_fintrack_profiles_analytics_and_testing.md](./01_python_fundamentals/week_03_fintrack_profiles_analytics_and_testing.md) |
| **Week 4** | `PF-104` | OOP Core Refactor & Local Environment Setup | `venv`/`pip`/Env Vars, OOP Foundations, Inheritance, Class State & Higher-Order Functions | [week_04_fintrack_oop_refactor_and_env.md](./01_python_fundamentals/week_04_fintrack_oop_refactor_and_env.md) |
| **Week 5** | `PF-105` | Persistent Storage, Comprehensions & Fault-Tolerant Pipeline | `with`/Pathlib/CSV, Comprehensions, `*args`/`**kwargs`, `try`/`except`/`finally` & JSON | [week_05_fintrack_persistence_and_error_handling.md](./01_python_fundamentals/week_05_fintrack_persistence_and_error_handling.md) |

---

### Module 2: Data Science Fundamentals — *Dataset Case Studies*

| Session | Ticket | Case Study | Dataset | Syllabus Coverage | Brief |
|---|---|---|---|---|---|
| **Session 1** | `DS-201` | Chinook Digital Media — Database Audit & SQL Query Pack | `chinook.db` | Data team roles, Star/Snowflake schemas, `SELECT`/`INSERT`/`DELETE`, `WHERE`/`IN`/`NOT IN`/`DISTINCT`/`LIKE`/`ORDER BY` | [session_01_chinook_sql_audit.md](./02_data_science_fundamentals/session_01_chinook_sql_audit.md) |
| **Session 2** | `DS-202` | Multi-Table Revenue Analytics & Premier League Pandas Kickoff | `chinook.db` + `Premier league data .xlsx` | `INNER`/`LEFT`/`RIGHT`/`UNION`, SQL Aggs, Jupyter, NumPy & `np.where`, Pandas Essentials & `.loc`/`.iloc` | [session_02_chinook_joins_and_pandas.md](./02_data_science_fundamentals/session_02_chinook_joins_and_pandas.md) |
| **Session 3** | `DS-203` | E-Commerce Data Cleaning Pipeline & SQL-vs-Pandas Migration | Multi-table E-Commerce CSVs (e.g., Olist) | Masks & index reset, SQL vs. Pandas parity, `merge()`/`concat()`, `groupby`/`map`/`apply`, 4-stage Cleaning Checklist | [session_03_ecommerce_cleaning_and_sql_to_pandas.md](./02_data_science_fundamentals/session_03_ecommerce_cleaning_and_sql_to_pandas.md) |
| **Session 4** | `DS-204` | 30 Years of Premier League Visual Storytelling & ML Scoping Memo | `Premier league data .xlsx` | Matplotlib timestamps & smoothing, multi-line/donut/box/stacked charts, saving PNGs, ML Foundations & Ethics/Bias | [session_04_premier_league_viz_and_ml.md](./02_data_science_fundamentals/session_04_premier_league_viz_and_ml.md) |
| **Session 5** | `DS-205` | The Titanic Post-Mortem & Olympic Safety Strategy (Capstone) | Kaggle Titanic (`train.csv`) | Seaborn & bubble charts, Linear Regression, Logistic Regression, Decision Tree, Random Forest, Accuracy/Precision/Recall | [session_05_titanic_capstone.md](./02_data_science_fundamentals/session_05_titanic_capstone.md) |

---

### Module 3: Coding Best Practices — *Production Engineering Upgrades*

| Session | Ticket | Engineering Upgrade | Syllabus Coverage | Brief |
|---|---|---|---|---|
| **Session 1** | `BP-301` | Productionizing Your Data Project — Agile, Poetry & Clean Code | SCRUM vs. Kanban, Data User Stories, Poetry & `pyproject.toml`, PEP 8, DataFrame Type Hints, Docstrings, `Black` & `isort` | [session_01_agile_poetry_and_clean_code.md](./03_coding_best_practices/session_01_agile_poetry_and_clean_code.md) |
| **Session 2** | `BP-302` | Team GitFlow Simulation — Branching, PRs & Conflict Resolution | GitFlow (`main`/`develop`/`feature/*`/`hotfix/*`), Atomic Commits, Pull Requests, Merge Conflict Resolution, Releases | [session_02_gitflow_prs_and_conflict_resolution.md](./03_coding_best_practices/session_02_gitflow_prs_and_conflict_resolution.md) |

---

### Group Capstones — *Team Projects with Pre-Written FastAPI REST APIs (3–4 Students)*

| Placement | Ticket | Project Title | Duration | Scope | Brief & API Starter |
|---|---|---|---|---|---|
| **After Python Fundamentals** | `GP-01` | EcoRide — Urban Bike-Sharing Operations REST API | 1–2 weeks | Full Python Fundamentals stack (OOP inheritance, custom exceptions, Pathlib JSON/CSV persistence, comprehensions, `*args`/`**kwargs`, unit + `TestClient` API tests) wired into a pre-written FastAPI server | [Brief](./04_group_projects/group_project_01_post_python_ecoride.md) · [FastAPI Starter](./04_group_projects/starters/gp01_ecoride_api/) |
| **End of Entire Course** | `GP-02` | End-to-End Production Data Science Platform *(3 Tracks: Credit Risk, Urban Mobility, or Customer Churn)* | 2 weeks | Full course stack (Agile sprints, SQLite/SQL, 4-stage Pandas cleaning, 5 Matplotlib/Seaborn charts, 3-model Scikit-learn bake-off, Ethics audit, Poetry + `Black`/`isort` + `pytest`, team GitFlow PRs, `v1.0.0` release, pre-written FastAPI ML serving API & Board presentation) | [Brief](./04_group_projects/group_project_02_final_capstone.md) · [FastAPI Starter](./04_group_projects/starters/gp02_capstone_api/) |

---

## How to Use These Briefs

- Each brief is self-contained and formatted for direct sharing with students (via GitHub, Google Drive, or LMS).
- **Functional Requirements** cover the core pass criteria; **Stretch Goals** give faster students meaningful extensions without blocking beginners.
- **Python Fundamentals** tickets (`PF-101` → `PF-105`) are designed so students build on their previous week's code, while **Coding Best Practices** (`BP-301` → `BP-302`) wraps one of their completed projects into a portfolio-ready GitHub repository.
