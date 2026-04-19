### MoPhones | Case Study: Data Analyst – Product

# Case Study

## Data Analyst – Product & Credit

```
Position: Data Analyst – Product
Time expectation: 72 hours
Submission: A slide deck (max 12 slides) with supporting analysis in a Jupyter notebook
```
## Our Mission

Mo is about empowering Africans with high-quality, premium refurbished phones, available for
everyone. We believe that quality mobile phones help create opportunity and the way to get them in
the hands of all Africans is through circular models. Our devices are sourced and refurbished
internationally and are high-quality, affordable and have a positive sustainability impact. We offer
them to consumers in plans that allow for micropayment so they really are ‘the smart choice’.

## Case Study Context

MoPhones offers smartphones to customers through installment-based credit plans and manages
these accounts throughout the repayment period. Customers typically make regular payments
toward their outstanding balances, and credit decisions and follow-ups play a key role in both
portfolio performance and customer experience.
You are provided with three datasets:

- **Credit portfolio snapshots** — point-in-time views taken at 1 Jan, 31 Mar, 30 Jun, 30 Sep, and
    31 Dec
- **Customer demographics** — including DOB, income fields, and employment duration
- **NPS survey responses** — linked to customer IDs
While MoPhones has systems in place to process payments and manage accounts, the company is
still developing its analytics and reporting capabilities. This case study focuses on analysing the
provided data to generate insights that support better credit monitoring, reporting, and
decision-making.
**Reference: Customer Data and Credit Data Datasets**

## Data Preparation

Before starting the analysis, derive the following fields:

1. **Age band** — Calculate age from DOB as at the reporting date. Group into: 18–25, 26–35,
    36–45, 46–55, 55+
2. **Average monthly income** — Sum all income-related columns and divide by Duration. Band
    into: Below 5,000 | 5,000–9,999 | 10,000–19,999 | 20,000–29,999 | 30,000–49,999 |
    50,000–99,999 | 100,000–149,999 | 150,000+
_State your assumptions clearly._

## Analysis Questions


### MoPhones | Case Study: Data Analyst – Product

Answer **all three** questions below. We care about clarity of thinking more than volume.
**Question 1: Portfolio Health (40%)**
Pick 3–5 metrics you would use to track credit portfolio performance over time. Show how they trend
across the snapshots and highlight one segment (age or income) where risk behaviour differs
meaningfully from the portfolio average. Explain why this matters operationally.
**Question 2: Credit Outcomes × Customer Experience (35%)**
Using the NPS data, explore whether there is a relationship between credit performance (e.g. arrears,
default, account status) and customer satisfaction. Where do you see tension between collections
effectiveness and customer experience? Recommend one concrete action.
**Question 3: Data Quality & Recommendations (25%)**
What limitations did you encounter in the data? What is missing, inconsistent, or ambiguous? Propose
2–3 specific improvements to how MoPhones captures or structures credit data to make ongoing
monitoring easier.

## Evaluation Criteria

```
Criteria What good looks like
Analytical judgement You pick the right metrics and cuts, not every possible one
Clarity A non-technical stakeholder (e.g. CCO) can follow your deck
Assumptions & limitations You are honest about what the data can and cannot tell you
Recommendations Practical, specific, and tied to evidence in the data
```
## Optional Bonus

_Only attempt this if you complete the above within the time budget._
Sketch a simple data model (ERD or dbt DAG diagram) showing how you would structure these
datasets for repeatable reporting. A diagram with brief annotations is sufficient — no working code is
required.

## What We Want to Test

- Ability to make progress without complete information
- Ability to prioritise what matters most
- Analytical proficiency and judgement
- Individual contribution potential
_Good luck! We look forward to reviewing your work._


