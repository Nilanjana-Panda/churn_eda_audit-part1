# Import Libraries
import pandas as pd

# Missing Value Summary
def missing_value_summary(df):

    summary = pd.DataFrame({
        "Missing Count": df.isnull().sum(),

        "Missing Percentage": (
            df.isnull().sum() / len(df)
        ) * 100
    })

    return summary.sort_values(
        by="Missing Percentage",
        ascending=False
    )


# Duplicate Count
def duplicate_count(df):

    return df.duplicated().sum()

# Dataset Shape
def dataset_shape(df):

    return df.shape