import streamlit as st
import pandas as pd
import matplotlib.pyplot as plt
import os
from datetime import date

# Page Config
st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💰",
    layout="wide"
)

FILE_NAME = "transactions.csv"

# Create CSV file if not exists
if not os.path.exists(FILE_NAME):
    df = pd.DataFrame(columns=[
        "type",
        "category",
        "amount",
        "date",
        "description"
    ])
    df.to_csv(FILE_NAME, index=False)

# Read CSV
df = pd.read_csv(FILE_NAME)

# Sidebar
st.sidebar.title("Navigation")

menu = st.sidebar.radio(
    "Select Page",
    ["Home", "Add Transaction", "View Transactions", "Summary"]
)

# Home Page
if menu == "Home":

    st.title("💰 Personal Expense Tracker")

    st.write("""
    This application helps users manage income and expenses.
    """)

# Add Transaction
elif menu == "Add Transaction":

    st.title("Add Transaction")

    transaction_type = st.selectbox(
        "Transaction Type",
        ["Income", "Expense"]
    )

    if transaction_type == "Income":
        category = st.text_input("Income Source")
    else:
        category = st.selectbox(
            "Expense Category",
            [
                "Food",
                "Travel",
                "Shopping",
                "Bills",
                "Education",
                "Medical",
                "Others"
            ]
        )

    amount = st.number_input(
        "Amount",
        min_value=0.0
    )

    transaction_date = st.date_input("Date")

    description = st.text_area("Description")

    if st.button("Add Transaction"):

        new_data = {
            "type": transaction_type,
            "category": category,
            "amount": amount,
            "date": transaction_date,
            "description": description
        }

        df = pd.concat(
            [df, pd.DataFrame([new_data])],
            ignore_index=True
        )

        df.to_csv(FILE_NAME, index=False)

        st.success("Transaction Added Successfully!")

# View Transactions
elif menu == "View Transactions":

    st.title("Transaction History")

    st.dataframe(df)

# Summary
elif menu == "Summary":

    st.title("Financial Summary")

    total_income = df[df["type"] == "Income"]["amount"].sum()

    total_expense = df[df["type"] == "Expense"]["amount"].sum()

    balance = total_income - total_expense

    st.subheader(f"Total Income: ₹ {total_income}")

    st.subheader(f"Total Expense: ₹ {total_expense}")

    st.subheader(f"Balance: ₹ {balance}")

    expense_df = df[df["type"] == "Expense"]

    category_summary = expense_df.groupby(
        "category"
    )["amount"].sum()

    st.write("## Category-wise Expense Summary")

    st.dataframe(category_summary)

    # Pie Chart
    if not category_summary.empty:

        fig, ax = plt.subplots()

        ax.pie(
            category_summary,
            labels=category_summary.index,
            autopct='%1.1f%%'
        )

        ax.set_title("Expense Distribution")

        st.pyplot(fig)