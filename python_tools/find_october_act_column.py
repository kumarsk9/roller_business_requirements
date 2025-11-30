#!/usr/bin/env python3
"""
Find the ACT column for October 2025 in Pipeline sheet
"""

import openpyxl
from openpyxl.utils import get_column_letter
from datetime import datetime

excel_file = "/Users/kumarkothapalli/Development/roller_business_requirements/docs/Steven - Copy of CY25 Acquisition Model.xlsx"

wb = openpyxl.load_workbook(excel_file, data_only=True)
pipeline = wb["Pipeline"]

print("="*80)
print("FINDING OCTOBER 2025 ACT COLUMN")
print("="*80)

# Check column C structure
print("\nColumn C structure:")
print(f"  C1: {pipeline.cell(1, 3).value}")
print(f"  C2: {pipeline.cell(2, 3).value}")
print(f"  C3: {pipeline.cell(3, 3).value}")
print(f"  C6: {pipeline.cell(6, 3).value}")

# Search ACT columns (X:BL range) for October 2025
# X is column 24, BL is column 64
print("\n" + "="*80)
print("SEARCHING ACT COLUMNS (X:BL) FOR OCTOBER 2025")
print("="*80)

target_date = datetime(2025, 10, 1)

print("\nChecking first 10 ACT columns (X-AH) for structure:")
for col_idx in range(24, 34):  # Columns X (24) to AH (34)
    col_letter = get_column_letter(col_idx)
    r1 = pipeline.cell(1, col_idx).value
    r2 = pipeline.cell(2, col_idx).value
    r3 = pipeline.cell(3, col_idx).value
    r6 = pipeline.cell(6, col_idx).value
    
    if r1 or r2 or r3 or r6:
        print(f"\nColumn {col_letter}:")
        print(f"  Row 1: {r1}")
        print(f"  Row 2: {r2}")
        print(f"  Row 3: {r3}")
        print(f"  Row 6: {r6}")

print("\n" + "="*80)
print("SEARCHING ALL ACT COLUMNS FOR OCTOBER 2025")
print("="*80)

target_date = datetime(2025, 10, 1)
found_oct = False

for col_idx in range(24, 65):  # Columns X (24) to BL (64)
    col_letter = get_column_letter(col_idx)
    
    # Row 1 has date serial + PLAN/ACT
    r1 = pipeline.cell(1, col_idx).value
    # Row 6 has the actual date
    r6 = pipeline.cell(6, col_idx).value
    
    # Check if row 6 has October 2025 date AND row 1 has "ACT"
    is_oct_2025 = False
    is_act = False
    
    if r6 and isinstance(r6, datetime):
        if r6.year == 2025 and r6.month == 10:
            is_oct_2025 = True
    
    if r1 and isinstance(r1, str) and 'ACT' in str(r1).upper():
        is_act = True
    
    if is_oct_2025 and is_act:
        found_oct = True
        print(f"\n✅ FOUND OCTOBER 2025 ACT COLUMN: {col_letter} (index {col_idx})")
        print(f"   Row 1: {r1}")
        print(f"   Row 6: {r6.strftime('%Y-%m-%d') if isinstance(r6, datetime) else r6}")
        
        # Show values for rows 13-23
        print(f"\n   Values for rows 13-23:")
        for row in range(13, 24):
            label = pipeline.cell(row, 2).value
            value = pipeline.cell(row, col_idx).value
            if value is not None or label:
                print(f"     Row {row} ({label}): {value}")

if not found_oct:
    print("\n⚠️  October 2025 ACT column not found")
    print("   Note: Column AG has October 2025 date but may be PLAN, not ACT")

