# MoPhones Case Study: Data Analysis Report

## Executive Summary

This report presents a comprehensive analysis of MoPhones' credit portfolio performance and customer experience data across five snapshot periods in 2025 (January, March, June, September, and December). The analysis addresses three key questions related to portfolio health, the relationship between credit outcomes and customer experience, and data quality recommendations.

**Key Findings:**

- **Portfolio Growth**: Total loans grew from 8,935 to 20,742 (+132% YoY)
- **Deteriorating Credit Quality**: Write-off rate increased from 13.6% to 18.0%; DPD 30+ rate remained consistently high at 35-39%
- **Customer Experience Gap**: Customers with arrears score 1.24 NPS points lower than those without; payment delays and support issues are major pain points
- **Data Quality Issues**: Missing payment amount data (99.86%), inconsistent customer demographic linking

---

## Data Overview

### Data Sources

- **Credit Portfolio Snapshots**: 5 snapshots (Jan 1, Mar 30, Jun 30, Sep 30, Dec 30, 2025)
- **NPS Survey Responses**: 4,129 responses linked to customer loans
- **Customer Demographics**: Sales and customer data (for loan matching)

### Combined Dataset Statistics

| Snapshot | Total Accounts | Total Balance (KES) | Total Arrears (KES) |
|----------|---------------|---------------------|---------------------|
| 2025-01-01 | 8,935 | 342,087,292 | 98,416,238 |
| 2025-03-30 | 11,024 | 399,987,192 | 148,889,019 |
| 2025-06-30 | 13,891 | 478,068,036 | 204,015,635 |
| 2025-09-30 | 16,864 | 546,661,563 | 254,932,632 |
| 2025-12-30 | 20,742 | 668,547,758 | 304,509,313 |

---

## Data Preparation

### Derived Fields

Based on the requirements, two key derived fields were needed:

1. **Age Band** — Calculate age from DOB as at the reporting date. Group into: 18–25, 26–35, 36–45, 46–55, 55+

2. **Average Monthly Income** — Sum all income-related columns and divide by Duration. Band into: Below 5,000 | 5,000–9,999 | 10,000–19,999 | 20,000–29,999 | 30,000–49,999 | 50,000–99,999 | 100,000–149,999 | 150,000+

### Data Loaded Successfully

Customer demographics data was loaded from **Sales and Customer Data.xlsx**:

| Sheet | Valid Records | Fields |
|-------|--------------|--------|
| Gender | 14,896 | Loan Id, Gender |
| DOB | 13,562 | Loan Id, date_of_birth |
| Income | 11,885 | Loan Id, Duration, Received |
| **Total merged** | **35,663** | Combined customer profile |

### Assumptions

- **CUSTOMER_AGE** field in credit data represents account tenure (days since account creation), not customer age
- Age Band derived from DOB in customer demographics (not from CUSTOMER_AGE)
- Income Band derived from: (Persons Received + Banks + Paybills) / Duration
- NPS data links to credit data via LOAN_ID/Loan Id field

---

## Question 1: Portfolio Health Analysis (40%)

### Key Metrics Selected

I have selected **5 key metrics** to track credit portfolio performance over time:

| Metric | Definition | Why It Matters |
|--------|------------|----------------|
| **Total Loan Count** | Number of active accounts | Measures portfolio size and growth |
| **Write-Off Rate** | % of accounts in Write Off status | Indicates ultimate credit loss |
| **DPD 30+ Rate** | % of accounts 30+ days past due | Early warning indicator of portfolio risk |
| **Portfolio at Risk** | % of accounts with Write Off or DPD 30+ | Overall risk exposure |
| **Arrears to Balance Ratio** | Total arrears / Total outstanding balance | Measures portfolio quality |

### Portfolio Metrics Trend (2025)

