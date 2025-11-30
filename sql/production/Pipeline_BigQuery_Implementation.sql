-- ============================================================================
-- PIPELINE CALCULATIONS - BIGQUERY IMPLEMENTATION
-- ============================================================================
-- Dataset: salesforce_kpi_analysis
-- Source: ext_salesforce.opportunity
-- Purpose: Replicate Excel Pipeline calculations from ACT (Actuals) columns
--
-- Key Fields:
--   - S2 Date (SQL_Date__c): When opportunity reaches Stage 2 (qualified)
--   - S2 Piped ACV (First_Pipeline_ACV__c): Pipeline value at Stage 2
--   - Theater: APAC, EMEA, AMER
--   - Source: Inbound, Outbound, Partnerships
--
-- Date: 2025-11-28
-- ============================================================================

-- ============================================================================
-- STEP 1: CREATE CLEANSED NEW LOGO PIPELINE TABLE
-- ============================================================================
-- This table replicates cd_New_Logo_Pipeline_CY25 from Excel
-- Contains all S2 qualified opportunities for new business

CREATE OR REPLACE TABLE `ent-data-warehouse-dev.salesforce_kpi_analysis.pipeline_new_logo_cleansed` AS
SELECT
  -- Core identification
  Id AS opportunity_id,
  Name AS opportunity_name,
  AccountId AS account_id,
  OwnerId AS owner_id,

  -- Date fields (S2 Date is PRIMARY for pipeline)
  SQL_Date__c AS s2_date_original,
  CAST(SQL_Date__c AS DATE) AS s2_date,
  DATE_TRUNC(CAST(SQL_Date__c AS DATE), MONTH) AS s2_date_cleansed,

  S1_Date__c AS s1_date_original,
  CAST(S1_Date__c AS DATE) AS s1_date,

  CAST(CloseDate AS DATE) AS close_date,
  DATE_TRUNC(CAST(CloseDate AS DATE), MONTH) AS close_month,

  CAST(CreatedDate AS DATE) AS created_date,
  DATE_TRUNC(CAST(CreatedDate AS DATE), MONTH) AS created_month,

  -- Amount fields (S2 Piped ACV is PRIMARY)
  First_Pipeline_ACV__c AS s2_piped_acv,
  S2_Piped_iACV__c AS s2_piped_iacv,
  S1_Piped_ACV__c AS s1_piped_acv,
  Amount AS amount,
  iACV__c AS iacv,
  Start_ACV__c AS starting_period_acv,
  End_ACV__c AS ending_period_acv,

  -- Venue counts
  of_Deal_Venues__c AS deal_venue_count,
  Total_Primary_SKU_Count__c AS ending_period_venue_count,
  Starting_Period_Venue_Count__c AS starting_period_venue_count,

  -- Theater mapping (BA column in Excel maps Internal_Region__c to APAC/EMEA/AMER)
  Internal_Region__c AS internal_region_original,
  CASE
    WHEN UPPER(Internal_Region__c) IN ('ANZ', 'INDIA', 'SINGAPORE', 'APAC') THEN 'APAC'
    WHEN UPPER(Internal_Region__c) IN ('EUROPE', 'MEA', 'EMEA') THEN 'EMEA'
    WHEN UPPER(Internal_Region__c) IN ('NORTH AMER', 'SOUTH AMER', 'AMER') THEN 'AMER'
    ELSE 'Unknown'
  END AS theater,
  Internal_Sub__c AS internal_sub_region,

  -- Source mapping (BE column in Excel)
  Converting_Inbound__c AS converting_inbound,
  Converting_Outbound__c AS converting_outbound,
  Partner_Account__c AS partner_account,
  CASE
    WHEN Converting_Inbound__c = TRUE THEN 'Inbound'
    WHEN Converting_Outbound__c = TRUE THEN 'Outbound'
    WHEN Partner_Account__c IS NOT NULL THEN 'Partnerships'
    ELSE 'Unknown'
  END AS source_mapped,

  -- Channel (BF column in Excel)
  Converting_Marketing_Channel__c AS channel_original,
  UPPER(TRIM(Converting_Marketing_Channel__c)) AS channel_mapped,

  Converting_Lead_Source__c AS converting_lead_source,
  LeadSource AS first_lead_source,

  -- Business classification (BC, BD columns in Excel)
  Account_Vertical__c AS business_unit,
  Account_Sub_Vertical__c AS sub_vertical,
  Account_Segment__c AS segment,
  Annual_Revenue_Range__c AS annual_revenue_range,

  -- Type fields
  Type__c AS type,
  Sub_Type__c AS sub_type,

  -- Stage and status
  StageName AS stage_name,
  IsClosed AS is_closed,
  IsWon AS is_won,
  Is_SQL__c AS is_s2,
  Is_S1__c AS is_s1,

  -- Additional context
  Sourced_By_Role__c AS sourced_by_role,
  Owner_Role__c AS owner_role,
  BDR__c AS sourced_by_user_id,

  -- Metadata
  CreatedDate AS created_date_time,
  LastModifiedDate AS last_modified_date,
  SystemModstamp AS system_modstamp

