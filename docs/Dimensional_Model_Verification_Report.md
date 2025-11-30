# Dimensional Model Design Verification Report

**Date:** December 2025
**Purpose:** Verify that `Dimensional_Model_Design_Phase1.md` reflects latest findings from MQL and Pipeline analysis

---

## Executive Summary

After comparing the Dimensional Model Design document with the validated MQL and Pipeline analysis findings, **several discrepancies and missing details** were identified. This report documents these issues and provides recommendations for updates.

---

## ✅ CORRECTLY DOCUMENTED

### MQL Definition - Core Logic
- ✅ Uses `Inbound_Outbound_Partner__c = 'Inbound'` as primary filter
- ✅ Uses `CreatedDate` truncated to month (not Latest_Qualified_Date__c)
- ✅ MQL date logic correctly documented

### Pipeline - Source Classification
- ✅ Uses `Converting_Inbound__c` and `Converting_Outbound__c` for opportunity source
- ✅ Inbound/Outbound classification logic is correct

---

## ⚠️ DISCREPANCIES FOUND

### 1. MQL Theater Field Mapping (CRITICAL)

**Current Document (Section 12.1, lines 1453, 1466-1472):**
```sql
Internal_Region__c AS region_raw,
CASE
  WHEN UPPER(Internal_Region__c) IN ('ANZ', 'INDIA', 'SINGAPORE') THEN 'APAC'
  ...
END AS theater
```

**Actual Finding (MQL Analysis):**
- **Leads use `Theater__c` field**, NOT `Internal_Region__c`
- `Internal_Region__c` is used for **Opportunities**, not Leads
- Theater defaults to 'AMER' if `Theater__c` is blank

**Correct Mapping:**
```sql
-- For Leads (MQL)
COALESCE(Theater__c, 'AMER') AS theater

-- For Opportunities (Pipeline)
CASE
  WHEN Internal_Region__c IN ('ANZ', 'India', 'Singapore') THEN 'APAC'
  WHEN Internal_Region__c IN ('Europe', 'MEA') THEN 'EMEA'
  WHEN Internal_Region__c LIKE '%AMER%' THEN 'AMER'
  ELSE 'Unknown'
END AS theater
```

**Impact:** High - This would cause incorrect theater assignments for MQL calculations

---

### 2. MQL Exclusion Logic (MISSING)

**Current Document:** Only mentions `Inbound_Outbound_Partner__c = 'Inbound'`

**Actual Finding (MQL Analysis):**
MQL calculation must **exclude** leads where:
1. `Latest_Lead_Source__c IN ('Inbound/Webinar', 'Outbound - Webinar', 'Partner')` → These become "Not MQL"
2. `Test_Lead__c = TRUE` → Test leads excluded
3. `IsDeleted = TRUE` → Deleted leads excluded

**Missing Logic:**
```sql
-- Source Mapped logic (from MQL analysis)
CASE
  WHEN Latest_Lead_Source__c IN ('Inbound/Webinar', 'Outbound - Webinar', 'Partner')
    THEN 'Not MQL'
  WHEN Inbound_Outbound_Partner__c IS NULL OR Inbound_Outbound_Partner__c = ''
    THEN 'Inbound'  -- Default to Inbound if blank
  ELSE Inbound_Outbound_Partner__c
END AS source_mapped

-- Then filter
WHERE source_mapped = 'Inbound'
  AND COALESCE(Test_Lead__c, FALSE) = FALSE
  AND IsDeleted = FALSE
```

**Impact:** Medium - Missing exclusions could inflate MQL counts

---

### 3. MQL Theater Default Logic (MISSING)

**Current Document:** Does not mention default to 'AMER'

**Actual Finding:**
- If `Theater__c` is blank, it defaults to 'AMER'
- This is critical for ensuring all leads have a theater assignment

**Missing Logic:**
```sql
COALESCE(Theater__c, 'AMER') AS theater
```

**Impact:** Medium - Leads without theater would be excluded or misclassified

---

### 4. Pipeline Date Field (INCORRECT)