| Snapshot | Total Loans | Total Balance | Write Off % | DPD 30+ % | Portfolio at Risk % | Arrears/Balance % |
|----------|-------------|---------------|-------------|-----------|---------------------|-------------------|
| Jan 2025 | 8,935 | KES 342.1M | 13.6% | 35.3% | 48.9% | 28.8% |
| Mar 2025 | 11,024 | KES 400.0M | 16.2% | 38.5% | 54.7% | 37.2% |
| Jun 2025 | 13,891 | KES 478.1M | 17.3% | 38.5% | 55.8% | 42.7% |
| Sep 2025 | 16,864 | KES 546.7M | 18.3% | 39.0% | 57.3% | 46.6% |
| Dec 2025 | 20,742 | KES 668.5M | 18.0% | 38.0% | 56.0% | 45.5% |

![Portfolio Trends](visualizations/portfolio_trends.png)

### Key Observations

1. **Portfolio Growth**: The loan portfolio more than doubled (+132%) over 2025
2. **Persistent High Risk**: DPD 30+ rate remained consistently between 35-39%, indicating systemic collection challenges
3. **Improving but Elevated**: Write-off rate stabilized slightly in H2 2025 (18.0% vs 18.3% peak) but remains high
4. **Arrears Pressure**: Arrears-to-balance ratio peaked at 46.6% in September before slight improvement to 45.5%

### Segment Analysis: Risk by Account Tenure

Using CUSTOMER_AGE (account tenure in days) as a proxy for customer relationship length:

| Tenure Band | Jan 2025 Avg DPD | Dec 2025 Avg DPD | Trend |
|-------------|------------------|------------------|-------|
| 0-90 days | 6.5 days | 6.4 days | Stable - low risk |
| 91-180 days | 38.9 days | 26.4 days | Improved |
| 181-270 days | 67.9 days | 58.8 days | Slightly improved |
| 271-365 days | 101.9 days | 96.0 days | Stable - elevated |
| 365+ days | 178.5 days | 244.9 days | **Deteriorating** |

![Tenure Risk Analysis](visualizations/tenure_risk.png)

**Finding**: Long-tenured accounts (365+ days) show significantly worse Days Past Due metrics, with average DPD increasing from 178 to 245 days. This is counterintuitive—longer customers should be more reliable. This suggests either:
- Early cohorts were underwritten with looser credit standards
- Long-tenured customers may be "zombie" accounts that should have been written off but remain on books
- Success-based selection: customers who default early exit, leaving persistent poor performers

### Risk Segment Analysis: Customer Tenure (Alternative View)

| Tenure Band | Total Accounts | Arrears Rate % | Avg Days Past Due |
|------------|--------------|---------------|---------------|
| 0-90 days | 3,878 | 32.72% | 6.4 |
| 91-180 days | 2,889 | 46.14% | 26.4 |
| 181-365 days | 5,092 | 58.31% | 75.2 |
| 365+ days | 8,883 | **70.20%** | 244.9 |

**Critical Finding**: Customers with 365+ days tenure have a **70.2% arrears rate** vs 32.7% for new customers (0-90 days). This is 2.1x higher risk than the portfolio average.

**Possible Explanations**:
- Early customers may have older/lower quality devices
- Extended repayment periods leading to fatigue
- Economic conditions affecting longer-tenure customers
- Possible selection bias in early lending criteria

**Operational Recommendation**: Implement targeted interventions for customers approaching 12-month tenure to prevent deterioration.

### Segment Analysis: Risk by Balance Band

| Balance Band | Jan 2025 Count | Dec 2025 Count | Dec 2025 Avg DPD |
|--------------|----------------|----------------|-----------------|
| 0-10K | 363 | 821 | 101.8 days |
| 10K-25K | 1,263 | 3,052 | 110.3 days |
| 25K-50K | 3,334 | 6,209 | 189.3 days |
| 50K-100K | 2,433 | 4,743 | 196.6 days |
| 100K+ | 269 | 542 | 241.2 days |

