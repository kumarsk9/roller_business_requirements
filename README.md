# ROLLER Business Requirements & Analysis Tools

This repository contains business requirements documentation and automated analysis tools for ROLLER's sales and marketing operations.

## 📁 Repository Structure

```
roller_business_requirements/
├── docs/                           # Documentation
│   ├── Salesforce_Data_Pipeline_Understanding.md  # Salesforce → BigQuery pipeline guide
│   ├── README_ANALYSIS.md                          # Excel analysis tool user guide
│   ├── SETUP_COMPLETE.md                           # Setup summary
│   ├── WORK_SUMMARY.md                             # Complete work summary
│   └── WORKSPACE_ORGANIZATION.md                   # Workspace organization guide
│
├── python_tools/                   # Python analysis scripts
│   ├── analyze_excel_optimized.py  # Main Excel analysis tool (RECOMMENDED)
│   ├── analyze_excel.py            # Full-featured version
│   ├── quick_check.py              # Excel structure checker
│   └── pyproject.toml              # Python dependencies
│
├── source_files/                   # Original business documents
│   ├── Steven - Copy of CY25 Acquisition Model.xlsx  # Acquisition model (14.3 MB)
│   ├── LL-Salesforce-131125-213047.pdf               # Salesforce process guide
│   └── Screenshot 2025-09-16 at 2.09.12 PM.png       # Supporting visual
│
├── logs/                           # Execution logs and temp files
│   └── analysis_output.log
│
├── .venv/                          # Python virtual environment (uv)
├── CLAUDE.md                       # AI assistant guidance
└── README.md                       # This file
```

## 🎯 What's Inside

### 1. Salesforce Data Pipeline Documentation
**File:** `docs/Salesforce_Data_Pipeline_Understanding.md`

Comprehensive guide for data engineers building Salesforce → Google Cloud pipelines:
- 7-stage sales process (S1-S7)
- Salesforce object relationships
- Process flow diagrams
- MEDDICC qualification framework
- BigQuery pipeline architecture
- Field mappings and metrics

### 2. Excel Formula Analysis Tool
**Files:** `python_tools/analyze_excel_optimized.py`

Automated Python tool to extract and document MQL formulas from Excel files:
- Preserves Excel formulas (not just values)
- Identifies MQL-related calculations
- Analyzes formula patterns (conditional, lookup, aggregation)
- Filters data by date range
- Generates markdown documentation

## 🚀 Quick Start

### Analyze Excel Formulas

```bash
# 1. Navigate to repository
cd roller_business_requirements

# 2. Activate virtual environment
source .venv/bin/activate

# 3. Run analysis
python python_tools/analyze_excel_optimized.py

# Output: MQL_Formula_Analysis.md (in repository root)
```

### Read Documentation

```bash
# Salesforce pipeline guide
cat docs/Salesforce_Data_Pipeline_Understanding.md

# Excel tool user guide  
cat docs/README_ANALYSIS.md

# Complete work summary
cat docs/WORK_SUMMARY.md
```

## 📋 Requirements

- **Python:** 3.9+ (3.11.13 installed)
- **Package Manager:** uv
- **Dependencies:** openpyxl, pandas, tabulate (pre-installed in .venv)

## 📖 Documentation

| Document | Description |
|----------|-------------|
| `docs/Salesforce_Data_Pipeline_Understanding.md` | Salesforce sales process for data engineers (55 KB) |
| `docs/README_ANALYSIS.md` | Excel tool usage guide (7.9 KB) |
| `docs/SETUP_COMPLETE.md` | Setup summary and next steps (9.4 KB) |
| `docs/WORK_SUMMARY.md` | Complete work summary (14 KB) |
| `docs/WORKSPACE_ORGANIZATION.md` | Workspace organization guide (16 KB) |

## 🔧 Python Tools

| Script | Purpose |
|--------|---------|
| `analyze_excel_optimized.py` | Main analysis tool - optimized for large files |
| `analyze_excel.py` | Full-featured version with detailed context |
| `quick_check.py` | Quick Excel structure checker |

## 📦 Source Files

| File | Size | Description |
|------|------|-------------|
| `Steven - Copy of CY25 Acquisition Model.xlsx` | 14.3 MB | Acquisition model with MQL formulas (44 sheets) |
| `LL-Salesforce-131125-213047.pdf` | 678 KB | Salesforce process documentation |
| `Screenshot 2025-09-16...png` | 252 KB | Supporting visual reference |

## 💡 Use Cases

### For Data Engineers
- Build Salesforce → BigQuery data pipelines
- Understand sales funnel stages and transitions
- Map Salesforce fields to warehouse schema
- Implement MQL calculation logic

### For Business Analysts
- Document MQL calculation business rules
- Understand segment definitions
- Analyze formula dependencies
- Validate acquisition model logic

### For Developers
- Translate Excel formulas to SQL/Python
- Implement automated reporting
- Build data quality checks
- Create sales analytics dashboards

## ⚙️ Configuration

Python dependencies managed by `uv`:
```toml
[project]
dependencies = [
    "openpyxl>=3.1.2",
    "pandas>=2.0.0",
    "tabulate>=0.9.0",
]
```

## 📊 Expected Output

Running the Excel analysis tool generates:

**`MQL_Formula_Analysis.md`** containing:
- Sheet overview and relationships
- MQL formula breakdown (cell location, formula, analysis)
- Business logic interpretation
- Formula patterns (conditional, lookup, aggregation)
- Data sample (Jan-Mar 2025 from Leads sheet)
- Developer implementation notes

## 🤝 Support

For questions about:
- **Salesforce processes:** See `docs/Salesforce_Data_Pipeline_Understanding.md`
- **Excel tool usage:** See `docs/README_ANALYSIS.md`
- **Setup issues:** See `docs/SETUP_COMPLETE.md`
- **Complete work summary:** See `docs/WORK_SUMMARY.md`
- **Workspace organization:** See `docs/WORKSPACE_ORGANIZATION.md`

## 📝 Notes

- Excel analysis may take 5-15 minutes for large files (14MB+)
- Pivot cache warnings are safe to ignore
- Virtual environment (.venv) is pre-configured with all dependencies

---

**Created:** November 13, 2025  
**Tools Used:** uv, Python 3.11, openpyxl, pandas  
**Status:** ✓ Production Ready
