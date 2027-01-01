# Week 5 Project: FinTrack — Persistent Storage, Comprehensions & Fault-Tolerant Pipeline

**Module:** Python Fundamentals (Week 5 — Intermediate)  
**Estimated Effort:** 4–5 hours  
**Topics Practiced:** The File System (`with`, read/write, `pathlib` relative & absolute paths, CSV), Advanced Logic (list & dict comprehensions, `*args`, `**kwargs`), Errors & JSON Data (`try`/`except`/`finally`, raising exceptions, JSON read/write/update)

---

## Scenario

Right now, every time FinTrack closes, all customer accounts and transactions vanish from memory. Before handing the app over to real beta testers, the engineering lead wants persistent JSON storage, automated CSV statement exports, cleaner Pythonic transformations using comprehensions, flexible report filters via `*args`/`**kwargs`, and rock-solid error handling so corrupted files or bad user inputs never crash the system.

---

## Jira Ticket

| Field | Value |
|---|---|
| **Ticket ID** | `PF-105` |
| **Epic** | FinTrack OOP Backend |
| **Priority** | High |
| **Assignee** | Student (Share Network Data Track) |
| **Depends On** | `PF-104` |
| **Summary** | Add Pathlib/JSON persistence, CSV exports, comprehension-based analytics, and comprehensive exception handling |

### Description
Complete the Python Fundamentals capstone by adding file-system persistence (`storage.py`), comprehension-driven reporting (`reports.py`), flexible `*args`/`**kwargs` helpers, and full `try`/`except`/`finally` resilience around all I/O and user operations.

---

## Functional Requirements

1. **Pathlib & Persistent JSON Storage (`storage.py`)**
   - Use `pathlib.Path` (never hardcoded OS-specific string slashes) to manage a `data/` directory relative to the script (`Path(__file__).parent / "data"`), creating it automatically with `.mkdir(parents=True, exist_ok=True)`.
   - Implement `save_accounts(accounts, filepath)` using `with open(...)` and `json.dump(..., indent=2)` to serialize all accounts (including their account type: `CheckingAccount` vs. `SavingsAccount`) and nested `Transaction` objects.
   - Implement `load_accounts(filepath)` using `json.load(...)` to reconstruct the exact Python objects (`CheckingAccount`, `SavingsAccount`, `Transaction`) on startup.
   - Support **updating** an existing JSON store cleanly when new transactions are recorded (read → update → save).

2. **CSV Statement Export**
   - Implement `export_statement_csv(account, output_dir)` using `with open(...)` and Python's `csv` module (or `csv.DictWriter`) to write a clean CSV file named `<account_id>_statement.csv` inside `data/exports/`.
   - Include a header row: `tx_id,timestamp,merchant,category,amount,status`.

3. **Advanced Logic: Comprehensions, `*args`, and `**kwargs` (`reports.py`)**
   - Refactor data aggregation using **list comprehensions** and **dictionary comprehensions**:
     - List comprehension: extract all approved transaction amounts or high-value flagged transactions (`amount >= threshold`).
     - Dict comprehension: build `{account.account_id: account.get_balance() for account in accounts}` and `{category: total_for_category}` summaries.
   - Implement a flexible search helper using **`**kwargs`**:
     - `search_transactions(account, **filters)` supporting any combination of `category=...`, `status=...`, `min_amount=...`, `max_amount=...`, and `merchant=...`.
   - Implement a batch-logging helper using **`*args`**:
     - `record_batch(account, *transactions)` that processes any number of incoming transaction tuples/dicts in one call and reports how many succeeded vs. failed.

4. **Fault-Tolerant Error Handling (`try` / `except` / `finally`)**
   - Define at least **two custom exceptions** (e.g., `InsufficientFundsError(Exception)` and `InvalidTransactionError(Exception)`) and raise them in your account methods when business rules are violated.
   - Handle file & JSON failures gracefully:
     - `FileNotFoundError`: start cleanly with an empty database and notify the user.
     - `json.JSONDecodeError`: log a clear error message, back up the corrupt file (e.g., rename to `.bak`), and avoid crashing.
     - `ValueError` / `TypeError`: catch invalid numeric input in the CLI and re-prompt without exiting.
   - Include a `finally` block in at least one I/O or batch operation (e.g., printing/logging an audit timestamp or closing/confirming a save attempt).

---

## Deliverables

- Complete runnable FinTrack application:
  - `models.py` (with custom exceptions & `to_dict()` / `from_dict()` serialization)
  - `storage.py` (Pathlib JSON load/save + CSV export)
  - `reports.py` (comprehensions + `*args` / `**kwargs` helpers)
  - `main.py` (resilient CLI tying everything together)
- Sample generated files in `data/`: `accounts.json` and at least one exported `<account_id>_statement.csv`.

---

## Stretch Goals (Optional)

- **Atomic File Writes:** Write JSON to a temporary `.tmp` file first and replace the target file with `Path.replace()` so a mid-write crash can never corrupt `accounts.json`.
- **Bulk CSV Import:** Add an `import_transactions_csv(account, csv_path)` function that ingests a bank CSV file, skips malformed rows (logging them to `data/errors.log`), and imports all valid rows.
- **Tkinter Mini-Dashboard:** Using the supplementary Tkinter lectures in the course folder, wrap your FinTrack account balance and "Add Transaction" form in a simple desktop window!
