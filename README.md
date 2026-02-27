# Personal Finance Dashboard

A lightweight personal finance dashboard built with **Python** and **Streamlit** to help you track day‑to‑day money flow.

It lets you:

- Track **income** and **expenses** with date, category, description, and amount
- Use custom **categories** (e.g. Rent, Groceries, Salary, Investments)
- See **summaries** by month, by type (Income vs Expense), and by category
- View simple **line and bar charts** of your spending and earnings over time

---

## Tech stack

- **Python 3.9+**
- **Streamlit** for the UI
- **pandas / numpy** for data handling

---

## Setup

1. **Clone / download** the project into a folder on your machine.
2. Make sure you have Python and `pip` installed.
3. Install dependencies:

```bash
cd c:\Users\admin\.cursor\ai-tracking
pip install -r requirements.txt
```

---

## Run the dashboard

```bash
streamlit run app.py
```

Then open the URL Streamlit prints (usually `http://localhost:8501`) in your browser.

---

## How to use

1. Go to the **sidebar** on the left and add transactions:
   - Choose a **date**
   - Select **type**: `Income` or `Expense`
   - Enter a **category**
   - Optionally add a **description**
   - Enter the **amount**
2. Use the **Filters** section on the main page to:
   - Filter by **type** (Income / Expense)
   - Filter by **category**
   - Restrict to a **date range**
3. Review:
   - **Overview** cards: total income, total expenses, and current balance
   - **Transactions table**: all filtered records
   - **Charts**:
     - By **month** (line chart)
     - By **category** (bar chart)

---

## Project structure

```text
.
├── app.py            # Streamlit app entry point
├── requirements.txt  # Python dependencies
└── README.md         # Project documentation
```

---

## Ideas for future improvements

- Persist data to a local file (CSV/SQLite) instead of using only in‑memory session state
- Add **budgeting** per category with alerts when overspending
- Add **monthly / yearly reports** exportable to CSV or Excel
- Support **multi‑currency** with simple conversion

