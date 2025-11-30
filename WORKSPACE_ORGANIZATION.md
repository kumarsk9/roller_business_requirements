# Workspace Organization

## 📁 Repository Structure

```
roller_business_requirements/
│
├── 📄 README.md (5.7 KB)              # Main repository guide
├── 📄 CLAUDE.md (1.3 KB)              # AI assistant guidance
│
├── 📂 docs/                           # 📚 Documentation (4 files, 86.3 KB)
│   ├── Salesforce_Data_Pipeline_Understanding.md (55 KB)
│   │   └── Comprehensive Salesforce → BigQuery pipeline guide
│   │       • 7-stage sales process (S1-S7)
│   │       • Process flow diagrams
│   │       • MEDDICC framework
│   │       • Data pipeline architecture
│   │       • Field mappings & metrics
│   │
│   ├── README_ANALYSIS.md (7.9 KB)
│   │   └── Excel analysis tool user guide
│   │       • Installation instructions
│   │       • Usage examples
│   │       • Troubleshooting
│   │       • Customization options
│   │
│   ├── SETUP_COMPLETE.md (9.4 KB)
│   │   └── Setup summary & next steps
│   │       • What was built
│   │       • How to run analysis
│   │       • Expected output
│   │       • Technical specs
│   │
│   └── WORK_SUMMARY.md (14 KB)
│       └── Complete work summary
│           • Deliverables overview
│           • Requirements fulfilled
│           • Technical specifications
│           • Next steps
│
├── 📂 python_tools/                   # 🐍 Python Scripts (4 files, 51 KB)
│   ├── analyze_excel_optimized.py (23 KB)  ⭐ MAIN TOOL
│   │   └── Optimized Excel formula analyzer
│   │       • Preserves Excel formulas
│   │       • Extracts MQL calculations
│   │       • Filters by date (Jan-Mar 2025)
│   │       • Generates markdown report
│   │
│   ├── analyze_excel.py (27 KB)
│   │   └── Full-featured version
│   │       • More detailed context extraction
│   │       • Suitable for smaller files
│   │
│   ├── quick_check.py (770 B)
│   │   └── Excel structure checker
│   │       • Lists all sheets
│   │       • Shows dimensions
│   │       • Verifies target sheets
│   │
│   └── pyproject.toml (324 B)
│       └── Python project configuration
│           • Dependencies: openpyxl, pandas, tabulate
│           • Python version: >=3.9
│
├── 📂 source_files/                   # 📦 Original Documents (3 files, 14.9 MB)
│   ├── Steven - Copy of CY25 Acquisition Model.xlsx (14.3 MB)
│   │   └── Acquisition model with MQL formulas
│   │       • 44 sheets total
│   │       • Target: cd_Leads_CY25, Leads
│   │       • Contains MQL segment calculations
│   │
│   ├── LL-Salesforce-131125-213047.pdf (678 KB)
│   │   └── Salesforce process documentation
│   │       • Lead → Opportunity → Closed Won
│   │       • 7-stage pipeline
│   │       • TNI handoff process
│   │
│   └── Screenshot 2025-09-16 at 2.09.12 PM.png (252 KB)
│       └── Supporting visual reference
│
├── 📂 logs/                           # 📋 Logs & Temp Files (2 files)
│   ├── analysis_output.log (510 B)
│   │   └── Script execution log
│   │
│   └── ~$Steven - Copy of CY25 Acquisition Model.xlsx (165 B)
│       └── Excel temp file
│
└── 📂 .venv/                          # 🔧 Python Virtual Environment
    └── Python 3.11.13 with installed packages:
        • openpyxl 3.1.5
        • pandas 2.3.3
        • tabulate 0.9.0
        • numpy 2.3.4
        • python-dateutil 2.9
```

---

## 📊 File Organization Summary

