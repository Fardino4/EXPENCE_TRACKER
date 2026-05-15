import streamlit as st
    )

    # Delete Transaction
    if not df.empty:

        delete_index = st.number_input(
            "Enter Row Number to Delete",
            min_value=0,
            max_value=len(df)-1,
            step=1
        )

        if st.button("Delete Transaction"):

            df = df.drop(delete_index)
            df.to_csv(FILE_NAME, index=False)

            st.success("Transaction Deleted")

# Summary
elif menu == "Summary":

    st.title("Financial Summary")

    total_income = df[df["type"] == "Income"]["amount"].sum()

    total_expense = df[df["type"] == "Expense"]["amount"].sum()

    balance = total_income - total_expense

    st.subheader(f"Total Income: ₹ {total_income}")

    st.subheader(f"Total Expenses: ₹ {total_expense}")

    st.subheader(f"Remaining Balance: ₹ {balance}")

    st.write("## Category-wise Expense Summary")

    expense_df = df[df["type"] == "Expense"]

    category_summary = expense_df.groupby(
        "category"
    )["amount"].sum()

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