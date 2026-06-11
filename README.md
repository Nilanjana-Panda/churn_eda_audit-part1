# D2C Customer Churn Analysis & Data Audit

## Project Overview

This repository contains **Part 1** of the **D2C Customer Churn Intelligence Project**.

The primary goal of this project is to:

1. inspect and understand the raw datasets
2. perform data-quality auditing
3. conduct exploratory data analysis (EDA)
4. identify potential churn-risk patterns
5. generate business insights before predictive modeling

The analysis focuses on customer behavior using:

1. customer profile data
2. transaction history
3. support-ticket interactions
4. web/app engagement activity
5. churn labels



# Project Structure


churn-eda-audit/
│
├── data/
│   ├── raw/
│   └── processed/
│
├── docs/
│
├── notebooks/
│   └── eda_audit.ipynb
│
├── outputs/
│   ├── charts/
│   └── tables/
│
├── reports/
│
├── src/
│
├── main.py
├── requirements.txt
├── README.md
└── .gitignore




# Datasets Used

The project uses the following datasets:

1. 'customers.csv'
2. 'orders.csv'
3. 'support_tickets.csv'
4. 'web_events_snapshot.csv'
5. 'churn_labels.csv'
6. 'intervention_history.csv'
7. 'rfm_modeling_snapshot.csv'



# Key Tasks Performed

## A. Dataset Inspection

1. dataset structure inspection
2. schema understanding
3. dataset shape analysis
4. column-level review



## B. Data Quality Analysis

1. missing value analysis
2. duplicate record inspection
3. outlier detection
4. invalid value checks
5. leakage prevention



## C. Exploratory Data Analysis (EDA)

1. dataset joins and customer-level analysis
2. churn distribution analysis
3. support-ticket analysis
4. web/app engagement analysis



## D. Churn-Risk Hypothesis Generation

1. customer engagement hypotheses
2. support dissatisfaction hypotheses
3. retention-risk observations



## E. Business Interpretation

1. churn-related behavioral insights
2. business risk observations
3. retention-focused interpretation


# Processed Datasets

The following processed datasets were generated during analysis:

| Dataset                   | Description                                    |
| ------------------------- | ---------------------------------------------- |
| 'orders_pre_snapshot.csv' | Leakage-safe transaction dataset               |
| 'customer_level_eda.csv'  | Consolidated customer-level analytical dataset |



# Output Files
Generated outputs include:

## Charts
1. churn distribution charts
2. gross amount distribution charts
3. sentiment score distribution charts
4. engagement analysis charts

## Tables
1. dataset summary tables
2. missing value reports
3. duplicate record reports



# Technologies Used

1. Python
2. Pandas
3. NumPy
4. Matplotlib
5. Seaborn
6. Jupyter Notebook



# How to Run the Project

## 1. Create Virtual Environment
python -m venv venv

## 2. Activate 
### Windows
venv\Scripts\activate
### Mac/Linux
source venv/bin/activate

## 3. Install Dependencies
pip install -r requirements.txt


## 4. Run the Notebook
Open the notebook:
notebooks/eda_audit.ipynb


## 5. Run the Main Pipeline
python main.py



# Key Learning Outcomes
This project helped develop understanding of:

1. customer-level analytical workflows
2. data-quality auditing
3. leakage prevention
4. customer behavior analysis
5. exploratory churn analysis



# Future Scope
Future project stages may include:

1. customer segmentation
2. feature engineering
3. churn prediction modeling
4. retention recommendation systems
