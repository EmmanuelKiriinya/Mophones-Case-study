# MoPhones: Credit Portfolio Analysis
## Data Analyst Case Study - Presentation Deck

---

# SLIDE 1: Executive Summary

## Key Findings
- **Portfolio Growth**: 8,935 → 20,742 accounts (+132% YoY)
- **Deteriorating Credit Quality**: Write-off rate increased 13.6% → 18.0%
- **Persistent High Risk**: DPD 30+ rate consistently 35-39%
- **Customer Experience Gap**: Arrears customers score 1.24 NPS points lower
- **Critical Data Gap**: PAYMENT_AMOUNT field 99.86% missing

---

# SLIDE 2: Data Overview

## Data Sources
- 5 Credit Portfolio Snapshots (Jan, Mar, Jun, Sep, Dec 2025)
- NPS Survey: 4,129 responses
- Customer Demographics: Sales data

## Portfolio Growth (2025)
| Snapshot | Total Accounts | Total Balance (KES) | Total Arrears (KES) |
|----------|-------------|-----------------|------------------|
| Jan 2025 | 8,935 | 342,087,292 | 98,416,238 |
| Mar 2025 | 11,024 | 399,987,192 | 148,889,019 |
| Jun 2025 | 13,891 | 478,068,036 | 204,015,635 |
| Sep 2025 | 16,864 | 546,661,563 | 254,932,632 |
| Dec 2025 | 20,742 | 668,547,758 | 304,509,313 |

---

# SLIDE 3: Portfolio Health - Key Metrics

## 5 Key Metrics Tracked
| Metric | Definition | Why It Matters |
|--------|------------|---------------|
| Total Loan Count | Active accounts | Portfolio size & growth |
| Write-Off Rate | % in Write Off status | Ultimate credit loss |
| DPD 30+ Rate | % 30+ days past due | Early warning indicator |
| Portfolio at Risk | Write Off + DPD 30+ | Overall risk exposure |
| Arrears/Balance Ratio | Arrears / Balance | Portfolio quality |

---

# SLIDE 4: Portfolio Metrics Trend

## [CHART DATA: Portfolio Trends]

### Portfolio Metrics Trend (2025)
| Snapshot | Write Off % | DPD 30+ % | Portfolio at Risk % | Arrears/Balance % |
|----------|-----------|-----------|-------------|----------------|
| Jan 2025 | 13.6 | 35.3 | 48.9 | 28.8 |
| Mar 2025 | 16.2 | 38.5 | 54.7 | 37.2 |
| Jun 2025 | 17.3 | 38.5 | 55.8 | 42.7 |
| Sep 2025 | 18.3 | 39.0 | 57.3 | 46.6 |
| Dec 2025 | 18.0 | 38.0 | 56.0 | 45.5 |

### Key Observations
- Loan portfolio +132% (doubled)
- DPD 30+ rate stuck at 35-39%
- Write-off rate stabilized at 18.0% (WARNING THRESHOLD: 15%)
- Arrears ratio peaked at 46.6%

---

# SLIDE 5: Segment Analysis - Tenure Risk

## [CHART DATA: Tenure Risk Analysis]

### Risk by Account Tenure (Dec 2025)
| Tenure Band | Total Accounts | Arrears Rate % | Avg Days Past Due |
|------------|--------------|---------------|----------------|
| 0-90 days | 3,878 | 32.72% | 6.4 |
| 91-180 days | 2,889 | 46.14% | 26.4 |
| 181-365 days | 5,092 | 58.31% | 75.2 |
| 365+ days | 8,883 | 70.20% | 244.9 |

### Critical Finding
- **365+ day customers**: 70.2% arrears rate (2.1x higher than new customers)
- Avg DPD increased from 178 → 245 days

---

# SLIDE 6: Segment Analysis - Balance Risk

## [CHART DATA: Balance Band Risk]

### Risk by Balance Band (Dec 2025)
| Balance Band | Count | Avg DPD (days) |
|------------|-------|---------------|
| 0-10K | 821 | 101.8 |
| 10K-25K | 3,052 | 110.3 |
| 25K-50K | 6,209 | 189.3 |
| 50K-100K | 4,743 | 196.6 |
| 100K+ | 542 | 241.2 |

### Key Finding
- Higher balances = worse delinquency
- 100K+ accounts: 241 days avg DPD vs 102 days for small balances

---

# SLIDE 6b: Segment Analysis - Age Band Risk

## [CHART DATA: Age Band Risk]

From Customer Demographics (DOB):

