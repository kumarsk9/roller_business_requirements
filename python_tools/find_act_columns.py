#!/usr/bin/env python3
"""
Find where ACT (Actuals) columns start in Pipeline sheet
"""

import openpyxl
from openpyxl.utils import get_column_letter, column_index_from_string

excel_file = "/Users/kumarkothapalli/Development/roller_business_requirements/docs/Steven - Copy of CY25 Acquisition Model.xlsx"

wb_formulas = openpyxl.load_workbook(excel_file, data_only=False)
wb_values = openpyxl.load_workbook(excel_file, data_only=True)

pipeline_formulas = wb_formulas["Pipeline"]
pipeline_values = wb_values["Pipeline"]

print("="*80)
print("FINDING ACT vs PLAN COLUMNS")
print("="*80)

x_idx = column_index_from_string('X')
bl_idx = column_index_from_string('BL')

act_start_col = None
plan_columns = []
act_columns = []

print("\nScanning row 5 for 'Actuals' indicator:")
print("-"*80)

for col_idx in range(x_idx, bl_idx + 1):
    col_letter = get_column_letter(col_idx)
    row5_value = pipeline_values.cell(5, col_idx).value
    row1_value = pipeline_values.cell(1, col_idx).value
    row6_value = pipeline_values.cell(6, col_idx).value

    if row5_value and "Actual" in str(row5_value):
        act_start_col = col_letter
        print(f"  ✅ ACT columns start at: {col_letter}")
        print(f"     {col_letter}5: {row5_value}")
        break

    if row6_value:  # Month date exists
        plan_columns.append(col_letter)

# Now collect all ACT columns
if act_start_col:
    act_start_idx = column_index_from_string(act_start_col)
    for col_idx in range(act_start_idx, bl_idx + 1):
        col_letter = get_column_letter(col_idx)
        row6_value = pipeline_values.cell(6, col_idx).value
        if row6_value:  # Month date exists
            act_columns.append(col_letter)

print(f"\nPLAN Columns: {', '.join(plan_columns[:5])}... ({len(plan_columns)} total)")
print(f"ACT Columns: {', '.join(act_columns[:5])}... ({len(act_columns)} total)")

print("\n" + "="*80)
print("ACT COLUMN DETAILS")
print("="*80)

if act_columns:
    print(f"\nAnalyzing ACT columns for months (showing first 5 of {len(act_columns)}):")
    print("-"*80)

    for col_letter in act_columns[:5]:
        col_idx = column_index_from_string(col_letter)

        month_date = pipeline_values.cell(6, col_idx).value
        month_str = month_date.strftime('%Y-%m') if hasattr(month_date, 'strftime') else str(month_date)

        # Get row 13 (Inbound) for this month
        row13_value = pipeline_values.cell(13, col_idx).value
        row13_formula = pipeline_formulas.cell(13, col_idx).value

        # Get row 28 (APAC Inbound) for this month
        row28_value = pipeline_values.cell(28, col_idx).value
        row28_formula = pipeline_formulas.cell(28, col_idx).value

        print(f"\n{col_letter} ({month_str}):")
        print(f"  Row 13 (Total Inbound):")
        print(f"    Value: {row13_value}")
        if row13_formula and isinstance(row13_formula, str):
            print(f"    Formula: {row13_formula[:150]}")

        print(f"  Row 28 (APAC Inbound):")
        print(f"    Value: {row28_value}")
        if row28_formula and isinstance(row28_formula, str):
            print(f"    Formula: {row28_formula[:150]}")

print("\n" + "="*80)
print("CHECKING IF ACT FORMULAS REFERENCE SALESFORCE DATA")
print("="*80)

# Check if any ACT column formulas contain SUMIFS/COUNTIFS or data sheet references
found_data_refs = False

if act_columns:
    for col_letter in act_columns[:3]:
        col_idx = column_index_from_string(col_letter)

        for row_num in [13, 14, 28, 29]:  # Inbound, Outbound, APAC Inbound, APAC Outbound
            formula = pipeline_formulas.cell(row_num, col_idx).value
            if formula and isinstance(formula, str):
                # Check for data references
                if any(keyword in formula for keyword in ['SUMIFS', 'COUNTIFS', 'cd_', 'rd_', 'Opps', 'Opportunities']):
                    found_data_refs = True
                    row_label = pipeline_values.cell(row_num, 2).value
                    print(f"\n✅ Found data reference in {col_letter}{row_num} ({row_label}):")
                    print(f"   {formula[:200]}")

if not found_data_refs:
    print("\n⚠️  No direct Salesforce data references found in ACT columns.")
    print("   ACT columns may still be using calculated/forecasted values.")

print("\n✅ ACT column analysis complete")
