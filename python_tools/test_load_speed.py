#!/usr/bin/env python3
"""Test how long it takes to just load the workbook"""
import openpyxl
import time
import os

file_path = "docs/KPI_Data.xlsx"

print(f"Testing load speed for: {file_path}")
print(f"File size: {os.path.getsize(file_path) / (1024*1024):.2f} MB\n")

# Test 1: read_only=True, data_only=True (fastest)
print("Test 1: read_only=True, data_only=True (values only, no formulas)")
start = time.time()
wb1 = openpyxl.load_workbook(file_path, read_only=True, data_only=True, keep_links=False)
elapsed1 = time.time() - start
print(f"  Time: {elapsed1:.2f} seconds")
print(f"  Sheets: {wb1.sheetnames}")
wb1.close()

# Test 2: read_only=True, data_only=False (formulas preserved)
print("\nTest 2: read_only=True, data_only=False (WITH formulas)")
start = time.time()
wb2 = openpyxl.load_workbook(file_path, read_only=True, data_only=False, keep_links=False)
elapsed2 = time.time() - start
print(f"  Time: {elapsed2:.2f} seconds")
print(f"  Sheets: {wb2.sheetnames}")
wb2.close()

# Test 3: Check sheet dimensions
print("\nTest 3: Quick check of sheet dimensions")
start = time.time()
wb3 = openpyxl.load_workbook(file_path, read_only=True, data_only=True, keep_links=False)
for sheet_name in wb3.sheetnames:
    sheet = wb3[sheet_name]
    print(f"  {sheet_name}: {sheet.max_row} rows × {sheet.max_column} columns")
elapsed3 = time.time() - start
print(f"  Time: {elapsed3:.2f} seconds")
wb3.close()

print("\n" + "="*60)
print("CONCLUSION:")
if elapsed2 > 30:
    print(f"Loading with formulas takes {elapsed2:.1f} seconds - TOO SLOW!")
    print("The issue is likely:")
    print("  1. The sheet has MANY rows/columns with formulas")
    print("  2. openpyxl is parsing each formula individually")
    print("\nRECOMMENDATION: Export to CSV or use alternative approach")
else:
    print(f"Loading time: {elapsed2:.1f} seconds - acceptable")