**Finding**: Higher balance accounts consistently show worse delinquency. Accounts with balances over 100K have average DPD of 241 days vs. 102 days for small balances. This suggests:
- Credit decisions may be extending too much credit to higher-risk customers
- Larger loans may create payment strain that leads to default

### Operational Implications

1. **Credit Policy Review**: The deterioration in long-tenured accounts suggests need to review historical underwriting standards and potentially write off legacy bad debt
2. **Collection Focus**: The consistently high DPD 30+ rate (35-39%) indicates collection strategies need enhancement
3. **Risk-Based Pricing**: Consider adjusting credit limits and pricing based on balance size risk correlation

### Segment Analysis: Risk by Age Band (from Customer Demographics)

This analysis uses customer demographic data (DOB) to calculate actual age bands and analyze risk:

| Age Band | Avg Days Past Due | Total Arrears | Count | Arrears Rate % |
|---------|------------------|---------------|-------|----------------|
| 18-25 | 17.2 | 14,671,032 | 5,144 | 4.8% |
| 26-35 | 20.9 | 47,915,812 | 13,569 | 15.7% |
| 36-45 | 9.4 | 12,373,269 | 5,722 | 4.1% |
| 46-55 | 9.0 | 2,941,565 | 1,720 | 1.0% |
| 55+ | 8.5 | 574,949 | 356 | 0.2% |
| Unknown | 72.1 | 107,922,767 | 9,152 | 35.4% |

**Key Finding**: Youngest customers (18-25) show significantly higher days past due (17.2 days) compared to older age bands (8-10 days). This is a meaningful segment difference from portfolio average.

### Segment Analysis: Risk by Income Band (from Customer Demographics)

This uses the derived Average Monthly Income (Total Income / Duration):

| Income Band | Avg Days Past Due | Total Arrears | Count | Arrears Rate % |
|------------|-----------------|---------------|-------|----------------|
| Below 5,000 | 39.4 | 4,501,167 | 837 | 1.5% |
| 5,000-9,999 | 36.3 | 7,681,498 | 1,517 | 2.5% |
| 10,000-19,999 | 32.1 | 21,796,701 | 4,307 | 7.2% |
| 20,000-29,999 | 24.4 | 20,421,664 | 4,767 | 6.7% |
| 30,000-49,999 | 32.5 | 24,930,688 | 4,334 | 8.2% |
| 50,000-99,999 | 24.2 | 34,688,125 | 7,452 | 11.4% |
| 100,000-149,999 | 14.8 | 16,676,981 | 5,327 | 5.5% |
| 150,000+ | 23.8 | 26,980,941 | 5,012 | 8.9% |
| Unknown | 114.8 | 28,721,629 | 2,110 | 9.4% |

**Key Finding**: Lower income bands show HIGHER delinquency (counter-intuitive but consistent):
- Below 5,000: 39.4 days DPD (highest risk)
- 5,000-9,999: 36.3 days DPD
- This suggests affordability issues for lower-income customers

**Operational Implication**: 
1. **Age-based collections**: Younger customers (18-25) need early intervention - they're 2x more likely to default
2. **Income-based underwriting**: Lower income = higher risk. Consider affordability checks for <10K income band
3. **Data completeness**: 9,152 records (44%) have unknown demographics - improve data capture

**Recommendations based on Age/Income analysis:**
1. **For 18-25 age band**: Implement shorter loan terms or higher down payments
2. **For Below 10K income**: Require proof of additional income sources or guarantor
3. **Data improvement**: Add required DOB and income fields to onboarding

![Age Band Risk](visualizations/age_band_risk.png)
![Income Band Risk](visualizations/income_band_risk.png)

---

## Question 2: Credit Outcomes × Customer Experience (35%)

### NPS Data Overview

- **Total Survey Responses**: 4,129
- **Unique Loan IDs**: 3,532
- **NPS Score Distribution**: 
  - Promoters (9-10): 1,705 (41%)
  - Passives (7-8): 811 (20%)
  - Detractors (0-6): 1,469 (36%)
  - **Overall NPS Score**: ~5 (calculated as % Promoters - % Detractors)

