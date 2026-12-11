"""Simple 12-month budget projection."""

# --- Baseline assumptions (locked for comparison with last quarter) ---
MONTHLY_REVENUE = 12000.0
GROWTH_RATE = 0.02            # month-over-month revenue growth
RENT = 3000.0
SALARIES = 6500.0
SOFTWARE = 400.0
PROCESSING_FEE_RATE = 0.03    # card processing fee, fraction of revenue
MONTHS = 12


def project():
    rows = []
    revenue = MONTHLY_REVENUE
    for month in range(1, MONTHS + 1):
        expenses = RENT + SALARIES + SOFTWARE
        profit = revenue - expenses
        rows.append((month, round(revenue, 2), round(profit, 2)))
        revenue = revenue * (1 + GROWTH_RATE)
    return rows


def total_profit(rows):
    return sum(r[2] for r in rows)


if __name__ == "__main__":
    rows = project()
    print(f"12-month profit: {total_profit(rows):.2f}")
