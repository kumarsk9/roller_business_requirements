-- ============================================================================
-- PIPELINE COLUMN C (October 2025 ACT) - BigQuery SQL Implementation
-- ============================================================================
--
-- PURPOSE: Replicate Excel Pipeline sheet Column C rows 13-23
-- DATASET: ent-data-warehouse-dev.ext_salesforce.opportunity
-- TARGET MONTH: OCTOBER 2025 (not November)
--
-- ============================================================================

-- Set the target month to OCTOBER 2025
DECLARE target_month DATE DEFAULT '2025-10-01';

-- ============================================================================
-- STEP 1: Create base dataset from Opportunity table
-- ============================================================================

WITH pipeline_base AS (
  SELECT
    o.Id AS opportunity_id,
    o.Name AS opportunity_name,
    o.AccountId,
    o.Type AS opportunity_type,

    -- S2 Pipeline Date (cleansed to month)
    DATE_TRUNC(DATE(o.SQL_Date__c), MONTH) AS s2_month,

    -- S2 Pipeline ACV (the value field)
    o.First_Pipeline_ACV__c AS pipeline_acv,

    -- Theater mapping (NULL defaults to AMER per business rule)
    CASE
      WHEN o.Internal_Region__c IN ('ANZ', 'India', 'Singapore', 'APAC') THEN 'APAC'
      WHEN o.Internal_Region__c IN ('Europe', 'MEA', 'EMEA') THEN 'EMEA'
      WHEN o.Internal_Region__c LIKE '%AMER%'
        OR o.Internal_Region__c IN ('North AMER', 'South AMER') THEN 'AMER'
      WHEN o.Internal_Region__c IS NULL THEN 'AMER'
      ELSE 'AMER'
    END AS theater,

    -- Source mapping (Inbound/Outbound/Partnerships)
    CASE
      WHEN o.Converting_Inbound__c = TRUE THEN 'Inbound'
      WHEN o.Converting_Outbound__c = TRUE THEN 'Outbound'
      WHEN o.Partner_Account__c IS NOT NULL THEN 'Partnerships'
      ELSE 'Unknown'
    END AS source,

    -- Business type (New Logo vs Existing)
    CASE
      WHEN o.Type IN ('New Logo', 'New Business') THEN 'New Logo'
      WHEN o.Type IN ('Upsell', 'Cross-sell', 'Renewal', 'Existing Business') THEN 'Existing Logo'
      ELSE 'Other'
    END AS business_type,

    -- Include S2 qualified flag
    o.Is_SQL__c AS is_s2,
    o.IsClosed AS is_closed,
    o.IsWon AS is_won

  FROM
    `ent-data-warehouse-dev.ext_salesforce.opportunity` o
  WHERE
    -- Only S2 qualified opportunities
    o.Is_SQL__c = TRUE
    -- Must have S2 date
    AND o.SQL_Date__c IS NOT NULL
    -- Must have pipeline value
    AND o.First_Pipeline_ACV__c > 0
    -- Not deleted
    AND COALESCE(o.IsDeleted, FALSE) = FALSE
),

-- ============================================================================
-- STEP 2: Filter for target month (October 2025)
-- ============================================================================

pipeline_october AS (
  SELECT *
  FROM pipeline_base
  WHERE s2_month = target_month
),

-- ============================================================================
-- STEP 3: Aggregate by Source (Inbound/Outbound/Partnerships)
-- ============================================================================

pipeline_by_source AS (
  SELECT
    source,
    business_type,
    COUNT(*) AS opportunity_count,
    SUM(pipeline_acv) AS total_pipeline_acv
  FROM pipeline_october
  GROUP BY source, business_type
),

-- ============================================================================
-- STEP 4: Aggregate by Theater (APAC/EMEA/AMER)
-- ============================================================================

pipeline_by_theater AS (
  SELECT
    theater,
    COUNT(*) AS opportunity_count,
    SUM(pipeline_acv) AS total_pipeline_acv
  FROM pipeline_october
  GROUP BY theater
)

