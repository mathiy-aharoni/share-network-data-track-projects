# Session 1 Project: Chinook Digital Media — Database Audit & SQL Query Pack

**Module:** Data Science Fundamentals (Session 1 — SQL Phase)  
**Estimated Effort:** 2–3 hours  
**Dataset:** [Chinook SQLite Database (`chinook.db`)](https://github.com/lerocha/chinook-database) (introduced in Lecture 1)  
**Topics Practiced:** Data structures & types, Data team roles (Analyst, Scientist, Engineer, ML Engineer), Data quality issues, SQL setup (`sqlite3` + Jupyter Notebook), `SELECT`, `INSERT`, `DELETE`, Flat vs. Relational databases, Star & Snowflake schemas, `WHERE`, `IN`, `NOT IN`, `DISTINCT`, `LIKE`, `ORDER BY`

---

## Scenario

You are a newly hired **Junior Data Analyst** at **Chinook Digital Media**, an online music store operating across Europe and the Americas. Before the company launches its Q3 marketing campaign, leadership wants an initial audit of their relational database: how the tables are structured, which markets and catalog segments stand out, what data-quality issues exist, and a clean way to manage temporary test entries without corrupting production tables.

---

## Jira Ticket

| Field | Value |
|---|---|
| **Ticket ID** | `DS-201` |
| **Epic** | Chinook Store Analytics |
| **Priority** | High |
| **Assignee** | Student (Share Network Data Track) |
| **Summary** | Audit Chinook relational schema, deliver core SQL query insights, and test safe staging `INSERT`/`DELETE` operations |

### Description
Create a Jupyter Notebook (`ds_session_01_chinook_audit.ipynb`) connected to `chinook.db` via `sqlite3` and `pandas.read_sql()`. Combine short markdown memos with executable SQL queries to inspect the schema, answer 8 business questions, and run safe staging-table mutations.

---

## Functional Requirements

1. **Part 1 — Architecture & Data Team Brief (Markdown Section in Notebook)**
   - Run a query against `sqlite_master` to list all tables in `chinook.db`.
   - Answer in 3 short bullet blocks:
     - **Flat vs. Relational:** Explain why Chinook separates `artist`, `album`, and `track` into linked tables instead of storing everything in one massive flat spreadsheet.
     - **Schema Design:** Classify key Chinook tables into **Fact tables** (e.g., `invoice`, `invoice_line`) vs. **Dimension tables** (e.g., `customer`, `track`, `artist`, `genre`) and state whether Chinook looks closer to a **Star** or **Snowflake** schema (and why!).
     - **Data Team Handoff:** Give one realistic Chinook task each for a **Data Engineer**, **Data Analyst**, **Data Scientist**, and **ML Engineer**.

2. **Part 2 — Core SQL Query Pack (`SELECT`, `WHERE`, `IN`, `NOT IN`, `DISTINCT`, `LIKE`, `ORDER BY`)**
   Write SQL queries to answer all 8 stakeholder questions:
   1. **Market Footprint (`DISTINCT`, `ORDER BY`):** List all unique billing countries in `invoice` sorted alphabetically.
   2. **European Focus Markets (`IN`, `ORDER BY`):** Find all customers located in `'Netherlands'`, `'Germany'`, `'France'`, or `'United Kingdom'`, ordered by `country` then `last_name`.
   3. **Non-US High-Value Invoices (`NOT IN`, `WHERE`, `ORDER BY`, `LIMIT`):** Return the top 10 highest-total invoices billed outside `'USA'` and `'Canada'`.
   4. **Catalog Search (`LIKE`):** Find all tracks whose name starts with `'Love'` OR contains `'Night'` (case-insensitive in SQLite), showing track name, composer, and unit price.
   5. **Corporate Emails (`LIKE`, `IS NOT NULL`):** Find customers whose `company` is not null **or** whose email does not end in `'@gmail.com'`.
   6. **Long Premium Tracks (`WHERE`, `ORDER BY`):** List tracks longer than 5 minutes (`milliseconds > 300000`) priced above `$0.99`, sorted from longest to shortest.
   7. **Data Quality Audit (`IS NULL`):** Identify columns with missing values in `customer` (e.g., `state`, `company`, `fax`, `postal_code`) and `track` (e.g., `composer`). Summarize at least 2 real data-quality issues you found.
   8. **Support Rep Coverage (`DISTINCT`):** List all distinct `support_rep_id` values assigned to customers and inspect the corresponding employee rows in `employee`.

3. **Part 3 — Safe Data Manipulation (`INSERT` & `DELETE`)**
   - Work on a **copy** of `chinook.db` (e.g., `chinook_work.db`) OR create a staging table `promo_tracks_staging`.
   - Use `INSERT INTO` to add 3 new test promotional records (e.g., new genres or staging promo entries).
   - Verify your inserted rows with a `SELECT ... WHERE ...` query.
   - Use `DELETE FROM ... WHERE ...` to remove one specific test entry (never run `DELETE` without a `WHERE` clause!) and confirm the row count decreased by 1.

---

## Deliverables

- `ds_session_01_chinook_audit.ipynb` (fully executed with visible outputs and clean markdown headers between sections)
- Keep your original `chinook.db` untouched (perform `INSERT`/`DELETE` on a working copy or staging table).

---

## Stretch Goals (Optional)

- **Multi-Column Sorting & Pagination:** Write a query that returns pages 1 and 2 (10 tracks per page) of tracks sorted by `genre_id ASC, milliseconds DESC` using `LIMIT` and `OFFSET`.
- **SQL Injection Awareness:** Add a 3-line note explaining why parameterized queries (`?` placeholders in `sqlite3`) are safer than f-string SQL concatenation when building apps with user input.
- **Data Dictionary Table:** Include a small markdown table documenting the column names, data types, primary key, and foreign keys of the `invoice` and `track` tables using `PRAGMA table_info(...)`.
