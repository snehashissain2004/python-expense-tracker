import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt

from database import (
    create_table,
    add_transaction,
    get_transactions,
    delete_transaction
)

# Page configuration
st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💰",
    layout="wide"
)

# Initialize database
create_table()

# Title
st.title("💰 Expense Tracker")
st.caption("Personal Finance Management System")

# Sidebar
st.sidebar.header("Add Transaction")

transaction_type = st.sidebar.selectbox(
    "Transaction Type",
    ["Expense", "Income"]
)

category_options = {
    "Expense": [
        "Food",
        "Travel",
        "Shopping",
        "Education",
        "Bills",
        "Health",
        "Entertainment",
        "Other"
    ],
    "Income": [
        "Salary",
        "Pocket Money",
        "Freelance",
        "Scholarship",
        "Other"
    ]
}

category = st.sidebar.selectbox(
    "Category",
    category_options[transaction_type]
)

date = st.sidebar.date_input("Date")

amount = st.sidebar.number_input(
    "Amount (₹)",
    min_value=0.01,
    step=100.0
)

description = st.sidebar.text_input(
    "Description"
)

# Add transaction
if st.sidebar.button("Add Transaction", type="primary"):

    add_transaction(
        str(date),
        transaction_type,
        category,
        amount,
        description
    )

    st.sidebar.success("Transaction added successfully!")

    st.rerun()


# Fetch transactions
transactions = get_transactions()

if transactions:

    df = pd.DataFrame(
        transactions,
        columns=[
            "ID",
            "Date",
            "Type",
            "Category",
            "Amount",
            "Description"
        ]
    )

    df["Date"] = pd.to_datetime(df["Date"])

    # Monthly filter
    selected_month = st.selectbox(
        "Select Month",
        ["All Months"] + sorted(
            df["Date"].dt.strftime("%Y-%m").unique(),
            reverse=True
        )
    )

    if selected_month != "All Months":
        filtered_df = df[
            df["Date"].dt.strftime("%Y-%m") == selected_month
        ]
    else:
        filtered_df = df.copy()

    # Calculations
    total_income = filtered_df[
        filtered_df["Type"] == "Income"
    ]["Amount"].sum()

    total_expense = filtered_df[
        filtered_df["Type"] == "Expense"
    ]["Amount"].sum()

    balance = total_income - total_expense

    # Dashboard
    col1, col2, col3 = st.columns(3)

    col1.metric(
        "Total Income",
        f"₹{total_income:,.2f}"
    )

    col2.metric(
        "Total Expenses",
        f"₹{total_expense:,.2f}"
    )

    col3.metric(
        "Balance",
        f"₹{balance:,.2f}"
    )

    st.divider()

    # Expense chart
    st.subheader("📊 Category-wise Expenses")

    expense_df = filtered_df[
        filtered_df["Type"] == "Expense"
    ]

    if not expense_df.empty:

        category_expenses = expense_df.groupby(
            "Category"
        )["Amount"].sum()

        fig, ax = plt.subplots()

        category_expenses.plot(
            kind="pie",
            autopct="%1.1f%%",
            ax=ax
        )

        ax.set_ylabel("")

        st.pyplot(fig)

    else:
        st.info("No expenses available for this month.")

    st.divider()

    # Transaction history
    st.subheader("📋 Transaction History")

    st.dataframe(
        filtered_df,
        use_container_width=True,
        hide_index=True
    )

    # CSV download
    csv_data = filtered_df.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="📥 Download CSV Report",
        data=csv_data,
        file_name="expense_report.csv",
        mime="text/csv"
    )

    # Delete transaction
    st.subheader("🗑️ Delete Transaction")

    transaction_id = st.selectbox(
        "Select Transaction ID",
        filtered_df["ID"].tolist()
    )

    if st.button("Delete Selected Transaction"):

        delete_transaction(int(transaction_id))

        st.success("Transaction deleted successfully!")

        st.rerun()

else:

    st.info(
        "No transactions yet. "
        "Add your first transaction from the sidebar."
    )
