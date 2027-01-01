# Group Project 2 (Final Capstone): End-to-End Production Data Science Platform

**Placement:** End of Entire Course (After **Python Fundamentals** + **Data Science Fundamentals** + **Coding Best Practices**)  
**Team Size:** 3–4 students  
**Estimated Duration:** 2 weeks  
**Topics Integrated:** Full Course Stack — SQL & Relational Modeling, Pandas Data Cleaning & Feature Engineering, Matplotlib/Seaborn Visual Storytelling, Scikit-Learn Supervised/Unsupervised ML, Ethics & Bias Auditing, Agile/SCRUM Sprints, Poetry Packaging, PEP 8 (`Black`/`isort`, Type Hints, Docstrings), `pytest`, and Team GitFlow Pull Requests

---

## Scenario

You are a cross-functional **Data Consultancy Squad** hired by an executive sponsor to turn raw, messy operational data into a **reproducible, production-grade analytics and predictive modeling product**. Unlike a quick classroom notebook, your client requires both:
1. **Business Impact:** Clear visual insights, a rigorously evaluated Machine Learning model, and actionable strategic recommendations presented to leadership.
2. **Engineering Quality & Live API Serving:** A clean, Poetry-managed Python package developed collaboratively on GitHub with Agile user stories, automated formatting/tests, proper GitFlow Pull Requests, and a **pre-written FastAPI serving layer** ([app.py](./starters/gp02_capstone_api/app.py) + [handlers.py](./starters/gp02_capstone_api/handlers.py)) so leadership and downstream apps can query live KPIs and real-time ML predictions via REST endpoints.

---

## Jira Epic & Ticket

| Field | Value |
|---|---|
| **Ticket ID** | `GP-02` |
| **Epic** | Skill Path Data Track — Final Capstone |
| **Priority** | Critical |
| **Assignee** | Team of 3–4 Students |
| **Summary** | Deliver a reproducible, GitFlow-managed end-to-end SQL → Pandas → Visualization → ML solution with an executive Board presentation |

---

## Choose Your Capstone Track (1 Per Team)

Pick **one** of these three curated real-world tracks (or propose an equivalent open dataset with instructor approval):