| Folder | Files | Total Size | Purpose |
|--------|-------|------------|---------|
| **docs/** | 4 | 86.3 KB | Documentation and guides |
| **python_tools/** | 4 | 51 KB | Analysis scripts and config |
| **source_files/** | 3 | 14.9 MB | Original business documents |
| **logs/** | 2 | 675 B | Execution logs |
| **Root** | 2 | 7 KB | README and AI guidance |

**Total:** 15 files (excluding .venv, .git, .claude)

---

## 🎯 Quick Access Guide

### For Data Engineers

**Start here:**
1. 📖 Read `docs/Salesforce_Data_Pipeline_Understanding.md`
   - Understand Salesforce sales process
   - Review pipeline architecture
   - Study field mappings

2. 🐍 Run `python_tools/analyze_excel_optimized.py`
   - Extract MQL formulas
   - Understand calculation logic
   - Get business context

3. 📊 Review generated `MQL_Formula_Analysis.md`
   - Map formulas to SQL/Python
   - Identify data dependencies
   - Document business rules

### For Business Analysts

**Start here:**
1. 📖 Read `docs/WORK_SUMMARY.md`
   - Overview of deliverables
   - Business value
   - Next steps

2. 📊 Review `source_files/Steven - Copy of CY25 Acquisition Model.xlsx`
   - MQL segment definitions
   - Calculation formulas

3. 📖 Check `docs/Salesforce_Data_Pipeline_Understanding.md`
   - Sales process stages
   - MEDDICC framework
   - Post-sales handoff

### For Developers

**Start here:**
1. 📖 Read `docs/README_ANALYSIS.md`
   - Tool usage guide
   - Customization options
   - API documentation

2. 🔍 Review `python_tools/analyze_excel_optimized.py`
   - Code structure
   - Formula analysis logic
   - Markdown generation

3. ⚙️ Check `python_tools/pyproject.toml`
   - Dependencies
   - Configuration

---

## 🚀 Common Tasks

### Run Excel Analysis

```bash
# Navigate to repository
cd roller_business_requirements

# Activate environment
source .venv/bin/activate

# Run analysis (generates MQL_Formula_Analysis.md)
python python_tools/analyze_excel_optimized.py
```

### Check Excel Structure

```bash
source .venv/bin/activate
python python_tools/quick_check.py
```

### Read Documentation

```bash
# Salesforce pipeline guide
cat docs/Salesforce_Data_Pipeline_Understanding.md

# Excel tool guide
cat docs/README_ANALYSIS.md

# Work summary
cat docs/WORK_SUMMARY.md
```

### View Logs

```bash
cat logs/analysis_output.log
```

---

## 📝 File Details

### Documentation Files

| File | Purpose | Key Sections |
|------|---------|--------------|
| `Salesforce_Data_Pipeline_Understanding.md` | Salesforce → BigQuery guide | Objects, Stages S1-S7, Flow diagrams, MEDDICC, Metrics, Field mapping |
| `README_ANALYSIS.md` | Excel tool user guide | Installation, Usage, Features, Troubleshooting, Customization |
| `SETUP_COMPLETE.md` | Setup summary | What's built, How to run, Output format, Performance notes |
| `WORK_SUMMARY.md` | Complete work summary | Deliverables, Requirements, Technical specs, Next steps |

### Python Scripts

| File | Purpose | Features |
|------|---------|----------|
| `analyze_excel_optimized.py` | **Main analysis tool** | Formula extraction, MQL detection, Date filtering, Markdown generation |
| `analyze_excel.py` | Full-featured version | Detailed context, More analysis, Larger output |
| `quick_check.py` | Structure checker | Sheet listing, Dimension display, Target verification |

### Source Files

| File | Type | Content |
|------|------|---------|
| `Steven - Copy of CY25 Acquisition Model.xlsx` | Excel (14.3 MB) | 44 sheets, MQL formulas, Acquisition model |
| `LL-Salesforce-131125-213047.pdf` | PDF (678 KB) | Salesforce process, 7 stages, TNI handoff |
| `Screenshot 2025-09-16...png` | Image (252 KB) | Supporting visual |

---

## 🔧 Environment Details

### Python Virtual Environment (.venv)

**Created with:** uv package manager
**Python Version:** 3.11.13
**Compatible:** Python 3.9+

**Installed Packages:**
```
openpyxl==3.1.5         # Excel reading with formula support
pandas==2.3.3           # Data manipulation
tabulate==0.9.0         # Markdown table generation
numpy==2.3.4            # Numerical operations
python-dateutil==2.9    # Date parsing
```

### Dependencies

Defined in `python_tools/pyproject.toml`:
```toml
[project]
name = "roller-excel-analyzer"
version = "1.0.0"
requires-python = ">=3.9"
dependencies = [
    "openpyxl>=3.1.2",
    "pandas>=2.0.0",
    "tabulate>=0.9.0",
]
```

---

## 📌 Key Features

### Salesforce Documentation
✓ 7-stage sales process (S1-S7)
✓ Process flow diagrams
✓ MEDDICC qualification framework
✓ 4-layer BigQuery architecture
✓ Complete field mappings
✓ 25+ sales metrics

### Excel Analysis Tool
✓ Preserves formulas (not just values)
✓ MQL formula detection
✓ Business context extraction
✓ Cross-sheet dependency tracking
✓ Date-based filtering (Jan-Mar 2025)
✓ Markdown documentation generation

---

## 📋 Generated Output

When you run the Excel analysis tool, it creates:

**`MQL_Formula_Analysis.md`** (in repository root)

Contents:
- Executive summary
- Table of contents
- Sheet overview (dimensions)
- Sheet relationships (cross-references)
- Per-sheet formula analysis:
  - Formula location (cell address)
  - Business context (headers, labels)
  - Excel formula (exact syntax)
  - Analysis (functions, logic type)
  - Business interpretation
- MQL formula patterns
- Business logic summary
- Data sample (Jan-Mar 2025 from Leads)
- Developer implementation notes

---

## ⚡ Performance Notes

### Excel Analysis Runtime

| File Size | Sheets | Expected Time |
|-----------|--------|---------------|
| < 1 MB | 1-5 | 30 seconds - 2 minutes |
| 1-5 MB | 5-20 | 2-5 minutes |
| 5-15 MB | 20-50 | 5-15 minutes |

**Your file:** 14.3 MB, 44 sheets → **5-15 minutes**

### Memory Usage

- Workbook loading: ~500-800 MB
- Formula analysis: ~200-400 MB
- Peak usage: ~1 GB

---

## 🎓 Learning Resources

### Understand Salesforce Sales Process
📖 `docs/Salesforce_Data_Pipeline_Understanding.md`
- Start with "Executive Summary"
- Review process flow diagrams
- Study opportunity stages S1-S7

### Learn Excel Analysis Tool
📖 `docs/README_ANALYSIS.md`
- Quick Start section
- Feature descriptions
- Code structure

### Explore Business Logic
📊 Generated `MQL_Formula_Analysis.md`
- MQL formula breakdowns
- Business interpretations
- Implementation notes

---

## 🔄 Workflow

### For New Excel Files

1. Place Excel file in `source_files/`
2. Update script target sheets (if different)
3. Run `python python_tools/analyze_excel_optimized.py`
4. Review generated `MQL_Formula_Analysis.md`
5. Archive analysis in `docs/`

### For Documentation Updates

1. Update source PDFs in `source_files/`
2. Update corresponding markdown in `docs/`
3. Commit changes to git
4. Update README.md if structure changes

---

## 📧 Support

### Questions About Files

| Topic | Reference |
|-------|-----------|
| Salesforce process | `docs/Salesforce_Data_Pipeline_Understanding.md` |
| Excel tool usage | `docs/README_ANALYSIS.md` |
| Setup & installation | `docs/SETUP_COMPLETE.md` |
| Complete overview | `docs/WORK_SUMMARY.md` |
| Repository guide | `README.md` |

### Common Issues

**Script takes too long:**
- Normal for large files (14 MB+)
- Expected time: 5-15 minutes
- Check `logs/analysis_output.log` for progress

**Cannot find Create Date:**
- Verify column name in Excel
- Script searches for "create" + "date" (case-insensitive)
- Check Leads sheet structure

**Out of memory:**
- Close other applications
- Script already optimized for large files
- Consider analyzing one sheet at a time

---

## ✅ Organization Complete

**Date:** November 13, 2025
**Status:** ✓ Workspace Organized
**Structure:** 5 folders, 15 files

**Ready for:**
- Data pipeline development
- MQL formula implementation
- Business logic validation
- Team collaboration