**Current Document (Section 5.3, line 335):**
```sql
**pipeline_date** | TIMESTAMP | S2 pipeline date | Pipeline_Date__c |
```

**Actual Finding (Pipeline Analysis):**
- Pipeline uses **`SQL_Date__c`** (S2 Date), NOT `Pipeline_Date__c`
- This is the date when opportunity reaches Stage 2 (qualified pipeline)
- Must be truncated to month for grouping

**Correct Field:**
```sql
**pipeline_date** | TIMESTAMP | S2 pipeline date | SQL_Date__c |
```

**Impact:** High - Wrong field would cause incorrect pipeline date assignments

---

### 5. Pipeline Value Field (MISSING)

**Current Document:** Uses generic `amount` field

**Actual Finding (Pipeline Analysis):**
- Pipeline uses **`First_Pipeline_ACV__c`** (S2 Piped ACV), NOT standard `Amount`
- This is the pipeline value at Stage 2 qualification
- More accurate for forecasting than standard Amount field

**Missing Specification:**
```sql
**s2_piped_acv** | NUMERIC | S2 Pipeline ACV | First_Pipeline_ACV__c |
```

**Impact:** High - Using wrong field would cause incorrect pipeline values

---

### 6. Pipeline S2 Qualification Filter (MISSING)

**Current Document:** Does not specify how to filter for S2 qualified opportunities

**Actual Finding (Pipeline Analysis):**
- Must filter for `Is_SQL__c = TRUE` (S2 qualified flag)
- This identifies opportunities that have reached Stage 2 (qualified pipeline)

**Missing Filter:**
```sql
WHERE Is_SQL__c = TRUE  -- Only S2 qualified opportunities
  AND IsClosed = FALSE  -- Open pipeline only
  AND SQL_Date__c IS NOT NULL  -- Must have S2 date
  AND First_Pipeline_ACV__c > 0  -- Must have pipeline value
```

**Impact:** High - Without this filter, would include non-qualified opportunities

---

### 7. MQL Channel Mapping (INCOMPLETE)

**Current Document:** Mentions channel mapping but doesn't provide complete logic

**Actual Finding (MQL Analysis):**
Complete channel mapping logic:
```sql
CASE
  WHEN Latest_Lead_Source__c = 'Event/Trade Show - Inbound' THEN 'Events'
  WHEN HS_Latest_Source__c = 'PAID_SEARCH' THEN 'Paid Search'
  WHEN HS_Latest_Source__c = 'DIRECT_TRAFFIC' THEN 'Direct'
  WHEN HS_Latest_Source__c = 'ORGANIC_SEARCH' THEN 'Organic Search'
  WHEN HS_Latest_Source__c = 'REFERRALS' THEN 'Referrals'
  WHEN HS_Latest_Source__c = 'EMAIL_MARKETING' THEN 'Email'
  WHEN HS_Latest_Source__c = 'OFFLINE' THEN 'Events'
  ELSE 'Other'
END AS channel_mapped
```

**Impact:** Low - Channel mapping is nice-to-have but not critical for core MQL count

---

### 8. Pipeline Theater Data Quality Issue (MISSING)

**Current Document:** Does not mention data quality issue

**Actual Finding (Pipeline Analysis):**
- **60% of S2 opportunities have NULL Internal_Region__c**
- $43M in pipeline value unassigned to theater
- Excel has these pre-mapped, but BigQuery shows as "Unknown"
- Should document this as a known data quality issue

**Impact:** Medium - Important to document for stakeholders understanding variances

---

### 9. Fact Table Field Mappings (INCOMPLETE)

**Current Document (Section 5.1 - fact_lead_snapshot):**
- Line 219: Uses `Internal_Region__c` for `internal_region` field
- Should use `Theater__c` for leads

**Current Document (Section 5.3 - fact_opportunity_snapshot):**
- Line 335: Uses `Pipeline_Date__c` instead of `SQL_Date__c`
- Missing `s2_piped_acv` field using `First_Pipeline_ACV__c`
- Missing `is_s2` field using `Is_SQL__c`

**Impact:** High - Fact table schemas need correction

---

## 📋 RECOMMENDED UPDATES

