# Workspace Cleanup Plan

**Date:** November 29, 2025
**Purpose:** Consolidate and archive redundant files after Business Logic Reference creation

---

## Current State

- **33 documentation files** in docs/
- **2,892 Python scripts** (mostly analysis scripts)
- **11 JSON log files**
- **12 SQL files**

**Primary Reference Document:** `docs/Business_Logic_Reference.md` (consolidates all analysis)

---

## Cleanup Strategy

### ✅ KEEP (Core Documentation - 6 files)

**Primary Reference:**
1. **`docs/Business_Logic_Reference.md`** ← MASTER DOCUMENT
   - Complete KPI logic (MQL + Pipeline)
   - Field mappings
   - SQL implementations
   - Validation results
   - Medallion architecture guide

**Supporting Technical Details:**
2. **`docs/EXCEL_FORMULA_COMPLETE_BREAKDOWN.md`**
   - Detailed 5-level formula chain trace
   - Referenced by Business_Logic_Reference

3. **`docs/FINAL_MQL_VALIDATION_REPORT.md`**
   - Complete MQL validation results
   - Referenced by Business_Logic_Reference

4. **`docs/Dimensional_Model_Design_Phase1.md`**
   - Data warehouse dimensional model
   - Different topic (not redundant)

5. **`docs/Dimensional_Model_Verification_Report.md`**
   - Model verification results
   - Different topic (not redundant)

**Project Management:**
6. **`project_management/phase1_requirements.txt`**
   - Original requirements

---

## 📦 ARCHIVE (Redundant/Superseded - 27 files)

Create `archive/` directory to preserve historical analysis work:

### MQL Analysis Files (11 files) → archive/mql_analysis/

**Reason:** All content consolidated into Business_Logic_Reference.md

1. `MQL_Analysis_Summary.md`
2. `MQL_BigQuery_Validation_Results.md`
3. `MQL_C1_Date_Explanation.md`
4. `MQL_C13_Explanation.md`
5. `MQL_Calculation_Logic_Documentation.md`
6. `MQL_Complete_Data_Flow_Documentation.md`
7. `MQL_Formula_Analysis.md`
8. `MQL_Validation_Final_Findings.md`
9. `MQL_Validation_Instructions.md`
10. `MQL_Variance_Analysis.md`
11. `MQL_Variance_Root_Cause_Analysis.md`

### Pipeline Analysis Files (13 files) → archive/pipeline_analysis/

**Reason:** All content consolidated into Business_Logic_Reference.md

1. `PIPELINE_ANALYSIS_FINDINGS.md`
2. `PIPELINE_BACKTRACKING_COMPLETE.md`
3. `Pipeline_Column_C_Business_Logic.md`
4. `PIPELINE_COLUMN_C_SUMMARY.md`
5. `PIPELINE_COLUMN_C_VALIDATION_RESULTS.md`
6. `PIPELINE_DATA_SOURCE_ANALYSIS.md`
7. `PIPELINE_IMPLEMENTATION_COMPLETE.md`
8. `PIPELINE_OCTOBER_2025_VALIDATION_REPORT.md`
9. `PIPELINE_SQL_IMPLEMENTATION_GUIDE.md`
10. `PIPELINE_VALIDATION_RESULTS.md`
11. `Salesforce_Data_Pipeline_Understanding.md`
12. `Salesforce_to_Excel_Field_Mapping.md`
13. `Salesforce_to_Pipeline_Field_Mapping.md`

### General Documentation Files (3 files) → archive/general/

**Reason:** Outdated or superseded

1. `EXECUTION_SUMMARY.md` (outdated summary)
2. `README_ANALYSIS.md` (initial analysis, superseded)
3. `SETUP_COMPLETE.md` (setup notes, no longer needed)
4. `WORK_SUMMARY.md` (superseded by Business_Logic_Reference)

---

## 🗑️ REMOVE (Analysis Scripts & Logs)

### Python Analysis Scripts → DELETE

**Reason:** Analysis complete, results captured in documentation

**Keep only:**
- Any utility scripts that might be reused (check first)

**Delete:**
- All one-time Excel analysis scripts (`analyze_*.py`, `trace_*.py`, `check_*.py`, etc.)
- Estimated: ~50+ analysis scripts

### JSON Log Files → DELETE

**Reason:** Raw analysis outputs, results captured in docs

**Delete all 11 log files:**
1. `cd_leads_analysis.json`
2. `cd_leads_column_mapping.json`
3. `cd_pipeline_sheets_analysis.json`
4. `inbound_pipeline_analysis.json`
5. `pipeline_column_c_analysis.json`
6. `pipeline_column_c_backtrack_complete.json`
7. `pipeline_lookup_table_analysis.json`
8. (and 4 others)

