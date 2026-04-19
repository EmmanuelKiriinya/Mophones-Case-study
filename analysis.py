"""
MoPhones Case Study - Data Analysis Script
"""

import pandas as pd
import numpy as np
from datetime import datetime
import warnings
warnings.filterwarnings('ignore')

# Define paths
base_path = "D:\\My dcs\\Mophones\\Case Study"

# Load credit data snapshots
print("Loading credit data snapshots...")
credit_files = {
    '2025-01-01': f'{base_path}\\Credit Data\\Credit Data - 01-01-2025.csv',
    '2025-03-30': f'{base_path}\\Credit Data\\Credit Data - 30-03-2025.csv',
    '2025-06-30': f'{base_path}\\Credit Data\\Credit Data - 30-06-2025.csv',
    '2025-09-30': f'{base_path}\\Credit Data\\Credit Data - 30-09-2025.csv',
    '2025-12-30': f'{base_path}\\Credit Data\\Credit Data - 30-12-2025.csv'
}

credit_data = {}
for date, path in credit_files.items():
    credit_data[date] = pd.read_csv(path)
    credit_data[date]['SNAPSHOT_DATE'] = pd.to_datetime(date)
    print(f"  Loaded {date}: {len(credit_data[date])} records")

# Combine all snapshots for trend analysis
all_credit = pd.concat(credit_data.values(), ignore_index=True)
print(f"\nTotal combined records: {len(all_credit)}")

# Save combined data
all_credit.to_csv(f'{base_path}\\combined_credit_data.csv', index=False)
print("Saved combined credit data")

# Portfolio metrics by snapshot
print("\n=== PORTFOLIO METRICS BY SNAPSHOT ===")
portfolio_metrics = []

for date, df in credit_data.items():
    total_loan_count = len(df)
    total_balance = df['BALANCE'].sum()
    total_arrears = df['ARREARS'].sum()
    
    # Calculate metrics
    active_accounts = len(df[df['ACCOUNT_STATUS_L1'].isin(['Existing Active', 'New Active'])])
    write_off = len(df[df['ACCOUNT_STATUS_L1'].isin(['Write Off', 'Lost Write Off'])])
    blocked = len(df[df['ACCOUNT_STATUS_L1'].str.contains('Blocked', na=False)])
    paid_off = len(df[df['ACCOUNT_STATUS_L1'].str.contains('Paid Off', na=False)])
    
    # Days past due distribution
    dpd_30_plus = len(df[df['DAYS_PAST_DUE'] > 30])
    dpd_60_plus = len(df[df['DAYS_PAST_DUE'] > 60])
    dpd_90_plus = len(df[df['DAYS_PAST_DUE'] > 90])
    
    metrics = {
        'Snapshot Date': date,
        'Total Loans': total_loan_count,
        'Total Balance': total_balance,
        'Total Arrears': total_arrears,
        'Active Accounts': active_accounts,
        'Write Off': write_off,
        'Blocked': blocked,
        'Paid Off': paid_off,
        'DPD 30+': dpd_30_plus,
        'DPD 60+': dpd_60_plus,
        'DPD 90+': dpd_90_plus
    }
    portfolio_metrics.append(metrics)

portfolio_df = pd.DataFrame(portfolio_metrics)
print(portfolio_df.to_string(index=False))

# Calculate derived metrics
portfolio_df['Write Off Rate %'] = (portfolio_df['Write Off'] / portfolio_df['Total Loans'] * 100).round(2)
portfolio_df['DPD 30+ Rate %'] = (portfolio_df['DPD 30+'] / portfolio_df['Total Loans'] * 100).round(2)
portfolio_df['Portfolio at Risk %'] = ((portfolio_df['Write Off'] + portfolio_df['DPD 30+']) / portfolio_df['Total Loans'] * 100).round(2)
portfolio_df['Arrears Rate %'] = (portfolio_df['Total Arrears'] / portfolio_df['Total Balance'] * 100).round(2)

print("\n=== DERIVED PORTFOLIO METRICS ===")
derived_metrics = portfolio_df[['Snapshot Date', 'Total Loans', 'Total Balance', 'Write Off Rate %', 'DPD 30+ Rate %', 'Portfolio at Risk %', 'Arrears Rate %']]
print(derived_metrics.to_string(index=False))

# Save portfolio metrics
portfolio_df.to_csv(f'{base_path}\\portfolio_metrics.csv', index=False)

# Analysis by CUSTOMER_AGE (using Customer Age from credit data)
print("\n=== RISK ANALYSIS BY CUSTOMER_AGE (using credit data) ===")
# Customer_AGE appears to be days since account creation, not customer age

# Let's use CUSTOMER_AGE as proxy for tenure
for date, df in credit_data.items():
    df_tenure = df.copy()
    df_tenure['Tenure_Band'] = pd.cut(df_tenure['CUSTOMER_AGE'], 
                                       bins=[0, 90, 180, 270, 365, float('inf')],
                                       labels=['0-90 days', '91-180 days', '181-270 days', '271-365 days', '365+ days'])
    
    tenure_risk = df_tenure.groupby('Tenure_Band').agg({
        'LOAN_ID': 'count',
        'ARREARS': 'sum',
        'DAYS_PAST_DUE': 'mean'
    }).round(2)
    tenure_risk.columns = ['Count', 'Total Arrears', 'Avg DPD']
    print(f"\n{date} - Risk by Tenure:")
    print(tenure_risk.to_string())

# Analyze by BALANCE bands
print("\n=== RISK ANALYSIS BY BALANCE BAND ===")
for date, df in credit_data.items():
    df_copy = df.copy()
    df_copy['Balance_Band'] = pd.cut(df_copy['BALANCE'], 
                                       bins=[0, 10000, 25000, 50000, 100000, float('inf')],
                                       labels=['0-10K', '10K-25K', '25K-50K', '50K-100K', '100K+'])
    
    balance_risk = df_copy.groupby('Balance_Band').agg({
        'LOAN_ID': 'count',
        'ARREARS': 'sum',
        'DAYS_PAST_DUE': 'mean'
    }).round(2)
    balance_risk.columns = ['Count', 'Total Arrears', 'Avg DPD']
    print(f"\n{date} - Risk by Balance:")
    print(balance_risk.to_string())

print("\n\nData analysis complete. Check output files.")