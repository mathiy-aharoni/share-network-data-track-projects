# Week 3 Project: FinTrack — Nested Profiles, Analytics Engine & Automated Testing

**Module:** Python Fundamentals (Week 3 — Beginner)  
**Estimated Effort:** 3–4 hours  
**Topics Practiced:** Dictionaries & Nesting (dict deep dive, JSON-style schemas), Functions with Outputs (return values, multiple returns, docstrings), Debugging & Testing (using the IDE debugger, reproducing bugs, basic unit tests, `datetime` / `logging`)

---

## Scenario

FinTrack is preparing to support multiple customers at once, and the analytics team needs structured, JSON-ready customer records instead of positional lists like `["GreenMart", "groceries", 42.5, "approved"]`. Worse yet, QA reported several subtle bugs in early prototypes (negative transfers, division-by-zero when a customer has no transactions, and accidental data mutation). This week, you will redesign the data model using nested dictionaries, write documented analytics functions, and protect your logic with automated tests.

---

## Jira Ticket

| Field | Value |
|---|---|
| **Ticket ID** | `PF-103` |
| **Epic** | FinTrack Core CLI |
| **Priority** | High |
| **Assignee** | Student (Share Network Data Track) |
| **Depends On** | `PF-102` |
| **Summary** | Migrate ledger to nested dictionaries, build multi-return analytics functions, and add unit tests |

### Description
Refactor FinTrack into a multi-user dictionary schema (`fintrack_w3.py`) that mirrors real JSON API payloads, implement pure analytics functions with clear docstrings and return values, debug edge cases using your IDE debugger, and verify your functions with an automated test file (`test_fintrack_w3.py`).

---

## Functional Requirements

1. **Nested Dictionary Data Model (JSON-Ready)**
   - Store all customers in a top-level dictionary keyed by `account_id` (e.g., `"ACC-1001"`):
     ```python
     accounts = {
         "ACC-1001": {
             "owner": "Alex Rivera",
             "tier": "premium",
             "balance": 1250.00,
             "monthly_budget": 800.00,
             "transactions": [
                 {
                     "id": "TX-001",
                     "timestamp": "2026-03-01 14:22",
                     "merchant": "GreenMart",
                     "category": "groceries",
                     "amount": 45.50,
                     "status": "approved",
                 }
             ],
         }
     }
     ```
   - Use `.get()` safely when looking up accounts or optional fields so missing keys do not crash the program.
   - Use Python's `json.dumps(accounts, indent=2)` to preview a formatted JSON snapshot of any customer profile.

2. **Analytics Functions with Multiple Returns & Docstrings**
   - Every core function must include a clear **docstring** describing its purpose, parameters, and return value(s).
   - Implement pure functions that **return** results instead of only printing them:
     - `record_transaction(accounts, account_id, merchant, category, amount)` → returns `(success: bool, message: str)`
     - `get_spending_metrics(account)` → returns `(total_spent, avg_transaction, top_category)` (handle empty transaction lists safely without crashing on division by zero!)
     - `evaluate_budget_health(account)` → returns `(percent_used, status_label)` where status is `"Healthy"` (< 75%), `"Warning"` (75–100%), or `"Over Budget"` (> 100%)
     - `group_spend_by_category(account)` → returns a dictionary mapping `{category: total_amount}`

3. **Debugging & Bug-Hunting Checklist**
   - Use your IDE's **Debugger** (breakpoints + step-over + variable inspection) to trace and ensure your code properly handles these 5 edge cases:
     1. Account with **0 transactions** (avoid `ZeroDivisionError` in averages).
     2. Customer with `monthly_budget == 0` (avoid `ZeroDivisionError`).
     3. Negative or zero transaction amount (must be rejected, not increase balance!).
     4. Non-existent `account_id` passed to `record_transaction`.
     5. Filtering or reporting functions must **not** accidentally mutate the original `accounts` dictionary.

4. **Basic Unit Tests (`test_fintrack_w3.py`)**
   - Write a separate test script (using `unittest` or a structured suite of `assert` test functions) with **at least 6 unit tests** covering:
     - Approved transaction updates balance and appends to `transactions`.
     - Declined overdraft leaves balance unchanged.
     - Negative transaction amount is rejected.
     - `get_spending_metrics()` returns `(0.0, 0.0, None)` for a new account with no transactions.
     - `group_spend_by_category()` accurately sums multiple purchases in the same category.
     - `evaluate_budget_health()` returns the right label for Healthy, Warning, and Over Budget states.

---

## Deliverables

- `fintrack_w3.py` — Multi-user dictionary engine and analytics functions
- `test_fintrack_w3.py` — Passing unit test suite (`python -m unittest test_fintrack_w3.py` or `python test_fintrack_w3.py`)
- A brief 3–5 line note in comments describing one bug you caught or verified using the IDE debugger.

---

## Stretch Goals (Optional)

- **Peer-to-Peer Transfers:** Add `transfer_funds(accounts, from_id, to_id, amount)` returning `(success, message)` with atomic rollback (never deduct from the sender if the receiver ID is invalid).
- **Logging:** Replace debug `print()` calls with Python's built-in `logging` module (`INFO` for approved transactions, `WARNING` for declined/flagged transactions).
- **Datetime Stamps:** Use `datetime.now().strftime("%Y-%m-%d %H:%M")` to automatically timestamp every new transaction.