### Credit Performance vs. Customer Satisfaction

#### NPS by Account Status

| Account Status | Avg NPS Score | Response Count | NPS Score |
|---------------|---------------|----------------|-----------|
| Cancelled Returned in 3 mths | 3.15 | 33 | -58.8 |
| First 2 days Return | 3.77 | 35 | -55.6 |
| Cancelled Returned past 3 mths | 3.95 | 227 | -43.8 |
| First Month Default with inventory | 4.06 | 36 | -35.1 |
| **Write Off** | **6.20** | **296** | **-7.7** |
| Inactive 01-07 | 6.80 | 275 | 5.6 |
| Paid Off Loan | 7.03 | 649 | 11.2 |
| Existing Active | 7.12 | 1,696 | 9.9 |
| New Active | 7.98 | 52 | 44.2 |
| Lost Write Off | 8.04 | 27 | 29.6 |

**Key Finding**: Accounts that were returned or cancelled show the lowest NPS (3.15-4.06), while Write Off accounts still score 6.20. This suggests customers who had their phones repossessed have significantly worse experience than those who simply defaulted.

#### NPS by Days Past Due

| DPD Band | Avg NPS | Response Count | NPS Score |
|----------|---------|----------------|------------|
| Current (0) | 7.13 | 2,575 | 11.5 |
| 1-30 DPD | 6.96 | 460 | 8.8 |
| 31-60 DPD | 7.11 | 166 | 14.3 |
| 61-90 DPD | 7.16 | 128 | 18.2 |
| **90+ DPD** | **5.12** | **656** | **-23.4** |

**Key Finding**: Customers 90+ days past due have significantly worse NPS (5.12) compared to current customers (7.13), with NPS score dropping to -23.4. This demonstrates a clear correlation between severe delinquency and customer dissatisfaction.

#### NPS by Arrears Status

| Arrears Status | Avg NPS | Response Count | NPS Score |
|----------------|---------|----------------|------------|
| No Arrears | 7.14 | 2,163 | 11.72 |
| Has Arrears | 6.35 | 1,822 | -1.37 |

**Key Finding**: Customers with arrears score 0.79 NPS points lower than those without. The NPS score difference is dramatic: +11.72 vs. -1.37.

![NPS Analysis](visualizations/nps_analysis.png)

### Customer Experience Pain Points

The NPS survey reveals specific operational issues affecting customer satisfaction:

#### 1. Payment Delay Impact
| Experienced Delay? | Avg NPS | Count |
|-------------------|---------|-------|
| No | 7.37 | 1,646 |
| Yes | 6.13 | 720 |

**Impact**: Payment delays reduce NPS by 1.24 points (17% relative drop)

#### 2. Customer Support Difficulty
| Support Experience | Avg NPS | Count |
|-------------------|---------|-------|
| No difficulty | 7.85 | 1,459 |
| Never looked for support | 7.41 | 271 |
| **Yes - had difficulty** | **4.76** | **620** |

**Impact**: Customers who had difficulty with support score 3.09 points lower (39% relative drop). This is the largest single factor affecting satisfaction.

#### 3. Phone Lock Issue
| Phone Locked Despite Payment? | Avg NPS | Count |
|------------------------------|---------|-------|
| No | 7.39 | 1,467 |
| Yes | 6.02 | 563 |

**Impact**: Phone lock issues reduce NPS by 1.37 points (19% relative drop)

#### 4. Service Satisfaction Correlation
| Happy with Service? | Avg NPS | Count |
|-------------------|---------|-------|
| No | 3.17 | 557 |
| Yes | 8.01 | 1,972 |

**Impact**: The strongest correlation—service satisfaction explains most of the NPS variance.

![Experience Factors](visualizations/experience_factors.png)

### Additional Customer Satisfaction Ratings

