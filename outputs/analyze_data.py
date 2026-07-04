import pandas as pd


def load_cleaned():
    df = pd.read_csv("outputs/cleaned_loans.csv")
    df["loan_date"] = pd.to_datetime(df["loan_date"])
    df["return_date"] = pd.to_datetime(df["return_date"])
    return df


def add_metrics(df):
    df["loan_month"] = df["loan_date"].dt.strftime("%b %Y")
    df["loan_year"] = df["loan_date"].dt.year
    df["is_overdue"] = df["loan_days"] > df["max_days"]
    df["overdue_days"] = (df["loan_days"] - df["max_days"]).clip(lower=0)
    return df


def compute_kpis(df):
    return {
        "total_loans": len(df),
        "unique_books": df["book_id"].nunique(),
        "unique_members": df["member_id"].nunique(),
        "avg_loan_days": round(df["loan_days"].mean(), 1),
        "overdue_count": int(df["is_overdue"].sum()),
        "overdue_rate_pct": round(df["is_overdue"].mean() * 100, 1),
    }


def loans_by_genre(df):
    return df.groupby("genre")["loan_id"].count().sort_values(ascending=False)


def loans_by_member_type(df):
    return df.groupby("member_type")["loan_id"].count().sort_values(ascending=False)


def avg_loan_days_by_genre(df):
    return df.groupby("genre")["loan_days"].mean().round(1).sort_values(ascending=False)


def monthly_loans(df):
    return df.groupby("loan_month")["loan_id"].count()


def top_books(df):
    return (
        df.groupby(["book_id", "book_title", "genre"])["loan_id"]
        .count()
        .reset_index()
        .rename(columns={"loan_id": "total_loans"})
        .sort_values("total_loans", ascending=False)
        .head(10)
    )


def overdue_by_genre(df):
    return (
        df.groupby("genre")["is_overdue"]
        .mean()
        .mul(100)
        .round(1)
        .sort_values(ascending=False)
    )


def save_reports(kpis, genre, member, avg_days, monthly, top, overdue):
    with open("outputs/kpi_summary.csv", "w") as f:
        f.write("KPI,Value\n")
        for k, v in kpis.items():
            f.write(f"{k},{v}\n")
    genre.to_csv("outputs/loans_by_genre.csv")
    member.to_csv("outputs/loans_by_member_type.csv")
    avg_days.to_csv("outputs/avg_loan_days_by_genre.csv")
    monthly.to_csv("outputs/monthly_loans.csv")
    top.to_csv("outputs/top_books.csv", index=False)
    overdue.to_csv("outputs/overdue_by_genre.csv")
