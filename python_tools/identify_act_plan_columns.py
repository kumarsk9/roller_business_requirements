#!/usr/bin/env python3
"""
Identify which columns are ACT (Actuals) vs PLAN (Forecast) in Pipeline sheet
"""

import openpyxl
from openpyxl.utils import get_column_letter, column_index_from_string

excel_file = "/Users/kumarkothapalli/Development/roller_business_requirements/docs/Steven - Copy of CY25 Acquisition Model.xlsx"

wb_formulas = openpyxl.load_workbook(excel_file, data_only=False)
wb_values = openpyxl.load_workbook(excel_file, data_only=True)

pipeline_formulas = wb_formulas["Pipeline"]
pipeline_values = wb_values["Pipeline"]

print("="*80)
print("IDENTIFYING ACT vs PLAN COLUMNS")
print("="*80)

x_idx = column_index_from_string('X')
bl_idx = column_index_from_string('BL')

print("\nChecking row 3 (month dates) and row 6 (ACT/PLAN indicator) across columns X to BL:")
print("\n" + "-"*80)

act_columns = []
plan_columns = []

for col_idx in range(x_idx, bl_idx + 1):
    col_letter = get_column_letter(col_idx)

    row3_value = pipeline_values.cell(3, col_idx).value  # Month date
    row6_value = pipeline_values.cell(6, col_idx).value  # ACT or PLAN indicator
    row1_formula = pipeline_formulas.cell(1, col_idx).value  # Check concatenation formula

    if row3_value:
        indicator = "UNKNOWN"
        if row6_value:
            if "ACT" in str(row6_value).upper():
                indicator = "ACT"
                act_columns.append(col_letter)
            elif "PLAN" in str(row6_value).upper():
                indicator = "PLAN"
                plan_columns.append(col_letter)

        # Format the date
        date_str = str(row3_value)
        if hasattr(row3_value, 'strftime'):
            date_str = row3_value.strftime('%Y-%m-%d')

        print(f"{col_letter}3: {date_str:12} | {col_letter}6: {str(row6_value):10} → {indicator}")

print("\n" + "="*80)
print("SUMMARY")
print("="*80)

print(f"\nACT Columns ({len(act_columns)}): {', '.join(act_columns)}")
print(f"PLAN Columns ({len(plan_columns)}): {', '.join(plan_columns)}")

print("\n" + "="*80)
print("CHECKING ACT COLUMN FORMULAS (Row 13 - Inbound Pipeline)")
print("="*80)

if act_columns:
    print(f"\nAnalyzing first 3 ACT columns: {', '.join(act_columns[:3])}")

    for col_letter in act_columns[:3]:
        col_idx = column_index_from_string(col_letter)

        # Get row 13 (Inbound) value and formula
        row13_value = pipeline_values.cell(13, col_idx).value
        row13_formula = pipeline_formulas.cell(13, col_idx).value

        # Get row 14 (Outbound) value and formula
        row14_value = pipeline_values.cell(14, col_idx).value
        row14_formula = pipeline_formulas.cell(14, col_idx).value

        # Get month from row 3
        month_date = pipeline_values.cell(3, col_idx).value
        month_str = month_date.strftime('%Y-%m') if hasattr(month_date, 'strftime') else str(month_date)

        print(f"\n{col_letter} ({month_str}):")
        print(f"  Row 13 (Inbound):")
        print(f"    Value: {row13_value}")
        if row13_formula and isinstance(row13_formula, str):
            print(f"    Formula: {row13_formula[:200]}")

        print(f"  Row 14 (Outbound):")
        print(f"    Value: {row14_value}")
        if row14_formula and isinstance(row14_formula, str):
            print(f"    Formula: {row14_formula[:200]}")

print("\n✅ ACT/PLAN column identification complete")