FROM
  `ent-data-warehouse-dev.ext_salesforce.opportunity`
WHERE
  Is_SQL__c = TRUE  -- Only S2 qualified opportunities (pipeline stage)
  AND Type__c = 'New Logo'  -- New Logo business
  AND SQL_Date__c IS NOT NULL  -- Must have S2 date
;

-- ============================================================================
-- STEP 2: CREATE CLEANSED EXISTING LOGO PIPELINE TABLE
-- ============================================================================
-- This table replicates cd_Existing_Logo_Pipeline_CY25 from Excel
-- Contains all S2 qualified opportunities for existing business (expansion/upsell)

CREATE OR REPLACE TABLE `ent-data-warehouse-dev.salesforce_kpi_analysis.pipeline_existing_logo_cleansed` AS
SELECT
  -- Core identification
  Id AS opportunity_id,
  Name AS opportunity_name,
  AccountId AS account_id,
  OwnerId AS owner_id,

  -- Date fields
  SQL_Date__c AS s2_date_original,
  CAST(SQL_Date__c AS DATE) AS s2_date,
  DATE_TRUNC(CAST(SQL_Date__c AS DATE), MONTH) AS s2_date_cleansed,

  CAST(CloseDate AS DATE) AS close_date,
  DATE_TRUNC(CAST(CloseDate AS DATE), MONTH) AS close_month,

  CAST(CreatedDate AS DATE) AS created_date,

  -- Amount fields
  First_Pipeline_ACV__c AS s2_piped_acv,
  S2_Piped_iACV__c AS s2_piped_iacv,
  Amount AS amount,
  iACV__c AS iacv,
  Available_To_Renew_Dollars__c AS available_to_renew_dollars,

  -- Venue counts
  of_Deal_Venues__c AS deal_venue_count,
  Available_To_Renew_Venues__c AS available_to_renew_venues,

  -- Theater mapping
  Internal_Region__c AS internal_region_original,
  CASE
    WHEN UPPER(Internal_Region__c) IN ('ANZ', 'INDIA', 'SINGAPORE', 'APAC') THEN 'APAC'
    WHEN UPPER(Internal_Region__c) IN ('EUROPE', 'MEA', 'EMEA') THEN 'EMEA'
    WHEN UPPER(Internal_Region__c) IN ('NORTH AMER', 'SOUTH AMER', 'AMER') THEN 'AMER'
    ELSE 'Unknown'
  END AS theater,

  -- Source (for existing business, may be different)
  EB_Lead_Source__c AS eb_lead_source,
  CASE
    WHEN Converting_Inbound__c = TRUE THEN 'Inbound'
    WHEN Converting_Outbound__c = TRUE THEN 'Outbound'
    ELSE 'Existing Business'
  END AS source_mapped,

  -- Business classification
  Account_Vertical__c AS business_unit,
  Account_Sub_Vertical__c AS sub_vertical,
  Account_Segment__c AS segment,

  -- Type fields
  Type__c AS type,
  Sub_Type__c AS sub_type,

  -- Stage and status
  StageName AS stage_name,
  IsClosed AS is_closed,
  IsWon AS is_won,
  Is_SQL__c AS is_s2,

  -- Renewal specific
  Renewal_Manager__c AS renewal_manager,
  Expected_Renewal_Date__c AS expected_renewal_date,

  -- Metadata
  CreatedDate AS created_date_time,
  LastModifiedDate AS last_modified_date