-- ============================================================================
-- FINAL OUTPUT: Match Excel Pipeline sheet Column C rows 13-23
-- ============================================================================

SELECT
  '=== OCTOBER 2025 ACT - PIPELINE VALUES ===' AS section,
  CAST(NULL AS STRING) AS metric,
  CAST(NULL AS FLOAT64) AS value,
  CAST(NULL AS INT64) AS opportunity_count

UNION ALL

-- Row 13: Inbound (New Logo only)
SELECT
  'Row 13' AS section,
  'Inbound' AS metric,
  SUM(total_pipeline_acv) AS value,
  SUM(opportunity_count) AS opportunity_count
FROM pipeline_by_source
WHERE source = 'Inbound' AND business_type = 'New Logo'

UNION ALL

-- Row 14: Outbound (New Logo only)
SELECT
  'Row 14' AS section,
  'Outbound' AS metric,
  SUM(total_pipeline_acv) AS value,
  SUM(opportunity_count) AS opportunity_count
FROM pipeline_by_source
WHERE source = 'Outbound' AND business_type = 'New Logo'

UNION ALL

-- Row 15: Partnerships (New Logo only)
SELECT
  'Row 15' AS section,
  'Partnerships' AS metric,
  COALESCE(SUM(total_pipeline_acv), 0) AS value,
  COALESCE(SUM(opportunity_count), 0) AS opportunity_count
FROM pipeline_by_source
WHERE source = 'Partnerships' AND business_type = 'New Logo'

UNION ALL

-- Row 16: Total New Sales (sum of rows 13-15)
SELECT
  'Row 16' AS section,
  'Total New Sales' AS metric,
  SUM(total_pipeline_acv) AS value,
  SUM(opportunity_count) AS opportunity_count
FROM pipeline_by_source
WHERE business_type = 'New Logo'

UNION ALL

-- Row 17: Existing Business
SELECT
  'Row 17' AS section,
  'Existing Business' AS metric,
  COALESCE(SUM(total_pipeline_acv), 0) AS value,
  COALESCE(SUM(opportunity_count), 0) AS opportunity_count
FROM pipeline_by_source
WHERE business_type = 'Existing Logo'

UNION ALL

-- Row 18: Total Pipeline (sum of rows 16-17)
SELECT
  'Row 18' AS section,
  'Total Pipeline' AS metric,
  SUM(total_pipeline_acv) AS value,
  SUM(opportunity_count) AS opportunity_count
FROM pipeline_by_source

UNION ALL

SELECT
  '=== BY THEATER ===' AS section,
  CAST(NULL AS STRING) AS metric,
  CAST(NULL AS FLOAT64) AS value,
  CAST(NULL AS INT64) AS opportunity_count

UNION ALL

-- Row 20: APAC
SELECT
  'Row 20' AS section,
  'APAC' AS metric,
  COALESCE(total_pipeline_acv, 0) AS value,
  COALESCE(opportunity_count, 0) AS opportunity_count
FROM pipeline_by_theater
WHERE theater = 'APAC'

UNION ALL

-- Row 21: EMEA
SELECT
  'Row 21' AS section,
  'EMEA' AS metric,
  COALESCE(total_pipeline_acv, 0) AS value,
  COALESCE(opportunity_count, 0) AS opportunity_count
FROM pipeline_by_theater
WHERE theater = 'EMEA'

UNION ALL

-- Row 22: AMER
SELECT
  'Row 22' AS section,
  'AMER' AS metric,
  COALESCE(total_pipeline_acv, 0) AS value,
  COALESCE(opportunity_count, 0) AS opportunity_count
FROM pipeline_by_theater
WHERE theater = 'AMER'

UNION ALL

-- Row 23: Total Pipeline (sum of theaters)
SELECT
  'Row 23' AS section,
  'Total Pipeline (by Theater)' AS metric,
  SUM(total_pipeline_acv) AS value,
  SUM(opportunity_count) AS opportunity_count
FROM pipeline_by_theater

ORDER BY section;
