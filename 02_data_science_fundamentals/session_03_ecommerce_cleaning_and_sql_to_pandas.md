# Session 3 Project: E-Commerce Data Cleaning Pipeline & SQL-vs-Pandas Migration

**Module:** Data Science Fundamentals (Session 3 — Pandas Phase)  
**Estimated Effort:** 4–5 hours  
**Dataset:** Any multi-table messy e-commerce dataset (recommended: [Brazilian E-Commerce Public Dataset by Olist](https://www.kaggle.com/datasets/olistbr/brazilian-ecommerce) — using `orders`, `order_items`, `customers`, and `products` — OR a 3-CSV instructor-provided retail bundle with `orders.csv`, `customers.csv`, and `returns.csv`).  
**Topics Practiced:** Advanced Filtering (boolean masks, resetting index, logical `if` conditions), SQL vs. Pandas equivalence (filtering, sorting, aggregating, joins), `merge()` and `concat()`, Data Cleaning (data types & memory compression, `isna()`, creating new columns, `groupby`, `map()`, `apply()`, 4-step Cleaning Checklist: empty rows → data compression → categorical encoding → outlier removal)

---

## Scenario

An online retailer currently runs slow, manual monthly SQL queries on a messy transactional export and wants to migrate their reporting workflow into a clean, repeatable **Pandas data-cleaning pipeline**. The raw tables suffer from missing values, bloated data types, duplicate/empty rows, inconsistent text categories, and extreme pricing outliers. Your job is to prove that Pandas reproduces the legacy SQL metrics **100% identically** and execute the full 4-stage Data Cleaning Checklist.

---

## Jira Ticket

| Field | Value |
|---|---|
| **Ticket ID** | `DS-203` |
| **Epic** | Retail Analytics Modernization |
| **Priority** | High |
| **Assignee** | Student (Share Network Data Track) |
| **Summary** | Migrate core SQL reporting queries to Pandas (`merge`/`concat`) and execute the 4-stage Data Cleaning Checklist |

### Description
Build a Jupyter Notebook (`ds_session_03_cleaning_and_migration.ipynb`) that combines multiple CSV tables, verifies exact parity between SQL and Pandas operations, and transforms the raw dataset into an analysis-ready, memory-compressed DataFrame.

---

## Functional Requirements

1. **Combining Multi-Table Data (`merge()` & `concat()`)**
   - Load at least 3 relational CSV tables (e.g., `orders`, `order_items`, `customers`).
   - Use **`pd.merge()`** (demonstrating both `inner` and `left` joins) to assemble a unified `orders_full` DataFrame. Check row counts before and after each merge to ensure you did not introduce accidental many-to-many row explosions!
   - Simulate two monthly batches (e.g., split by quarter or load two period CSVs) and recombine them using **`pd.concat(..., ignore_index=True)`** (and practice `.reset_index(drop=True)` after filtering).

2. **SQL vs. Pandas Parity Proof**
   - Load the raw tables into an in-memory SQLite database (`sqlite3.connect(":memory:")` + `df.to_sql(...)`) and write **both** a SQL query and the equivalent Pandas code for 4 operations, verifying that their results match:
     1. **Filtering:** Orders delivered in a target year/region with order value > threshold (using Pandas **boolean masks** with `&`, `|`, `~`).
     2. **Sorting:** Top 10 most expensive items sorted by price descending, then freight/shipping ascending.
     3. **Aggregating:** Revenue, order count, and average item price grouped by state/region (`GROUP BY` vs. `.groupby().agg(...)`).
     4. **Joining:** Customers who placed orders vs. customers with 0 delivered orders (`LEFT JOIN` vs. `merge(..., how="left")`).

3. **Feature Engineering with `map()`, `apply()`, and Conditional Logic**
   - Use **`.map()`** to standardize a status/category column or map 2-letter region/state codes into broader macro-regions (e.g., North, South, East, West).
   - Use **`.apply()`** (or vectorized conditional logic) to create a new business column such as `delivery_tier` (`"Early"`, `"On Time"`, `"Delayed"`) or `order_size_bucket` (`"Small"`, `"Medium"`, `"Enterprise"`).

4. **The 4-Stage Data Cleaning Checklist (Must Follow & Document Every Step!)**
   Track shape (`rows, cols`) and memory usage (`df.memory_usage(deep=True).sum()`) before and after each stage:
   - **Stage 1 — Empty & Missing Row Handling:** Audit missingness with `df.isna().sum()` and percentage missing. Drop completely empty rows/unusable keys, and impute non-critical missing values (document *why* you chose drop vs. mean/median/mode/`"Unknown"` for each column).
   - **Stage 2 — Data Compression & Type Optimization:** Convert string timestamps with `pd.to_datetime()`, downcast numeric columns (`int64` → `int32`/`int16`, `float64` → `float32`), and convert low-cardinality string columns to `category` dtype. Report the **% memory reduction** achieved!
   - **Stage 3 — Categorical Encoding Options:** Demonstrate two encoding strategies on appropriate categorical columns:
     - **Label / Ordinal encoding** (e.g., mapping `"Small" < "Medium" < "Large"` to `0, 1, 2`).
     - **One-Hot encoding** (`pd.get_dummies(...)`) for nominal categories like payment type or region.
   - **Stage 4 — Outlier Detection & Removal:** Identify extreme outliers in price or delivery time using the **IQR rule** ($Q_1 - 1.5 \times \text{IQR}$ to $Q_3 + 1.5 \times \text{IQR}$) or 99th percentile. Compare summary statistics (`.describe()`) before vs. after handling outliers, and save the cleaned dataset to `orders_cleaned.parquet` or `orders_cleaned.csv`.

---

## Deliverables

- `ds_session_03_cleaning_and_migration.ipynb` (executed cleanly)
- A **Cleaning Impact Summary Table** (in markdown at the end of the notebook) comparing Raw vs. Cleaned: row count, null count, memory usage (MB), and mean/median order value.

---

## Stretch Goals (Optional)

- **Reusable Cleaning Function:** Wrap Stages 1–4 into a single clean Python function `clean_orders_pipeline(raw_df)` that returns `(cleaned_df, audit_report_dict)`.
- **Duplicate Forensic Check:** Check for partial duplicates (same customer + same timestamp + same product) using `.duplicated(subset=[...], keep=False)` and explain how you resolved them.
- **Method Chaining:** Rewrite one multi-step Pandas transformation using clean method chaining (`.query().assign().groupby().agg().reset_index()`).