FROM
  `ent-data-warehouse-dev.ext_salesforce.opportunity`
WHERE
  Is_SQL__c = TRUE  -- Only S2 qualified opportunities
  AND Type__c IN ('Existing Logo', 'Renewal', 'Operations')  -- Existing business types
  AND SQL_Date__c IS NOT NULL
;

-- ============================================================================
-- STEP 3: CREATE MONTHLY PIPELINE BY THEATER, SOURCE, AND SEGMENT
-- ============================================================================
-- This view aggregates pipeline similar to how Excel SUMIFS formulas work
-- Replicates the calculations in Inbound Pipeline, Outbound Pipeline sheets

CREATE OR REPLACE VIEW `ent-data-warehouse-dev.salesforce_kpi_analysis.pipeline_monthly_by_theater_source_segment` AS
SELECT
  s2_date_cleansed AS pipeline_month,
  theater,
  source_mapped,
  business_unit,
  segment,

  -- Pipeline metrics
  SUM(s2_piped_acv) AS total_pipeline_value,
  SUM(s2_piped_iacv) AS total_pipeline_iacv,
  COUNT(*) AS opportunity_count,

  -- Average metrics
  AVG(s2_piped_acv) AS avg_deal_size,

  -- Stage breakdown
  SUM(CASE WHEN is_won = TRUE THEN s2_piped_acv ELSE 0 END) AS won_value,
  SUM(CASE WHEN is_closed = FALSE THEN s2_piped_acv ELSE 0 END) AS open_pipeline_value,

  COUNT(CASE WHEN is_won = TRUE THEN 1 END) AS won_count,
  COUNT(CASE WHEN is_closed = FALSE THEN 1 END) AS open_pipeline_count

FROM
  `ent-data-warehouse-dev.salesforce_kpi_analysis.pipeline_new_logo_cleansed`
GROUP BY
  pipeline_month,
  theater,
  source_mapped,
  business_unit,
  segment
;

-- ============================================================================
-- STEP 4: CREATE MONTHLY PIPELINE BY THEATER AND SOURCE (SIMPLIFIED)
-- ============================================================================
-- This view matches the Excel Pipeline sheet structure more closely
-- Rows 28-30 (APAC: Inbound, Outbound, Partnerships)
-- Rows 38-40 (EMEA: Inbound, Outbound, Partnerships)
-- Rows 48-50 (AMER: Inbound, Outbound, Partnerships)

CREATE OR REPLACE VIEW `ent-data-warehouse-dev.salesforce_kpi_analysis.pipeline_monthly_by_theater_source` AS
SELECT
  s2_date_cleansed AS pipeline_month,
  theater,
  source_mapped,

  -- New Logo Pipeline
  SUM(s2_piped_acv) AS new_logo_pipeline,
  COUNT(*) AS new_logo_opp_count,
  AVG(s2_piped_acv) AS new_logo_avg_deal_size,

  -- Open pipeline only
  SUM(CASE WHEN is_closed = FALSE THEN s2_piped_acv ELSE 0 END) AS open_pipeline,
  COUNT(CASE WHEN is_closed = FALSE THEN 1 END) AS open_opp_count

FROM
  `ent-data-warehouse-dev.salesforce_kpi_analysis.pipeline_new_logo_cleansed`
GROUP BY
  pipeline_month,
  theater,
  source_mapped
;

