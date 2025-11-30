#!/usr/bin/env python3
"""Quick check of Excel file structure"""

import openpyxl

file_path = "Steven - Copy of CY25 Acquisition Model.xlsx"

print("Loading workbook...")
wb = openpyxl.load_workbook(file_path, read_only=True, data_only=True)

print(f"\nTotal sheets: {len(wb.sheetnames)}")
print("\nSheet details:")
for sheet_name in wb.sheetnames:
    sheet = wb[sheet_name]
    print(f"  - {sheet_name}: {sheet.max_row} rows × {sheet.max_column} cols")

# Check if target sheets exist
target_sheets = ['cd_Leads_CY25', 'Leads']
print(f"\nTarget sheets:")
for s in target_sheets:
    if s in wb.sheetnames:
        sheet = wb[s]
        print(f"  ✓ {s}: {sheet.max_row} rows × {sheet.max_column} cols")
    else:
        print(f"  ✗ {s}: NOT FOUND")

wb.close()