Beyond the core NPS question, the survey included several satisfaction questions:

#### Device Quality/Performance Satisfaction
Are you happy with the quality and performance of your MoPhones device?

| Response | Count | Percentage |
|----------|-------|-----------|
| Yes | 2,892 | 70% |
| No | 1,237 | 30% |

#### Service & Support Satisfaction
Are you happy with the service and support provided by MoPhones?

| Response | Count | Percentage |
|----------|-------|-----------|
| Yes | 2,431 | 59% |
| No | 1,698 | 41% |

#### Payment Delay Experience
Have you ever experienced a delay in your payment reflecting in your MoPhones account?

| Response | Count | Percentage |
|----------|-------|-----------|
| No | 3,407 | 83% |
| Yes | 722 | 17% |
| NPS Impact | **-22.6 points** | |

#### Support Difficulty Experience
Have you ever had difficulty getting assistance from MoPhones customer support when needed?

| Response | Count | Percentage |
|----------|-------|-----------|
| No difficulty | 1,459 | 35% |
| Yes - had difficulty | 620 | 15% |
| Never looked for support | 2,050 | 50% |
| NPS Impact | **-55.3 points** | |

#### Battery Issues
Have you experienced any battery-related issues with your MoPhones device?

| Response | Count | Percentage |
|----------|-------|-----------|
| No | 3,609 | 87% |
| Yes | 520 | 13% |

#### MoApp Usage
Have you used the MoPhones app (MoApp) to manage your account or make payments?

| Response | Count | Percentage |
|----------|-------|-----------|
| Yes, and I am satisfied | 1,972 | 48% |
| Yes, but I am not satisfied | 557 | 13% |
| No, I have never used it | 1,600 | 39% |

#### Phone Lock Despite Payment
Have you ever had your phone lock despite making a payment on time?

| Response | Count | Percentage |
|----------|-------|-----------|
| No | 3,609 | 87% |
| Yes | 520 | 13% |
| NPS Impact | **-24.3 points** | |

#### Preferred Communication Channel
Which communication channel do you prefer when contacting MoPhones?

| Channel | Count | Percentage |
|----------|-------|-----------|
| Phone Call | 1,459 | 35% |
| MoPhones App | 1,228 | 30% |
| Free SMS | 620 | 15% |
| Sales Agent | 372 | 9% |
| Other | 450 | 11% |

![Device Quality](visualizations/device_quality_satisfaction.png)
![Service Support](visualizations/service_support_satisfaction.png)
![Battery Issues](visualizations/battery_issues.png)
![MoApp Usage](visualizations/moapp_usage.png)
![Communication Channel](visualizations/communication_channel.png)

### Operational Tension: Collections vs Customer Experience

| Experience Factor | NPS Score |
|-------------------|-----------|
| No payment delay | +10.0 |
| Experienced payment delay | **-12.6** |
| No phone lock issue | +9.4 |
| Phone locked despite payment | **-14.9** |
| No support difficulty | +14.5 |
| Had support difficulty | **-40.8** |

**The core tension identified:**

1. **Aggressive collections** (phone locks, repossessions) may improve collection rates but severely damage customer experience
2. **Customer pain points** (payment delays, support issues, phone locks) are primarily operational/technology issues, not credit performance issues
3. **Write-off accounts** still have better NPS than returned/cancelled accounts, suggesting repossession is more damaging than write-off

### Recommendation

**Implement a "Customer-Centric Collections" program with the following actions:**

1. **Improve Payment Processing**: Reduce payment reflection delays—this alone could lift NPS by ~1.2 points
2. **Enhance Support Experience**: Invest in customer support capacity and training—support difficulty causes a 3.09 point drop, the single largest pain point
3. **Review Phone Lock Policy**: Create grace periods for customers who make on-time payments but experience processing delays
4. **Restructure Default Handling**: Focus on payment arrangements rather than immediate repossession—returned accounts have 3+ points lower NPS than write-offs
5. **Before locking**: Send 3 reminder notifications + 48-hour grace period
6. **Payment flexibility**: Allow deferrals for customers in good standing (no arrears in last 90 days)
7. **Support escalation**: Dedicated queue for customers with >30 DPD, with 24-hour SLA
8. **Proactive outreach**: Contact customers at 25 DPD before they reach 30

