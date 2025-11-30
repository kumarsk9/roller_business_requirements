#!/usr/bin/env python3
"""
Explain how C1 = 45931ACT and what date it represents
"""
import openpyxl
from datetime import datetime

def excel_date_to_datetime(excel_date):
    """Convert Excel serial date to Python datetime"""
    try:
        # Excel's epoch is 1900-01-01, but there's a bug for dates before 1900-03-01
        if isinstance(excel_date, (int, float)):
            # Excel date: days since 1900-01-01 (with 1900 leap year bug)
            epoch = datetime(1899, 12, 30)  # Adjusted for Excel's bug
            from datetime import timedelta
            return epoch + timedelta(days=excel_date)
        return None
    except:
        return None

def main():
    file_path = "docs/KPI_Data.xlsx"

    print("Loading workbook...")
    wb_values = openpyxl.load_workbook(file_path, read_only=True, data_only=True)
    wb_formulas = openpyxl.load_workbook(file_path, read_only=True, data_only=False)

    sheet_values = wb_values['Leads']
    sheet_formulas = wb_formulas['Leads']

    print("\n" + "="*80)
    print("TRACING: Cell C1 = 45931ACT")
    print("="*80)

    # Get C1
    c1_formula = sheet_formulas['C1'].value
    c1_value = sheet_values['C1'].value

    print(f"\nCell C1:")
    print(f"  Formula: {c1_formula}")
    print(f"  Result: {c1_value}")

    # Parse CONCATENATE(C5,C6)
    print(f"\n{c1_formula} breaks down to:")

    # Get C5
    c5_formula = sheet_formulas['C5'].value
    c5_value = sheet_values['C5'].value

    print(f"\n1. C5 (First part):")
    print(f"   Formula: {c5_formula}")
    print(f"   Value: {c5_value}")
    print(f"   Type: {type(c5_value)}")

    # If C5 is a date, convert it
    if isinstance(c5_value, (int, float)):
        date_obj = excel_date_to_datetime(c5_value)
        if date_obj:
            print(f"   Interpreted as Excel date serial: {c5_value}")
            print(f"   Date: {date_obj.strftime('%Y-%m-%d')} ({date_obj.strftime('%B %d, %Y')})")
            print(f"   Month/Year: {date_obj.strftime('%b %Y')}")
    elif isinstance(c5_value, datetime):
        print(f"   Date: {c5_value.strftime('%Y-%m-%d')} ({c5_value.strftime('%B %d, %Y')})")
        print(f"   Month/Year: {c5_value.strftime('%b %Y')}")

    # Get C6
    c6_formula = sheet_formulas['C6'].value
    c6_value = sheet_values['C6'].value

    print(f"\n2. C6 (Second part):")
    print(f"   Formula: {c6_formula}")
    print(f"   Value: {c6_value}")
    print(f"   Type: {type(c6_value)}")

    # Show concatenation
    print(f"\n3. Concatenation:")
    print(f"   C5 ({c5_value}) + C6 ({c6_value}) = {c1_value}")

    # Get context from surrounding cells
    print(f"\n4. Context around C1:")
    print(f"   Row 1:")
    for col in ['A', 'B', 'C', 'D', 'E']:
        val = sheet_values[f'{col}1'].value
        formula = sheet_formulas[f'{col}1'].value
        if val:
            print(f"     {col}1 = {val}")
            if formula and str(formula).startswith('='):
                print(f"          formula: {formula}")

    print(f"\n5. Checking C5 source:")
    print(f"   Row 5:")
    for col in ['A', 'B', 'C', 'D', 'E']:
        val = sheet_values[f'{col}5'].value
        formula = sheet_formulas[f'{col}5'].value
        if val:
            print(f"     {col}5 = {val}")
            if formula and str(formula).startswith('='):
                print(f"          formula: {formula}")

    print(f"\n6. Checking C6 source:")
    print(f"   Row 6:")
    for col in ['A', 'B', 'C', 'D', 'E']:
        val = sheet_values[f'{col}6'].value
        formula = sheet_formulas[f'{col}6'].value
        if val:
            print(f"     {col}6 = {val}")
            if formula and str(formula).startswith('='):
                print(f"          formula: {formula}")

    # Check if C3 has a base date
    print(f"\n7. Checking for base dates in rows 2-4:")
    for row in [2, 3, 4]:
        for col in ['A', 'B', 'C', 'D', 'E']:
            val = sheet_values.cell(row=row, column=openpyxl.utils.column_index_from_string(col)).value
            formula = sheet_formulas.cell(row=row, column=openpyxl.utils.column_index_from_string(col)).value
            if val:
                print(f"     {col}{row} = {val}", end="")
                if isinstance(val, (int, float)) and val > 40000 and val < 50000:
                    date_obj = excel_date_to_datetime(val)
                    if date_obj:
                        print(f" → {date_obj.strftime('%Y-%m-%d')}", end="")
                elif isinstance(val, datetime):
                    print(f" → {val.strftime('%Y-%m-%d')}", end="")
                print()
                if formula and str(formula).startswith('='):
                    print(f"          formula: {formula}")

    # Output explanation
    output_path = "docs/MQL_C1_Date_Explanation.md"
    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("# Explanation: C1 = 45931ACT and Date Representation\n\n")

        f.write("## Cell C1 Formula\n")
        f.write(f"```excel\n{c1_formula}\n```\n\n")

        f.write("## Breakdown\n\n")
        f.write("### C5 (First Part)\n")
        f.write(f"- **Value:** {c5_value}\n")
        if c5_formula:
            f.write(f"- **Formula:** `{c5_formula}`\n")

        if isinstance(c5_value, (int, float)) and c5_value > 40000:
            date_obj = excel_date_to_datetime(c5_value)
            if date_obj:
                f.write(f"- **Excel Serial Date:** {c5_value}\n")
                f.write(f"- **Actual Date:** {date_obj.strftime('%B %d, %Y')} ({date_obj.strftime('%Y-%m-%d')})\n")
                f.write(f"- **Period:** {date_obj.strftime('%b %Y')}\n")
        elif isinstance(c5_value, datetime):
            f.write(f"- **Date:** {c5_value.strftime('%B %d, %Y')} ({c5_value.strftime('%Y-%m-%d')})\n")
            f.write(f"- **Period:** {c5_value.strftime('%b %Y')}\n")

        f.write("\n### C6 (Second Part)\n")
        f.write(f"- **Value:** {c6_value}\n")
        if c6_formula:
            f.write(f"- **Formula:** `{c6_formula}`\n")
        f.write(f"- **Meaning:** {c6_value} likely means 'Actual' (vs 'PLAN')\n")

        f.write("\n### Result\n")
        f.write(f"- **C1 = {c5_value} + {c6_value} = {c1_value}**\n")

        if isinstance(c5_value, (int, float)) and c5_value > 40000:
            date_obj = excel_date_to_datetime(c5_value)
            if date_obj:
                f.write(f"\n### Date Interpretation\n")
                f.write(f"- **{c5_value}** is an Excel serial date number\n")
                f.write(f"- Represents: **{date_obj.strftime('%B %Y')}**\n")
                f.write(f"- **ACT** suffix means this is the **Actual** data for {date_obj.strftime('%b %Y')}\n")
                f.write(f"\n**Therefore:** `{c1_value}` = Actual MQLs for **{date_obj.strftime('%B %Y')}**\n")

    print(f"\n✓ Explanation saved to: {output_path}")

    wb_values.close()
    wb_formulas.close()

if __name__ == "__main__":
    main()
