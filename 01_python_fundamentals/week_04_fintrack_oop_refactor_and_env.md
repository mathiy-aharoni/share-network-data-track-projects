# Week 4 Project: FinTrack — OOP Core Refactor & Local Environment Setup

**Module:** Python Fundamentals (Week 4 — Intermediate)  
**Estimated Effort:** 4–5 hours  
**Topics Practiced:** Local Environment (IDE setup, `venv`, `pip`, `requirements.txt`, environment variables), OOP Foundations (classes, objects, attributes, methods, `__init__`), Advanced OOP & State (inheritance, class state, encapsulation, higher-order functions)

---

## Scenario

FinTrack's nested dictionaries have grown hard to maintain: every time the business adds a new account type (like a Savings Account with interest or a Green Checking Account with cashback), developers have to copy-paste `if tier == ...` checks across five different functions. At the same time, new developers are struggling to run the project with consistent settings on their own machines. Your job this week is to set up a reproducible local Python environment and refactor FinTrack's backend into an Object-Oriented class hierarchy.

---

## Jira Ticket

| Field | Value |
|---|---|
| **Ticket ID** | `PF-104` |
| **Epic** | FinTrack OOP Backend |
| **Priority** | High |
| **Assignee** | Student (Share Network Data Track) |
| **Depends On** | `PF-103` |
| **Summary** | Establish local virtual environment with env config and migrate FinTrack to an OOP class hierarchy |

### Description
Create an isolated project environment using `venv`, `pip`, and environment variables, then refactor FinTrack's dictionary-based accounts and transactions into clean Python classes using inheritance, class-level state, and higher-order query functions.

---

## Functional Requirements

1. **Local Development Environment & Configuration**
   - Create a dedicated virtual environment (`python -m venv .venv`) and activate it.
   - Install at least one helpful third-party package via `pip` (e.g., `python-dotenv` for loading `.env` files, and optionally `tabulate` or `rich` for clean CLI tables).
   - Generate a `requirements.txt` (`pip freeze > requirements.txt`).
   - Load runtime configuration from environment variables (using `os.getenv` + `.env` file, plus a `.env.example` template):
     - `FINTRACK_CURRENCY` (default `"EUR"`)
     - `FINTRACK_OVERDRAFT_LIMIT` (default `"100.0"`)
     - `FINTRACK_SAVINGS_RATE` (default `"0.03"`)

2. **OOP Foundations (`Transaction` & `Account` Classes)**
   - **`Transaction` class:**
     - Instance attributes initialized in `__init__`: `tx_id`, `merchant`, `category`, `amount`, `status`, `timestamp`.
     - Class attribute: `total_transactions_created = 0` (incremented automatically whenever a `Transaction` object is created to generate sequential IDs like `TX-001`, `TX-002`).
     - Human-readable `__str__` (or `summary()`) method.
   - **Base `Account` class:**
     - Class attribute: `bank_name = "FinTrack"` and `total_accounts = 0`.
     - Instance attributes: `account_id`, `owner`, protected/encapsulated `_balance`, and `transactions` (list of `Transaction` objects).
     - Methods: `deposit(amount)`, `withdraw(amount, merchant, category)`, `get_balance()`, and `get_statement()`.

3. **Inheritance & Specialized Account Types**
   - Create at least **two child classes** inheriting from `Account` using `super().__init__(...)`:
     - **`CheckingAccount(Account)`:** Supports an `overdraft_limit` (loaded from env config). Overrides `withdraw()` so transactions up to `_balance + overdraft_limit` succeed (applying a small overdraft fee if the balance drops below 0).
     - **`SavingsAccount(Account)`:** Stores an `interest_rate` and `monthly_withdrawal_limit` (e.g., max 3 withdrawals). Overrides `withdraw()` to enforce the withdrawal cap and adds an `apply_interest()` method.
   - *(Optional 3rd subclass)* **`GreenAccount(CheckingAccount)`:** Automatically adds 2% eco-cashback on transactions in the `"sustainability"` category.

4. **Higher-Order Functions for Querying**
   - Implement a `BankLedger` (or manager module) that holds multiple `Account` objects and supports flexible querying using **higher-order functions** (functions passed as arguments, `lambda`, `filter()`, `sorted(..., key=...)`):
     - `filter_transactions(account, predicate_fn)` — e.g., pass a `lambda tx: tx.amount > 50` or `lambda tx: tx.category == "groceries"`.
     - `rank_accounts(accounts, key_fn, reverse=True)` — rank accounts by balance, transaction count, or total spend by passing different key functions.

---

## Deliverables

- Project folder containing:
  - `models.py` (`Transaction`, `Account`, `CheckingAccount`, `SavingsAccount`)
  - `main.py` (demo script exercising all classes, inheritance behaviors, env config, and higher-order queries)
  - `requirements.txt` and `.env.example` (do **not** commit `.venv/` or private `.env` secrets)

---

## Stretch Goals (Optional)

- **Class Methods & Static Methods:** Add a `@staticmethod` to validate IBAN/account ID formats and a `@classmethod` `from_dict(data)` constructor on `Transaction` to prepare for Week 5 JSON loading.
- **Unit Tests for OOP:** Port your Week 3 unit tests to verify `CheckingAccount` overdrafts, `SavingsAccount` interest/withdrawal caps, and class-level `total_transactions_created` counters.
- **Rich Table Output:** Format account statements using `tabulate` or `rich` installed in your `venv`.
