import matplotlib.pyplot as plt


def plot_genre(genre):
    plt.figure()
    genre.plot(kind="bar", color="steelblue")
    plt.title("Loans by Genre")
    plt.xlabel("Genre")
    plt.ylabel("Total Loans")
    plt.tight_layout()
    plt.savefig("outputs/loans_by_genre.png")
    plt.show()


def plot_member(member):
    plt.figure()
    member.plot(kind="pie", autopct="%1.1f%%")
    plt.title("Loans by Member Type")
    plt.ylabel("")
    plt.tight_layout()
    plt.savefig("outputs/loans_by_member.png")
    plt.show()


def plot_monthly(monthly):
    plt.figure()
    monthly.plot(kind="line", marker="o", color="darkorange")
    plt.title("Monthly Loan Trend")
    plt.xlabel("Month")
    plt.ylabel("Loans")
    plt.tight_layout()
    plt.savefig("outputs/monthly_loans.png")
    plt.show()


def plot_overdue(overdue):
    plt.figure()
    overdue.plot(kind="bar", color="tomato")
    plt.title("Overdue Rate by Genre (%)")
    plt.xlabel("Genre")
    plt.ylabel("Overdue Rate (%)")
    plt.tight_layout()
    plt.savefig("outputs/overdue_by_genre.png")
    plt.show()