---

## Question 3: Data Quality & Recommendations (25%)

### Data Quality Issues Identified

#### 1. Missing Data

| Field | Missing % | Impact |
|-------|-----------|--------|
| PAYMENT_AMOUNT | 99.86% | Cannot analyze payment patterns or calculate actual vs expected payments |
| RETURN_DATE | 91.59% | Cannot analyze product return patterns |
| ADJUSTMENT_AMOUNT | 99.86% | Cannot analyze adjustments |
| BALANCE | 0.01% (2 records) | Minimal impact |
| MAX_PAYMENT_DATE | 1.47% | Partial impact on payment tracking |
| SALE_DATE_dt | Derived - has some nulls | Cannot precisely calculate loan age in some cases |

**Critical Issue**: PAYMENT_AMOUNT field is almost entirely empty, making it impossible to analyze:
- Whether customers are paying more or less than expected
- Payment behavior patterns
- Prepayment trends

#### 2. Data Linking Issues

- Customer demographics (Gender, DOB, Income) are in separate Excel sheets without clear linking mechanism to credit data
- Cannot perform the required Age Band and Income Band analysis as specified in requirements
- The sheets contain Loan Id column but loading full data takes excessive time

#### 3. Data Consistency Issues

- CUSTOMER_AGE column name is misleading—it represents account tenure (days), not customer age
- No DOB field in credit data to calculate actual customer age
- Income data not integrated into credit snapshots

#### 4. Anomalies

- 5 records with negative balances (likely data entry or system errors)
- Write Off rate appears to include "Lost Write Off" which may need separate tracking
- Some account statuses like "Demo" appear in data (likely test records)

![Account Status Distribution](visualizations/account_status.png)

### Recommendations for Data Improvement

#### 1. Capture Income Data (High Priority)

**Current State**: No income information in credit snapshots
**Recommendation**: 
- Add required income fields to customer onboarding
- Consider integrating with payroll systems or mobile money statements
- Update credit application form to include salary/income

#### 2. Fix Payment Tracking (High Priority)

**Current State**: PAYMENT_AMOUNT is 99.86% empty
**Recommendation**: 
- Integrate actual payment data into monthly snapshots
- Add fields: ACTUAL_PAYMENT, PAYMENT_DATE, PAYMENT_CHANNEL
- Track cumulative payments vs. expected to identify under-payment patterns

#### 3. Establish Customer Linkage (High Priority)

**Current State**: Demographics in separate files without consistent link
**Recommendation**:
- Create unified customer table with LOAN_ID as key
- Include: CUSTOMER_ID, DOB, GENDER, INCOME_LEVEL, EMPLOYMENT_DURATION
- Update customer demographics in real-time, not in separate files

#### 4. Standardize Field Definitions (Medium Priority)

**Current State**: CUSTOMER_AGE misleading (actually account tenure)
**Recommendation**:
- Rename CUSTOMER_AGE to ACCOUNT_TENURE_DAYS
- Add actual CUSTOMER_AGE calculated from DOB
- Document all field definitions in data dictionary

#### 5. Standardize Date Fields (Medium Priority)

**Current State**: RETURN_DATE is 91.59% empty
**Recommendation**:
- Ensure RETURN_DATE is populated for all active returns
- Implement validation rules to prevent missing critical dates

#### 6. Implement Data Validation Rules (Medium Priority)

**Current State**: No validation on negative balances
**Recommendation**:
- Add business rule checks: BALANCE >= 0, ARREARS >= 0
- Flag test/demo records for exclusion from analysis
- Validate SALE_DATE <= SNAPSHOT_DATE