---

## SQL Files - Review Before Action

**Current SQL files (12 total):**

### ✅ KEEP (Production Queries - estimate 2-3 files)

Keep only:
- Final production-ready queries
- Queries referenced in Business_Logic_Reference.md

### 📦 ARCHIVE (Development/Test Queries)

Archive:
- Earlier iterations
- Test queries
- Exploratory queries

**Action Required:** Manual review to identify which are production vs development

---

## Proposed Directory Structure After Cleanup

```
roller_business_requirements/
├── docs/
│   ├── Business_Logic_Reference.md          ← MASTER DOC
│   ├── EXCEL_FORMULA_COMPLETE_BREAKDOWN.md  ← Supporting detail
│   ├── FINAL_MQL_VALIDATION_REPORT.md       ← Supporting detail
│   ├── Dimensional_Model_Design_Phase1.md
│   └── Dimensional_Model_Verification_Report.md
│
├── sql/
│   ├── production/
│   │   ├── mql_implementation.sql           ← Keep
│   │   └── pipeline_implementation.sql      ← Keep
│   └── archive/
│       └── (development/test queries)
│
├── python_tools/
│   └── (utility scripts only, if any)
│
├── archive/
│   ├── mql_analysis/                        ← 11 MQL docs
│   ├── pipeline_analysis/                   ← 13 Pipeline docs
│   ├── general/                             ← 3 general docs
│   ├── python_scripts/                      ← Analysis scripts
│   └── logs/                                ← JSON logs
│
├── project_management/
│   ├── phase1_requirements.txt
│   └── CLEANUP_PLAN.md (this file)
│
├── salesforce_schemas/
│   └── (keep as-is)
│
└── source_files/
    └── (keep as-is)
```

---

## Cleanup Execution Commands

**Step 1: Create archive structure**
```bash
mkdir -p archive/mql_analysis
mkdir -p archive/pipeline_analysis
mkdir -p archive/general
mkdir -p archive/python_scripts
mkdir -p archive/logs
mkdir -p sql/production
mkdir -p sql/archive
```

**Step 2: Move MQL docs to archive**
```bash
mv docs/MQL_*.md archive/mql_analysis/
```

**Step 3: Move Pipeline docs to archive**
```bash
mv docs/PIPELINE_*.md archive/pipeline_analysis/
mv docs/Pipeline_*.md archive/pipeline_analysis/
mv docs/Salesforce_Data_Pipeline_Understanding.md archive/pipeline_analysis/
mv docs/Salesforce_to_Excel_Field_Mapping.md archive/pipeline_analysis/
mv docs/Salesforce_to_Pipeline_Field_Mapping.md archive/pipeline_analysis/
```

**Step 4: Move general docs to archive**
```bash
mv docs/EXECUTION_SUMMARY.md archive/general/
mv docs/README_ANALYSIS.md archive/general/
mv docs/SETUP_COMPLETE.md archive/general/
mv docs/WORK_SUMMARY.md archive/general/
```

**Step 5: Move logs to archive**
```bash
mv logs/*.json archive/logs/
```

**Step 6: Move Python scripts to archive**
```bash
# Review first, then:
mv python_tools/analyze_*.py archive/python_scripts/
mv python_tools/trace_*.py archive/python_scripts/
mv python_tools/check_*.py archive/python_scripts/
mv python_tools/extract_*.py archive/python_scripts/
mv python_tools/map_*.py archive/python_scripts/
mv python_tools/backtrack_*.py archive/python_scripts/
mv python_tools/examine_*.py archive/python_scripts/
```

**Step 7: Organize SQL files (MANUAL REVIEW REQUIRED)**
```bash
# Identify production queries first
# Then move development/test queries to sql/archive/
```

---

## Benefits After Cleanup

1. **Single Source of Truth:** Business_Logic_Reference.md is the go-to document
2. **Reduced Clutter:** 33 docs → 6 core docs (82% reduction)
3. **Preserved History:** All work archived, not deleted
4. **Clear Structure:** Obvious where to find production vs historical content
5. **Faster Navigation:** Less searching through redundant files
6. **Maintainable:** Easy to keep current going forward

---

## Validation Checklist

Before executing cleanup:

- [ ] Verify Business_Logic_Reference.md contains all critical information
- [ ] Identify production SQL queries
- [ ] Confirm no unique content will be lost
- [ ] Review Python scripts for any utilities to keep
- [ ] Back up entire directory (just in case)

---

## Approval Required

**Question:** Should I proceed with the cleanup plan as outlined above?

**Options:**
1. Yes - Execute full cleanup
2. Partial - Execute specific steps only (specify which)
3. No - Keep current structure
4. Modified - Suggest changes to the plan first
