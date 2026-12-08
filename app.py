import streamlit as st
import pandas as pd
from pathlib import Path
from datetime import date
from finance import load_transactions, save_transactions, add_transaction, monthly_summary, generate_insights, CATEGORIES

DATA_FILE = Path("data/transactions.csv")

st.set_page_config(page_title="AI Personal Finance Manager", page_icon="💰", layout="wide")
st.title("💰 AI Personal Finance Manager")
st.caption("A beginner-friendly finance tracker with smart, explainable spending insights.")

df = load_transactions(DATA_FILE)

with st.sidebar:
    st.header("➕ Add a transaction")
    with st.form("transaction_form", clear_on_submit=True):
        tx_date = st.date_input("Date", value=date.today())
        tx_type = st.selectbox("Type", ["Expense", "Income"])
        category = st.selectbox("Category", CATEGORIES[tx_type])
        amount = st.number_input("Amount (₹)", min_value=1.0, step=50.0)
        description = st.text_input("Description", placeholder="e.g. Monthly groceries")
        submitted = st.form_submit_button("Save transaction", use_container_width=True)
        if submitted:
            df = add_transaction(df, tx_date.isoformat(), tx_type, category, amount, description)
            save_transactions(df, DATA_FILE)
            st.success("Transaction saved!")
            st.rerun()

st.subheader("Your overview")
today = date.today()
summary = monthly_summary(df, today.year, today.month)
c1, c2, c3 = st.columns(3)
c1.metric("Income this month", f"₹{summary['income']:,.2f}")
c2.metric("Expenses this month", f"₹{summary['expenses']:,.2f}")
c3.metric("Net savings", f"₹{summary['balance']:,.2f}")

left, right = st.columns([1, 1])
with left:
    st.subheader("Spending by category")
    expenses = df[(df["type"] == "Expense")] if not df.empty else df
    if not expenses.empty:
        expenses = expenses.copy()
        expenses["date"] = pd.to_datetime(expenses["date"], errors="coerce")
        expenses = expenses[(expenses["date"].dt.year == today.year) & (expenses["date"].dt.month == today.month)]
        by_category = expenses.groupby("category")["amount"].sum().sort_values(ascending=False)
        if not by_category.empty:
            st.bar_chart(by_category)
        else:
            st.info("No expenses recorded this month yet.")
    else:
        st.info("Add an expense to see your spending chart.")

with right:
    st.subheader("🧠 Smart money insights")
    for insight in generate_insights(df, today.year, today.month):
        st.write("• " + insight)

st.divider()
st.subheader("Transaction history")
if df.empty:
    st.info("No transactions yet. Add your first transaction from the sidebar.")
else:
    display_df = df.sort_values("date", ascending=False).copy()
    display_df["amount"] = display_df["amount"].map(lambda x: f"₹{x:,.2f}")
    st.dataframe(display_df, use_container_width=True, hide_index=True)
    csv = df.to_csv(index=False).encode("utf-8")
    st.download_button("⬇️ Download transactions as CSV", csv, "transactions.csv", "text/csv")
    if st.button("Delete all transactions", type="secondary"):
        save_transactions(pd.DataFrame(columns=["date", "type", "category", "amount", "description"]), DATA_FILE)
        st.warning("All transactions deleted.")
        st.rerun()