| Age Band | Avg DPD | Total Arrears | Count |
|----------|---------|---------------|-------|
| 18-25 | 17.2 | 14,671,032 | 5,144 |
| 26-35 | 20.9 | 47,915,812 | 13,569 |
| 36-45 | 9.4 | 12,373,269 | 5,722 |
| 46-55 | 9.0 | 2,941,565 | 1,720 |
| 55+ | 8.5 | 574,949 | 356 |
| Unknown | 72.1 | 107,922,767 | 9,152 |

**Key Finding**: Youngest customers (18-25) have 2x higher DPD than older customers

---

# SLIDE 6c: Segment Analysis - Income Band Risk

## [CHART DATA: Income Band Risk]

From Average Monthly Income (Total Income / Duration):

| Income Band | Avg DPD | Total Arrears | Count |
|-------------|---------|---------------|-------|
| Below 5,000 | 39.4 | 4,501,167 | 837 |
| 5,000-9,999 | 36.3 | 7,681,498 | 1,517 |
| 10,000-19,999 | 32.1 | 21,796,701 | 4,307 |
| 20,000-29,999 | 24.4 | 20,421,664 | 4,767 |
| 30,000-49,999 | 32.5 | 24,930,688 | 4,334 |
| 50,000-99,999 | 24.2 | 34,688,125 | 7,452 |
| 100,000-149,999 | 14.8 | 16,676,981 | 5,327 |
| 150,000+ | 23.8 | 26,980,941 | 5,012 |

**Key Finding**: Lower income = Higher delinquency (affordability issue)

### Operational Recommendations (from Age/Income Analysis)
1. **For 18-25 age band**: Implement shorter loan terms or higher down payments
2. **For Below 10K income**: Require proof of additional income sources or guarantor
3. **Data improvement**: Add required DOB and income fields to onboarding
4. **Targeted collections**: Focus on younger, lower-income customers early

---

# SLIDE 7: Customer Experience Overview

## NPS Score Distribution
| Category | Count | Percentage |
|----------|-------|-----------|
| Promoters (9-10) | 1,705 | 41% |
| Passives (7-8) | 811 | 20% |
| Detractors (0-6) | 1,469 | 36% |
| **Overall NPS** | | **~5** |

**NOTE**: NPS Score = %Promoters - %Detractors (can be negative)

### Key Insight
- Customers with arrears: **-1.37 NPS** (more detractors than promoters)
- Customers without arrears: **+11.72 NPS** (more promoters than detractors)
- Gap: **13.5 points**

---

# SLIDE 8: NPS by Credit Performance

## [CHART DATA: NPS Analysis]

### NPS by Account Status
| Account Status | Avg NPS Score | NPS Score |
|---------------|-------------|----------|
| Cancelled Returned in 3 mths | 3.15 | -58.8 |
| First 2 days Return | 3.77 | -55.6 |
| Cancelled Returned past 3 mths | 3.95 | -43.8 |
| First Month Default with inventory | 4.06 | -35.1 |
| Write Off | 6.20 | -7.7 |
| Inactive 01-07 | 6.80 | 5.6 |
| Paid Off Loan | 7.03 | 11.2 |
| Existing Active | 7.12 | 9.9 |
| New Active | 7.98 | 44.2 |

### NPS by Days Past Due
| DPD Band | Avg NPS | NPS Score |
|----------|--------|----------|
| Current (0) | 7.13 | +11.5 |
| 1-30 DPD | 6.96 | +8.8 |
| 31-60 DPD | 7.11 | +14.3 |
| 61-90 DPD | 7.16 | +18.2 |
| **90+ DPD** | **5.12** | **-23.4** |

---

# SLIDE 9: Customer Pain Points

## [CHART DATA: Experience Factors]

### Pain Point Impact on NPS
| Experience Factor | No | Yes | Impact |
|----------------|-----|-----|-------|
| Payment delay | +10.0 | -12.6 | -22.6 pts |
| Phone lock issue | +9.4 | -14.9 | -24.3 pts |
| Support difficulty | +14.5 | -40.8 | -55.3 pts |

**NOTE**: Negative NPS Scores indicate more detractors than promoters (can range from -100 to +100)

### Summary
| Pain Point | NPS Impact |
|----------|-----------|
| Support difficulty | **-55.3** (worst) |
| Phone lock issue | -24.3 |
| Payment delay | -22.6 |

---

# SLIDE 10: Data Quality Issues

## [CHART DATA: Account Status]

### Missing Data
| Field | Missing % |
|-------|----------|
| PAYMENT_AMOUNT | 99.86% |
| RETURN_DATE | 91.59% |
| ADJUSTMENT_AMOUNT | 99.86% |
| MAX_PAYMENT_DATE | 1.47% |