-- ============================================================================
-- STEP 5: CREATE MONTHLY TOTAL PIPELINE BY SOURCE
-- ============================================================================
-- This view matches Excel Pipeline sheet rows 13-15
-- Row 13: Total Inbound = SUM(APAC + EMEA + AMER Inbound)
-- Row 14: Total Outbound = SUM(APAC + EMEA + AMER Outbound)
-- Row 15: Total Partnerships = SUM(APAC + EMEA + AMER Partnerships)

CREATE OR REPLACE VIEW `ent-data-warehouse-dev.salesforce_kpi_analysis.pipeline_monthly_by_source` AS
SELECT
  s2_date_cleansed AS pipeline_month,
  source_mapped,

  -- Total across all theaters
  SUM(s2_piped_acv) AS total_pipeline,
  COUNT(*) AS opportunity_count,

  -- By theater
  SUM(CASE WHEN theater = 'APAC' THEN s2_piped_acv ELSE 0 END) AS apac_pipeline,
  SUM(CASE WHEN theater = 'EMEA' THEN s2_piped_acv ELSE 0 END) AS emea_pipeline,
  SUM(CASE WHEN theater = 'AMER' THEN s2_piped_acv ELSE 0 END) AS amer_pipeline,

  COUNT(CASE WHEN theater = 'APAC' THEN 1 END) AS apac_count,
  COUNT(CASE WHEN theater = 'EMEA' THEN 1 END) AS emea_count,
  COUNT(CASE WHEN theater = 'AMER' THEN 1 END) AS amer_count

FROM
  `ent-data-warehouse-dev.salesforce_kpi_analysis.pipeline_new_logo_cleansed`
WHERE
  is_closed = FALSE  -- Open pipeline only
GROUP BY
  pipeline_month,
  source_mapped
;

-- ============================================================================
-- STEP 6: CREATE MONTHLY TOTAL PIPELINE BY THEATER
-- ============================================================================
-- This view matches Excel Pipeline sheet rows 20-22
-- Row 20: APAC Total = APAC Inbound + Outbound + Partnerships + Existing
-- Row 21: EMEA Total = EMEA Inbound + Outbound + Partnerships + Existing
-- Row 22: AMER Total = AMER Inbound + Outbound + Partnerships + Existing

CREATE OR REPLACE VIEW `ent-data-warehouse-dev.salesforce_kpi_analysis.pipeline_monthly_by_theater` AS
WITH new_logo AS (
  SELECT
    s2_date_cleansed AS pipeline_month,
    theater,
    SUM(s2_piped_acv) AS new_logo_pipeline,
    COUNT(*) AS new_logo_count
  FROM
    `ent-data-warehouse-dev.salesforce_kpi_analysis.pipeline_new_logo_cleansed`
  WHERE
    is_closed = FALSE
  GROUP BY pipeline_month, theater
),
existing_logo AS (
  SELECT
    s2_date_cleansed AS pipeline_month,
    theater,
    SUM(s2_piped_acv) AS existing_logo_pipeline,
    COUNT(*) AS existing_logo_count
  FROM
    `ent-data-warehouse-dev.salesforce_kpi_analysis.pipeline_existing_logo_cleansed`
  WHERE
    is_closed = FALSE
  GROUP BY pipeline_month, theater
)
SELECT
  COALESCE(n.pipeline_month, e.pipeline_month) AS pipeline_month,
  COALESCE(n.theater, e.theater) AS theater,

  COALESCE(n.new_logo_pipeline, 0) AS new_logo_pipeline,
  COALESCE(e.existing_logo_pipeline, 0) AS existing_logo_pipeline,
  COALESCE(n.new_logo_pipeline, 0) + COALESCE(e.existing_logo_pipeline, 0) AS total_pipeline,

  COALESCE(n.new_logo_count, 0) AS new_logo_count,
  COALESCE(e.existing_logo_count, 0) AS existing_logo_count,
  COALESCE(n.new_logo_count, 0) + COALESCE(e.existing_logo_count, 0) AS total_count

FROM
  new_logo n
FULL OUTER JOIN
  existing_logo e