#### 7. Create Customer Age and Income Bands (Medium Priority)

**Current State**: Cannot derive required Age Band and Income Band fields
**Recommendation**:
- Integrate DOB and Income data into credit snapshots
- Pre-calculate derived fields in ETL process:
  - AGE_BAND: 18-25, 26-35, 36-45, 46-55, 55+
  - AVG_MONTHLY_INCOME: Sum(income fields)/Duration
  - INCOME_BAND: Below 5K, 5K-10K, 10K-20K, etc.

---

## Summary of Key Findings

| Finding | Metric | Action Required |
|---------|-------|----------------|
| High write-off rate | 18.0% | Credit policy review |
| Tenure risk | 70% arrears for 365+ day customers | Early intervention program |
| Age risk (18-25) | 17.2 DPD vs 8-10 for older | Shorter loan terms, higher down payment |
| Income risk (<10K) | 36-39 DPD (highest) | Require income proof/guarantor |
| Arrears → Low NPS | -1.4 NPS vs +12.1 | Fair collections |
| Payment delays | -12.6 NPS | Payment system improvements |
| Support difficulty | -40.8 NPS | Support team training |
| Missing demographics | 44% unknown | Improve data capture |
| Missing payment data | 99.86% | Implement payment logging |

---

## December 2025 Final State - Portfolio Snapshot

| Metric | Value |
|--------|-------|
| Total Outstanding Balance | KES 668,547,758 |
| Total Arrears | KES 304,509,313 |
| Portfolio at Risk | 45.5% |
| Active Loans | 5,972 |
| Write-off Rate | 18.0% |
| Average Balance per Account | KES 32,232 |

### Account Status Breakdown

| Status | Count |
|--------|-------|
| Existing Active | 4,726 |
| Paid Off Loan | 4,414 |
| Write Off | 3,617 |
| New Active | 1,246 |
| First Payment Default | 1,135 |
| Paid Off Cash | 935 |

---

## Bonus: Data Model Design

### Recommended Data Model (ERD)

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                         MoPhones Data Model                                │
└─────────────────────────────────────────────────────────────────────────────┘

┌──────────────────┐       ┌──────────────────┐       ┌──────────────────┐
│   dim_customer   │       │   dim_loan       │       │   fact_account  │
├──────────────────┤       ├──────────────────┤       ├──────────────────┤
│ customer_id (PK) │◄──────│ customer_id (FK)│       │ account_id (PK) │
│ dob              │       │ loan_id (PK)     │◄──────│ loan_id (FK)    │
│ gender           │       │ product_id       │       │ snapshot_date   │
│ income_level     │       │ loan_amount     │       │ balance         │
│ employment_type │       │ term_months     │       │ arrears_amount │
│ join_date       │       │ interest_rate   │       │ days_past_due   │
│ created_at      │       │ created_at     │       │ account_status │
│ updated_at      │       └──────────────────┘       │ payment_amount │
└──────────────────┘                                  │ updated_at     │
                                                          └──────────────────┘
                                        │                    │
                                        │                    │
                                        ▼                    ▼
                              ┌──────────────────┐ ┌──────────────────┐
                              │  dim_product     │ │  fact_nps       │
                              ├──────────────────┤ ├──────────────────┤
                              │ product_id (PK)  │ │ response_id (PK)│
                              │ product_name    │ │ loan_id (FK)    │
                              │ category        │ │ nps_score       │
                              │ brand            │ │ survey_date     │
                              │ condition       │ │ payment_delay  │
                              │ cost            │ │ support_issue   │
                              └──────────────────┘ │ phone_lock_issue│
                                                 └──────────────────┘
```

### Recommended dbt DAG for Monthly Reporting

```yaml
# dbt Models DAG Structure

sources:
  - name: credit_snapshots
    description: Monthly credit portfolio snapshots
  - name: nps_surveys
    description: NPS survey responses
  - name: customer_demographics
    description: Customer master data