### Priority 1: Critical Corrections

1. **Update MQL Theater Field (Section 12.1)**
   - Change from `Internal_Region__c` to `Theater__c` for leads
   - Add default to 'AMER' logic

2. **Update Pipeline Date Field (Section 5.3)**
   - Change `pipeline_date` source from `Pipeline_Date__c` to `SQL_Date__c`

3. **Add Pipeline Value Field (Section 5.3)**
   - Add `s2_piped_acv` field using `First_Pipeline_ACV__c`

4. **Add Pipeline S2 Filter (Section 5.3)**
   - Document `Is_SQL__c = TRUE` filter requirement

### Priority 2: Important Additions

5. **Complete MQL Exclusion Logic (Section 12.1)**
   - Add Latest_Lead_Source__c exclusion logic
   - Add Test_Lead__c exclusion
   - Add IsDeleted exclusion

6. **Update Fact Table Schemas (Sections 5.1, 5.3)**
   - Correct field mappings in fact_lead_snapshot
   - Correct field mappings in fact_opportunity_snapshot

7. **Add Data Quality Notes (Section 12)**
   - Document Internal_Region__c NULL issue for opportunities
   - Document expected variances

### Priority 3: Enhancements

8. **Complete Channel Mapping Logic (Section 12.1)**
   - Add full channel mapping CASE statement

9. **Add Theater Default Documentation (Section 12.1)**
   - Document 'AMER' default for leads

---

## ✅ VALIDATION CHECKLIST

- [ ] MQL uses `Theater__c` (not `Internal_Region__c`) for leads
- [ ] MQL theater defaults to 'AMER' when blank
- [ ] MQL excludes Latest_Lead_Source__c webinars/partner
- [ ] MQL excludes Test_Lead__c = TRUE
- [ ] Pipeline uses `SQL_Date__c` (not `Pipeline_Date__c`)
- [ ] Pipeline uses `First_Pipeline_ACV__c` (not `Amount`)
- [ ] Pipeline filters for `Is_SQL__c = TRUE`
- [ ] Fact table schemas match validated field mappings
- [ ] Data quality issues documented

---

## 📝 SPECIFIC LINE REFERENCES

### Section 5.1 (fact_lead_snapshot)
- **Line 219:** Change `Internal_Region__c` to `Theater__c`
- **Line 227:** Add complete MQL logic with exclusions
- **Line 228:** Clarify mql_date uses CreatedDate (not LeadHistory)

### Section 5.3 (fact_opportunity_snapshot)
- **Line 335:** Change `Pipeline_Date__c` to `SQL_Date__c`
- **Add:** `s2_piped_acv` field using `First_Pipeline_ACV__c`
- **Add:** `is_s2` field using `Is_SQL__c`
- **Line 325:** Keep `Internal_Region__c` (correct for opportunities)

### Section 12.1 (MQL Definition Logic)
- **Line 1442-1446:** Add exclusion logic for Latest_Lead_Source__c
- **Line 1453:** Change `Internal_Region__c` to `Theater__c`
- **Line 1466-1472:** Update theater mapping to use `Theater__c` with default
- **Add:** Test_Lead__c and IsDeleted exclusions

### Section 12.2 (Inbound vs. Outbound)
- **Line 1487:** Keep Converting_Inbound__c (correct for opportunities)
- **Add:** Note that leads use Inbound_Outbound_Partner__c

---

## 🎯 CONCLUSION

The Dimensional Model Design document has the **correct high-level approach** but contains **several field mapping discrepancies** that need correction before implementation. The most critical issues are:

1. **MQL theater field** (Theater__c vs Internal_Region__c)
2. **Pipeline date field** (SQL_Date__c vs Pipeline_Date__c)
3. **Pipeline value field** (First_Pipeline_ACV__c vs Amount)
4. **MQL exclusion logic** (missing exclusions)

**Recommendation:** Update the document with the corrections identified above before proceeding with dbt model implementation.

---

**Status:** ⚠️ **UPDATES REQUIRED**
**Next Step:** Update `Dimensional_Model_Design_Phase1.md` with corrections

