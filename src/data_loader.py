# Import Libraries


import pandas as pd
from pathlib import Path



# Define Paths


BASE_DIR = Path(__file__).resolve().parent.parent

RAW_DATA_DIR = BASE_DIR / "data" / "raw"



# Load Datasets


def load_customers():
    return pd.read_csv(
        RAW_DATA_DIR / "customers.csv"
    )


def load_orders():
    return pd.read_csv(
        RAW_DATA_DIR / "orders.csv"
    )


def load_support_tickets():
    return pd.read_csv(
        RAW_DATA_DIR / "support_tickets.csv"
    )


def load_web_events():
    return pd.read_csv(
        RAW_DATA_DIR / "web_events_snapshot.csv"
    )


def load_churn_labels():
    return pd.read_csv(
        RAW_DATA_DIR / "churn_labels.csv"
    )


def load_intervention_history():
    return pd.read_csv(
        RAW_DATA_DIR / "intervention_history.csv"
    )


def load_rfm_snapshot():
    return pd.read_csv(
        RAW_DATA_DIR / "rfm_modeling_snapshot.csv"
    )