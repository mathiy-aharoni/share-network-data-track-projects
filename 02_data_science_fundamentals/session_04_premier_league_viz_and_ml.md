# Session 4 Project: 30 Years of Premier League Visual Storytelling & ML Scoping Memo

**Module:** Data Science Fundamentals (Session 4 — Visualization & ML Foundations)  
**Estimated Effort:** 3–4 hours  
**Dataset:** `Premier league data .xlsx` (included in the course archive; or your cleaned CSV from Session 2)  
**Topics Practiced:** Matplotlib Visualization (timestamps, rolling/smoothing data, multi-line charts), Pyplot Charts (pie/donut charts, type conversion, box plots, `.stack()` / stacked bar charts, labels, bars, titles, saving charts), ML Foundations (Classification vs. Regression vs. Clustering, Ethics & Bias, ML vs. AI vs. Deep Learning)

---

## Scenario

A sports media broadcaster is producing a documentary titled **"How Modern Football Changed: 30 Years of the Premier League"**. They have hired you to produce a set of publication-ready Matplotlib charts revealing how scoring, home advantage, and team dominance evolved over time—and to advise their product team on which **Machine Learning** features make sense (and which ethical/bias traps to avoid) for their upcoming fan analytics app.

---

## Jira Ticket

| Field | Value |
|---|---|
| **Ticket ID** | `DS-204` |
| **Epic** | Sports Media Visual Report & AI Strategy |
| **Priority** | High |
| **Assignee** | Student (Share Network Data Track) |
| **Summary** | Produce a 4-chart Matplotlib visual report on Premier League history and deliver an ML Foundations & Ethics scoping memo |

### Description
Create a Jupyter Notebook (`ds_session_04_premier_league_viz_and_ml.ipynb`) that converts match dates properly, builds 4 distinct publication-grade charts exported as PNG files, and concludes with a structured ML Feasibility & Ethics Brief.

---

## Functional Requirements

### Part A — Visual Storytelling with Matplotlib & Pyplot
1. **Timestamp Parsing & Type Conversion**
   - Convert the `Date` column to proper `datetime` (`pd.to_datetime(..., dayfirst=True)`), sort chronologically, and verify numeric dtypes for goals and season years.
   - Compute per-match `total_goals`, `home_goals`, and `away_goals`.

2. **Chart 1 — Smoothed Multi-Line Trend Over Time (Timestamps + Rolling Smoothing)**
   - Compute average `home_goals` and `away_goals` by month or season (or across match dates), and apply **rolling-window smoothing** (e.g., `.rolling(window=5).mean()` across seasons or a 100-match rolling average).
   - Plot a **multi-line chart** comparing smoothed **Home Goals vs. Away Goals** over time with a clear legend, axis labels, gridlines, and at least one annotated historical callout (e.g., the 2020–21 season when fans were absent).

3. **Chart 2 — Match Outcome Share (Pie / Donut Chart)**
   - Visualize the overall share of **Home Wins (`H`)**, **Draws (`D`)**, and **Away Wins (`A`)** as a clean **Donut Chart** (a pie chart with a white center circle) displaying percentage labels, custom contrasting colors, and a centered total-matches callout.

4. **Chart 3 — Goal Scoring Distribution Across Eras or Top Clubs (Box Plot)**
   - Group seasons into 3 decades (e.g., `1990s`, `2000s`, `2010s+`) **or** select 6 historic clubs (e.g., Arsenal, Chelsea, Liverpool, Man City, Man United, Tottenham).
   - Create a **Box Plot** comparing total goals per match (or home goals per match) across those groups to highlight medians, interquartile ranges, and extreme high-scoring outlier matches.

5. **Chart 4 — Stacked Breakdown with `.stack()` / Stacked Bar Chart**
   - Build a summary table (e.g., via `groupby(["season_end_year", "ftr"]).size().unstack()` and demonstrate `.stack()` reshaping) showing the proportion or count of Home Wins, Draws, and Away Wins per season (or for the Top 8 clubs).
   - Plot a **Stacked Bar Chart** with clear titles, axis labels, rotated tick labels, and an external legend.

6. **Exporting Publication-Ready Assets**
   - Save all 4 figures cleanly to a `charts/` folder using `plt.savefig("charts/<name>.png", dpi=200, bbox_inches="tight")` and verify no titles or labels are clipped!

### Part B — ML Foundations & Ethics Memo (Markdown Section in Notebook)
7. **Distinguishing AI, ML, and Deep Learning**
   - In 4–6 concise lines, explain to a non-technical sports executive the difference between **Artificial Intelligence**, **Machine Learning**, and **Deep Learning**, with one football/sports example for each.
8. **Framing 3 ML Problems on Premier League Data**
   For each learning paradigm, specify the **business goal**, **input features ($X$)**, and **target ($y$)** (if supervised):
   - **Classification:** e.g., predicting match outcome (`H` / `D` / `A`).
   - **Regression:** e.g., predicting total goals scored in a match or a team's end-of-season points.
   - **Clustering:** e.g., grouping teams into tactical/performance archetypes (e.g., "High-Scoring Dominant", "Defensive Draw Specialists", "Relegation Contenders") without labels.
9. **Ethics, Bias & Data Leakage Audit**
   - Identify **3 realistic risks** in sports/commercial ML models:
     1. **Historical/Survivorship Bias** (e.g., newly promoted teams have sparse history compared to ever-present clubs).
     2. **Data Leakage** (e.g., accidentally using `FTR` or `Home_matches` when trying to predict `HomeGoals`!).
     3. **Real-World Ethical Impact** (e.g., gambling addiction / responsible betting, or unfairness when predictive models are used in player recruitment/contracting).

---

## Deliverables

- `ds_session_04_premier_league_viz_and_ml.ipynb` (with embedded charts and the ML & Ethics Memo)
- `charts/` directory containing 4 exported `.png` charts:
  - `01_goals_trend_multiline.png`
  - `02_outcomes_donut.png`
  - `03_goals_boxplot.png`
  - `04_outcomes_stacked_bar.png`

---

## Stretch Goals (Optional)

- **Multi-Panel Dashboard (`plt.subplots`):** Combine 2 or 4 complementary views into a single `2x2` executive summary figure with a unified `fig.suptitle(...)`.
- **Season-by-Season Rivalry Line Chart:** Plot the cumulative points trajectory across match weeks `1..38` for the top 2 title contenders in a dramatic season (e.g., 2011–12 or 2018–19).
- **Colorblind-Safe Palette:** Style all 4 charts with a consistent, colorblind-friendly palette (e.g., Okabe-Ito or Viridis/Cividis) and remove top/right chart spines for a modern editorial look.
