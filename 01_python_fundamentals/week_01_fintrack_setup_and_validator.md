# Week 1 Project: FinTrack — Account Onboarding & Transaction Validator

**Module:** Python Fundamentals (Week 1 — Beginner)  
**Estimated Effort:** 2–3 hours  
**Topics Practiced:** Variables & Basic I/O (`print`, `input`, string manipulation, `import`), Data Types & Math (`int`, `float`, `bool`, type checking, f-strings, slicing), Control Flow & Logic (`if`/`elif`/`else`, modulo `%`, logical operators `and`/`or`/`not`)

---

## Scenario

You have just joined the engineering team at **FinTrack**, a digital banking and sustainability-focused personal finance startup. Before building a full multi-account platform, the product team needs a working command-line prototype that onboards a single user and validates their first transaction—including fees, cashback rewards, and fraud/overdraft checks.

---

## Jira Ticket

| Field | Value |
|---|---|
| **Ticket ID** | `PF-101` |
| **Epic** | FinTrack Core CLI |
| **Priority** | High |
| **Assignee** | Student (Share Network Data Track) |
| **Summary** | Implement single-user onboarding and core transaction validation logic |

### Description
Build a Python script (`fintrack_w1.py`) that collects user account details and a single purchase via the terminal, cleans and validates the inputs, calculates the final transaction amount (including tax or processing fees), checks whether the transaction should be approved or declined, and prints a formatted summary receipt.

---

## Functional Requirements

1. **User Onboarding & Input Normalization**
   - Prompt the user for:
     - Full name (e.g., `"  alex rivera  "`)
     - Starting account balance (convert to `float`)
     - Account tier (`"standard"` or `"premium"`)
     - Whether the account is active (`"yes"` / `"no"` → store as a `bool`)
   - Clean the user's name using string methods (`.strip()`, `.title()`).
   - Generate a short **Account Code** using string slicing and uppercase formatting: the first 3 letters of the user's name + the last 2 letters of their account tier (e.g., `"ALE-UM"` for Alex / premium).

2. **Transaction Input & Math Calculations**
   - Prompt for a single transaction:
     - Merchant name and category (e.g., `"GreenMart"`, `"groceries"`)
     - Base purchase amount (`float`)
     - Transaction ID number (`int`, e.g., `104`)
   - Calculate:
     - **Service fee:** `0.0%` for `"premium"` accounts, `1.5%` for `"standard"` accounts.
     - **Total cost:** `base_amount + service_fee` (rounded to 2 decimal places using `round()` or f-string formatting).
   - Use the **modulo operator (`%`)** to implement a promotional perk: every 5th transaction ID (`transaction_id % 5 == 0`) earns a **€2.00 loyalty bonus** (or reduces the fee to €0).

3. **Validation & Control Flow**
   - Check the transaction using `if` / `elif` / `else` and logical operators (`and`, `or`, `not`):
     - **Decline** if the account is *not* active (`not is_active`), printing a clear reason.
     - **Decline** if the purchase amount is `<= 0`, printing an invalid amount message.
     - **Decline** if `total_cost > balance`, showing exactly how much money the user is short.
     - **Flag for review** (approve with a warning) if `total_cost >= 500` **and** the account tier is `"standard"`.
     - **Approve** otherwise, deduct `total_cost` from `balance`, and add any loyalty bonus.
   - Check whether the merchant name (case-insensitive) contains eco-friendly keywords (`"green"`, `"eco"`, `"solar"`, or `"bike"`). If so, award **+10 Eco Points** and display a sustainability badge on the receipt.

4. **Formatted Output & Type Verification**
   - Import the built-in `math` module to display a "Round-Up Savings" suggestion (the difference between `math.ceil(total_cost)` and `total_cost` that could be auto-saved).
   - Print a clean, aligned **Transaction Receipt** using **f-strings** showing: Account Code, Customer Name, Status (`APPROVED` / `DECLINED`), Merchant, Base Amount, Fee, Total, Updated Balance, Eco Points, and Round-Up Savings.
   - Include a brief debug section (or comment-toggled lines) using `type()` to confirm that `balance`, `is_active`, and `transaction_id` hold the expected data types.

---

## Deliverables

- A single runnable Python file: `fintrack_w1.py`
- At least 3 example runs tested manually (e.g., an approved eco purchase, a declined overdraft, and an inactive account) documented as comments at the bottom of your script or in a short `NOTES.md`.

---

## Stretch Goals (Optional)

- **Currency Converter:** Import a module or define exchange-rate constants (`EUR`, `USD`, `GBP`) and let the user enter a purchase in a foreign currency, converting it to EUR before validation.
- **PIN Verification:** Ask the user to set a 4-digit PIN (validate its length with `len()` and `.isdigit()`) and require them to re-enter it to authorize purchases over €200.
- **Daily Budget Warning:** Ask for a daily spending limit and print a percentage bar showing how much of their daily budget this single purchase consumed.
