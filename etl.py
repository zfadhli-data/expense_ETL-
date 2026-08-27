import pandas as pd
from db_connection import engine

# ==========================================
# 1. EXTRACT
# ==========================================
# Load raw, uncleaned transaction dataset
df = pd.read_csv("messy_transactions.csv")


# ==========================================
# 2. CONFIGURATIONS & MAPPINGS
# ==========================================
# Static currency exchange rates normalized to MYR
Exchange_rates = {
    'MYR': 1,
    'USD': 4.10,
    'JPY': 0.025,
    'SGD': 3.18,
    'EUR': 4.7
}

# Mapping rules for category-to-account assignment
category_map = {
    'dining': 'CC-001',
    'travel': 'CC-001',
    'interest': 'SAV-010'
}


# ==========================================
# 3. TRANSFORM & DATA CLEANING
# ==========================================

# --- Date Normalization ---
df['date'] = pd.to_datetime(df['date'], format='%m/%d/%Y', errors='coerce')
df['date'] = df['date'].ffill().bfill()
# df['date_str'] = df['date'].dt.strftime('%d/%m/%Y')

# --- Account ID Mapping & Standardization ---
df['account_id'] = df['category'].map(category_map).fillna('CHK-001')
df['account_id'] = df['account_id'].astype(str).str.lower().str.strip()

# --- Category Standardization ---
df['category'] = df['category'].astype(str).str.lower().str.strip()

# --- Amount Cleaning & Imputation ---
# Strip non-numeric characters (currency codes, symbols, spaces, commas)
df['amount'] = df['amount'].replace(r'[A-Za-z\s,]', '', regex=True)
df['amount'] = pd.to_numeric(df['amount'], errors='coerce')

# Impute missing values using category-level median
df['amount'] = df.groupby('category')['amount'].transform(lambda x: x.fillna(x.median()))

# --- Currency Standardization ---
# print(df['currency'].unique()) # Audit unique currency values
df['currency'] = df['currency'].str.upper().str.strip()
df['currency'] = df['currency'].replace({'RM': 'MYR'})

# --- Status Standardization ---
df['status'] = df['status'].astype(str).str.lower()

# --- Currency Conversion ---
# Compute normalized transaction amounts in MYR
df['amount(MYR)'] = df['amount'] * df['currency'].str.upper().map(Exchange_rates)

# --- Final Data Quality Checks & Anomaly Removal ---
df['date'] = pd.to_datetime(df['date'], errors='coerce')
df = df.dropna(subset=['date'])

# Remove identified outlier row
df = df[df['transaction_id'] != 140]

# Pipeline Sanity Check
print(df.head())


# ==========================================
# 4. LOAD
# ==========================================
# Ingest cleaned dataframe into PostgreSQL database
df.to_sql(
    name="cleaned_transactions",
    con=engine,
    if_exists="replace",
    index=False
)

print("Data successfully uploaded to PostgreSQL!")