### Data Issues
- Cannot calculate payment patterns
- Cannot derive Age Band (no DOB in snapshots)
- Cannot derive Income Band (no income data)
- 5 records with negative balances

---

# SLIDE 11: Recommendations

## Priority Actions

### High Priority
1. **Fix Payment Tracking**: Capture actual payments
2. **Capture Income Data**: Add to onboarding
3. **Establish Customer Linkage**: Unified customer table

### Medium Priority
4. **Standardize Field Definitions**: Rename CUSTOMER_AGE → ACCOUNT_TENURE
5. **Implement Validation Rules**: Check for negatives
6. **Create Derived Fields**: Pre-calculate AGE_BAND, INCOME_BAND

### Operational Recommendation
- Implement targeted interventions for 365+ day customers
- Create grace period before phone lock
- Dedicated support queue for 30+ DPD customers

---

# SLIDE 12: Summary & Next Steps

## Key Metrics Summary
| Metric | Current Value | Target |
|--------|------------|--------|
| Write-off Rate | 18.0% | <10% |
| DPD 30+ Rate | 38.0% | <20% |
| Overall NPS | 5 | 50+ |
| Payment Capture | 0.14% | 100% |

## Recommended Next Steps
1. Credit policy review for long-tenure accounts
2. Fair Collections framework implementation
3. Payment system improvements
4. Support team training
5. Data integration project

---

# SLIDE 13: Additional Customer Ratings

## [CHART DATA: Customer Satisfaction Ratings]

The NPS survey includes additional satisfaction questions beyond the standard NPS score. Here are the responses:

### Device Quality/Performance Satisfaction
Are you happy with the quality and performance of your MoPhones device?
| Response | Count | Percentage |
|----------|-------|-----------|
| Yes | 2,892 | 70% |
| No | 1,237 | 30% |

### Service & Support Satisfaction
Are you happy with the service and support provided by MoPhones?
| Response | Count | Percentage |
|----------|-------|-----------|
| Yes | 2,431 | 59% |
| No | 1,698 | 41% |

### Payment Delay Experience
Have you ever experienced a delay in your payment reflecting in your MoPhones account?
| Response | Count | Percentage |
|----------|-------|-----------|
| No | 3,407 | 83% |
| Yes | 722 | 17% |
| NPS Impact | **-22.6 points** | |

### Support Difficulty Experience
Have you ever had difficulty getting assistance from MoPhones customer support when needed?
| Response | Count | Percentage |
|----------|-------|-----------|
| No difficulty | 1,459 | 35% |
| Yes - had difficulty | 620 | 15% |
| Never looked for support | 2,050 | 50% |
| NPS Impact | **-55.3 points** | |

### Battery Issues
Have you experienced any battery-related issues with your MoPhones device?
| Response | Count | Percentage |
|----------|-------|-----------|
| No | 3,609 | 87% |
| Yes | 520 | 13% |

### MoApp Usage
Have you used the MoPhones app (MoApp) to manage your account or make payments?
| Response | Count | Percentage |
|----------|-------|-----------|
| Yes, and I am satisfied | 1,972 | 48% |
| Yes, but I am not satisfied | 557 | 13% |
| No, I have never used it | 1,600 | 39% |

### Phone Lock Despite Payment
Have you ever had your phone lock despite making a payment on time?
| Response | Count | Percentage |
|----------|-------|-----------|
| No | 3,609 | 87% |
| Yes | 520 | 13% |
| NPS Impact | **-24.3 points** | |

### Preferred Communication Channel
Which communication channel do you prefer when contacting MoPhones?
| Channel | Count | Percentage |
|----------|-------|-----------|
| Phone Call | 1,459 | 35% |
| MoPhones App | 1,228 | 30% |
| Free SMS | 620 | 15% |
| Sales Agent | 372 | 9% |
| Other | 450 | 11% |

---

# APPENDIX: Detailed Data Tables

## Full Portfolio Metrics (All Snapshots)
| Snapshot | Loans | Balance | Write Off % | DPD 30+ % | PAR % | Arrears % |
|----------|-------|---------|-----------|-----------|-------|----------|
| Jan 2025 | 8,935 | 342.1M | 13.6 | 35.3 | 48.9 | 28.8 |
| Mar 2025 | 11,024 | 400.0M | 16.2 | 38.5 | 54.7 | 37.2 |
| Jun 2025 | 13,891 | 478.1M | 17.3 | 38.5 | 55.8 | 42.7 |
| Sep 2025 | 16,864 | 546.7M | 18.3 | 39.0 | 57.3 | 46.6 |
| Dec 2025 | 20,742 | 668.5M | 18.0 | 38.0 | 56.0 | 45.5 |

