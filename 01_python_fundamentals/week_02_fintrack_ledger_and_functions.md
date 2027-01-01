# Week 2 Project: FinTrack — Interactive Ledger, Batch Simulation & Core Functions

**Module:** Python Fundamentals (Week 2 — Beginner)  
**Estimated Effort:** 3–4 hours  
**Topics Practiced:** Randomness & Lists (`random` module, list methods, nested lists, sets, tuples), Loops & Iteration (`for`/`while` loops, `range()`), Functions & Scope (defining/calling functions, parameters, indentation, local vs. global scope)

---

## Scenario

The Week 1 prototype worked for a single transaction, but real customers make dozens of purchases every week. FinTrack's product manager wants an interactive **Transaction Ledger** where users can log multiple transactions, auto-generate sample activity for testing, inspect unique merchants, and view spending summaries—all organized into clean, reusable functions.

---

## Jira Ticket

| Field | Value |
|---|---|
| **Ticket ID** | `PF-102` |
| **Epic** | FinTrack Core CLI |
| **Priority** | High |
| **Assignee** | Student (Share Network Data Track) |
| **Depends On** | `PF-101` |
| **Summary** | Upgrade FinTrack to support multi-transaction ledgers, batch simulation, and modular functions |

### Description
Expand your Week 1 validator into a menu-driven CLI application (`fintrack_w2.py`) that stores a session's transactions in Python collections, runs continuously via a `while` loop until the user quits, generates simulated transactions with `random`, and separates core actions into dedicated functions.

---

## Functional Requirements

1. **Collections Architecture**
   - **Allowed Categories (`tuple`):** Store fixed, immutable categories in a tuple, e.g.:
     `CATEGORIES = ("groceries", "transport", "utilities", "entertainment", "sustainability")`
   - **Transaction Ledger (`list` of nested lists or tuples):** Each recorded transaction must store `[merchant, category, amount, status]`.
   - **Unique Merchants Tracker (`set`):** Maintain or compute a `set` of all distinct merchant names the user has transacted with.

2. **Modular Functions & Proper Scope**
   - Break your code into clearly named functions—avoid putting all logic in one giant loop. Include at least:
     - `add_transaction(ledger, balance, merchant, category, amount)`
     - `generate_sample_transactions(count)` (using `random.choice()` and `random.uniform()`)
     - `calculate_summary(ledger)` (computes total spent, approved count, declined count, and highest purchase)
     - `filter_by_category(ledger, target_category)`
     - `display_ledger(ledger)`
   - Follow clean **scope rules**: pass `ledger` and `balance` as function arguments (or return updated values) rather than mutating everything with scattered global variables. Define module-level constants (like `CATEGORIES` and `FEE_RATE`) in `UPPER_CASE`.

3. **Interactive CLI Menu (`while` Loop)**
   - Run a continuous menu loop offering these options until the user selects `Exit`:
     1. **Log a new transaction** (validate that the category is in `CATEGORIES`; if not, re-prompt or reject cleanly)
     2. **Simulate N random transactions** (ask for `N`, use `for _ in range(N)` + `random` to generate realistic test entries and process them through your validation logic)
     3. **View full ledger** (iterate with `for` and print numbered rows)
     4. **Filter transactions by category**
     5. **View spending summary & unique merchants** (show total spent, average approved purchase, count of unique merchants from your `set`, and largest transaction)
     6. **Exit**

4. **List Operations & Iteration**
   - Use standard list methods (`.append()`, `.sort()` or `sorted()`, `len()`, indexing/slicing) to display the **Top 3 Largest Transactions** in the summary view.
   - Use `for` loops to scan transactions and flag any duplicate back-to-back charges (same merchant and same amount in consecutive ledger entries).

---

## Deliverables

- Runnable Python script: `fintrack_w2.py`
- A short sample terminal session (pasted in comments or `README_w2.md`) showing: simulating 5 random transactions, adding 1 manual transaction, filtering by category, and printing the summary.

---

## Stretch Goals (Optional)

- **Undo Last Transaction:** Add a menu option that uses `.pop()` to reverse the last approved transaction and refund the balance.
- **Category Breakdown:** Loop over `CATEGORIES` and display the subtotal and percentage of total spend for each category, including categories with `€0.00` spent.
- **Budget Alert Loop:** Add a spending cap; whenever cumulative approved spend exceeds 80% of the cap, print an automated warning after each transaction.
