import pandas as pd
import streamlit as st
from datetime import date


st.set_page_config(page_title="Personal Finance Dashboard", layout="wide")


@st.cache_data
def init_data() -> pd.DataFrame:
    """Initialize an empty transactions table."""
    return pd.DataFrame(
        columns=["date", "type", "category", "description", "amount"]
    )


def load_data() -> pd.DataFrame:
    if "transactions" not in st.session_state:
        st.session_state["transactions"] = init_data()
    return st.session_state["transactions"]


def save_data(df: pd.DataFrame) -> None:
    st.session_state["transactions"] = df


def sidebar_inputs() -> None:
    st.sidebar.header("Add transaction")

    t_date = st.sidebar.date_input("Date", value=date.today())
    t_type = st.sidebar.selectbox("Type", ["Expense", "Income"])
    t_category = st.sidebar.text_input("Category", "General")
    t_description = st.sidebar.text_input("Description", "")
    t_amount = st.sidebar.number_input("Amount", min_value=0.0, format="%.2f")

    if st.sidebar.button("Add / Save"):
        if t_amount <= 0:
            st.sidebar.warning("Amount must be greater than 0.")
            return

        df = load_data()
        new_row = pd.DataFrame(
            [
                {
                    "date": pd.to_datetime(t_date),
                    "type": t_type,
                    "category": t_category or "Uncategorized",
                    "description": t_description,
                    "amount": t_amount,
                }
            ]
        )
        df = pd.concat([df, new_row], ignore_index=True)
        save_data(df)
        st.sidebar.success("Transaction added.")


def summary_section(df: pd.DataFrame) -> None:
    st.subheader("Overview")
    if df.empty:
        st.info("No transactions yet. Use the sidebar to add some.")
        return

    total_income = df.loc[df["type"] == "Income", "amount"].sum()
    total_expense = df.loc[df["type"] == "Expense", "amount"].sum()
    balance = total_income - total_expense

    col1, col2, col3 = st.columns(3)
    col1.metric("Total income", f"${total_income:,.2f}")
    col2.metric("Total expenses", f"${total_expense:,.2f}")
    col3.metric("Balance", f"${balance:,.2f}")


def tables_section(df: pd.DataFrame) -> None:
    st.subheader("Transactions")
    if df.empty:
        st.write("No data to show yet.")
        return

    with st.expander("Show raw table", expanded=True):
        st.dataframe(df.sort_values("date", ascending=False), use_container_width=True)

    st.markdown("---")
    st.subheader("Breakdown by category")
    cat = (
        df.groupby(["type", "category"], as_index=False)["amount"]
        .sum()
        .sort_values("amount", ascending=False)
    )
    st.dataframe(cat, use_container_width=True)


def charts_section(df: pd.DataFrame) -> None:
    st.subheader("Charts")
    if df.empty:
        st.write("No charts yet. Add some transactions first.")
        return

    df = df.copy()
    df["date"] = pd.to_datetime(df["date"])
    df["month"] = df["date"].dt.to_period("M").dt.to_timestamp()

    tab1, tab2 = st.tabs(["By month", "By category"])

    with tab1:
        monthly = (
            df.groupby(["month", "type"], as_index=False)["amount"]
            .sum()
            .sort_values("month")
        )
        st.line_chart(
            monthly.pivot(index="month", columns="type", values="amount"),
            use_container_width=True,
        )

    with tab2:
        by_cat = (
            df.groupby(["category", "type"], as_index=False)["amount"]
            .sum()
            .sort_values("amount", ascending=False)
        )
        st.bar_chart(
            by_cat.pivot(index="category", columns="type", values="amount")
        )


def filters_section(df: pd.DataFrame) -> pd.DataFrame:
    st.subheader("Filters")
    if df.empty:
        st.write("No data yet.")
        return df

    col1, col2, col3 = st.columns(3)

    with col1:
        types = ["All"] + sorted(df["type"].unique().tolist())
        type_filter = st.selectbox("Type", types, index=0)

    with col2:
        categories = ["All"] + sorted(df["category"].unique().tolist())
        cat_filter = st.selectbox("Category", categories, index=0)

    with col3:
        min_date = df["date"].min().date()
        max_date = df["date"].max().date()
        date_range = st.date_input(
            "Date range", value=(min_date, max_date), min_value=min_date, max_value=max_date
        )

    filtered = df.copy()

    if type_filter != "All":
        filtered = filtered[filtered["type"] == type_filter]

    if cat_filter != "All":
        filtered = filtered[filtered["category"] == cat_filter]

    if isinstance(date_range, tuple) and len(date_range) == 2:
        start, end = date_range
        filtered = filtered[
            (filtered["date"].dt.date >= start) & (filtered["date"].dt.date <= end)
        ]

    return filtered


def main() -> None:
    st.title("📊 Personal Finance Dashboard")
    st.caption("Track your spending and earnings locally on your machine.")

    sidebar_inputs()

    df = load_data()
    if not df.empty:
        df["date"] = pd.to_datetime(df["date"])

    filtered_df = filters_section(df)
    summary_section(filtered_df)
    tables_section(filtered_df)
    charts_section(filtered_df)


if __name__ == "__main__":
    main()