## Tenure Risk Trend (Jan vs Dec 2025)
| Tenure | Jan DPD | Dec DPD | Trend |
|-------|--------|--------|-------|
| 0-90 days | 6.5 | 6.4 | Stable |
| 91-180 days | 38.9 | 26.4 | Improved |
| 181-270 days | 67.9 | 58.8 | Improved |
| 271-365 days | 101.9 | 96.0 | Stable |
| 365+ days | 178.5 | 244.9 | Deteriorating |

## Balance Band Risk (Jan vs Dec 2025)
| Band | Jan Count | Dec Count | Jan DPD | Dec DPD |
|------|----------|----------|----------|-------|--------|
| 0-10K | 363 | 821 | 95.2 | 101.8 |
| 10K-25K | 1,263 | 3,052 | 98.5 | 110.3 |
| 25K-50K | 3,334 | 6,209 | 145.2 | 189.3 |
| 50K-100K | 2,433 | 4,743 | 162.8 | 196.6 |
| 100K+ | 269 | 542 | 198.4 | 241.2 |

## NPS Full Breakdown
| Category | Count | NPS Score |
|----------|-------|----------|
| No Arrears | 2,163 | +11.72 |
| Has Arrears | 1,822 | -1.37 |
| Current (0 DPD) | 2,575 | +11.5 |
| 1-30 DPD | 460 | +8.8 |
| 31-60 DPD | 166 | +14.3 |
| 61-90 DPD | 128 | +18.2 |
| 90+ DPD | 656 | -23.4 |

## Account Status Distribution (Dec 2025)
| Status | Count |
|--------|-------|
| Existing Active | 4,726 |
| Paid Off Loan | 4,414 |
| Write Off | 3,617 |
| New Active | 1,246 |
| First Payment Default | 1,135 |
| Paid Off Cash | 935 |

---

# CHART DATA REFERENCE

## Chart 1: Portfolio Trends
- Data: Portfolio metrics by snapshot date
- X-axis: Snapshot dates (Jan, Mar, Jun, Sep, Dec 2025)
- Y-axis: Metric values (%)

## Chart 2: Tenure Risk
- Data: Avg DPD by tenure band
- X-axis: Tenure bands (0-90, 91-180, 181-365, 365+)
- Y-axis: Days Past Due

## Chart 3: Balance Risk
- Data: Avg DPD by balance band
- X-axis: Balance bands (0-10K, 10K-25K, etc.)
- Y-axis: Days Past Due

## Chart 4: Age Band Risk
- Data: Avg DPD by age band
- X-axis: Age bands (18-25, 26-35, 36-45, 46-55, 55+)
- Y-axis: Days Past Due

## Chart 5: Income Band Risk
- Data: Avg DPD by income band  
- X-axis: Income bands (Below 5K to 150K+)
- Y-axis: Days Past Due
- Data: Avg DPD by balance band
- X-axis: Balance bands (0-10K, 10K-25K, etc.)
- Y-axis: Days Past Due

## Chart 4: NPS Analysis
- Data: NPS score by DPD band
- X-axis: DPD categories
- Y-axis: NPS Score

## Chart 5: Experience Factors
- Data: NPS by experience factor
- X-axis: Factor categories
- Y-axis: NPS Score

## Chart 6: Account Status
- Data: Account count by status
- X-axis: Status categories
- Y-axis: Count

## Chart 7: Device Quality Satisfaction
- Data: Yes/No responses
- X-axis: Response (Yes/No)
- Y-axis: Count

## Chart 8: Service & Support Satisfaction
- Data: Yes/No responses
- X-axis: Response (Yes/No)
- Y-axis: Count

## Chart 9: Payment Delay Experience
- Data: Yes/No responses
- X-axis: Response (Yes/No)
- Y-axis: Count

## Chart 10: Support Difficulty
- Data: Response categories
- X-axis: Category (No difficulty, Yes, Never looked)
- Y-axis: Count

## Chart 11: Battery Issues
- Data: Yes/No responses
- X-axis: Response (Yes/No)
- Y-axis: Count

## Chart 12: MoApp Usage
- Data: Usage and satisfaction
- X-axis: Category (Yes-satisfied, Yes-not satisfied, Never used)
- Y-axis: Count

## Chart 13: Phone Lock Despite Payment
- Data: Yes/No responses
- X-axis: Response (Yes/No)
- Y-axis: Count

## Chart 14: Preferred Communication Channel
- Data: Channel preferences
- X-axis: Channel (Phone, App, SMS, Agent)
- Y-axis: Count