"""Core finance logic for the AI Personal Finance Manager.

The insights are explainable, rule-based suggestions. They run locally and do not
send financial data to an external AI service.
"""
from pathlib import Path
import pandas as pd

COLUMNS = ["date", "type", "category", "amount", "description"]
CATEGORIES = {
    "Expense": ["Food", "Transport", "Shopping", "Bills", "Education", "Health", "Entertainment", "Other"],
    "Income": ["Salary", "Allowance", "Freelance", "Gift", "Other"],
}

def empty_transactions():
    return pd.DataFrame(columns=COLUMNS)

def load_transactions(path):
    path = Path(path)
    if not path.exists():
        return empty_transactions()
    try:
        df = pd.read_csv(path)
        for column in COLUMNS:
            if column not in df.columns:
                df[column] = ""
        df = df[COLUMNS]
        df["amount"] = pd.to_numeric(df["amount"], errors="coerce").fillna(0.0)
        return df
    except (pd.errors.EmptyDataError, OSError):
        return empty_transactions()

def save_transactions(df, path):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.reindex(columns=COLUMNS).to_csv(path, index=False)

def add_transaction(df, tx_date, tx_type, category, amount, description=""):
    if tx_type not in CATEGORIES:
        raise ValueError("Transaction type must be Income or Expense.")
    if category not in CATEGORIES[tx_type]:
        raise ValueError("Choose a valid category for this transaction type.")
    if float(amount) <= 0:
        raise ValueError("Amount must be greater than zero.")
    row = {"date": str(tx_date), "type": tx_type, "category": category,
           "amount": float(amount), "description": str(description)}
    return pd.concat([df.reindex(columns=COLUMNS), pd.DataFrame([row])], ignore_index=True)

def monthly_summary(df, year, month):
    if df.empty:
        return {"income": 0.0, "expenses": 0.0, "balance": 0.0}
    dates = pd.to_datetime(df["date"], errors="coerce")
    month_df = df[(dates.dt.year == year) & (dates.dt.month == month)]
    income = float(month_df.loc[month_df["type"] == "Income", "amount"].sum())
    expenses = float(month_df.loc[month_df["type"] == "Expense", "amount"].sum())
    return {"income": income, "expenses": expenses, "balance": income - expenses}

def generate_insights(df, year, month):
    """Return short, understandable suggestions based on this month's data."""
    if df.empty:
        return ["Start by adding your income and expenses. Your dashboard will build as you track transactions."]
    dates = pd.to_datetime(df["date"], errors="coerce")
    month_df = df[(dates.dt.year == year) & (dates.dt.month == month)]
    if month_df.empty:
        return ["No transactions found for this month. Add a few to unlock spending insights."]
    summary = monthly_summary(df, year, month)
    insights = []
    if summary["income"] == 0 and summary["expenses"] > 0:
        insights.append("You have recorded expenses but no income this month. Add income entries for a complete picture.")
    elif summary["income"] > 0:
        savings_rate = summary["balance"] / summary["income"] * 100
        if savings_rate < 0:
            insights.append("Your spending is higher than your recorded income. Review non-essential purchases first.")
        elif savings_rate < 20:
            insights.append(f"Your savings rate is {savings_rate:.1f}%. Try setting aside a small amount before discretionary spending.")
        else:
            insights.append(f"Your savings rate is {savings_rate:.1f}%. Good progress—keep tracking consistently.")
    expenses = month_df[month_df["type"] == "Expense"]
    if not expenses.empty:
        totals = expenses.groupby("category")["amount"].sum().sort_values(ascending=False)
        top_category = totals.index[0]
        share = float(totals.iloc[0] / expenses["amount"].sum() * 100)
        insights.append(f"{top_category} is your largest expense category ({share:.1f}% of recorded spending). Check whether it matches your priorities.")
        if len(totals) >= 2:
            second = totals.index[1]
            insights.append(f"Your next-largest category is {second}. Comparing these two categories may reveal an easy saving opportunity.")
    return insights or ["Keep recording transactions to receive useful spending insights."]
