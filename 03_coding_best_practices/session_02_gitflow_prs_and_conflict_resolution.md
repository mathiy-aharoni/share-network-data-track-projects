# Session 2 Project: Team GitFlow Simulation — Branching, Atomic Commits, PRs & Conflict Resolution

**Module:** Coding Best Practices (Session 2 — Final Course Project)  
**Estimated Effort:** 2–3 hours  
**Starting Repository:** Your Poetry-packaged repository from Session 1 (`BP-301`) pushed to GitHub  
**Topics Practiced:** Professional Git, Branching Strategies (`GitFlow`: `main`, `develop`, `feature/*`, `hotfix/*`), Atomic Commits, Writing Professional Pull Requests (PRs), Code Review, Resolving Merge Conflicts

---

## Scenario

In a real engineering or data science team, committing everything directly to `main` with messages like `"fixed stuff"` or `"final_v2"` breaks production and frustrates teammates. In this hands-on simulation (completed solo with two local branches or paired with a classmate), you will operate a full **GitFlow** release cycle on GitHub—shipping two features in parallel, writing atomic commits, opening professional Pull Requests, safely resolving a real merge conflict, and tagging your `v1.0.0` release.

---

## Jira Ticket

| Field | Value |
|---|---|
| **Ticket ID** | `BP-302` |
| **Epic** | Engineering Standards & Reproducibility |
| **Priority** | High |
| **Assignee** | Student (Share Network Data Track) |
| **Depends On** | `BP-301` |
| **Summary** | Execute a complete GitFlow workflow with atomic commits, Pull Requests, intentional merge-conflict resolution, and tagged release |

### Description
Using your `BP-301` repository on GitHub, set up `main` and `develop` branches, implement two small enhancements on dedicated `feature/*` branches, simulate and resolve a merge conflict, open and merge clean Pull Requests, and publish a `v1.0.0` release tag.

---

## Functional Requirements

1. **Repository Hygiene & GitFlow Branch Setup**
   - Ensure your repository has a proper `.gitignore` excluding `.venv/`, `__pycache__/`, `.env`, `.ipynb_checkpoints/`, and large raw datasets.
   - Establish the two long-lived GitFlow branches on GitHub:
     - `main` (production-ready releases only—never commit directly to `main` after initial setup!)
     - `develop` (integration branch branched from `main`)

2. **Feature Branch 1 & Atomic Commits (`feature/<name-1>`)**
   - Branch off `develop` (e.g., `git checkout -b feature/summary-metrics`).
   - Implement a small, meaningful enhancement (for example: a new summary/export function + unit test, or a new validation check + README update).
   - Make **at least 3 small, atomic commits**—each commit must represent **one logical change** with a clear, imperative commit message (Conventional Commits recommended, e.g.:
     - `feat: add category spending percentage calculation`
     - `test: add unit tests for empty ledger percentage edge case`
     - `docs: document summary metrics command in README`)
   - Push the branch and open a **Pull Request** targeting `develop`.

3. **Professional Pull Request (PR) Standards**
   - Write a structured PR description on GitHub containing:
     - **Summary / Why:** What problem this PR solves (linking to ticket `BP-302`)
     - **Changes Made:** Concise bullet list of key modifications
     - **How to Test:** Exact commands run (`poetry run pytest`, `poetry run black --check .`) and observed output
     - **Checklist:** PEP 8 formatted, docstrings/types added, tests passing, no secrets committed
   - Review your own diff line-by-line on GitHub (or swap reviews with a classmate!), add at least 1 review comment, and merge the PR into `develop`.

4. **Intentional Merge Conflict & Clean Resolution (`feature/<name-2>` vs. `hotfix/<name>`)**
   - **Step A:** Create a second branch `feature/config-update` from the *older* `develop` commit (before Feature 1 was merged, or create a `hotfix/readme-fix` branch that edits the exact same lines in a shared function or `README.md`!).
   - **Step B:** Edit the **same lines** of the same file on both branches so Git cannot auto-merge them.
   - **Step C:** Merge/update the second branch with `develop` (`git merge develop`), inspect the conflict markers (`<<<<<<<`, `=======`, `>>>>>>>`), resolve the conflict cleanly so **both** intended changes are preserved, verify tests & formatting still pass, commit the merge resolution, and merge via a second Pull Request into `develop`.
   - Document in a brief `GIT_WORKFLOW_LOG.md` (or in your PR description) which file conflicted and how you resolved it without losing either branch's work.

5. **Release Merge & Version Tag**
   - Open a final Pull Request from `develop` → `main` titled `Release v1.0.0`.
   - Once merged, pull `main` locally, create an annotated Git tag (`git tag -a v1.0.0 -m "First production-ready release"`), and push the tag to GitHub (`git push origin v1.0.0`).
   - Run `git log --oneline --graph --decorate --all` and save the terminal output in `GIT_WORKFLOW_LOG.md` as visual proof of your clean GitFlow history.

---

## Deliverables

- Link to your GitHub repository showing:
  - Clean `.gitignore` (zero `.venv` or `.env` files tracked)
  - `main` and `develop` branches with at least **2 merged Pull Requests** (including clear PR descriptions)
  - Clean atomic commit history
  - Tag `v1.0.0` on `main`
- `GIT_WORKFLOW_LOG.md` containing your `git log --oneline --graph --decorate --all` output and a 3–5 sentence reflection on resolving the merge conflict.

---

## Stretch Goals (Optional)

- **Branch Protection Rules:** Enable GitHub branch protection on `main` requiring a Pull Request before merging.
- **GitHub Actions CI Check:** Add a minimal `.github/workflows/ci.yml` that automatically runs `poetry install`, `poetry run black --check .`, and `poetry run pytest` on every Pull Request!
- **Git Stash Drill:** Practice interrupting unfinished work with `git stash push -m "wip: ..."` to apply an urgent hotfix, then restore your work cleanly with `git stash pop`.
