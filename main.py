# Import Libraries
import pandas as pd




# Import Project Modules
from src.data_loader import (
    load_customers,
    load_orders,
    load_support_tickets,
    load_web_events,
    load_churn_labels,
    load_intervention_history
)

from src.data_quality import (
    missing_value_summary,
    duplicate_count
)

from src.eda_utils import (
    dataset_summary
)




# Main Function
def main():

    print("\nStarting Part 1 Pipeline...\n")

  
    # Load Datasets
    customers = load_customers()

    orders = load_orders()

    support_tickets = load_support_tickets()

    web_events = load_web_events()

    churn_labels = load_churn_labels()

    intervention_history = (
        load_intervention_history()
    )

    print("Datasets loaded successfully.\n")

   
    # Dataset Summary
    datasets = {
        "customers": customers,
        "orders": orders,
        "support_tickets": support_tickets,
        "web_events": web_events,
        "churn_labels": churn_labels,
        "intervention_history": (
            intervention_history
        )
    }

    for name, df in datasets.items():

        print("=" * 50)

        print(f"\nDataset: {name}")

        print("\nShape:")
        print(dataset_summary(df))

        print("\nDuplicate Rows:")
        print(duplicate_count(df))

        print("\nMissing Values:")
        print(
            missing_value_summary(df).head()
        )

        print("\n")

    print("=" * 50)

    print("\nPipeline completed successfully.\n")



# Run Pipeline
if __name__ == "__main__":
    main()