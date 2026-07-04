import pandas as pd


def load_data():
    df = pd.read_csv("data/library_loans.csv")
    return df


def clean_data(df):
    df = df.drop_duplicates()
    df = df.dropna()
    df["loan_date"] = pd.to_datetime(df["loan_date"])
    df["return_date"] = pd.to_datetime(df["return_date"])
    df["genre"] = df["genre"].str.title()
    df["member_type"] = df["member_type"].str.title()
    df["status"] = df["status"].str.title()
    df = df[df["loan_days"] > 0]
    return df


def save_cleaned(df):
    df.to_csv("outputs/cleaned_loans.csv", index=False)
