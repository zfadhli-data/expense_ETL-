# FinClean Studio 📊
Unified Financial ETL & Interactive Analytics Dashboard

## 📌 Introduction
FinClean Studio is a Streamlit-based financial analytics dashboard designed to:
- Clean messy transaction data (ETL pipeline)
- Normalize multi-currency transactions into MYR
- Provide interactive expense insights and visualizations

## ⚙️ Features
- ETL pipeline with data cleaning and currency conversion
- PostgreSQL integration for storing cleaned transactions
- Interactive dashboard with KPIs:
  - Total yearly expenses
  - Highest spending category
  - Average monthly expenses
- Visualizations:
  - Monthly expense trend (line chart)
  - Category breakdown (bar + pie chart)
  - Account-level distribution

## 🛠️ Tech Stack
- **Python** (pandas, SQLAlchemy)
- **Streamlit** (dashboard UI)
- **Plotly Express** (interactive charts)
- **PostgreSQL** (data storage)

## 🚀 How to Run
1. Clone this repository:
   ```bash
   git clone https://github.com/your-username/FinClean-Studio.git
   cd FinClean-Studio
    ```

2. Install dependencies
     ```bash
    pip install -r requirements.txt
    ```

3. Configure database credentials in .streamlit/secrets.toml
    ⚠️ Use dummy credentials in secrets.toml for public repo. 
        Replace with your actual DB password locally.

    ```toml
    [connections.postgresql]
    host = "localhost"
    port = "5432"
    user = "postgres"
    password = "admin"
    database = "cleaned_data"
    ```

4. Run the dashboard
   ```bash
    python -m streamlit run app.py
    ```

📊 Screenshot
## 📊 Screenshot
![FinClean Studio Dashboard](screenshot.png)