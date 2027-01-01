# Session 5 Capstone Project: The Titanic Post-Mortem & Olympic Safety Strategy

**Module:** Data Science Fundamentals (Session 5 — Supervised Machine Learning Capstone)  
**Estimated Effort:** 5–6 hours  
**Dataset:** [Kaggle Titanic Dataset (`train.csv`)](https://www.kaggle.com/c/titanic/data) *(builds directly on the course's Titanic Safety Consultancy brief)*  
**Topics Practiced:** Linear Regression (Seaborn, bubble charts, Scikit-learn basics, filtering), Classification (Logistic Regression, `train_test_split`, evaluation metrics: Accuracy, Precision, Recall, Confusion Matrix), Tree-Based Models (Decision Trees, Random Forest, feature importance), Final Project Storytelling

---

## Scenario

**April 1912.** Following the sinking of the RMS Titanic, the **White Star Line Board of Directors** has hired your team as **Data Science Safety Consultants**. Their sister ship, the **RMS Olympic**, is still in active service and requires an immediate, evidence-backed safety overhaul. Your mandate is to investigate the passenger manifest with visual exploration and Scikit-learn models—first modeling ticket economics via Linear Regression, then building and comparing three Survival Classifiers—so you can quantify risk and present concrete safety recommendations to the Board.

---

## Jira Ticket

| Field | Value |
|---|---|
| **Ticket ID** | `DS-205` |
| **Epic** | Data Science Fundamentals Capstone |
| **Priority** | Critical |
| **Assignee** | Student (Share Network Data Track) |
| **Summary** | Deliver end-to-end Titanic EDA, Linear Regression baseline, 3-model Classification comparison, and Board safety recommendations |

### Description
Produce an executable capstone notebook (`ds_session_05_titanic_capstone.ipynb`) plus a concise 5–8 slide executive summary (or markdown Board Memo) backing every safety recommendation with model metrics and feature-importance evidence.

---

## Functional Requirements

1. **Part 1 — Visual Exploration with Seaborn & Bubble Charts**
   - Load `train.csv` and apply your Session 3 cleaning skills (document how you handle missing `Age`, `Embarked`, and `Cabin`, plus any categorical encoding for `Sex` and `Embarked`).
   - Filter out obvious invalid/extreme edge cases cleanly (e.g., analyze passengers with `Fare > 0` separately when studying ticket pricing).
   - Create at least **3 Seaborn visualizations**, including:
     - A **Bubble Chart** (`sns.scatterplot` with `x="Age"`, `y="Fare"`, `hue="Survived"`, `size="FamilySize"` or `Pclass`) revealing how age, wealth, family size, and survival interact.
     - A **Survival Rate Breakdown** (`sns.barplot` or `sns.catplot`) by `Pclass` and `Sex`.
     - A **Correlation Heatmap** (`sns.heatmap`) of numeric and encoded features.

2. **Part 2 — Linear Regression Warm-Up (Predicting Ticket Fare)**
   - Before classification, practice Scikit-learn's regression workflow (`LinearRegression`) on a continuous target: predict passenger `Fare` from features like `Pclass`, `Age`, `SibSp`, `Parch`, and `Embarked`.
   - Split data with `train_test_split(test_size=0.2, random_state=42)`.
   - Evaluate with **$R^2$** and **MAE** (Mean Absolute Error) and inspect the model coefficients: how much does moving from 3rd class to 1st class change expected fare?

3. **Part 3 — Survival Classification & Model Bake-Off (`train_test_split`)**
   - Define your target `y = df["Survived"]` and clean feature matrix `X` (avoid leakage!).
   - Perform a stratified `train_test_split(X, y, test_size=0.2, random_state=42, stratify=y)`.
   - Train and evaluate **3 Scikit-learn classifiers** on the exact same train/test split:
     1. **Logistic Regression** (`LogisticRegression`)
     2. **Decision Tree** (`DecisionTreeClassifier` — experiment with `max_depth` to avoid overfitting!)
     3. **Random Forest** (`RandomForestClassifier`)
   - Build a clean **Model Comparison Table** reporting **Accuracy**, **Precision**, **Recall**, and **F1-Score** (plus Confusion Matrices) for all 3 models.
   - Answer in markdown: *In a life-or-death rescue/safety triage context, why is **Accuracy alone misleading**, and what is the practical trade-off between **Precision** and **Recall**?*

4. **Part 4 — Feature Importance & Board Recommendations**
   - Extract and plot **Feature Importances** from your Random Forest (and/or inspect the top splits of your shallow Decision Tree).
   - Quantify risk for the Board: using your best model's `.predict_proba()`, compare the predicted survival probability of 2–3 concrete passenger personas (e.g., a 30-year-old 3rd-class male vs. a 30-year-old 1st-class female, or solo traveler vs. small family).
   - Write **3 concrete, data-backed policy/structural recommendations** for the RMS Olympic (e.g., lower-deck evacuation routing, lifeboat allocation per cabin class, family boarding protocols), explicitly citing the chart or model evidence behind each recommendation.

---

## Deliverables

- `ds_session_05_titanic_capstone.ipynb` (fully executed, clean narrative flow from data cleaning → EDA → regression → classification → recommendations)
- Executive Summary (`board_recommendations.md` or a 5–8 slide presentation deck for the White Star Line Board)

---

## Stretch Goals (Optional)

- **Feature Engineering Boost:** Engineer `Title` extracted from passenger `Name` (`Mr`, `Mrs`, `Miss`, `Master`, `Rare`), `FamilySize = SibSp + Parch + 1`, and `IsAlone` — measure how much your Random Forest Recall & Accuracy improve!
- **Cross-Validation & Hyperparameter Tuning:** Use `cross_val_score` (5-fold CV) and test 3 values of `max_depth` / `n_estimators` to show train vs. validation performance and discuss overfitting (bias-variance tradeoff).
- **Scikit-Learn `Pipeline`:** Combine imputation, scaling/encoding (`ColumnTransformer`), and your classifier inside a single `sklearn.pipeline.Pipeline` to guarantee zero data leakage.
