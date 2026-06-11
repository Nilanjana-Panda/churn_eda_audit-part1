# Data Quality Report

## Overview

A data quality assessment was performed on the provided D2C customer datasets before conducting exploratory analysis.

The objective was to identify potential issues that could affect business insights and future predictive modeling.



## Checks Performed

### 1. Missing Values

Missing values were identified across several datasets.

Most missing values appeared in optional customer attributes and feedback-related fields. These values were documented for future handling during modeling.



### 2. Duplicate Records

The order dataset was inspected for duplicate-like records.

Records containing the `_DUP` suffix in the `order_id` field were identified as intentional audit records provided within the project dataset.



### 3. Outlier Detection

Transaction-related variables such as `gross_amount` were reviewed for unusually large values.

Several high-value transactions were observed and may represent premium purchases, bulk orders, or potential anomalies.


### 4. Invalid Value Inspection

Datasets were checked for suspicious values including:

* negative quantities,
* unusual delivery durations,
* and inconsistent ratings.

Any identified issues were documented for future investigation.



### 5. Leakage Prevention

To avoid target leakage, transaction records occurring after the project snapshot date were excluded from downstream customer-level analysis.

A leakage-safe dataset named `orders_pre_snapshot.csv` was created for analytical use.



## Conclusion

The datasets were generally suitable for exploratory analysis after applying quality checks and leakage controls.

The identified issues were documented and considered during customer-level dataset preparation.
