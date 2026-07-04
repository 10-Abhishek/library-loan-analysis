# Library Book Loan Analysis

Python EDA project analysing borrowing patterns across a library dataset of 40 loans, 15 books, and 15 members over 6 months. Covers genre demand, overdue behaviour, member type breakdown, and monthly loan trends.

---

## Tools

Python (pandas, matplotlib)

---

## Project Structure

| File | Description |
|---|---|
| `clean_data.py` | Loads raw data, removes duplicates, parses dates, standardises text |
| `analyze_data.py` | Derives metrics, flags overdue loans, computes all aggregations |
| `visualize_data.py` | Generates and saves 4 charts as PNGs |
| `main.py` | Runs the full pipeline end to end |
| `data/library_loans.csv` | Raw loan records |
| `outputs/` | Cleaned data, report CSVs, chart PNGs |
| `dashboard_preview.png` | Dashboard screenshot |

---

## What the Pipeline Does

**Cleaning** — Removes duplicates and nulls, parses loan and return dates, standardises genre and member type casing, filters invalid loan durations.

**Derived Metrics** — Flags overdue loans (loan days exceeded max allowed), calculates overdue days per record, extracts loan month and year.

**Analysis** — KPI summary, loans by genre, loans by member type, average loan duration by genre, monthly loan trend, top books by borrow count, overdue rate by genre.

**Visualization** — 4 charts: loans by genre, monthly trend, overdue rate by genre, member type breakdown.

---

## Key Findings

- Self-Help is the most borrowed genre — Atomic Habits alone has 5 loans, the highest for any single title
- Overall overdue rate is 40% — Fantasy and Sci-Fi titles show the highest overdue rates, likely due to longer reading time
- Loan activity peaks in February and March, aligning with the Student segment being the largest borrower group
- Average loan duration is 15.5 days — close to the 14-day limit, suggesting reminders or shorter loan windows could reduce overdues

---

## How to Run

```
python main.py
```

Runs cleaning, analysis, and visualization — all outputs saved to `outputs/` folder.

## Requirements

```
pandas
matplotlib
```
