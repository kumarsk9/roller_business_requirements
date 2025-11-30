#!/usr/bin/env python3
"""
Deep Analysis of MQL Calculations from Roller's CY25 Acquisition Model
Analyzes both formula logic AND source data structure
"""

import openpyxl
from openpyxl.utils import get_column_letter, column_index_from_string
import pandas as pd
import json
from pathlib import Path
import re

class DeepMQLAnalyzer:
    def __init__(self, excel_path):
        self.excel_path = excel_path
        self.wb = openpyxl.load_workbook(excel_path, data_only=False)
        self.wb_values = openpyxl.load_workbook(excel_path, data_only=True)
        self.leads_sheet = self.wb["Leads"]
        self.leads_sheet_values = self.wb_values["Leads"]
        self.results = {}

    def analyze_mql_row_formulas(self, row_num, label):
        """Analyze all formulas in a specific MQL row"""
        row_data = {
            'row': row_num,
            'label': label,
            'formulas': {},
            'values': {}
        }

        # Key columns to analyze
        key_columns = {
            'C': 'Current_Month_ACT',
            'D': 'Current_Month_PLAN',
            'E': 'Variance',
            'F': 'Attainment',
            'G': 'Prior_Year',
            'H': 'YoY',
            'J': 'YTD_ACT',
            'K': 'YTD_PLAN',
            'L': 'YTD_Variance',
            'M': 'YTD_Attainment',
            'N': 'Prior_Year_YTD',
            'O': 'YTD_YoY',
            'Q': 'Rolling_3Mo_M1',
            'R': 'Rolling_3Mo_M2',
            'S': 'Rolling_3Mo_M3',
            'T': 'Rolling_3Mo_Plan'
        }

        for col_letter, col_name in key_columns.items():
            col_idx = column_index_from_string(col_letter)
            cell = self.leads_sheet.cell(row_num, col_idx)
            cell_value = self.leads_sheet_values.cell(row_num, col_idx)

            row_data['formulas'][col_name] = {
                'address': f"{col_letter}{row_num}",
                'formula': cell.value if isinstance(cell.value, str) else None,
                'calculated_value': cell_value.value
            }

        return row_data

    def extract_source_data_structure(self):
        """Extract the source data structure from columns X through BL"""
        print("\n" + "="*80)
        print("EXTRACTING SOURCE DATA STRUCTURE (Columns X-BL)")
        print("="*80)

        # Define column range: X = 24, BL = 64
        start_col = column_index_from_string('X')
        end_col = column_index_from_string('BL')

        # Get headers (row 6)
        headers = []
        header_row = 6
        for col_idx in range(start_col, end_col + 1):
            cell = self.leads_sheet.cell(header_row, col_idx)
            cell_value = self.leads_sheet_values.cell(header_row, col_idx)
            col_letter = get_column_letter(col_idx)
            headers.append({
                'col_letter': col_letter,
                'col_idx': col_idx,
                'header_formula': cell.value,
                'header_value': cell_value.value
            })

        print(f"\nFound {len(headers)} columns in source data range")
        print(f"First 10 headers:")
        for h in headers[:10]:
            print(f"  {h['col_letter']}: {h['header_value']} (Formula: {h['header_formula']})")

        # Extract MQL data from key rows
        mql_rows = [
            (13, 'APAC'),
            (14, 'EMEA'),
            (15, 'USA'),
            (16, 'Total MQLs - Group'),
            (19, 'Paid Search'),
            (20, 'Direct'),
            (21, 'Organic Search'),
            (22, 'Referral'),
            (23, 'Social'),
            (24, 'Events')
        ]

        source_data = []
        for row_num, label in mql_rows:
            row_values = []
            for col_idx in range(start_col, end_col + 1):
                cell = self.leads_sheet.cell(row_num, col_idx)
                cell_value = self.leads_sheet_values.cell(row_num, col_idx)
                col_letter = get_column_letter(col_idx)

                row_values.append({
                    'address': f"{col_letter}{row_num}",
                    'formula': cell.value if isinstance(cell.value, str) else None,
                    'value': cell_value.value
                })

            source_data.append({
                'row': row_num,
                'label': label,
                'data': row_values
            })

        self.results['source_data_structure'] = {
            'headers': headers,
            'data_rows': source_data
        }

        return headers, source_data

    def analyze_hlookup_pattern(self):
        """Analyze the HLOOKUP pattern used in MQL calculations"""
        print("\n" + "="*80)
        print("ANALYZING HLOOKUP PATTERN")
        print("="*80)

        # Sample HLOOKUP from C13: =HLOOKUP(C$1,$X:$BL,ROW(),FALSE)
        sample_cell = self.leads_sheet.cell(13, 3)  # C13 (APAC - Current Month ACT)

        print(f"\nSample HLOOKUP formula from C13:")
        print(f"  Formula: {sample_cell.value}")
        print(f"  Value: {self.leads_sheet_values.cell(13, 3).value}")

        # Parse HLOOKUP components
        hlookup_pattern = {
            'lookup_value': 'C$1 (references header row for column identification)',
            'table_array': '$X:$BL (the source data range)',
            'row_index_num': 'ROW() (uses current row number)',
            'range_lookup': 'FALSE (exact match)'
        }

        print(f"\nHLOOKUP Components:")
        for key, val in hlookup_pattern.items():
            print(f"  {key}: {val}")

        # Check what C1 contains (the lookup value)
        c1_cell = self.leads_sheet.cell(1, 3)
        c1_value = self.leads_sheet_values.cell(1, 3)
        print(f"\nLookup Value (C1):")
        print(f"  Formula: {c1_cell.value}")
        print(f"  Value: {c1_value.value}")

        self.results['hlookup_pattern'] = hlookup_pattern

    def analyze_mql_calculation_logic(self):
        """Analyze the complete MQL calculation logic"""
        print("\n" + "="*80)
        print("COMPLETE MQL CALCULATION LOGIC ANALYSIS")
        print("="*80)

        mql_calculations = []

        # Key MQL rows to analyze
        mql_rows = [
            (13, 'APAC Region'),
            (14, 'EMEA Region'),
            (15, 'USA Region'),
            (16, 'Total MQLs - Group (Sum of regions)'),
            (19, 'Paid Search Source'),
            (20, 'Direct Source'),
            (21, 'Organic Search Source'),
            (22, 'Referral Source'),
            (23, 'Social Source'),
            (24, 'Events Source')
        ]

        for row_num, label in mql_rows:
            print(f"\n{'='*80}")
            print(f"ROW {row_num}: {label}")
            print(f"{'='*80}")

            analysis = self.analyze_mql_row_formulas(row_num, label)

            # Print key formulas
            print(f"\n📊 CURRENT MONTH:")
            print(f"  ACT (C{row_num}):  {analysis['formulas']['Current_Month_ACT']['formula']}")
            print(f"    → Value: {analysis['formulas']['Current_Month_ACT']['calculated_value']}")
            print(f"  PLAN (D{row_num}): {analysis['formulas']['Current_Month_PLAN']['formula']}")
            print(f"    → Value: {analysis['formulas']['Current_Month_PLAN']['calculated_value']}")

            print(f"\n📈 YEAR-TO-DATE:")
            print(f"  ACT (J{row_num}):  {analysis['formulas']['YTD_ACT']['formula']}")
            print(f"    → Value: {analysis['formulas']['YTD_ACT']['calculated_value']}")
            print(f"  PLAN (K{row_num}): {analysis['formulas']['YTD_PLAN']['formula']}")
            print(f"    → Value: {analysis['formulas']['YTD_PLAN']['calculated_value']}")

            print(f"\n📅 ROLLING 3-MONTH:")
            print(f"  M-2 (Q{row_num}): {analysis['formulas']['Rolling_3Mo_M1']['formula']}")
            print(f"    → Value: {analysis['formulas']['Rolling_3Mo_M1']['calculated_value']}")
            print(f"  M-1 (R{row_num}): {analysis['formulas']['Rolling_3Mo_M2']['formula']}")
            print(f"    → Value: {analysis['formulas']['Rolling_3Mo_M2']['calculated_value']}")
            print(f"  M0  (S{row_num}): {analysis['formulas']['Rolling_3Mo_M3']['formula']}")
            print(f"    → Value: {analysis['formulas']['Rolling_3Mo_M3']['calculated_value']}")

            mql_calculations.append(analysis)

        self.results['mql_calculations'] = mql_calculations

    def analyze_sumif_pattern(self):
        """Analyze the SUMIF pattern used for YTD calculations"""
        print("\n" + "="*80)
        print("ANALYZING SUMIF PATTERN FOR YTD")
        print("="*80)

        # Sample SUMIF from J13: =SUMIF($AL$6:$AW$6,"<="&$C$3,$AL13:$AW13)
        j13_cell = self.leads_sheet.cell(13, 10)  # J13 (APAC YTD ACT)

        print(f"\nSample SUMIF formula from J13 (APAC YTD ACT):")
        print(f"  Formula: {j13_cell.value}")
        print(f"  Value: {self.leads_sheet_values.cell(13, 10).value}")

        print(f"\nSUMIF Components:")
        print(f"  range: $AL$6:$AW$6 (date headers)")
        print(f"  criteria: \"<=\"&$C$3 (less than or equal to current month)")
        print(f"  sum_range: $AL13:$AW13 (actual values for this row)")

        # Check what C3 contains (the current month reference)
        c3_cell = self.leads_sheet.cell(3, 3)
        c3_value = self.leads_sheet_values.cell(3, 3)
        print(f"\nCurrent Month Reference (C3):")
        print(f"  Value: {c3_value.value}")

        # Extract date range from AL6:AW6
        print(f"\nDate Headers in SUMIF range:")
        al_col = column_index_from_string('AL')
        aw_col = column_index_from_string('AW')

        for col_idx in range(al_col, min(al_col + 10, aw_col + 1)):
            cell_value = self.leads_sheet_values.cell(6, col_idx)
            col_letter = get_column_letter(col_idx)
            print(f"  {col_letter}6: {cell_value.value}")

    def extract_complete_monthly_data(self):
        """Extract complete monthly data from source columns"""
        print("\n" + "="*80)
        print("EXTRACTING COMPLETE MONTHLY DATA")
        print("="*80)

        # Columns X through BL contain monthly data
        # Let's identify which are ACT vs PLAN

        start_col = column_index_from_string('X')
        end_col = column_index_from_string('BL')

        print(f"\nMonthly Data Columns (X-BL):")
        print(f"Row 6 contains the date headers")
        print(f"Row 1 contains ACT/PLAN indicators\n")

        monthly_structure = []
        for col_idx in range(start_col, end_col + 1):
            col_letter = get_column_letter(col_idx)

            # Get row 1 (ACT/PLAN indicator)
            r1_cell = self.leads_sheet.cell(1, col_idx)
            r1_value = self.leads_sheet_values.cell(1, col_idx)

            # Get row 6 (date header)
            r6_cell = self.leads_sheet.cell(6, col_idx)
            r6_value = self.leads_sheet_values.cell(6, col_idx)

            monthly_structure.append({
                'col_letter': col_letter,
                'col_idx': col_idx,
                'type_indicator_formula': r1_cell.value,
                'type_indicator_value': r1_value.value,
                'date_header_formula': r6_cell.value,
                'date_header_value': r6_value.value
            })

        # Display first 15 columns
        print("First 15 columns:")
        for i, col_info in enumerate(monthly_structure[:15]):
            print(f"{col_info['col_letter']}: Type={col_info['type_indicator_value']}, Date={col_info['date_header_value']}")

        self.results['monthly_data_structure'] = monthly_structure

    def summarize_mql_logic(self):
        """Create a human-readable summary of MQL calculation logic"""
        print("\n" + "="*80)
        print("MQL CALCULATION LOGIC SUMMARY")
        print("="*80)

        summary = {
            'data_organization': {
                'primary_sheet': 'Leads',
                'source_data_columns': 'X through BL',
                'reporting_columns': 'C, D (Current Month), J, K (YTD), Q-T (Rolling 3-mo)'
            },
            'mql_segmentation': {
                'by_region': ['APAC (Row 13)', 'EMEA (Row 14)', 'USA (Row 15)', 'Total Group (Row 16)'],
                'by_source': ['Paid Search (Row 19)', 'Direct (Row 20)', 'Organic Search (Row 21)',
                             'Referral (Row 22)', 'Social (Row 23)', 'Events (Row 24)']
            },
            'calculation_methods': {
                'current_month_actuals': {
                    'formula_pattern': '=HLOOKUP(C$1,$X:$BL,ROW(),FALSE)',
                    'description': 'Looks up current month from source data using column header match',
                    'lookup_value': 'C$1 (contains current month ACT identifier)',
                    'data_range': '$X:$BL (monthly actuals and plan data)',
                    'row_index': 'ROW() (uses current row number for correct metric)'
                },
                'current_month_plan': {
                    'formula_pattern': '=HLOOKUP(D$1,$X:$BL,ROW(),FALSE)',
                    'description': 'Same as actuals but references PLAN column header'
                },
                'ytd_actuals': {
                    'formula_pattern': '=SUMIF($AL$6:$AW$6,"<="&$C$3,$AL13:$AW13)',
                    'description': 'Sums all months from start of year through current month',
                    'date_range': '$AL$6:$AW$6 (monthly date headers)',
                    'criteria': '"<="&$C$3 (dates <= current month from C3)',
                    'sum_range': 'Changes by row (e.g., $AL13:$AW13 for APAC)'
                },
                'ytd_plan': {
                    'formula_pattern': '=SUMIF($X$6:$AI$6,"<="&$C$3,$X13:$AI13)',
                    'description': 'Same logic as YTD actuals but for planned values'
                },
                'rolling_3_month': {
                    'formula_pattern': '=HLOOKUP(Q$1,$X:$BL,ROW(),FALSE)',
                    'description': 'Uses HLOOKUP for each of the 3 months (M-2, M-1, M0)'
                },
                'totals': {
                    'formula_pattern': '=SUM(C13:C15)',
                    'description': 'Simple sum of regional values for Group totals'
                }
            },
            'variance_calculations': {
                'absolute_variance': '=ACT - PLAN',
                'attainment_percent': '=IFERROR(ACT/PLAN,"-")',
                'year_over_year': '=IFERROR(ACT/PY-1,)'
            }
        }

        print("\n📋 DATA ORGANIZATION:")
        for key, val in summary['data_organization'].items():
            print(f"  {key}: {val}")

        print("\n📊 MQL SEGMENTATION:")
        print(f"  By Region: {', '.join(summary['mql_segmentation']['by_region'])}")
        print(f"  By Source: {', '.join(summary['mql_segmentation']['by_source'])}")

        print("\n🧮 CALCULATION METHODS:")
        for calc_type, details in summary['calculation_methods'].items():
            print(f"\n  {calc_type.upper()}:")
            print(f"    Pattern: {details['formula_pattern']}")
            print(f"    Description: {details['description']}")

        print("\n📈 VARIANCE CALCULATIONS:")
        for var_type, formula in summary['variance_calculations'].items():
            print(f"  {var_type}: {formula}")

        self.results['summary'] = summary
        return summary

    def save_results(self, output_path):
        """Save all analysis results to JSON"""
        output_file = Path(output_path)
        with open(output_file, 'w') as f:
            json.dump(self.results, f, indent=2, default=str)
        print(f"\n✅ Complete analysis saved to: {output_file}")

    def run_complete_analysis(self):
        """Run all analysis steps"""
        print("\n" + "="*80)
        print("DEEP MQL CALCULATION ANALYSIS - ROLLER CY25 ACQUISITION MODEL")
        print("="*80)

        # Step 1: Analyze HLOOKUP pattern
        self.analyze_hlookup_pattern()

        # Step 2: Analyze SUMIF pattern
        self.analyze_sumif_pattern()

        # Step 3: Extract source data structure
        self.extract_source_data_structure()

        # Step 4: Extract complete monthly data structure
        self.extract_complete_monthly_data()

        # Step 5: Analyze MQL calculations in detail
        self.analyze_mql_calculation_logic()

        # Step 6: Create summary
        self.summarize_mql_logic()

        # Step 7: Save results
        self.save_results("/Users/kumarkothapalli/Development/roller_business_requirements/logs/deep_mql_analysis.json")

        print("\n" + "="*80)
        print("✅ COMPLETE ANALYSIS FINISHED")
        print("="*80)


if __name__ == "__main__":
    excel_file = "/Users/kumarkothapalli/Development/roller_business_requirements/docs/Steven - Copy of CY25 Acquisition Model.xlsx"

    analyzer = DeepMQLAnalyzer(excel_file)
    analyzer.run_complete_analysis()
