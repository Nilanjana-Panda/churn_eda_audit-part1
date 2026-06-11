
# Import Libraries
import matplotlib.pyplot as plt
import seaborn as sns

# Count Plot
def create_countplot(
    data,
    column,
    title,
    xlabel,
    ylabel
):

    plt.figure(figsize=(6, 5))

    sns.countplot(
        x=column,
        data=data
    )

    plt.title(title)

    plt.xlabel(xlabel)
    plt.ylabel(ylabel)

    plt.show()


# Histogram
def create_histogram(
    data,
    column,
    bins,
    title,
    xlabel,
    ylabel
):

    plt.figure(figsize=(10, 5))

    sns.histplot(
        data[column],
        bins=bins
    )

    plt.title(title)

    plt.xlabel(xlabel)
    plt.ylabel(ylabel)

    plt.show()

# Box Plot
def create_boxplot(
    data,
    column,
    title,
    xlabel
):

    plt.figure(figsize=(10, 4))

    sns.boxplot(
        x=data[column]
    )

    plt.title(title)

    plt.xlabel(xlabel)

    plt.show()    