# 🧾 TELECOM CUSTOMER CHURN ANALYTICS & PREDICTION

---

## 📌 Table of Contents
- <a href="#overview">Overview</a>
- <a href="#business-problem">Business Problem</a>
- <a href="#dataset">Dataset</a>
- <a href="#data-cleaning-validation">Data cleaning & Validation</a>
- <a href="#tools--technologies">Tools & Technologies</a>
- <a href="#Key-Business-Questions-Answered">Key Business Questions Answered</a>
- <a href="#Key-Insights">Key Insights</a>
- <a href="#modelling-summary">Modelling Summary</a>
- <a href="#final-recommendations">Final Recommendations</a>
- <a href="#dashboard_preview">Dashboard Preview</a>
- <a href="#project-structure">Project Structure</a>
- <a href="#how-to-run-this-project">How to Run This Project</a>
- <a href="#author--contact">Author & Contact</a>

---
<h2><a class="anchor" id="overview"></a>Overview</h2>

An end-to-end customer churn analytics project combining SQL analysis, EDA, machine learning, explainability (SHAP), and Streamlit deployment to identify churn-prone customers and enable data-driven retention strategies.

---
<h2><a class="anchor" id="business-problem"></a>Business Problem</h2>

- Telecom companies lose significant revenue due to customer churn.
- The objective is to:
    - Identify customers likely to churn
    - Understand why they churn
    - Quantify revenue at risk
    - Enable proactive retention actions

---
<h2><a class="anchor" id="dataset"></a>Dataset</h2>

- Source: SQLite database (telecom_churn.db)
- Records: 100,000 customers
- Target: churn_flag (1 = Churn, 0 = Not Churn)
- Data includes:
    - Customer demographics
    - Service usage
    - Billing & payments
    - Support interactions
    - Contract details

- Raw data organized into: (database\telecom_churn.db)
    - Customer Master
    - Service Usage
    - Billing
    - Churn Status

- Cleaned data merged into a single analytics-ready fact table (final_customer_churn_data) into (database\cleaned_telecom_churn.db)

---
<h2><a class="anchor" id="data-cleaning-validation"></a>Data cleaning & Validation</h2>

- Removed duplicate customer records
- Handled missing values (mode / logical defaults)
- Corrected business rule violations (tenure vs billing, negative charges)
- Treated outliers using IQR capping
- Enforced churn logic using assertion-based validation

---
<h2><a class="anchor" id="tools--technologies"></a>Tools & Technologies</h2>

- Python: Pandas, NumPy, Scikit-learn
- SQL: SQLite
- Visualization: Matplotlib, Seaborn
- ML Models: Logistic Regression, Random Forest, Gradient Boosting
- Explainability: SHAP
- Deployment: Streamlit

---
<h2><a class="anchor" id="Key-Business-Questions-Answered"></a>Key Business Questions Answered</h2>

- What is the overall churn rate?
- Which customers are most likely to churn?
- How much revenue is at risk due to churn?
- Which factors drive churn the most?
- How can customers be prioritized for retention?

---
<h2><a class="anchor" id="Key-Insights"></a>Key Insights</h2>

- Overall churn rate: 23.17%
- Month-to-month contracts have highest churn (~25%)
- Early tenure (<12 months) customers churn the most
- Bill increases >6% lead to very high churn (~36%)
- Higher downtime and support calls increase churn risk
- ₹1.5M monthly revenue at risk from churn
- High-value churners: 5,849 customers

---
<h2><a class="anchor" id="modelling-summary"></a>Modelling Summary</h2>

- Evaluated multiple models; Gradient Boosting selected
- Accuracy was misleading due to class imbalance
- Optimized churn recall using threshold tuning
- Final churn recall improved from ~1% → ~62%
- Customers segmented into High / Medium / Low churn risk

---
<h2><a class="anchor" id="final-recommendations"></a>Final Recommendations</h2>

- Focus retention campaigns on High & Medium risk customers
- Reduce pricing shocks (bill increase transparency)
- Improve service reliability & downtime response
- Push long-term contracts for early-tenure customers

---
<h2><a class="anchor" id="dashboard_preview"></a>Dashboard Preview</h2>

### Interactive Streamlit app provides:
- Churn probability
- Risk segmentation
- Visual churn indicators
- Business-ready insights

### Churn Prediction App
![App Home](images/app_home.png)

### Prediction & Risk Segmentation
![Prediction Result](images/prediction_result.png)

### Interactive Visual Insights
![Charts](images/charts_view.png)

---
<h2><a class="anchor" id="project-structure"></a>Project Structure</h2>

```
telecom-customer-churn/
│
├── app.py
├── requirements.txt
├── images/
│   ├── app_home.png
│   ├── prediction_result.png
│   └── charts_view.png
├── database/
│   ├── telecom_churn.db
│   └── cleaned_telecom_churn.db
├── notebooks/
│   ├── 01_Inspection_Cleaning_Validation.ipynb
│   ├── 02_SQL_Analysis.ipynb
│   ├── 03_EDA.ipynb
│   └── 04_Modelling_Evaluation_SHAP.ipynb
└── model/
    └── churn_pipeline.pkl

```
---
<h2><a class="anchor" id="how-to-run-this-project"></a>How to Run This Project</h2>

### Option 1: Run Locally
```bash
pip install -r requirements.txt
python -m streamlit run app.py

```
---
<h2><a class="anchor" id="author--contact"></a>Author & Contact</h2>

**Rahul Patel**  
Data Analyst  
- 📧 Email: rahul.patel0890@gmail.com
- 🔗 [LinkedIn](https://www.linkedin.com/in/rahul-patel-analyst/)
