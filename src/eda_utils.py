# Import Libraries
import pandas as pd

# Dataset Summary
def dataset_summary(df):

    summary = {
        "Rows": df.shape[0],
        "Columns": df.shape[1],
        "Missing Values": df.isnull().sum().sum(),
        "Duplicate Rows": df.duplicated().sum()
    }

    return summary



# Value Counts Percentage
def percentage_distribution(series):

    return (
        series.value_counts(normalize=True)
        * 100
    )