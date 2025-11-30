# Dimensional Data Model Design for ROLLER Salesforce Data Warehouse
## Phase 1: MQL Tracking & Stage 1/2 Sales Volume

**Version:** 1.0
**Date:** November 28, 2025
**Audience:** Data Engineers, Data Architects, Analytics Team

---

## Table of Contents

1. [Executive Summary](#1-executive-summary)
2. [Requirements Summary](#2-requirements-summary)
3. [Dimensional Modeling Approach](#3-dimensional-modeling-approach)
4. [Data Architecture Overview](#4-data-architecture-overview)
5. [Fact Tables Design](#5-fact-tables-design)
6. [Dimension Tables Design](#6-dimension-tables-design)
7. [Slowly Changing Dimensions (SCD) Strategy](#7-slowly-changing-dimensions-scd-strategy)
8. [Snapshot Strategy for Trending](#8-snapshot-strategy-for-trending)
9. [Data Lineage & ETL Flow](#9-data-lineage--etl-flow)
10. [Data Quality Framework](#10-data-quality-framework)
11. [Implementation Roadmap](#11-implementation-roadmap)
12. [Appendix](#12-appendix)

---

## 1. Executive Summary

This document outlines a **robust, scalable dimensional data model** for ROLLER's Salesforce data in BigQuery, specifically designed to support Phase 1 KPIs:

- **Daily snapshots of MQL** (Marketing Qualified Leads)
- **Daily snapshots of inbound and outbound pipelines**
- **Sales Volume tracking for Stage 1 (Discovery) and Stage 2 (Qualified)**

### Key Design Principles

1. **Industry Best Practice:** Follows Ralph Kimball's dimensional modeling methodology
2. **Separate Fact Tables:** Distinct fact tables for Lead and Opportunity processes
3. **Conformed Dimensions:** Shared dimensions across fact tables for consistent reporting
4. **Snapshot Architecture:** Daily snapshots enable point-in-time trending analysis
5. **MEDDICC as Degenerate Dimensions:** Performance-optimized approach
6. **Future-Proof:** Designed for all 7 sales stages (S1-S7), Phase 1 focuses on S1-S2

---

## 2. Requirements Summary

### Phase 1 Deliverables

| Requirement | Description | Data Source |
|-------------|-------------|-------------|
| **MQL Tracking** | Daily snapshots of Marketing Qualified Leads with trending | Lead, LeadHistory |
| **Inbound Pipeline** | Track inbound-sourced opportunities by stage | Opportunity, OpportunityHistory, Campaign |
| **Outbound Pipeline** | Track outbound-sourced opportunities by stage | Opportunity, OpportunityHistory |
| **Stage 1 Volume** | Daily counts and amounts in S1 (Discovery) | Opportunity, OpportunityHistory |
| **Stage 2 Volume** | Daily counts and amounts in S2 (Qualified) | Opportunity, OpportunityHistory |

### Confirmed Design Decisions

✅ **Separate fact tables** for Lead and Opportunity (industry best practice)
✅ **Daily snapshots** for trending analysis
✅ **All 7 stages** modeled from the start (future-proof)
✅ **MEDDICC fields** as degenerate dimensions
✅ **Salesforce-only data** (no external tool integration in Phase 1)
✅ **No DocuSign** tracking (excluded)

---

## 3. Dimensional Modeling Approach

### 3.1 Kimball Methodology

We follow **Ralph Kimball's dimensional modeling** approach, which is the industry standard for data warehousing:

**Core Principles:**
- **One fact table per business process**
- **Star schema** (fact table surrounded by dimension tables)
- **Conformed dimensions** (shared across multiple fact tables)
- **Slowly Changing Dimensions (SCD)** for historical tracking

### 3.2 Business Processes Identified

| Business Process | Fact Table | Grain | Update Frequency |
|------------------|-----------|-------|------------------|
| **Lead Management** | `fact_lead_snapshot` | One row per lead per day | Daily |
| **Lead Status Changes** | `fact_lead_history` | One row per status change event | Real-time/Batch |
| **Opportunity Pipeline** | `fact_opportunity_snapshot` | One row per opportunity per day | Daily |
| **Opportunity Stage Progression** | `fact_opportunity_stage_history` | One row per stage change event | Real-time/Batch |

### 3.3 Conformed Dimensions

These dimensions are **shared** across multiple fact tables:

- `dim_date` - Calendar dimension
- `dim_account` - Customer/prospect companies (SCD Type 2)
- `dim_user` - Salesforce users (AEs, SDRs, BDRs, managers) (SCD Type 2)
- `dim_campaign` - Marketing campaigns
- `dim_record_type` - Record types for segmentation
- `dim_product` - Product catalog

---

## 4. Data Architecture Overview

### 4.1 Layered Architecture

```
┌─────────────────────────────────────────────────────────────────┐
│  LAYER 1: RAW / STAGING (BigQuery Dataset: salesforce_raw)     │
│  - Exact replica of Salesforce objects                          │
│  - Append-only with extract timestamps                          │
│  - No transformations                                            │
│  Tables: raw_sf_lead, raw_sf_opportunity, raw_sf_account, etc.  │
└─────────────────────────────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│  LAYER 2: CLEANSED (BigQuery Dataset: salesforce_cleansed)      │
│  - Data quality rules applied                                    │
│  - Standardized formats, deduplication                           │
│  - Type conversions, null handling                               │
│  Tables: cleansed_lead, cleansed_opportunity, etc.               │
└─────────────────────────────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│  LAYER 3: DIMENSIONAL MODEL (BigQuery Dataset: salesforce_dw)   │
│  - Star schema: Fact + Dimension tables                          │
│  - SCD Type 2 for historical dimensions                          │
│  - Surrogate keys for dimension tables                           │
│  - Business logic applied                                        │
│  Tables: fact_*, dim_*                                           │
└─────────────────────────────────────────────────────────────────┘
                             │
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│  LAYER 4: ANALYTICS (BigQuery Dataset: salesforce_analytics)    │
│  - Pre-aggregated metrics and KPIs                               │
│  - Looker-friendly views                                         │
│  - Materialized views for performance                            │
│  Tables: agg_pipeline_by_stage, agg_mql_trending, etc.          │
└─────────────────────────────────────────────────────────────────┘
```

### 4.2 Star Schema Design

```
                    ┌─────────────────┐
                    │   dim_date      │
                    └─────────────────┘
                            │
                            │
       ┌────────────────────┼────────────────────┐
       │                    │                    │
┌──────────────┐   ┌───────────────────┐   ┌─────────────┐
│ dim_account  │───│ fact_lead_        │───│  dim_user   │
│ (SCD Type 2) │   │   snapshot        │   │(SCD Type 2) │
└──────────────┘   └───────────────────┘   └─────────────┘
                            │
                    ┌───────┴─────────┐
                    │                 │
              ┌─────────────┐   ┌──────────────┐
              │dim_campaign │   │dim_record_   │
              │             │   │    type      │
              └─────────────┘   └──────────────┘


                    ┌─────────────────┐
                    │   dim_date      │
                    └─────────────────┘
                            │
       ┌────────────────────┼────────────────────┐
       │                    │                    │
┌──────────────┐   ┌───────────────────┐   ┌─────────────┐
│ dim_account  │───│ fact_opportunity_ │───│  dim_user   │
│ (SCD Type 2) │   │   snapshot        │   │(SCD Type 2) │
└──────────────┘   └───────────────────┘   └─────────────┘
                            │
                    ┌───────┴────────────┐
                    │                    │
              ┌─────────────┐      ┌─────────────┐
              │dim_campaign │      │dim_product  │
              │             │      │             │
              └─────────────┘      └─────────────┘
```

---

## 5. Fact Tables Design

### 5.1 Fact Table: `fact_lead_snapshot`

**Purpose:** Daily snapshot of all leads for trending analysis

**Grain:** One row per lead per day

**Type:** Periodic Snapshot Fact Table

**Update Frequency:** Daily (run at EOD UTC)

#### Schema

| Column Name | Data Type | Description | Source |
|-------------|-----------|-------------|--------|
| **snapshot_date** | DATE | The snapshot date (PK1) | Process date |
| **lead_key** | STRING | Lead ID (PK2) | Lead.Id |
| **date_key** | INT64 | Foreign key to dim_date | Derived |
| **account_key** | INT64 | FK to dim_account (SCD) | Account__c or created from Company |
| **owner_key** | INT64 | FK to dim_user (SCD) | OwnerId |
| **assigned_ae_key** | INT64 | FK to dim_user (SCD) | Assigned_AE__c |
| **record_type_key** | INT64 | FK to dim_record_type | RecordTypeId |
| **lead_status** | STRING | Current lead status | Status |
| **lead_source** | STRING | Original lead source | LeadSource |
| **latest_lead_source** | STRING | Most recent lead source | Latest_Lead_Source__c |
| **hs_lifecycle_stage** | STRING | HubSpot lifecycle stage | HS_Lifecycle_Stage__c |
| **hs_lead_status** | STRING | HubSpot lead status | HS_Lead_Status__c |
| **vertical** | STRING | Experience category | Vertical_2025__c |
| **sub_vertical** | STRING | Sub vertical | Sub_Vertical_2025__c |
| **theater** | STRING | Theater (APAC/EMEA/AMER) | Theater__c (defaults to 'AMER' if NULL) |
| **internal_region** | STRING | Region | Internal_Region__c |
| **internal_sub_region** | STRING | Sub-region | Internal_Sub_Region__c |
| **annual_revenue_range** | STRING | Revenue range | Annual_Revenue__c |
| **employee_range** | STRING | Employee count range | No_Of_Employees__c |
| **is_converted** | BOOLEAN | Converted to opportunity | ConvertedOpportunityId IS NOT NULL |
| **converted_opportunity_id** | STRING | Converted opportunity | ConvertedOpportunityId |
| **converted_account_id** | STRING | Converted account | ConvertedAccountId |
| **converted_date** | DATE | Date converted | ConvertedDate |
| **is_mql** | BOOLEAN | Is MQL? | Derived logic (see Section 12.1) |
| **mql_date** | DATE | Date became MQL | CreatedDate (truncated to month) |
| **is_inbound** | BOOLEAN | Inbound sourced | Inbound_Outbound_Partner__c = 'Inbound' |
| **is_outbound** | BOOLEAN | Outbound sourced | Inbound_Outbound_Partner__c = 'Outbound' |
| **source_mapped** | STRING | Source classification | Derived (Inbound/Outbound/Partner/Not MQL) |
| **channel_mapped** | STRING | Marketing channel | Derived from HS_Latest_Source__c |
| **priority** | STRING | Lead priority | Priority__c |
| **dq_reason** | STRING | Disqualification reason | DQ_Reason__c |
| **nurture_reason** | STRING | Nurture reason | Nurture_Reason__c |
| **lead_created_date** | DATE | Lead creation date | CreatedDate |
| **days_in_current_status** | INT64 | Days in current status | Derived |
| **last_activity_date** | DATE | Last activity | LastActivityDate |
| **is_active** | BOOLEAN | Active lead (not closed) | Status NOT IN ('Closed', 'Disqualified') |

**Primary Key:** (`snapshot_date`, `lead_key`)

**Partitioning:** Partition by `snapshot_date` (daily partitions)

**Clustering:** Cluster by (`lead_status`, `vertical`, `theater`)

---

### 5.2 Fact Table: `fact_lead_history`

**Purpose:** Track all lead status changes for velocity metrics

**Grain:** One row per status change event

**Type:** Transaction Fact Table

**Update Frequency:** Real-time (CDC) or Hourly Batch

#### Schema

| Column Name | Data Type | Description | Source |
|-------------|-----------|-------------|--------|
| **lead_history_key** | STRING | Unique ID (PK) | LeadHistory.Id |
| **lead_key** | STRING | Lead ID | LeadHistory.LeadId |
| **date_key** | INT64 | FK to dim_date | From CreatedDate |
| **owner_key** | INT64 | FK to dim_user | Lead.OwnerId at time of change |
| **changed_by_key** | INT64 | FK to dim_user | LeadHistory.CreatedById |
| **change_timestamp** | TIMESTAMP | When status changed | LeadHistory.CreatedDate |
| **change_date** | DATE | Date of change | DATE(CreatedDate) |
| **field_changed** | STRING | Field that changed | LeadHistory.Field |
| **old_status** | STRING | Previous status | LeadHistory.OldValue (if Field='Status') |
| **new_status** | STRING | New status | LeadHistory.NewValue (if Field='Status') |
| **old_value** | STRING | Previous value (generic) | LeadHistory.OldValue |
| **new_value** | STRING | New value (generic) | LeadHistory.NewValue |
| **data_type** | STRING | Data type of field | LeadHistory.DataType |
| **is_status_change** | BOOLEAN | TRUE if status change | Field = 'Status' |
| **is_owner_change** | BOOLEAN | TRUE if owner change | Field = 'Owner' |
| **sequence_number** | INT64 | Change sequence per lead | ROW_NUMBER() OVER (PARTITION BY lead_key ORDER BY change_timestamp) |

**Primary Key:** `lead_history_key`

**Partitioning:** Partition by `change_date` (daily partitions)

**Clustering:** Cluster by (`lead_key`, `field_changed`, `is_status_change`)

---

### 5.3 Fact Table: `fact_opportunity_snapshot`

**Purpose:** Daily snapshot of all opportunities for pipeline trending

**Grain:** One row per opportunity per day

**Type:** Periodic Snapshot Fact Table

**Update Frequency:** Daily (run at EOD UTC)

#### Schema

| Column Name | Data Type | Description | Source |
|-------------|-----------|-------------|--------|
| **snapshot_date** | DATE | The snapshot date (PK1) | Process date |
| **opportunity_key** | STRING | Opportunity ID (PK2) | Opportunity.Id |
| **date_key** | INT64 | FK to dim_date | Derived |
| **account_key** | INT64 | FK to dim_account (SCD) | AccountId |
| **owner_key** | INT64 | FK to dim_user (SCD - AE) | OwnerId |
| **bdr_key** | INT64 | FK to dim_user (SCD - BDR/SDR) | BDR__c |
| **record_type_key** | INT64 | FK to dim_record_type | RecordTypeId |
| **campaign_key** | INT64 | FK to dim_campaign | CampaignId |
| **stage_name** | STRING | Current stage (S1-S7 or Closed) | StageName |
| **stage_entered_date** | DATE | When entered current stage | Derived from OpportunityHistory |
| **days_in_current_stage** | INT64 | Days in current stage | snapshot_date - stage_entered_date |
| **opportunity_name** | STRING | Opportunity name | Name |
| **opportunity_type** | STRING | Type (New, Renewal, Upsell) | Type__c |
| **opportunity_sub_type** | STRING | Sub type | Sub_Type__c |
| **amount** | NUMERIC | Deal amount | Amount |
| **s2_piped_acv** | NUMERIC | S2 Pipeline ACV (primary pipeline value) | First_Pipeline_ACV__c |
| **expected_revenue** | NUMERIC | Weighted amount | ExpectedRevenue |
| **probability** | NUMERIC | Win probability % | Probability |
| **close_date** | DATE | Forecasted close date | CloseDate |
| **original_close_date** | DATE | Initial close date forecast | Derived from OpportunityHistory (first CloseDate) |
| **close_date_changes** | INT64 | # of times close date changed | Count from OpportunityHistory |
| **forecast_category** | STRING | Forecast category | ForecastCategory |
| **is_closed** | BOOLEAN | Closed? | IsClosed |
| **is_won** | BOOLEAN | Won? | IsWon |
| **is_s2** | BOOLEAN | S2 qualified (pipeline) | Is_SQL__c |
| **vertical** | STRING | Vertical | Derived from Account |
| **sub_vertical** | STRING | Sub vertical | Derived from Account |
| **theater** | STRING | Theater (APAC/EMEA/AMER) | Derived from Internal_Region__c (defaults to 'AMER' if NULL) |
| **internal_region** | STRING | Region | Internal_Region__c |
| **internal_sub_region** | STRING | Sub-region | Internal_Sub__c |
| **lead_source** | STRING | Original lead source | LeadSource |
| **converting_lead_source** | STRING | Converting lead source | Converting_Lead_Source__c |
| **converting_marketing_channel** | STRING | Marketing channel | Converting_Marketing_Channel__c |
| **is_inbound** | BOOLEAN | Inbound sourced | Converting_Inbound__c |
| **is_outbound** | BOOLEAN | Outbound sourced | Converting_Outbound__c |
| **source_mapped** | STRING | Source classification | Derived (Inbound/Outbound/Partnerships) |
| **loss_reason** | STRING | Loss reason (if lost) | Loss_Reason__c |
| **incumbent_solution** | STRING | Competitor | Incumbent_Solution__c |
| **created_date** | DATE | Opportunity creation date | CreatedDate |
| **pipeline_date** | TIMESTAMP | S2 pipeline date (when reached Stage 2) | SQL_Date__c |
| **qualified_date** | TIMESTAMP | Qualified date | Qualified_Date__c |
| **days_in_pipeline** | INT64 | Days since creation | snapshot_date - created_date |
| **has_products** | BOOLEAN | Has line items | HasOpportunityLineItem |
| **product_count** | INT64 | # of products | Count from OpportunityLineItem |
| **total_product_value** | NUMERIC | Sum of line items | SUM(OpportunityLineItem.TotalPrice) |
| **next_step** | STRING | Next step | NextStep |
| **next_step_date** | DATE | Next step date | Next_Step_due_date__c |
| **is_active** | BOOLEAN | Active opp (not closed) | NOT IsClosed |
| **s1_status** | STRING | S1 status | S1_Status__c |
| ****MEDDICC Fields (Degenerate Dimensions)**:** |  |  |  |
| **meddicc_metrics** | STRING | (M) Metrics | Impact_Metrics__c |
| **meddicc_economic_buyer** | STRING | (E) Economic Buyer | E_Economic_Buyer__c |
| **meddicc_decision_criteria** | STRING | (D) Decision Criteria | Decision_Criteria__c |
| **meddicc_decision_process** | STRING | (D) Decision Process | Decision_Process_Notes__c |
| **meddicc_identify_pain** | STRING | (I) Pain/Gain | Pain_Gain__c |
| **meddicc_champion** | STRING | (C) Champion | C_Champion__c |
| **meddicc_competition** | STRING | (C) Competition | Competitor_s__c |
| **meddicc_completion_pct** | NUMERIC | % MEDDICC complete | Derived (count non-null / 7) |

**Primary Key:** (`snapshot_date`, `opportunity_key`)

**Partitioning:** Partition by `snapshot_date` (daily partitions)

**Clustering:** Cluster by (`stage_name`, `vertical`, `theater`, `is_active`)

**Filter Requirements:**
- For pipeline reporting: `is_s2 = TRUE` (S2 qualified opportunities only)
- For active pipeline: `is_closed = FALSE`
- For pipeline value: `s2_piped_acv > 0` and `pipeline_date IS NOT NULL`

---

### 5.4 Fact Table: `fact_opportunity_stage_history`

**Purpose:** Track all stage transitions for velocity and funnel analysis

**Grain:** One row per stage change event

**Type:** Transaction Fact Table

**Update Frequency:** Real-time (CDC) or Hourly Batch

#### Schema

| Column Name | Data Type | Description | Source |
|-------------|-----------|-------------|--------|
| **opportunity_history_key** | STRING | Unique ID (PK) | OpportunityHistory.Id |
| **opportunity_key** | STRING | Opportunity ID | OpportunityHistory.OpportunityId |
| **date_key** | INT64 | FK to dim_date | From CreatedDate |
| **owner_key** | INT64 | FK to dim_user | Opportunity.OwnerId at time |
| **changed_by_key** | INT64 | FK to dim_user | OpportunityHistory.CreatedById |
| **change_timestamp** | TIMESTAMP | When stage changed | OpportunityHistory.CreatedDate |
| **change_date** | DATE | Date of change | DATE(CreatedDate) |
| **from_stage** | STRING | Previous stage | Derived (previous StageName in sequence) |
| **to_stage** | STRING | New stage | OpportunityHistory.StageName |
| **stage_name** | STRING | New stage (same as to_stage) | OpportunityHistory.StageName |
| **amount** | NUMERIC | Amount at time of change | OpportunityHistory.Amount |
| **prev_amount** | NUMERIC | Previous amount | OpportunityHistory.PrevAmount |
| **amount_change** | NUMERIC | Change in amount | Amount - PrevAmount |
| **close_date** | DATE | Close date at time | OpportunityHistory.CloseDate |
| **prev_close_date** | DATE | Previous close date | OpportunityHistory.PrevCloseDate |
| **close_date_change_days** | INT64 | Days moved | close_date - prev_close_date |
| **probability** | NUMERIC | Probability at time | OpportunityHistory.Probability |
| **forecast_category** | STRING | Forecast category | OpportunityHistory.ForecastCategory |
| **is_stage_progression** | BOOLEAN | Forward movement | Stage order increased |
| **is_stage_regression** | BOOLEAN | Backward movement | Stage order decreased |
| **is_closed_won** | BOOLEAN | Moved to Closed Won | to_stage = 'Closed Won' |
| **is_closed_lost** | BOOLEAN | Moved to Closed Lost | to_stage = 'Closed Lost' |
| **stage_sequence_number** | INT64 | Stage change sequence | ROW_NUMBER() OVER (PARTITION BY opp_key ORDER BY change_timestamp) |
| **days_in_previous_stage** | INT64 | Duration in prior stage | Derived from previous record |

**Primary Key:** `opportunity_history_key`

**Partitioning:** Partition by `change_date` (daily partitions)

**Clustering:** Cluster by (`opportunity_key`, `stage_name`, `is_closed_won`)

---

## 6. Dimension Tables Design

### 6.1 Dimension: `dim_date`

**Purpose:** Calendar dimension for time-based reporting

**Type:** Type 0 (Static - pre-populated for 10 years)

**SCD Type:** N/A

#### Schema

| Column Name | Data Type | Description |
|-------------|-----------|-------------|
| **date_key** | INT64 | Surrogate key (YYYYMMDD format) - PK |
| **date_actual** | DATE | Actual date |
| **day_of_week** | INT64 | Day of week (1=Monday, 7=Sunday) |
| **day_of_week_name** | STRING | Day name (Monday, Tuesday, etc.) |
| **day_of_month** | INT64 | Day number (1-31) |
| **day_of_year** | INT64 | Day of year (1-365/366) |
| **week_of_year** | INT64 | ISO week number (1-53) |
| **month** | INT64 | Month number (1-12) |
| **month_name** | STRING | Month name (January, etc.) |
| **quarter** | INT64 | Quarter (1-4) |
| **year** | INT64 | Year (YYYY) |
| **year_month** | STRING | YYYY-MM |
| **year_quarter** | STRING | YYYY-Q# |
| **is_weekend** | BOOLEAN | Weekend flag |
| **is_holiday** | BOOLEAN | Holiday flag |
| **holiday_name** | STRING | Holiday name (if applicable) |
| **fiscal_year** | INT64 | Fiscal year |
| **fiscal_quarter** | INT64 | Fiscal quarter |
| **fiscal_month** | INT64 | Fiscal month |
| **is_current_day** | BOOLEAN | Today flag |
| **is_current_week** | BOOLEAN | Current week flag |
| **is_current_month** | BOOLEAN | Current month flag |
| **is_current_quarter** | BOOLEAN | Current quarter flag |
| **is_current_year** | BOOLEAN | Current year flag |

**Primary Key:** `date_key`

**Population Strategy:** Pre-populate 2020-01-01 to 2035-12-31

---

### 6.2 Dimension: `dim_account` (SCD Type 2)

**Purpose:** Customer/prospect company information

**SCD Type:** Type 2 (Track historical changes)

**Type 2 Trigger Fields:** Name, Vertical_2025__c, Sub_Vertical__c, Segment_New__c, Internal_Region__c, Account_Executive__c

#### Schema

| Column Name | Data Type | Description | Source |
|-------------|-----------|-------------|--------|
| **account_key** | INT64 | Surrogate key (PK) | Auto-generated |
| **account_id** | STRING | Salesforce Account ID | Account.Id |
| **account_name** | STRING | Company name | Account.Name |
| **account_type** | STRING | Account type | Account.Type |
| **record_type_key** | INT64 | FK to dim_record_type | Account.RecordTypeId |
| **parent_account_key** | INT64 | FK to parent account | Account.ParentId |
| **vertical** | STRING | Experience category | Vertical_2025__c |
| **sub_vertical** | STRING | Sub vertical | Sub_Vertical__c |
| **vertical_group** | STRING | Vertical group | Vertical_Group__c |
| **segment** | STRING | Segment | Segment_New__c |
| **gtm_grouping** | STRING | GTM grouping | GTM_Grouping__c |
| **internal_region** | STRING | Region | Internal_Region__c |
| **internal_sub_region** | STRING | Sub-region | Internal_Sub_Region__c |
| **theater** | STRING | Theater | Theater__c |
| **annual_revenue_range** | STRING | Revenue range | Annual_Revenue_Range__c |
| **employee_range** | STRING | Employee range | No_Of_Employees_Range__c |
| **industry** | STRING | Industry | Industry |
| **category** | STRING | Category | Category__c |
| **ownership_type** | STRING | Ownership type | Ownership_Type__c |
| **billing_country** | STRING | Country | BillingCountry |
| **billing_state** | STRING | State | BillingState |
| **billing_city** | STRING | City | BillingCity |
| **website** | STRING | Website | Website |
| **account_source** | STRING | Source | AccountSource |
| **account_owner_key** | INT64 | FK to dim_user | OwnerId |
| **account_executive_key** | INT64 | FK to dim_user | Account_Executive__c |
| **account_manager_key** | INT64 | FK to dim_user | Account_Manager__c |
| **bdr_key** | INT64 | FK to dim_user | BDR__c |
| **is_test_account** | BOOLEAN | Test account flag | Test_Account__c |
| **is_active_customer** | BOOLEAN | Active customer | Derived from Opportunities |
| **customer_since** | DATE | Customer since date | Customer_Since__c |
| **mrr** | NUMERIC | Monthly recurring revenue | MRR__c |
| **created_date** | DATE | Account creation date | CreatedDate |
| ****SCD Type 2 Columns**:** |  |  |  |
| **effective_start_date** | DATE | When this version became effective | Derived |
| **effective_end_date** | DATE | When this version ended (NULL = current) | Derived |
| **is_current** | BOOLEAN | Current version flag | TRUE for active version |
| **version_number** | INT64 | Version number | Incremental per account_id |
| **row_hash** | STRING | MD5 hash of Type 2 fields | For change detection |

**Primary Key:** `account_key`

**Natural Key:** `account_id`

**Indexes:**
- `account_id` (for lookups)
- `account_id, is_current` (for current version lookups)

---

### 6.3 Dimension: `dim_user` (SCD Type 2)

**Purpose:** Salesforce users (AEs, SDRs, BDRs, managers, etc.)

**SCD Type:** Type 2 (Track role/region changes)

**Type 2 Trigger Fields:** Name, Title, Department, Region__c, Sub_Region__c, UserRoleId, ManagerId, IsActive

#### Schema

| Column Name | Data Type | Description | Source |
|-------------|-----------|-------------|--------|
| **user_key** | INT64 | Surrogate key (PK) | Auto-generated |
| **user_id** | STRING | Salesforce User ID | User.Id |
| **username** | STRING | Username | User.Username |
| **user_name** | STRING | Full name | User.Name |
| **first_name** | STRING | First name | User.FirstName |
| **last_name** | STRING | Last name | User.LastName |
| **email** | STRING | Email | User.Email |
| **title** | STRING | Job title | User.Title |
| **department** | STRING | Department | User.Department |
| **division** | STRING | Division | User.Division |
| **user_role_key** | INT64 | FK to dim_user_role | User.UserRoleId |
| **manager_key** | INT64 | FK to dim_user (self-ref) | User.ManagerId |
| **region** | STRING | Region | Region__c |
| **sub_region** | STRING | Sub-region | Sub_Region__c |
| **user_type** | STRING | User type | User.UserType |
| **is_active** | BOOLEAN | Active user | User.IsActive |
| **created_date** | DATE | User creation date | User.CreatedDate |
| ****SCD Type 2 Columns**:** |  |  |  |
| **effective_start_date** | DATE | When this version became effective | Derived |
| **effective_end_date** | DATE | When this version ended (NULL = current) | Derived |
| **is_current** | BOOLEAN | Current version flag | TRUE for active version |
| **version_number** | INT64 | Version number | Incremental per user_id |
| **row_hash** | STRING | MD5 hash of Type 2 fields | For change detection |

**Primary Key:** `user_key`

**Natural Key:** `user_id`

---

### 6.4 Dimension: `dim_campaign`

**Purpose:** Marketing campaigns for attribution

**SCD Type:** Type 1 (Overwrite changes)

#### Schema

| Column Name | Data Type | Description | Source |
|-------------|-----------|-------------|--------|
| **campaign_key** | INT64 | Surrogate key (PK) | Auto-generated |
| **campaign_id** | STRING | Salesforce Campaign ID | Campaign.Id |
| **campaign_name** | STRING | Campaign name | Campaign.Name |
| **campaign_type** | STRING | Campaign type | Campaign.Type |
| **campaign_status** | STRING | Status | Campaign.Status |
| **parent_campaign_key** | INT64 | FK to parent campaign | Campaign.ParentId |
| **start_date** | DATE | Start date | Campaign.StartDate |
| **end_date** | DATE | End date | Campaign.EndDate |
| **is_active** | BOOLEAN | Active flag | Campaign.IsActive |
| **budgeted_cost** | NUMERIC | Budget | Campaign.BudgetedCost |
| **actual_cost** | NUMERIC | Actual cost | Campaign.ActualCost |
| **expected_revenue** | NUMERIC | Expected revenue | Campaign.ExpectedRevenue |
| **num_leads** | INT64 | Leads in campaign | Campaign.NumberOfLeads |
| **num_converted_leads** | INT64 | Converted leads | Campaign.NumberOfConvertedLeads |
| **num_opportunities** | INT64 | Opportunities | Campaign.NumberOfOpportunities |
| **num_won_opportunities** | INT64 | Won opportunities | Campaign.NumberOfWonOpportunities |
| **amount_won_opportunities** | NUMERIC | Won revenue | Campaign.AmountWonOpportunities |
| **created_date** | DATE | Creation date | Campaign.CreatedDate |
| **owner_key** | INT64 | FK to dim_user | Campaign.OwnerId |

**Primary Key:** `campaign_key`

**Natural Key:** `campaign_id`

---

### 6.5 Dimension: `dim_record_type`

**Purpose:** Record types for segmentation

**SCD Type:** Type 1 (Overwrite changes)

#### Schema

| Column Name | Data Type | Description | Source |
|-------------|-----------|-------------|--------|
| **record_type_key** | INT64 | Surrogate key (PK) | Auto-generated |
| **record_type_id** | STRING | Salesforce Record Type ID | RecordType.Id |
| **record_type_name** | STRING | Display name | RecordType.Name |
| **developer_name** | STRING | API name | RecordType.DeveloperName |
| **sobject_type** | STRING | Object type (Account, Opportunity, etc.) | RecordType.SobjectType |
| **description** | STRING | Description | RecordType.Description |
| **is_active** | BOOLEAN | Active flag | RecordType.IsActive |
| **namespace_prefix** | STRING | Namespace | RecordType.NamespacePrefix |

**Primary Key:** `record_type_key`

**Natural Key:** `record_type_id`

---

### 6.6 Dimension: `dim_product`

**Purpose:** Product catalog

**SCD Type:** Type 1 (Overwrite changes)

#### Schema

| Column Name | Data Type | Description | Source |
|-------------|-----------|-------------|--------|
| **product_key** | INT64 | Surrogate key (PK) | Auto-generated |
| **product_id** | STRING | Salesforce Product2 ID | Product2.Id |
| **product_name** | STRING | Product name | Product2.Name |
| **product_code** | STRING | Product code | Product2.ProductCode |
| **product_sku** | STRING | SKU | Product2.StockKeepingUnit |
| **product_family** | STRING | Product family | Product2.Family |
| **product_category** | STRING | Category | Category__c |
| **classification** | STRING | Classification | Classification__c |
| **charge_model** | STRING | Charge model | Charge_Model__c |
| **payment_type** | STRING | Payment type | Payment_Type__c |
| **lifecycle** | STRING | Lifecycle stage | Lifecycle__c |
| **is_active** | BOOLEAN | Active flag | Product2.IsActive |
| **is_legacy** | BOOLEAN | Legacy product | Legacy_Product__c |
| **is_renewal_sku** | BOOLEAN | Renewal SKU | Renewal_Sku__c |
| **description** | STRING | Description | Product2.Description |
| **name_customer_facing** | STRING | Customer-facing name | Name_Customer_Facing__c |
| **order_form_grouping** | STRING | Order form grouping | Order_Form_Grouping__c |
| **uom** | STRING | Unit of measure | UOM_Unit_Of_Measure__c |
| **create_tni_case** | BOOLEAN | Create TNI case | Create_TNI_Case__c |

**Primary Key:** `product_key`

**Natural Key:** `product_id`

---

### 6.7 Dimension: `dim_user_role`

**Purpose:** User role hierarchy

**SCD Type:** Type 1 (Overwrite changes)

#### Schema

| Column Name | Data Type | Description | Source |
|-------------|-----------|-------------|--------|
| **user_role_key** | INT64 | Surrogate key (PK) | Auto-generated |
| **user_role_id** | STRING | Salesforce UserRole ID | UserRole.Id |
| **role_name** | STRING | Role name | UserRole.Name |
| **developer_name** | STRING | API name | UserRole.DeveloperName |
| **parent_role_key** | INT64 | FK to parent role | UserRole.ParentRoleId |
| **role_path** | STRING | Full hierarchy path | Derived |
| **role_level** | INT64 | Hierarchy level | Derived |

**Primary Key:** `user_role_key`

**Natural Key:** `user_role_id`

---

## 7. Slowly Changing Dimensions (SCD) Strategy

### 7.1 SCD Type 2 Implementation

**Purpose:** Track historical changes to dimensional attributes

**Tables Using SCD Type 2:**
- `dim_account`
- `dim_user`

**Implementation Pattern:**

```sql
-- Example: dim_account SCD Type 2 structure

CREATE TABLE salesforce_dw.dim_account (
  account_key INT64 NOT NULL,                    -- Surrogate key (PK)
  account_id STRING NOT NULL,                     -- Natural key (Salesforce ID)
  account_name STRING,
  vertical STRING,
  sub_vertical STRING,
  segment STRING,
  internal_region STRING,
  -- ... other attributes

  -- SCD Type 2 columns
  effective_start_date DATE NOT NULL,
  effective_end_date DATE,                        -- NULL = current version
  is_current BOOLEAN NOT NULL,                    -- TRUE = current version
  version_number INT64 NOT NULL,                  -- Version counter
  row_hash STRING NOT NULL,                       -- MD5 hash for change detection

  -- Audit columns
  inserted_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP(),
  updated_timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP()
);
```

### 7.2 Type 2 Change Detection Logic

**Trigger Fields (dim_account):**
- account_name
- vertical (Vertical_2025__c)
- sub_vertical (Sub_Vertical__c)
- segment (Segment_New__c)
- internal_region (Internal_Region__c)
- account_executive_key (Account_Executive__c)

**Change Detection Process:**

1. **Calculate row_hash** for incoming record:
   ```sql
   MD5(CONCAT_WS('|',
       COALESCE(account_name, ''),
       COALESCE(vertical, ''),
       COALESCE(sub_vertical, ''),
       COALESCE(segment, ''),
       COALESCE(internal_region, ''),
       COALESCE(CAST(account_executive_key AS STRING), '')
   ))
   ```

2. **Compare with current version:**
   - If `row_hash` differs → Create new version
   - If `row_hash` matches → Update last_updated_timestamp only

3. **Insert new version:**
   - Close previous version: `UPDATE effective_end_date = CURRENT_DATE() - 1, is_current = FALSE`
   - Insert new version: `INSERT new row with effective_start_date = CURRENT_DATE(), is_current = TRUE, version_number += 1`

### 7.3 Querying SCD Type 2 Dimensions

**Get Current Version:**
```sql
SELECT *
FROM salesforce_dw.dim_account
WHERE is_current = TRUE
  AND account_id = 'abc123';
```

**Get Version at Point in Time:**
```sql
SELECT *
FROM salesforce_dw.dim_account
WHERE account_id = 'abc123'
  AND effective_start_date <= '2025-06-15'
  AND (effective_end_date >= '2025-06-15' OR effective_end_date IS NULL);
```

**Get All Versions (History):**
```sql
SELECT
  version_number,
  effective_start_date,
  effective_end_date,
  account_name,
  vertical,
  segment
FROM salesforce_dw.dim_account
WHERE account_id = 'abc123'
ORDER BY version_number;
```

---

## 8. Snapshot Strategy for Trending

### 8.1 Daily Snapshot Process

**Purpose:** Enable point-in-time trending and historical analysis

**Snapshot Tables:**
- `fact_lead_snapshot`
- `fact_opportunity_snapshot`

**Snapshot Frequency:** Daily (once per day)

**Snapshot Timing:** End of day (EOD) UTC (e.g., 11:59 PM UTC)

### 8.2 Snapshot Logic

**For fact_lead_snapshot:**

```sql
-- Pseudo-code for daily snapshot process
INSERT INTO salesforce_dw.fact_lead_snapshot (
  snapshot_date,
  lead_key,
  account_key,
  owner_key,
  lead_status,
  vertical,
  -- ... all other fields
)
SELECT
  CURRENT_DATE() AS snapshot_date,
  l.Id AS lead_key,
  a.account_key,                              -- Join to SCD Type 2 dim_account (current version)
  u.user_key AS owner_key,                    -- Join to SCD Type 2 dim_user (current version)
  l.Status AS lead_status,
  a.vertical,
  -- Theater mapping (for Leads, use Theater__c, default to AMER)
  COALESCE(l.Theater__c, 'AMER') AS theater,
  -- MQL logic (see Section 12.1 for complete logic)
  CASE
    WHEN l.Latest_Lead_Source__c IN ('Inbound/Webinar', 'Outbound - Webinar', 'Partner')
      THEN FALSE  -- Not MQL
    WHEN COALESCE(l.Inbound_Outbound_Partner__c, 'Inbound') = 'Inbound'
      AND COALESCE(l.Theater__c, 'AMER') IN ('APAC', 'EMEA', 'AMER')
    THEN TRUE
    ELSE FALSE
  END AS is_mql,
  DATE_TRUNC(CAST(l.CreatedDate AS DATE), MONTH) AS mql_date,
  -- ... derive all metrics
FROM salesforce_cleansed.cleansed_lead l
LEFT JOIN salesforce_dw.dim_account a
  ON l.Account__c = a.account_id
  AND a.is_current = TRUE                     -- SCD Type 2: Get current version
LEFT JOIN salesforce_dw.dim_user u
  ON l.OwnerId = u.user_id
  AND u.is_current = TRUE                     -- SCD Type 2: Get current version
WHERE l.IsDeleted = FALSE                     -- Exclude deleted leads
  AND COALESCE(l.Test_Lead__c, FALSE) = FALSE;  -- Exclude test leads
```

**For fact_opportunity_snapshot:**

```sql
INSERT INTO salesforce_dw.fact_opportunity_snapshot (
  snapshot_date,
  opportunity_key,
  account_key,
  owner_key,
  stage_name,
  stage_entered_date,                         -- Derived from OpportunityHistory
  days_in_current_stage,                      -- snapshot_date - stage_entered_date
  amount,
  close_date,
  -- ... all fields including MEDDICC
)
SELECT
  CURRENT_DATE() AS snapshot_date,
  o.Id AS opportunity_key,
  a.account_key,
  u.user_key AS owner_key,
  o.StageName AS stage_name,
  stage_history.stage_entered_date,          -- From subquery
  DATE_DIFF(CURRENT_DATE(), stage_history.stage_entered_date, DAY) AS days_in_current_stage,
  o.Amount,
  o.First_Pipeline_ACV__c AS s2_piped_acv,   -- Primary pipeline value field
  o.Is_SQL__c AS is_s2,                      -- S2 qualified flag
  o.CloseDate,
  o.SQL_Date__c AS pipeline_date,            -- S2 pipeline date (when reached Stage 2)
  -- Theater mapping (for Opportunities, use Internal_Region__c, default NULL to AMER)
  CASE
    WHEN o.Internal_Region__c IN ('ANZ', 'India', 'Singapore', 'APAC') THEN 'APAC'
    WHEN o.Internal_Region__c IN ('Europe', 'MEA', 'EMEA') THEN 'EMEA'
    WHEN o.Internal_Region__c LIKE '%AMER%' OR o.Internal_Region__c IN ('North AMER', 'South AMER') THEN 'AMER'
    WHEN o.Internal_Region__c IS NULL THEN 'AMER'  -- Default NULL to AMER per business rule
    ELSE 'AMER'  -- Default all other values to AMER
  END AS theater,
  -- MEDDICC fields
  o.Impact_Metrics__c AS meddicc_metrics,
  o.E_Economic_Buyer__c AS meddicc_economic_buyer,
  o.Decision_Criteria__c AS meddicc_decision_criteria,
  o.Decision_Process_Notes__c AS meddicc_decision_process,
  o.Pain_Gain__c AS meddicc_identify_pain,
  o.C_Champion__c AS meddicc_champion,
  o.Competitor_s__c AS meddicc_competition,
  -- Calculate MEDDICC completion %
  (CASE WHEN o.Impact_Metrics__c IS NOT NULL THEN 1 ELSE 0 END +
   CASE WHEN o.E_Economic_Buyer__c IS NOT NULL THEN 1 ELSE 0 END +
   CASE WHEN o.Decision_Criteria__c IS NOT NULL THEN 1 ELSE 0 END +
   CASE WHEN o.Decision_Process_Notes__c IS NOT NULL THEN 1 ELSE 0 END +
   CASE WHEN o.Pain_Gain__c IS NOT NULL THEN 1 ELSE 0 END +
   CASE WHEN o.C_Champion__c IS NOT NULL THEN 1 ELSE 0 END +
   CASE WHEN o.Competitor_s__c IS NOT NULL THEN 1 ELSE 0 END
  ) / 7.0 * 100 AS meddicc_completion_pct,
  -- ... other fields
FROM salesforce_cleansed.cleansed_opportunity o
LEFT JOIN (
  -- Subquery: Get current stage entry date from OpportunityHistory
  SELECT
    OpportunityId,
    StageName,
    MAX(CreatedDate) AS stage_entered_date
  FROM salesforce_cleansed.cleansed_opportunity_history
  WHERE StageName = o.StageName
  GROUP BY OpportunityId, StageName
) stage_history ON o.Id = stage_history.OpportunityId
LEFT JOIN salesforce_dw.dim_account a ON o.AccountId = a.account_id AND a.is_current = TRUE
LEFT JOIN salesforce_dw.dim_user u ON o.OwnerId = u.user_id AND u.is_current = TRUE
WHERE o.IsDeleted = FALSE
  -- For pipeline reporting, filter for S2 qualified opportunities
  -- (Remove this filter if you want all opportunities in snapshot)
  -- AND o.Is_SQL__c = TRUE;
```

### 8.3 Snapshot Retention Policy

**Retention:** Keep all daily snapshots indefinitely (no deletion)

**Rationale:**
- Enables long-term trending analysis
- Supports year-over-year comparisons
- Required for cohort analysis

**Storage Optimization:**
- Use **table partitioning** by `snapshot_date` (daily partitions)
- Use **table clustering** on frequently filtered columns
- BigQuery automatically optimizes storage with **columnar compression**

**Estimated Storage (Annual):**
- Leads: ~10K leads × 365 days × ~5 KB/row ≈ **18 GB/year**
- Opportunities: ~5K opps × 365 days × ~8 KB/row ≈ **14 GB/year**
- **Total:** ~32 GB/year (very manageable)

---

## 9. Data Lineage & ETL Flow

### 9.1 End-to-End Data Flow

```
┌──────────────────────────────────────────────────────────────────────┐
│  SALESFORCE (Source System)                                          │
│  - Lead, LeadHistory                                                 │
│  - Opportunity, OpportunityHistory, OpportunityLineItem              │
│  - Account, Contact, User, UserRole                                  │
│  - Campaign, Product2, RecordType                                    │
└──────────────────────────────────────────────────────────────────────┘
                             │
                             │ Workato Recipe (Scheduled Sync)
                             │ Frequency: Every 1-4 hours
                             ▼
┌──────────────────────────────────────────────────────────────────────┐
│  GOOGLE CLOUD STORAGE (Staging)                                      │
│  - gs://roller-salesforce-raw/leads/YYYYMMDD_HHmmss.json            │
│  - gs://roller-salesforce-raw/opportunities/YYYYMMDD_HHmmss.json    │
│  - Partitioned by date and object type                               │
└──────────────────────────────────────────────────────────────────────┘
                             │
                             │ Cloud Function / Cloud Composer (Airflow)
                             │ Trigger: File arrival or Schedule
                             ▼
┌──────────────────────────────────────────────────────────────────────┐
│  BIGQUERY: salesforce_raw dataset                                    │
│  - raw_sf_lead, raw_sf_lead_history                                  │
│  - raw_sf_opportunity, raw_sf_opportunity_history                    │
│  - Append-only, timestamped                                          │
│  - Partitioned by _extract_timestamp                                 │
└──────────────────────────────────────────────────────────────────────┘
                             │
                             │ dbt Transformation (Cleansing Layer)
                             │ Schedule: Hourly or 4x daily
                             ▼
┌──────────────────────────────────────────────────────────────────────┐
│  BIGQUERY: salesforce_cleansed dataset                               │
│  - cleansed_lead, cleansed_opportunity                               │
│  - Data quality rules applied                                        │
│  - Deduplication, type conversion                                    │
│  - Latest records only (by SystemModstamp)                           │
└──────────────────────────────────────────────────────────────────────┘
                             │
                             │ dbt Transformation (Dimensional Model)
                             │ Schedule:
                             │   - Dimensions: 4x daily
                             │   - Snapshots: Once daily (EOD UTC)
                             │   - History: Real-time or hourly
                             ▼
┌──────────────────────────────────────────────────────────────────────┐
│  BIGQUERY: salesforce_dw dataset (Dimensional Model)                 │
│  DIMENSIONS (SCD):                                                   │
│  - dim_date, dim_account (SCD Type 2), dim_user (SCD Type 2)        │
│  - dim_campaign, dim_product, dim_record_type, dim_user_role        │
│                                                                      │
│  FACT TABLES:                                                        │
│  - fact_lead_snapshot (daily snapshot)                               │
│  - fact_lead_history (transaction)                                   │
│  - fact_opportunity_snapshot (daily snapshot)                        │
│  - fact_opportunity_stage_history (transaction)                      │
└──────────────────────────────────────────────────────────────────────┘
                             │
                             │ dbt Transformation (Analytics Layer)
                             │ Schedule: Hourly or On-Demand
                             ▼
┌──────────────────────────────────────────────────────────────────────┐
│  BIGQUERY: salesforce_analytics dataset                              │
│  AGGREGATED TABLES / VIEWS:                                          │
│  - agg_mql_daily_trending                                            │
│  - agg_pipeline_by_stage_daily                                       │
│  - agg_inbound_outbound_pipeline                                     │
│  - agg_stage1_stage2_volume                                          │
│  - view_opportunity_funnel                                           │
└──────────────────────────────────────────────────────────────────────┘
                             │
                             │ Looker / BI Tool
                             ▼
┌──────────────────────────────────────────────────────────────────────┐
│  LOOKER DASHBOARDS                                                   │
│  - MQL Trending Dashboard                                            │
│  - Pipeline Volume Dashboard (Inbound/Outbound)                      │
│  - Sales Funnel Analysis (S1/S2 Focus)                               │
│  - Sales Velocity Metrics                                            │
└──────────────────────────────────────────────────────────────────────┘
```

### 9.2 dbt Project Structure

```
dbt_salesforce/
├── models/
│   ├── staging/                     # Layer 1 → Layer 2 (Cleansing)
│   │   ├── stg_lead.sql
│   │   ├── stg_lead_history.sql
│   │   ├── stg_opportunity.sql
│   │   ├── stg_opportunity_history.sql
│   │   ├── stg_account.sql
│   │   └── ...
│   │
│   ├── intermediate/                # Helper models for complex logic
│   │   ├── int_lead_mql_logic.sql
│   │   ├── int_opportunity_stage_durations.sql
│   │   ├── int_meddicc_completion.sql
│   │   └── ...
│   │
│   ├── dimensions/                  # Dimension tables
│   │   ├── dim_date.sql            # Type 0 (static)
│   │   ├── dim_account.sql         # Type 2 (SCD)
│   │   ├── dim_user.sql            # Type 2 (SCD)
│   │   ├── dim_campaign.sql        # Type 1
│   │   ├── dim_product.sql         # Type 1
│   │   ├── dim_record_type.sql     # Type 1
│   │   └── dim_user_role.sql       # Type 1
│   │
│   ├── facts/                       # Fact tables
│   │   ├── fact_lead_snapshot.sql             # Incremental (daily snapshot)
│   │   ├── fact_lead_history.sql              # Incremental (transaction)
│   │   ├── fact_opportunity_snapshot.sql      # Incremental (daily snapshot)
│   │   └── fact_opportunity_stage_history.sql # Incremental (transaction)
│   │
│   └── analytics/                   # Analytics layer
│       ├── agg_mql_daily_trending.sql
│       ├── agg_pipeline_by_stage_daily.sql
│       ├── agg_inbound_outbound_pipeline.sql
│       ├── agg_stage1_stage2_volume.sql
│       └── view_opportunity_funnel.sql
│
├── tests/                           # Data quality tests
│   ├── schema_tests.yml
│   ├── data_quality_tests.sql
│   └── ...
│
├── macros/                          # Reusable SQL macros
│   ├── generate_surrogate_key.sql
│   ├── scd_type2_merge.sql
│   └── ...
│
└── dbt_project.yml                  # dbt configuration
```

### 9.3 Orchestration with Cloud Composer (Airflow)

**DAG Structure:**

```python
# salesforce_dw_pipeline.py

from airflow import DAG
from airflow.providers.google.cloud.operators.bigquery import BigQueryInsertJobOperator
from airflow.providers.dbt.cloud.operators.dbt import DbtRunOperationOperator
from datetime import datetime, timedelta

default_args = {
    'owner': 'data-engineering',
    'depends_on_past': False,
    'email_on_failure': True,
    'email': ['data-eng@roller.com'],
    'retries': 2,
    'retry_delay': timedelta(minutes=5),
}

# Daily snapshot DAG (runs at 23:59 UTC)
dag_snapshot = DAG(
    'salesforce_daily_snapshot',
    default_args=default_args,
    description='Daily snapshot of leads and opportunities',
    schedule_interval='59 23 * * *',  # 11:59 PM UTC daily
    start_date=datetime(2025, 1, 1),
    catchup=False,
    tags=['salesforce', 'snapshot', 'daily'],
)

# Tasks
task_refresh_dimensions = DbtRunOperationOperator(
    task_id='refresh_dimensions',
    models='dimensions',
    dag=dag_snapshot,
)

task_snapshot_leads = DbtRunOperationOperator(
    task_id='snapshot_leads',
    models='fact_lead_snapshot',
    dag=dag_snapshot,
)

task_snapshot_opportunities = DbtRunOperationOperator(
    task_id='snapshot_opportunities',
    models='fact_opportunity_snapshot',
    dag=dag_snapshot,
)

task_refresh_analytics = DbtRunOperationOperator(
    task_id='refresh_analytics',
    models='analytics',
    dag=dag_snapshot,
)

# Dependencies
task_refresh_dimensions >> [task_snapshot_leads, task_snapshot_opportunities] >> task_refresh_analytics


# Real-time history DAG (runs every hour)
dag_history = DAG(
    'salesforce_history_updates',
    default_args=default_args,
    description='Hourly updates for lead and opportunity history',
    schedule_interval='0 * * * *',  # Every hour
    start_date=datetime(2025, 1, 1),
    catchup=False,
    tags=['salesforce', 'history', 'hourly'],
)

task_update_lead_history = DbtRunOperationOperator(
    task_id='update_lead_history',
    models='fact_lead_history',
    dag=dag_history,
)

task_update_opportunity_history = DbtRunOperationOperator(
    task_id='update_opportunity_history',
    models='fact_opportunity_stage_history',
    dag=dag_history,
)

task_update_lead_history >> task_update_opportunity_history
```

---

## 10. Data Quality Framework

### 10.1 Data Quality Dimensions

| Dimension | Description | Implementation |
|-----------|-------------|----------------|
| **Completeness** | Required fields populated | dbt tests: `not_null`, `not_empty` |
| **Accuracy** | Data values are correct | Business rule validation, range checks |
| **Consistency** | Data relationships valid | Referential integrity tests |
| **Timeliness** | Data is up-to-date | Freshness checks, SLA monitoring |
| **Uniqueness** | No duplicates | dbt tests: `unique`, `unique_combination_of_columns` |
| **Validity** | Data conforms to format | Regex patterns, accepted values lists |

### 10.2 dbt Data Quality Tests

**schema.yml Example:**

```yaml
version: 2

models:
  - name: fact_opportunity_snapshot
    description: "Daily snapshot of opportunities for trending"

    tests:
      - dbt_utils.unique_combination_of_columns:
          combination_of_columns:
            - snapshot_date
            - opportunity_key

    columns:
      - name: snapshot_date
        description: "Snapshot date"
        tests:
          - not_null
          - dbt_expectations.expect_column_values_to_be_of_type:
              column_type: date

      - name: opportunity_key
        description: "Salesforce Opportunity ID"
        tests:
          - not_null
          - relationships:
              to: ref('cleansed_opportunity')
              field: Id

      - name: stage_name
        description: "Current opportunity stage"
        tests:
          - not_null
          - accepted_values:
              values: ['S1 - Discovery', 'S2 - Qualified', 'S3 - Evaluation',
                       'S4 - Negotiation', 'S5 - Quoted', 'S6 - Order Processing',
                       'S7 - Closed Won', 'Closed Lost']

      - name: amount
        description: "Opportunity amount"
        tests:
          - not_null
          - dbt_expectations.expect_column_values_to_be_between:
              min_value: 0
              max_value: 10000000

      - name: account_key
        description: "Foreign key to dim_account"
        tests:
          - not_null
          - relationships:
              to: ref('dim_account')
              field: account_key

      - name: owner_key
        description: "Foreign key to dim_user"
        tests:
          - not_null
          - relationships:
              to: ref('dim_user')
              field: user_key
```

### 10.3 Custom Data Quality Checks

**Salesforce-Specific Validation Rules:**

```sql
-- test_meddicc_complete_by_stage.sql
-- Test: Opportunities in S3+ should have complete MEDDICC

SELECT
  opportunity_key,
  stage_name,
  meddicc_completion_pct
FROM {{ ref('fact_opportunity_snapshot') }}
WHERE snapshot_date = CURRENT_DATE()
  AND stage_name IN ('S3 - Evaluation', 'S4 - Negotiation', 'S5 - Quoted', 'S6 - Order Processing')
  AND is_active = TRUE
  AND meddicc_completion_pct < 100;
```

```sql
-- test_stage_progression_logic.sql
-- Test: Stage should not skip (e.g., S1 → S3 is invalid)

WITH stage_transitions AS (
  SELECT
    opportunity_key,
    from_stage,
    to_stage,
    change_date
  FROM {{ ref('fact_opportunity_stage_history') }}
  WHERE change_date >= CURRENT_DATE() - 7
)
SELECT *
FROM stage_transitions
WHERE
  (from_stage = 'S1 - Discovery' AND to_stage NOT IN ('S2 - Qualified', 'Closed Lost'))
  OR (from_stage = 'S2 - Qualified' AND to_stage NOT IN ('S3 - Evaluation', 'Closed Lost'))
  OR (from_stage = 'S3 - Evaluation' AND to_stage NOT IN ('S4 - Negotiation', 'Closed Lost'))
  -- ... etc.
```

### 10.4 Data Quality Monitoring Dashboard

**Key Metrics to Track:**

1. **Data Freshness:**
   - Last successful load timestamp per object
   - Time since last update

2. **Record Counts:**
   - Daily lead count
   - Daily opportunity count
   - Growth trends

3. **Data Completeness:**
   - % of opportunities with complete MEDDICC
   - % of leads with assigned owner
   - % of null values in key fields
   - **Theater Mapping:** NULL Internal_Region__c defaults to 'AMER' per business rule
     - Previously: ~60% of S2 opportunities had NULL Internal_Region__c, appearing as "Unknown"
     - **CORRECTION:** Now defaults to 'AMER' for all NULL values
     - Impact: Partnerships and other opportunities with NULL theater now correctly assigned to AMER

4. **Data Anomalies:**
   - Spike/drop in record counts (> 20% variance)
   - Stage transitions violating business rules
   - Duplicate records detected

5. **SCD Type 2 Metrics:**
   - # of dimension versions created daily
   - Most frequently changing accounts

---

## 11. Implementation Roadmap

### Phase 1A: Foundation (Weeks 1-2)

**Deliverables:**
- ✅ GCP project setup (IAM, datasets, storage buckets)
- ✅ Workato recipes for Salesforce → GCS ingestion
- ✅ Raw layer (BigQuery tables created)
- ✅ dbt project initialized
- ✅ Date dimension populated

**Tasks:**
1. Create BigQuery datasets: `salesforce_raw`, `salesforce_cleansed`, `salesforce_dw`, `salesforce_analytics`
2. Set up GCS buckets with lifecycle policies
3. Configure Workato for hourly sync of all 12 Salesforce objects
4. Create raw tables with `_extract_timestamp` partitioning
5. Populate `dim_date` (2020-2035)
6. Set up dbt Cloud project and GitHub integration

---

### Phase 1B: Cleansed Layer (Week 3)

**Deliverables:**
- ✅ Cleansed tables for all Salesforce objects
- ✅ Data quality rules applied
- ✅ Initial data profiling complete

**Tasks:**
1. Build dbt staging models (`stg_lead.sql`, `stg_opportunity.sql`, etc.)
2. Apply data quality transformations:
   - Deduplication (by `Id`, latest `SystemModstamp`)
   - Type conversions (dates, numbers, booleans)
   - Null handling
   - Standardize picklist values
3. Create dbt tests for cleansed layer
4. Run data profiling to understand distributions

---

### Phase 1C: Dimensions (Week 4)

**Deliverables:**
- ✅ All dimension tables created (SCD Type 1 and Type 2)
- ✅ Initial dimension loads complete
- ✅ SCD Type 2 logic tested

**Tasks:**
1. Build dimension models:
   - `dim_account.sql` (SCD Type 2)
   - `dim_user.sql` (SCD Type 2)
   - `dim_campaign.sql` (Type 1)
   - `dim_product.sql` (Type 1)
   - `dim_record_type.sql` (Type 1)
   - `dim_user_role.sql` (Type 1)
2. Implement SCD Type 2 merge logic (dbt macro)
3. Create surrogate key generation macro
4. Backfill dimensions with historical data
5. Test SCD Type 2 versioning

---

### Phase 1D: Fact Tables - Snapshots (Week 5)

**Deliverables:**
- ✅ `fact_lead_snapshot` created and populated
- ✅ `fact_opportunity_snapshot` created and populated
- ✅ Backfill of historical snapshots (30-90 days)

**Tasks:**
1. Build `fact_lead_snapshot.sql` (dbt incremental model)
2. Build `fact_opportunity_snapshot.sql` (dbt incremental model)
3. Implement MQL logic (what defines an MQL?)
4. Implement inbound/outbound classification logic
5. Calculate MEDDICC completion percentage
6. Derive stage entry dates from OpportunityHistory
7. Backfill snapshots for last 90 days
8. Set up daily snapshot job (Airflow DAG at 23:59 UTC)

---

### Phase 1E: Fact Tables - History (Week 6)

**Deliverables:**
- ✅ `fact_lead_history` created and populated
- ✅ `fact_opportunity_stage_history` created and populated
- ✅ Historical data loaded

**Tasks:**
1. Build `fact_lead_history.sql` from `LeadHistory`
2. Build `fact_opportunity_stage_history.sql` from `OpportunityHistory`
3. Calculate derived metrics (days in stage, stage sequence, etc.)
4. Backfill all historical changes
5. Set up hourly incremental loads (Airflow DAG)

---

### Phase 1F: Analytics Layer & Looker (Weeks 7-8)

**Deliverables:**
- ✅ Aggregated tables/views for Phase 1 KPIs
- ✅ Looker dashboards deployed

**Tasks:**
1. Build analytics models:
   - `agg_mql_daily_trending.sql`
   - `agg_pipeline_by_stage_daily.sql`
   - `agg_inbound_outbound_pipeline.sql`
   - `agg_stage1_stage2_volume.sql`
2. Create Looker explores and views
3. Build Looker dashboards:
   - **MQL Trending Dashboard**
   - **Pipeline Volume Dashboard** (Inbound/Outbound, S1/S2)
   - **Sales Funnel Analysis**
   - **Sales Velocity Metrics**
4. User acceptance testing (UAT)
5. Training for analytics team

---

### Phase 1G: Monitoring & Documentation (Week 9)

**Deliverables:**
- ✅ Data quality monitoring dashboard
- ✅ Alerting configured
- ✅ Documentation complete

**Tasks:**
1. Set up data quality monitoring in Looker or Cloud Monitoring
2. Configure alerts for:
   - Data freshness SLA violations
   - Data quality test failures
   - Snapshot job failures
3. Create runbooks for common issues
4. Finalize technical documentation
5. Conduct knowledge transfer sessions

---

## 12. Appendix

### 12.1 MQL Definition Logic

**What qualifies as an MQL?**

Based on actual data analysis and Excel business logic reverse-engineering:

```sql
-- MQL Definition (VERIFIED from production data)
-- Complete MQL logic with all exclusions

-- Step 1: Determine Source Mapped
WITH source_mapped AS (
  SELECT
    Id,
    CreatedDate,
    Latest_Lead_Source__c,
    Inbound_Outbound_Partner__c,
    Theater__c,
    HS_Latest_Source__c,
    Test_Lead__c,
    IsDeleted,
    CASE
      -- Exclude webinars and partner leads
      WHEN Latest_Lead_Source__c IN ('Inbound/Webinar', 'Outbound - Webinar', 'Partner')
        THEN 'Not MQL'
      -- Default to Inbound if blank
      WHEN Inbound_Outbound_Partner__c IS NULL OR Inbound_Outbound_Partner__c = ''
        THEN 'Inbound'
      ELSE Inbound_Outbound_Partner__c
    END AS source_mapped
  FROM salesforce_cleansed.cleansed_lead
  WHERE IsDeleted = FALSE
    AND COALESCE(Test_Lead__c, FALSE) = FALSE
)

-- Step 2: Determine MQL status
SELECT
  Id AS lead_key,
  CreatedDate AS mql_created_date,
  DATE_TRUNC(CAST(CreatedDate AS DATE), MONTH) AS mql_month,
  source_mapped,
  -- Theater mapping (for Leads, use Theater__c field, default to AMER)
  COALESCE(Theater__c, 'AMER') AS theater,
  -- Channel mapping
  CASE
    WHEN Latest_Lead_Source__c = 'Event/Trade Show - Inbound' THEN 'Events'
    WHEN HS_Latest_Source__c = 'PAID_SEARCH' THEN 'Paid Search'
    WHEN HS_Latest_Source__c = 'DIRECT_TRAFFIC' THEN 'Direct'
    WHEN HS_Latest_Source__c = 'ORGANIC_SEARCH' THEN 'Organic Search'
    WHEN HS_Latest_Source__c = 'REFERRALS' THEN 'Referrals'
    WHEN HS_Latest_Source__c = 'EMAIL_MARKETING' THEN 'Email'
    WHEN HS_Latest_Source__c = 'OFFLINE' THEN 'Events'
    ELSE 'Other'
  END AS channel_mapped,
  -- MQL flag
  CASE
    WHEN source_mapped = 'Inbound' 
      AND COALESCE(Theater__c, 'AMER') IN ('APAC', 'EMEA', 'AMER')
    THEN TRUE
    ELSE FALSE
  END AS is_mql
FROM source_mapped
WHERE source_mapped = 'Inbound'  -- CRITICAL FILTER: Only Inbound leads count as MQL
```

**Key Findings from Data Analysis:**
- **MQL is defined by `Inbound_Outbound_Partner__c = 'Inbound'`** (after exclusions)
- **Exclusions:** Leads with `Latest_Lead_Source__c IN ('Inbound/Webinar', 'Outbound - Webinar', 'Partner')` are marked as "Not MQL"
- **Default Logic:** If `Inbound_Outbound_Partner__c` is blank, default to 'Inbound'
- **Test Leads:** Exclude `Test_Lead__c = TRUE`
- **Deleted Leads:** Exclude `IsDeleted = TRUE`
- **Theater Mapping:** For Leads, uses `Theater__c` field (NOT `Internal_Region__c`), defaults to 'AMER' if blank
- **Channel Mapping:** Uses `HS_Latest_Source__c` with special handling for 'Event/Trade Show - Inbound'
- Leads are continuously updated even for past months (30-41% modified after month-end)
- **MQL Date:** Uses `CreatedDate` truncated to month (when lead entered the system)

**Validated Results:**
- APAC August 2025: 55 MQLs (99.8% match with Excel)
- EMEA August 2025: 74 MQLs (98.6% match with Excel)
- Variance in AMER due to data timing differences (leads modified after snapshot date)

### 12.2 Inbound vs. Outbound Classification

**For Leads (MQL Calculation):**
- **Inbound:** `Inbound_Outbound_Partner__c = 'Inbound'` (or blank, which defaults to 'Inbound')
- **Outbound:** `Inbound_Outbound_Partner__c = 'Outbound'`
- **Partner:** `Inbound_Outbound_Partner__c = 'Partner'`
- **Not MQL:** `Latest_Lead_Source__c IN ('Inbound/Webinar', 'Outbound - Webinar', 'Partner')`

**For Opportunities (Pipeline Calculation):**
- **Inbound:** `Converting_Inbound__c = TRUE`
- **Outbound:** `Converting_Outbound__c = TRUE`
- **Partnerships:** `Partner_Account__c IS NOT NULL` or opportunity type indicates partnership

### 12.3 Stage Mapping to Business Process

| Salesforce Stage Name | Short Code | Business Process | Automated? |
|-----------------------|------------|------------------|------------|
| S1 - Discovery | S1 | Initial qualification, discovery call | Manual |
| S2 - Qualified | S2 | AE acceptance, MAP sent | Manual |
| S3 - Evaluation | S3 | Evaluation, MEDDICC complete | Manual |
| S4 - Negotiation | S4 | Pricing, legal terms | Manual |
| S5 - Quoted | S5 | Quote submitted for approval | **Automated** |
| S6 - Order Processing | S6 | DocuSign sent to customer | **Automated** |
| S7 - Closed Won | S7 | Deal won, TNI handoff | Manual |
| Closed Lost | Lost | Deal lost | Manual |

### 12.4 Sample Queries for Phase 1 KPIs

**Query 1: MQL Daily Trending (Last 90 Days)**

```sql
SELECT
  snapshot_date,
  COUNT(DISTINCT CASE WHEN is_mql THEN lead_key END) AS mql_count,
  COUNT(DISTINCT CASE WHEN is_mql AND is_inbound THEN lead_key END) AS mql_inbound_count,
  COUNT(DISTINCT CASE WHEN is_mql AND is_outbound THEN lead_key END) AS mql_outbound_count
FROM salesforce_dw.fact_lead_snapshot
WHERE snapshot_date >= CURRENT_DATE() - 90
  AND is_active = TRUE
GROUP BY snapshot_date
ORDER BY snapshot_date DESC;
```

**Query 2: Stage 1 & Stage 2 Volume by Day**

```sql
SELECT
  snapshot_date,
  COUNT(DISTINCT CASE WHEN stage_name = 'S1 - Discovery' THEN opportunity_key END) AS s1_count,
  SUM(CASE WHEN stage_name = 'S1 - Discovery' THEN amount ELSE 0 END) AS s1_total_amount,
  COUNT(DISTINCT CASE WHEN stage_name = 'S2 - Qualified' THEN opportunity_key END) AS s2_count,
  SUM(CASE WHEN stage_name = 'S2 - Qualified' THEN s2_piped_acv ELSE 0 END) AS s2_total_pipeline_acv
FROM salesforce_dw.fact_opportunity_snapshot
WHERE snapshot_date >= CURRENT_DATE() - 90
  AND is_active = TRUE
  AND is_s2 = TRUE  -- Only S2 qualified opportunities for pipeline reporting
GROUP BY snapshot_date
ORDER BY snapshot_date DESC;
```

**Query 3: Inbound vs. Outbound Pipeline (All Stages)**

```sql
SELECT
  stage_name,
  COUNT(DISTINCT CASE WHEN is_inbound THEN opportunity_key END) AS inbound_count,
  SUM(CASE WHEN is_inbound THEN s2_piped_acv ELSE 0 END) AS inbound_pipeline_acv,
  COUNT(DISTINCT CASE WHEN is_outbound THEN opportunity_key END) AS outbound_count,
  SUM(CASE WHEN is_outbound THEN s2_piped_acv ELSE 0 END) AS outbound_pipeline_acv
FROM salesforce_dw.fact_opportunity_snapshot
WHERE snapshot_date = CURRENT_DATE()
  AND is_active = TRUE
  AND is_s2 = TRUE  -- Only S2 qualified opportunities for pipeline reporting
GROUP BY stage_name
ORDER BY
  CASE stage_name
    WHEN 'S1 - Discovery' THEN 1
    WHEN 'S2 - Qualified' THEN 2
    WHEN 'S3 - Evaluation' THEN 3
    WHEN 'S4 - Negotiation' THEN 4
    WHEN 'S5 - Quoted' THEN 5
    WHEN 'S6 - Order Processing' THEN 6
    WHEN 'S7 - Closed Won' THEN 7
  END;
```

**Query 4: Sales Velocity - Average Days in Stage**

```sql
SELECT
  stage_name,
  COUNT(*) AS stage_changes,
  AVG(days_in_previous_stage) AS avg_days_in_stage,
  PERCENTILE_CONT(days_in_previous_stage, 0.5) OVER (PARTITION BY stage_name) AS median_days_in_stage
FROM salesforce_dw.fact_opportunity_stage_history
WHERE change_date >= CURRENT_DATE() - 90
  AND days_in_previous_stage IS NOT NULL
  AND is_stage_progression = TRUE
GROUP BY stage_name
ORDER BY stage_name;
```

---

## Document Version History

| Version | Date | Author | Changes |
|---------|------|--------|---------|
| 1.0 | 2025-11-28 | Data Engineering Team | Initial version based on schema analysis and requirements |
| 1.1 | 2025-12-XX | Data Engineering Team | Updated with validated MQL and Pipeline field mappings:<br>- MQL: Changed theater field from Internal_Region__c to Theater__c for leads<br>- MQL: Added complete exclusion logic (webinars, test leads, deleted leads)<br>- Pipeline: Changed pipeline_date from Pipeline_Date__c to SQL_Date__c<br>- Pipeline: Added s2_piped_acv field using First_Pipeline_ACV__c<br>- Pipeline: Added is_s2 field using Is_SQL__c<br>- Updated fact table schemas with correct field mappings<br>- Added theater field to fact_lead_snapshot<br>- Updated sample queries to use correct fields |
| 1.2 | 2025-12-XX | Data Engineering Team | **Theater Mapping Correction:**<br>- Opportunities: NULL Internal_Region__c now defaults to 'AMER' (was 'Unknown')<br>- Updated fact_opportunity_snapshot theater mapping logic<br>- Updated documentation to reflect business rule: NULL theater = AMER<br>- Impact: Partnerships and other opportunities with NULL theater now correctly assigned |
| 1.2 | 2025-12-XX | Data Engineering Team | **Theater Mapping Correction:**<br>- Opportunities: NULL Internal_Region__c now defaults to 'AMER' (was 'Unknown')<br>- Updated fact_opportunity_snapshot theater mapping logic<br>- Updated documentation to reflect business rule: NULL theater = AMER<br>- Impact: Partnerships and other opportunities with NULL theater now correctly assigned |

---

**END OF DOCUMENT**