ON
  n.pipeline_month = e.pipeline_month
  AND n.theater = e.theater
;

-- ============================================================================
-- STEP 7: CREATE GRAND TOTAL MONTHLY PIPELINE
-- ============================================================================
-- This view matches Excel Pipeline sheet row 18/23 "Total Pipeline"
-- Total Pipeline = Sum of all theaters (APAC + EMEA + AMER)

CREATE OR REPLACE VIEW `ent-data-warehouse-dev.salesforce_kpi_analysis.pipeline_monthly_totals` AS
SELECT
  pipeline_month,

  SUM(new_logo_pipeline) AS total_new_logo_pipeline,
  SUM(existing_logo_pipeline) AS total_existing_logo_pipeline,
  SUM(total_pipeline) AS total_pipeline,

  SUM(new_logo_count) AS total_new_logo_count,
  SUM(existing_logo_count) AS total_existing_logo_count,
  SUM(total_count) AS total_opportunity_count,

  -- By theater breakdown
  SUM(CASE WHEN theater = 'APAC' THEN total_pipeline ELSE 0 END) AS apac_total,
  SUM(CASE WHEN theater = 'EMEA' THEN total_pipeline ELSE 0 END) AS emea_total,
  SUM(CASE WHEN theater = 'AMER' THEN total_pipeline ELSE 0 END) AS amer_total

FROM
  `ent-data-warehouse-dev.salesforce_kpi_analysis.pipeline_monthly_by_theater`
GROUP BY
  pipeline_month
;

-- ============================================================================
-- STEP 8: CREATE CURRENT MONTH PIPELINE VIEW
-- ============================================================================
-- Similar to how Excel shows current month in column C

CREATE OR REPLACE VIEW `ent-data-warehouse-dev.salesforce_kpi_analysis.pipeline_current_month` AS
SELECT
  theater,
  source_mapped,
  business_unit,
  segment,
  SUM(s2_piped_acv) AS pipeline_value,
  COUNT(*) AS opportunity_count
FROM
  `ent-data-warehouse-dev.salesforce_kpi_analysis.pipeline_new_logo_cleansed`
WHERE
  s2_date_cleansed = DATE_TRUNC(CURRENT_DATE(), MONTH)
  AND is_closed = FALSE
GROUP BY
  theater,
  source_mapped,
  business_unit,
  segment
;

-- ============================================================================
-- VALIDATION QUERIES
-- ============================================================================

-- Query 1: Get January 2025 Pipeline by Theater and Source (matches Excel AL columns)
SELECT
  theater,
  source_mapped,
  SUM(s2_piped_acv) AS pipeline_value,
  COUNT(*) AS opportunity_count
FROM
  `ent-data-warehouse-dev.salesforce_kpi_analysis.pipeline_new_logo_cleansed`
WHERE
  s2_date_cleansed = '2025-01-01'
  AND is_closed = FALSE
GROUP BY
  theater,
  source_mapped
ORDER BY
  theater,
  source_mapped;

-- Query 2: Get January 2025 Total Inbound Pipeline (matches Excel AL13)
SELECT
  SUM(s2_piped_acv) AS total_inbound_pipeline
FROM
  `ent-data-warehouse-dev.salesforce_kpi_analysis.pipeline_new_logo_cleansed`
WHERE
  s2_date_cleansed = '2025-01-01'
  AND source_mapped = 'Inbound'
  AND is_closed = FALSE;

-- Query 3: Compare against Excel values for validation
SELECT
  pipeline_month,
  theater,
  source_mapped,
  total_pipeline_value AS sql_pipeline_value
FROM
  `ent-data-warehouse-dev.salesforce_kpi_analysis.pipeline_monthly_by_theater_source_segment`
WHERE
  pipeline_month >= '2025-01-01'
  AND pipeline_month <= '2025-10-01'
ORDER BY
  pipeline_month,
  theater,
  source_mapped;

-- ============================================================================
-- END OF PIPELINE BIGQUERY IMPLEMENTATION
-- ============================================================================
