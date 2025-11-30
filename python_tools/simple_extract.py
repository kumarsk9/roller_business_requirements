#!/usr/bin/env python3
"""
Simple extraction - no complex scanning, just get the data
"""
import openpyxl
import sys
import os

def main():
    file_path = "docs/KPI_Data.xlsx"

    print("Loading workbook...")
    wb = openpyxl.load_workbook(file_path, read_only=True, data_only=False)

    print(f"Sheets: {wb.sheetnames}")

    sheet = wb['Leads']
    print(f"Sheet 'Leads': {sheet.max_row} rows × {sheet.max_column} columns")

    # Just get ALL the data quickly without fancy scanning
    print("\nExtracting all data...")

    output_path = "docs/MQL_Formula_Analysis.md"

    with open(output_path, 'w', encoding='utf-8') as f:
        f.write("# MQL Formula Analysis - Leads Sheet\n\n")
        f.write(f"**Dimensions:** {sheet.max_row} rows × {sheet.max_column} columns\n\n")

        # Get header row
        f.write("## Headers (Row 1)\n\n")
        headers = []
        for col_idx in range(1, min(sheet.max_column + 1, 100)):
            cell = sheet.cell(row=1, column=col_idx)
            if cell.value:
                headers.append(str(cell.value))
                f.write(f"- Column {col_idx}: {cell.value}\n")

        f.write(f"\n**Total columns with headers:** {len(headers)}\n\n")

        # Find MQL columns
        f.write("## MQL-Related Columns\n\n")
        mql_cols = []
        for idx, header in enumerate(headers, 1):
            if 'MQL' in header.upper():
                mql_cols.append((idx, header))
                f.write(f"- Column {idx}: **{header}**\n")

        f.write(f"\n**Found {len(mql_cols)} MQL-related columns**\n\n")

        # Get formulas from MQL columns
        if mql_cols:
            f.write("## Sample Formulas from MQL Columns\n\n")

            for col_idx, col_name in mql_cols:
                f.write(f"### {col_name} (Column {col_idx})\n\n")

                # Check first 20 rows for formulas
                formula_count = 0
                for row_idx in range(2, min(22, sheet.max_row + 1)):
                    cell = sheet.cell(row=row_idx, column=col_idx)
                    if cell.value and isinstance(cell.value, str) and cell.value.startswith('='):
                        f.write(f"**Row {row_idx}:**\n```excel\n{cell.value}\n```\n\n")
                        formula_count += 1
                        if formula_count >= 3:  # Just show first 3 formulas per column
                            break

                if formula_count == 0:
                    f.write("*No formulas found in first 20 rows*\n\n")

        f.write("\n---\n\n")
        f.write("**Analysis complete**\n")

    print(f"\n✓ Report saved: {output_path}")
    wb.close()

if __name__ == "__main__":
    main()