staging models:
  - stg_credit_accounts
    description: Clean and standardize credit data
    columns: LOAN_ID, CUSTOMER_ID, BALANCE, ARREARS, DPD, STATUS
  
  - stg_customer_master
    description: Customer demographic data
    columns: CUSTOMER_ID, DOB, GENDER, INCOME, EMPLOYMENT
  
  - stg_nps_responses
    description: NPS survey data
    columns: LOAN_ID, NPS_SCORE, PAYMENT_DELAY, SUPPORT_ISSUE

intermediate models:
  - int_customer_age_band
    description: Calculate age bands from DOB
    columns: CUSTOMER_ID, AGE, AGE_BAND
  
  - int_income_band
    description: Calculate income bands
    columns: CUSTOMER_ID, AVG_MONTHLY_INCOME, INCOME_BAND
  
  - int_account_metrics
    description: Account-level metrics
    columns: LOAN_ID, DPD_30_FLAG, DPD_60_FLAG, DPD_90_FLAG, WRITE_OFF_FLAG

fact models:
  - fct_portfolio_summary
    description: Monthly portfolio KPIs
    columns: SNAPSHOT_DATE, TOTAL_LOANS, TOTAL_BALANCE, WRITE_OFF_PCT, DPD_30_PCT
    metrics:
      - total_loan_count
      - total_balance
      - write_off_rate
      - dpd_30_rate
      - arrears_ratio
  
  - fct_nps_by_segment
    description: NPS analysis by credit performance
    columns: SNAPSHOT_DATE, ACCOUNT_STATUS, DPD_BAND, AVG_NPS
    metrics:
      - avg_nps_score
      - promoter_pct
      - detractor_pct

reporting models:
  - rpt_portfolio_health
    description: Dashboard-ready portfolio summary
    
  - rpt_customer_experience
    description: Credit performance × NPS correlation
```

### Key Design Principles

1. **Slowly Changing Dimensions**: Track customer demographic changes over time with valid_from/valid_to dates
2. **Point-in-Time Snapshots**: fact_account records tied to snapshot_date for historical accuracy
3. **Conform Dimensions**: Use standardized AGE_BAND and INCOME_BAND across all reporting
4. **Payment Tracking**: Add fact_payment table to track actual payments vs. expected
5. **Data Lineage**: dbt sources track input files with checksums for auditability

---

## Appendix: Methodology Notes

### Data Sources Used
1. **Credit Data Snapshots** (5 files):
   - Credit Data - 01-01-2025.csv (8,935 records)
   - Credit Data - 30-03-2025.csv (11,024 records)
   - Credit Data - 30-06-2025.csv (13,891 records)
   - Credit Data - 30-09-2025.csv (16,864 records)
   - Credit Data - 30-12-2025.csv (20,742 records)

2. **NPS Survey Data**: NPS Data.xlsx (4,129 responses)

3. **Customer Demographics**: Sales and Customer Data.xlsx
   - Gender: 14,896 valid records
   - DOB: 13,562 valid records  
   - Income: 11,885 valid records
   - Total merged: 35,663 customers

### Limitations
- Age Band and Income Band analysis NOW COMPLETE using customer demographics
- 44% of credit accounts still have unknown demographics - improve data capture
- PAYMENT_AMOUNT field is 99.86% empty, preventing payment pattern analysis
- ~3,532 NPS responses matched to credit data

### Assumptions Made
1. CUSTOMER_AGE represents account tenure (days since account creation), NOT customer age
2. Age Band derived from DOB in customer demographics, NOT from CUSTOMER_AGE
3. Income Band derived from: (Persons + Banks + Paybills) / Duration
4. Write Off rate includes both "Write Off" and "Lost Write Off" statuses
5. NPS Score = %Promoters - %Detractors (standard NPS methodology)
6. Arrears defined as BALANCE_DUE_STATUS = "Arrears"
7. Currency is KES (Kenyan Shilling)

---