| Track | Business Problem | Suggested Public Dataset | Primary ML Task |
|---|---|---|---|
| **A. Fintech & Credit Risk** *(Banking Focus)* | Predict loan default risk & identify high-risk borrower segments while auditing fairness across demographics | [Kaggle Credit Risk Dataset](https://www.kaggle.com/datasets/laotse/credit-risk-dataset) or [Bank Marketing](https://archive.ics.uci.edu/dataset/222/bank+marketing) | **Classification** (Logistic Regression, Decision Tree, Random Forest) + Customer Clustering |
| **B. Sustainable Urban Mobility** *(Climate & Operations)* | Forecast hourly/daily bike-share or energy demand based on weather & calendar patterns to optimize city capacity | [London Bike Sharing](https://www.kaggle.com/datasets/hmavrodiev/london-bike-sharing-dataset) or [Seoul Bike Demand](https://archive.ics.uci.edu/dataset/560/seoul+bike+sharing+demand) | **Regression** (Linear Regression, Decision Tree / Random Forest Regressor) + Time-Series Smoothing |
| **C. Customer Retention & Churn** *(SaaS / Telecom)* | Predict which customers are about to cancel, quantify revenue at risk, and design a targeted retention strategy | [Telco Customer Churn](https://www.kaggle.com/datasets/blastchar/telco-customer-churn) | **Classification** (Recall-focused churn detection) + Churn Cohort Segmentation |

---

## Recommended Team Roles (3–4 Members)

Every team member must contribute Python code, open at least **2 feature Pull Requests**, and review at least **2 teammate Pull Requests**:

| Role | Primary Ownership |
|---|---|
| **1. Data Engineer** | Relational SQLite ingestion (`src/<pkg>/db.py`), SQL schema & extraction queries, and reproducible 4-stage Pandas cleaning pipeline (`src/<pkg>/cleaning.py`) |
| **2. Data Analyst & Storyteller** | Exploratory analysis, publication-ready Matplotlib/Seaborn visualization module (`src/<pkg>/viz.py`), exported figures, and executive slide deck narrative |
| **3. ML Engineer** | Feature engineering, train/test split, multi-model training & evaluation module (`src/<pkg>/modeling.py`), feature importance, and Ethics & Bias audit |
| **4. Tech Lead / API & Scrum Master** *(or rotated in 3-person teams)* | Agile backlog & Sprint board (`SPRINT_PLAN.md`), Poetry architecture (`pyproject.toml`), wiring `handlers.py` to the pre-written FastAPI `app.py`, `Black`/`isort`/`pytest` quality gates, GitFlow branch management, and `v1.0.0` release |

---

## Functional Requirements

### 1. Agile Planning & Collaboration (`SPRINT_PLAN.md`)
- Choose **SCRUM** (two 1-week sprints) or **Kanban**, document your team roles, and write **at least 6 Data User Stories** with clear Acceptance Criteria covering ingestion, cleaning, EDA, modeling, and engineering quality.
- Track sprint progress on a GitHub Projects board (or markdown board in `SPRINT_PLAN.md`).

### 2. Relational Storage & SQL Extraction Layer
- Ingest raw CSV/Excel source data into a local **SQLite database** organized cleanly (at least 2 related tables—e.g., Fact + Dimension split—or documented relational schema).
- Write **at least 5 reusable SQL queries** (saved in `sql/` or `db.py`) demonstrating filtering, multi-table `JOIN`s, and `GROUP BY` aggregations to produce both business KPIs and the model-ready extraction table.

### 3. Reproducible 4-Stage Pandas Cleaning Pipeline (`src/<pkg>/cleaning.py`)
- Convert exploratory cleaning into typed, documented Python functions (`def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:`).
- Explicitly implement and log all **4 cleaning stages**:
  1. Missing value & duplicate handling (with documented rationale)
  2. Data type optimization & memory compression (report before/after MB)
  3. Categorical encoding (ordinal and/or one-hot)
  4. Outlier detection & treatment (IQR or domain threshold)

### 4. Visual Storytelling Suite (`src/<pkg>/viz.py` + `reports/figures/`)
- Generate and export **at least 5 distinct, publication-ready charts** (PNG, `dpi=200`, clean titles, labels, units, and legends) covering:
  - Distributions & outliers (e.g., box plots / histograms)
  - Multi-variable relationships (e.g., Seaborn bubble chart / correlation heatmap)
  - Group or time-series comparisons (e.g., smoothed multi-line or stacked bar chart)
  - Model diagnostics (e.g., Confusion Matrix / Precision-Recall comparison or Predicted-vs-Actual scatter + Feature Importance bar chart)

### 5. Machine Learning Modeling & Ethics Audit (`src/<pkg>/modeling.py`)
- Perform a leak-free `train_test_split` (stratified for classification) and train **at least 3 distinct Scikit-learn models** (e.g., Logistic Regression, Decision Tree, and Random Forest for classification; or Linear Regression, Decision Tree Regressor, and Random Forest Regressor for regression).
- Compare all models in a single **Evaluation Summary Table**:
  - *Classification:* Accuracy, Precision, Recall, F1-Score, and Confusion Matrix—explicitly justifying which metric matters most for the business cost of False Positives vs. False Negatives.
  - *Regression:* $R^2$, MAE, and RMSE—plus residual inspection.
- Extract **Feature Importances** (or model coefficients) and translate them into **3–5 concrete business recommendations** quantified with data.
- Write a dedicated **Ethics, Bias & Limitations Section** (in `reports/ETHICS_AUDIT.md` or the final report): identify potential proxy discrimination, sampling bias, data leakage risks, and what human guardrails must exist before deployment.

### 6. Pre-Written FastAPI Model & Analytics Serving Layer (`app.py` + `handlers.py`)
- Copy the pre-written starter files from [`starters/gp02_capstone_api/`](./starters/gp02_capstone_api/) (`app.py` and `handlers.py`) into your Poetry project (`poetry add fastapi "uvicorn[standard]"` and `poetry add --group dev httpx`).
- You do **not** need to modify the FastAPI routing in `app.py`. Implement the **6 pure-Python functions in `handlers.py`** so every REST endpoint serves live outputs from your `src/` modules:
  - `GET /kpis` → `get_business_kpis(segment=None)` (queries your SQLite/Pandas KPI layer)
  - `GET /data/audit` → `get_cleaning_audit()` (returns raw vs. cleaned row/null/memory stats)
  - `GET /model/metrics` → `get_model_comparison()` (returns your 3-model bake-off table & champion model)
  - `GET /model/feature-importance` → `get_feature_importance(top_n=10)` (returns top drivers)
  - `POST /predict` → `predict_single(features)` (validates input, runs preprocessing + trained Scikit-learn model, and returns prediction + probability/label)
  - `POST /predict/batch` → `predict_batch(records)` (scores multiple records in one call)
- Verify the live interactive API via `poetry run uvicorn app:app --reload` at `http://127.0.0.1:8000/docs` and include a 2-minute live `POST /predict` demo during your Board presentation!

### 7. Production Engineering Standards (Poetry, Clean Code & GitFlow)
- **Poetry Packaging:** Manage all dependencies in `pyproject.toml` + `poetry.lock` with separate `dev` dependencies (`black`, `isort`, `pytest`, `httpx`). Any reviewer must be able to run `poetry install` and execute both your pipeline and FastAPI server cleanly.
- **Clean Code:** All Python files under `src/` and `handlers.py` must include **PEP 8 formatting** (`poetry run black --check .` and `poetry run isort --check .` pass), **type hints** (including `pd.DataFrame`), and **docstrings**.
- **Automated Tests (`tests/`):** Write **at least 8 `pytest` unit & API tests** covering data cleaning invariants (e.g., zero unexpected nulls after cleaning), SQL query sanity checks, model output shapes, and FastAPI `TestClient` checks for `GET /health`, `GET /model/metrics`, and `POST /predict` (including invalid input returning HTTP `400`).
- **Team GitFlow on GitHub:**
  - Maintain `main` (release only) and `develop` (integration).
  - All work happens on `feature/<short-name>` branches with **atomic commits**.
  - Merge into `develop` **exclusively via Pull Requests** reviewed and approved by at least one teammate (with meaningful review comments!).
  - Merge `develop` → `main` via a final Release PR and tag **`v1.0.0`**.

---

## Deliverables

1. **GitHub Repository (`v1.0.0`)** containing:
   - `pyproject.toml`, `poetry.lock`, `.gitignore`, and a thorough `README.md` (with 2-command reproducibility steps and key results)
   - `SPRINT_PLAN.md` and `reports/ETHICS_AUDIT.md`
   - Modular package code in `src/<package_name>/` (`db.py`, `cleaning.py`, `viz.py`, `modeling.py`, `pipeline.py`) plus the wired REST API (`app.py` + `handlers.py`)
   - Clean exploratory/storytelling notebook(s) in `notebooks/` calling your `src/` functions (not duplicating code!)
   - Passing test suite in `tests/` (`poetry run pytest`)
   - Exported charts in `reports/figures/`
2. **Executive Presentation (10–12 minutes + Q&A):**
   - 8–10 slides tailored to a non-technical Board / Sponsor audience (Problem → Data & Cleaning Insights → Visual Findings → Model Performance & Feature Drivers → Ethics/Risks → Concrete Recommendations & Next Steps). Every team member must present.

---

## Suggested 2-Week Sprint Schedule

- **Sprint 1 (Week 1 — Foundation & Data):**
  - Select track, assign roles, write `SPRINT_PLAN.md`, initialize Poetry + GitFlow repo (`main` & `develop`).
  - Build SQLite database + SQL extraction queries + 4-stage Pandas cleaning pipeline + initial EDA visuals + unit tests.
  - *End of Week 1:* Internal Sprint 1 Review & merge all Sprint 1 PRs into `develop`.
- **Sprint 2 (Week 2 — Modeling, Polish & Release):**
  - Train & evaluate 3 ML models, extract feature importance, complete `ETHICS_AUDIT.md`, polish exported charts, and build executive presentation.
  - Run full quality checks (`black`, `isort`, `pytest`), open Release PR `develop` → `main`, tag `v1.0.0`, and rehearse the Board demo.

---

## Stretch Goals (Optional)

- **GitHub Actions CI:** Add `.github/workflows/ci.yml` to automatically run `black --check`, `isort --check`, and `pytest` on every Pull Request to `develop` and `main`.
- **Scikit-Learn `Pipeline` + Cross-Validation:** Package preprocessing + model inside a single `sklearn.pipeline.Pipeline` with 5-fold cross-validation and save the trained artifact (`.joblib`).
- **Interactive Frontend / Dashboard:** Build a lightweight Streamlit UI or Power BI dashboard that calls your live FastAPI `/kpis` and `/predict` endpoints so executives can test "what-if" scenarios visually during Q&A!
