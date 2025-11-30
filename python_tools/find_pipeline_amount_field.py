#!/usr/bin/env python3
"""
Find the Amount/Value field in Pipeline data sheets
"""

import openpyxl
from openpyxl.utils import get_column_letter, column_index_from_string

excel_file = "/Users/kumarkothapalli/Development/roller_business_requirements/docs/Steven - Copy of CY25 Acquisition Model.xlsx"

wb = openpyxl.load_workbook(excel_file, data_only=True)

print("="*80)
print("FINDING AMOUNT/VALUE FIELD IN PIPELINE DATA SHEETS")
print("="*80)

sheet_name = "cd_New_Logo_Pipeline_CY25"
new_logo = wb[sheet_name]

print(f"\n{sheet_name} - ALL HEADERS:")
print("-"*80)

# Print all headers up to column 150
for col in range(1, 150):
    header = new_logo.cell(1, col).value
    if header:
        col_letter = get_column_letter(col)
        print(f"  {col_letter:3}: {header}")

print("\n" + "="*80)
print("KEY FIELDS FOR COUNTIFS FORMULA")
print("="*80)

# From the COUNTIFS formula we saw:
# COUNTIFS([1]cd_New_Logo_Pipeline_CY25!$BA:$BA,Z$2,
#          [1]cd_New_Logo_Pipeline_CY25!$BE:$BE,$A284,
#          [1]cd_New_Logo_Pipeline_CY25!$BB:$BB,$B284,
#          [1]cd_New_Logo_Pipeline_CY25!$BC:$BC,$C284,
#          [1]cd_New_Logo_Pipeline_CY25!$BD:$BD,$D284)

# Let's check what Z$2 is in Inbound Pipeline sheet
inbound = wb["Inbound Pipeline"]
z2_value = inbound.cell(2, column_index_from_string('Z')).value

print(f"\nInbound Pipeline Z2 (used in COUNTIFS): {z2_value}")

# Check what A284, B284, C284, D284 are in Inbound Pipeline
print(f"\nInbound Pipeline row 284 values:")
for col_letter in ['A', 'B', 'C', 'D']:
    col_idx = column_index_from_string(col_letter)
    value = inbound.cell(284, col_idx).value
    print(f"  {col_letter}284: {value}")

# Now show what those map to in cd_New_Logo_Pipeline_CY25
ba_idx = column_index_from_string('BA')
bb_idx = column_index_from_string('BB')
bc_idx = column_index_from_string('BC')
bd_idx = column_index_from_string('BD')
be_idx = column_index_from_string('BE')

print(f"\nMapping to cd_New_Logo_Pipeline_CY25:")
print(f"  BA (S2 Date Cleansed) - matches against: {z2_value}")
print(f"  BB ({new_logo.cell(1, bb_idx).value}) - matches against: {inbound.cell(284, 2).value}")
print(f"  BC ({new_logo.cell(1, bc_idx).value}) - matches against: {inbound.cell(284, 3).value}")
print(f"  BD ({new_logo.cell(1, bd_idx).value}) - matches against: {inbound.cell(284, 4).value}")
print(f"  BE ({new_logo.cell(1, be_idx).value}) - matches against: {inbound.cell(284, 1).value}")

print("\n" + "="*80)
print("CHECKING FOR SUMIFS (Amount summation)")
print("="*80)

# Now let's find if there are SUMIFS formulas that sum amounts
inbound_formulas = openpyxl.load_workbook(excel_file, data_only=False)["Inbound Pipeline"]

print("\nSearching Inbound Pipeline column Z for SUMIFS formulas...")

z_idx = column_index_from_string('Z')

for row in range(250, 400):
    formula = inbound_formulas.cell(row, z_idx).value
    if formula and isinstance(formula, str) and 'SUMIFS' in formula:
        row_label = inbound.cell(row, 2).value
        row_value = inbound.cell(row, z_idx).value
        print(f"\n  Z{row} ({row_label}): {row_value}")
        print(f"    Formula: {formula[:300]}")

print("\n✅ Amount field search complete")
