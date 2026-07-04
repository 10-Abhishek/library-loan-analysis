from clean_data import load_data, clean_data, save_cleaned
from analyze_data import (
    load_cleaned, add_metrics, compute_kpis,
    loans_by_genre, loans_by_member_type,
    avg_loan_days_by_genre, monthly_loans,
    top_books, overdue_by_genre, save_reports
)
from visualize_data import (
    plot_genre, plot_member,
    plot_monthly, plot_overdue
)


def main():

    # 1. CLEAN
    df = load_data()
    df = clean_data(df)
    save_cleaned(df)

    # 2. ANALYZE
    df = load_cleaned()
    df = add_metrics(df)

    kpis    = compute_kpis(df)
    genre   = loans_by_genre(df)
    member  = loans_by_member_type(df)
    avg_days= avg_loan_days_by_genre(df)
    monthly = monthly_loans(df)
    top     = top_books(df)
    overdue = overdue_by_genre(df)

    save_reports(kpis, genre, member, avg_days, monthly, top, overdue)

    print("KPI Summary:")
    for k, v in kpis.items():
        print(f"  {k}: {v}")

    # 3. VISUALIZE
    plot_genre(genre)
    plot_member(member)
    plot_monthly(monthly)
    plot_overdue(overdue)


if __name__ == "__main__":
    main()
