#!/usr/bin/env python3
"""
Explain the value 34 in cell C13
Trace the HLOOKUP formula: =HLOOKUP(C$1,$X:$BL,ROW(),FALSE)
"""
import openpyxl

def main():
    file_path = "docs/KPI_Data.xlsx"

    print("Loading workbook with calculated values...")
    # Load with data_only=True to get calculated values
    wb_values = openpyxl.load_workbook(file_path, read_only=True, data_only=True)
    sheet_values = wb_values['Leads']

    # Load with data_only=False to get formulas
    wb_formulas = openpyxl.load_workbook(file_path, read_only=True, data_only=False)
    sheet_formulas = wb_formulas['Leads']

    print("\n" + "="*80)
    print("TRACING: Cell C13 = 34")
    print("="*80)

    # Get C13 formula and value
    c13_formula = sheet_formulas['C13'].value
    c13_value = sheet_values['C13'].value

    print(f"\nCell C13:")
    print(f"  Formula: {c13_formula}")
    print(f"  Calculated Value: {c13_value}")

    # Parse the HLOOKUP formula: =HLOOKUP(C$1,$X:$BL,ROW(),FALSE)
    # Component 1: C$1 (lookup value)
    c1_value = sheet_values['C1'].value
    c1_formula = sheet_formulas['C1'].value
    print(f"\n1. Lookup Value (C$1):")
    print(f"   Cell C1 value: {c1_value}")
    if c1_formula and str(c1_formula).startswith('='):
        print(f"   Cell C1 formula: {c1_formula}")

    # Component 2: ROW() = 13 (current row)
    print(f"\n2. Row Index:")
    print(f"   ROW() = 13 (the current row number)")

    # Component 3: Search in range $X:$BL (columns X through BL)
    print(f"\n3. Search Range: Columns X through BL")
    print(f"   Converting column letters to indices:")

    # Column X = 24, Column BL = 64
    from openpyxl.utils import column_index_from_string
    col_x = column_index_from_string('X')
    col_bl = column_index_from_string('BL')
    print(f"   Column X = {col_x}")
    print(f"   Column BL = {col_bl}")
    print(f"   Range: {col_bl - col_x + 1} columns")

    # Search row 1 in range X:BL for the value in C1
    print(f"\n4. Searching for '{c1_value}' in row 1 (columns X to BL):")

    found_col = None
    for col_idx in range(col_x, col_bl + 1):
        cell_value = sheet_values.cell(row=1, column=col_idx).value
        col_letter = openpyxl.utils.get_column_letter(col_idx)

        if cell_value == c1_value:
            found_col = col_idx
            print(f"   ✓ MATCH FOUND at column {col_letter} (column {col_idx})")
            print(f"     {col_letter}1 = {cell_value}")
            break
        elif col_idx <= col_x + 5:  # Show first few columns
            print(f"     {col_letter}1 = {cell_value}")

    if not found_col:
        print("   ✗ No exact match found")
    else:
        # Get value from row 13 of the matched column
        result_col_letter = openpyxl.utils.get_column_letter(found_col)
        result_value = sheet_values.cell(row=13, column=found_col).value

        print(f"\n5. Retrieving value from row 13 of matched column:")
        print(f"   Column matched: {result_col_letter}")
        print(f"   Cell: {result_col_letter}13")
        print(f"   Value: {result_value}")

    # Show context around C13
    print(f"\n6. Context - Row 13 values:")
    print(f"   B13 (Region): {sheet_values['B13'].value}")
    print(f"   C13 (Result): {sheet_values['C13'].value}")
    print(f"   D13: {sheet_values['D13'].value}")
    print(f"   E13 (Variance): {sheet_values['E13'].value}")

    # Output to file
    output_path = "docs/MQL_C13_Explanation.md"
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("# Explanation: Cell C13 = 34\n\n")
        f.write("## Formula\n")
        f.write(f"```excel\n{c13_formula}\n```\n\n")

        f.write("## Step-by-Step Breakdown\n\n")

        f.write("### Step 1: Lookup Value\n")
        f.write(f"- **C$1** = `{c1_value}`\n")
        if c1_formula and str(c1_formula).startswith('='):
            f.write(f"- C1 contains formula: `{c1_formula}`\n")
        f.write("\n")

        f.write("### Step 2: Row Index\n")
        f.write("- **ROW()** = `13` (current row)\n\n")

        f.write("### Step 3: Search Range\n")
        f.write(f"- **$X:$BL** = Columns X through BL (columns {col_x} to {col_bl})\n")
        f.write(f"- Total columns searched: {col_bl - col_x + 1}\n\n")

        f.write("### Step 4: HLOOKUP Process\n")
        f.write(f"1. Search for `{c1_value}` in **row 1** of columns X:BL\n")
        if found_col:
            f.write(f"2. Match found in column **{result_col_letter}** (column {found_col})\n")
            f.write(f"3. Return value from **{result_col_letter}13** = `{result_value}`\n")
        else:
            f.write("2. No match found\n")
        f.write("\n")

        f.write("### Step 5: Result\n")
        f.write(f"- **Cell C13** = `{c13_value}`\n")
        f.write(f"- **Meaning**: {sheet_values['B13'].value} region has **{c13_value} MQLs** for the period `{c1_value}`\n\n")

        f.write("## Context\n\n")
        f.write(f"- **B12**: {sheet_values['B12'].value}\n")
        f.write(f"- **B13**: {sheet_values['B13'].value} (Region)\n")
        f.write(f"- **C13**: {c13_value} (Actual MQLs)\n")
        f.write(f"- **D13**: {sheet_values['D13'].value}\n")
        f.write(f"- **E13**: {sheet_values['E13'].value} (Variance)\n\n")

    print(f"\n✓ Detailed explanation saved to: {output_path}")

    wb_values.close()
    wb_formulas.close()

if __name__ == "__main__":
    main()
