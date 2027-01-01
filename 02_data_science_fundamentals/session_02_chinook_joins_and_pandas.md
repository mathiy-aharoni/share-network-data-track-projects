# Session 2 Project: Multi-Table Revenue Analytics & Premier League Pandas Kickoff

**Module:** Data Science Fundamentals (Session 2 — SQL → Pandas Transition)  
**Estimated Effort:** 3–4 hours  
**Datasets:**
- **Part A:** `chinook.db` (SQLite)
- **Part B:** `Premier league data .xlsx` (included in the course folder — 30+ seasons of English Premier League match results)

**Topics Practiced:** SQL Joins & Aggregations (`INNER JOIN`, `LEFT JOIN`, `RIGHT JOIN`, `UNION`, `SUM`, `AVG`, `COUNT`, `MAX`, `MIN`), Jupyter Notebooks, NumPy (arrays, indexing/slicing, vectorized operations, boolean filtering, `np.where`), Pandas Essentials (`Series`, reading CSV/Excel, renaming columns, `head()`, `info()`, `describe()`, `.loc` vs. `.iloc`)

---

## Scenario

Data analysts rarely live in just one tool: you extract joined, aggregated slices from a relational database in SQL, then hand off or load external spreadsheets into Python (NumPy + Pandas) for fast exploration. In this two-part project, you will first finish Chinook's multi-table executive revenue report in SQL, and then switch to Jupyter, NumPy, and Pandas to explore three decades of Premier League match data.

---

## Jira Ticket

| Field | Value |
|---|---|
| **Ticket ID** | `DS-202` |
| **Epic** | SQL-to-Python Analytics Pipeline |
| **Priority** | High |
| **Assignee** | Student (Share Network Data Track) |
| **Summary** | Deliver multi-table SQL revenue joins and build a NumPy/Pandas exploratory workbook for Premier League match data |

### Description
Create one well-structured Jupyter Notebook (`ds_session_02_joins_and_pandas.ipynb`) divided into **Part A (Chinook SQL Joins & Aggregations)** and **Part B (Premier League NumPy & Pandas Exploration)**.

---

## Functional Requirements

### Part A — Chinook SQL Joins & Aggregations
1. **Top-Grossing Genres (`INNER JOIN`, `SUM`, `COUNT`, `AVG`):**
   - Join `invoice_line` → `track` → `genre` to compute total revenue (`SUM(unit_price * quantity)`), tracks sold (`COUNT`), and average line value (`AVG`) per genre. Sort from highest to lowest revenue.
2. **Customer Spend Leaderboard (`INNER JOIN`, `SUM`, `MIN`, `MAX`):**
   - Join `customer` and `invoice` to show each customer's full name, country, invoice count, total spend, smallest invoice (`MIN`), and largest invoice (`MAX`). Display the top 10 spenders.
3. **Catalog Dead-Stock Check (`LEFT JOIN`):**
   - Use a `LEFT JOIN` from `track` to `invoice_line` to find tracks that have **never been purchased** (`invoice_line_id IS NULL`). Report how many unsold tracks exist and list 10 examples with their album/artist.
4. **Right Join & Unified Directory (`RIGHT JOIN` / `UNION`):**
   - Demonstrate a `RIGHT JOIN` (or equivalent swapped `LEFT JOIN` if using an older SQLite version—note your SQLite version in markdown!) comparing `employee` and `customer` to identify employees who do not support any customers.
   - Use `UNION` to combine customer names/emails and employee names/emails into a single company-wide contact directory with a `'role'` column (`'Customer'` vs. `'Employee'`).

### Part B — Premier League Exploration with NumPy & Pandas
5. **Load, Inspect & Clean Column Names (`Pandas Essentials`):**
   - Load `Premier league data .xlsx` (sheet `DATA`) into a DataFrame (`pd.read_excel(...)`, or export to CSV and read with `pd.read_csv(...)`).
   - Run `.head(10)`, `.info()`, and `.describe()` and summarize the dataset dimensions, date range, and column types in markdown.
   - Notice the trailing spaces in columns like `'Home_matches   '` and `'Away_matches  '`! Rename all columns into clean `snake_case` (e.g., `season_end_year`, `week`, `date`, `home_team`, `home_goals`, `away_goals`, `away_team`, `ftr`, `home_result`, `away_result`).
6. **NumPy Vectorized Metrics & `np.where`:**
   - Extract `home_goals` and `away_goals` as NumPy arrays (`df["home_goals"].to_numpy()`).
   - Compute vectorized NumPy arrays for:
     - `total_goals = home_goals + away_goals`
     - `goal_diff = home_goals - away_goals`
     - Basic NumPy slicing: average goals in the first 100 matches vs. the last 100 matches.
     - Boolean filtering in NumPy: percentage of matches with **5 or more total goals** ("Goal Thrillers").
   - Use **`np.where`** to create a new column/array:
     - `match_excitement`: `"High Scoring"` if `total_goals >= 4` else `"Standard"`
     - `home_points`: `3` if `home_goals > away_goals`, `1` if equal, `0` otherwise (nested `np.where`).
7. **Precision Indexing (`.loc` vs. `.iloc`):**
   - Using **`.iloc`**: extract rows 50 through 59 and only the first 6 columns.
   - Using **`.loc`**: filter all matches where `home_team == "Arsenal"` and `season_end_year == 1993`, selecting only `["date", "away_team", "home_goals", "away_goals", "ftr"]`.
   - Extract a single **Pandas `Series`** (`df["home_goals"]`) and compute its mean, median, max, and value counts.

---

## Deliverables

- `ds_session_02_joins_and_pandas.ipynb` with all cells executed cleanly and concise takeaway bullet points after each analysis.

---

## Stretch Goals (Optional)

- **Home-Field Advantage Index:** Using NumPy/Pandas, calculate the overall home win %, draw %, and away win % across all seasons, and check whether the 2021 COVID "empty stadiums" season had a noticeably lower home win rate.
- **SQL `HAVING` Filter:** Add a Chinook query showing only countries with **more than 5 customers** AND average invoice total above `$5.50`.
- **Save Cleaned CSV:** Export your renamed, enriched Premier League DataFrame to `premier_league_clean.csv` (without the extra index column) so it is ready for Session 4 visualizations.
