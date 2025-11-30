#!/usr/bin/env python3
"""
Validate Pipeline Sheet Column C (October 2025) values against BigQuery
Focus: Rows 13-23 in Pipeline sheet

This script:
1. Extracts values from Excel Pipeline sheet, column C, rows 13-23 for October 2025
2. Determines which ACT column corresponds to October 2025
3. Backtracks formulas to understand data sources
4. Queries BigQuery to calculate equivalent values
5. Compares and reports differences
"""

import openpyxl
from openpyxl.utils import get_column_letter, column_index_from_string
from google.cloud import bigquery
import json
from datetime import datetime
import os

# Configuration
EXCEL_FILE = "/Users/kumarkothapalli/Development/roller_business_requirements/docs/Steven - Copy of CY25 Acquisition Model.xlsx"
BIGQUERY_PROJECT = "ent-data-warehouse-dev"
BIGQUERY_DATASET = "ext_salesforce"
OUTPUT_FILE = "/Users/kumarkothapalli/Development/roller_business_requirements/logs/pipeline_october_2025_validation.json"

# Target month
TARGET_MONTH = "2025-10-01"  # October 2025

def get_act_column_for_month(wb_values, wb_formulas, target_month):
    """
    Column C uses HLOOKUP to reference ACT columns.
    C3 contains "Oct 2025" text, C6 contains "ACT".
    Need to find which ACT column (X:BL range) corresponds to October 2025.
    """
    pipeline_values = wb_values["Pipeline"]
    pipeline_formulas = wb_formulas["Pipeline"]
    target_date = datetime.strptime(target_month, "%Y-%m-%d")
    
    print(f"\n{'='*80}")
    print("FINDING OCTOBER 2025 ACT COLUMN")
    print(f"{'='*80}")
    
    # Check C1, C3, C6 to understand structure
    c1_value = pipeline_values.cell(1, 3).value
    c3_value = pipeline_values.cell(3, 3).value
    c6_value = pipeline_values.cell(6, 3).value
    
    print(f"\nColumn C structure:")
    print(f"  C1: {c1_value}")
    print(f"  C3: {c3_value}")
    print(f"  C6: {c6_value}")
    
    # Check C1 formula - HLOOKUP uses C$1 as lookup value
    c1_formula = pipeline_formulas.cell(1, 3).value
    print(f"  C1 formula: {c1_formula}")
    
    # Search ACT columns (X:BL range) for October 2025
    # Row 1 has date serial + PLAN/ACT, Row 6 has the actual date
    # X is column 24, BL is column 64
    print(f"\nSearching ACT columns (X:BL) for October 2025...")
    
    for col_idx in range(24, 65):  # Columns X (24) to BL (64)
        col_letter = get_column_letter(col_idx)
        r1 = pipeline_values.cell(1, col_idx).value  # Row 1: date serial + PLAN/ACT
        r6 = pipeline_values.cell(6, col_idx).value  # Row 6: actual date
        
        # Check if row 6 has October 2025 date AND row 1 has "ACT"
        is_oct_2025 = False
        is_act = False
        
        if r6 and isinstance(r6, datetime):
            if r6.year == target_date.year and r6.month == target_date.month:
                is_oct_2025 = True
        
        if r1 and isinstance(r1, str) and 'ACT' in str(r1).upper():
            is_act = True
        
        if is_oct_2025 and is_act:
            print(f"✅ Found October 2025 ACT column: {col_letter} (index {col_idx})")
            print(f"   Row 1: {r1}")
            print(f"   Row 6: {r6.strftime('%Y-%m-%d')}")
            return col_idx, col_letter
    
    print(f"⚠️  Could not find October 2025 ACT column in X:BL range")
    print(f"   Note: Column C shows November 2025 (C1: {pipeline_values.cell(1, 3).value})")
    return None, None

def extract_excel_values(wb_values, wb_formulas, target_col_idx, rows):
    """
    Extract values and formulas from Pipeline sheet for specified rows and column.
    """
    pipeline_values = wb_values["Pipeline"]
    pipeline_formulas = wb_formulas["Pipeline"]
    
    excel_data = {}
    
    print(f"\n{'='*80}")
    print(f"EXTRACTING VALUES FROM COLUMN {get_column_letter(target_col_idx)} (OCTOBER 2025)")
    print(f"{'='*80}")
    
    for row in rows:
        label = pipeline_values.cell(row, 2).value  # Column B has labels
        value = pipeline_values.cell(row, target_col_idx).value
        formula = pipeline_formulas.cell(row, target_col_idx).value
        
        excel_data[row] = {
            'label': label,
            'value': value,
            'formula': str(formula) if formula else None,
            'row': row
        }
        
        print(f"\nRow {row}: {label}")
        print(f"  Value: {value}")
        if formula:
            print(f"  Formula: {str(formula)[:200]}")
    
    return excel_data

def backtrack_formulas(wb_values, wb_formulas, excel_data):
    """
    Backtrack formulas to understand data sources and structure.
    """
    print(f"\n{'='*80}")
    print("BACKTRACKING FORMULAS TO UNDERSTAND DATA SOURCES")
    print(f"{'='*80}")
    
    pipeline_values = wb_values["Pipeline"]
    pipeline_formulas = wb_formulas["Pipeline"]
    
    # Check if formulas reference other sheets
    for row, data in excel_data.items():
        formula = data.get('formula')
        if formula and isinstance(formula, str):
            if "'" in formula or '[' in formula:
                print(f"\nRow {row} ({data['label']}):")
                print(f"  References other sheets: {formula[:300]}")
    
    return excel_data

def query_bigquery_pipeline(target_month):
    """
    Query BigQuery to calculate pipeline values for October 2025.
    Uses the validated logic from PIPELINE_IMPLEMENTATION_COMPLETE.md
    """
    print(f"\n{'='*80}")
    print("QUERYING BIGQUERY FOR PIPELINE VALUES")
    print(f"{'='*80}")
    
    client = bigquery.Client(project=BIGQUERY_PROJECT)
    
    # Based on validated pipeline logic:
    # - Use SQL_Date__c (S2 Date) truncated to month
    # - Use First_Pipeline_ACV__c for pipeline value
    # - Filter for Is_SQL__c = TRUE (S2 qualified)
    # - Map Internal_Region__c to theater
    # - Use Converting_Inbound__c and Converting_Outbound__c for source
    
    query = f"""
    WITH cleansed_opportunities AS (
      SELECT
        Id,
        Name,
        StageName,
        IsClosed,
        IsWon,
        Is_SQL__c AS is_s2,
        First_Pipeline_ACV__c AS s2_piped_acv,
        SQL_Date__c AS s2_date,
        DATE_TRUNC(CAST(SQL_Date__c AS DATE), MONTH) AS s2_date_month,
        Internal_Region__c,
        CASE
          WHEN Internal_Region__c IN ('ANZ', 'India', 'Singapore', 'APAC') THEN 'APAC'
          WHEN Internal_Region__c IN ('Europe', 'MEA', 'EMEA') THEN 'EMEA'
          WHEN Internal_Region__c LIKE '%AMER%' OR Internal_Region__c IN ('North AMER', 'South AMER') THEN 'AMER'
          WHEN Internal_Region__c IS NULL THEN 'AMER'
          ELSE 'AMER'
        END AS theater,
        Converting_Inbound__c AS is_inbound,
        Converting_Outbound__c AS is_outbound,
        CASE
          WHEN Converting_Inbound__c = TRUE THEN 'Inbound'
          WHEN Converting_Outbound__c = TRUE THEN 'Outbound'
          WHEN Partner_Account__c IS NOT NULL THEN 'Partnerships'
          ELSE 'Unknown'
        END AS source_mapped,
        Type__c AS opportunity_type,
        Account_Segment__c AS segment,
        Account_Vertical__c AS business_unit
      FROM `{BIGQUERY_PROJECT}.{BIGQUERY_DATASET}.opportunity`
      WHERE IsDeleted = FALSE
        AND SQL_Date__c IS NOT NULL
        AND First_Pipeline_ACV__c IS NOT NULL
        AND First_Pipeline_ACV__c > 0
    )
    
    SELECT
      source_mapped,
      theater,
      opportunity_type,
      COUNT(DISTINCT Id) AS opportunity_count,
      SUM(s2_piped_acv) AS total_pipeline_acv
    FROM cleansed_opportunities
    WHERE s2_date_month = '{target_month}'
      AND is_s2 = TRUE
      AND IsClosed = FALSE
    GROUP BY source_mapped, theater, opportunity_type
    ORDER BY source_mapped, theater, opportunity_type
    """
    
    print(f"\nExecuting BigQuery query...")
    print(f"Target month: {target_month}")
    
    try:
        query_job = client.query(query)
        results = query_job.result()
        
        bigquery_data = {
            'inbound': {'APAC': 0, 'EMEA': 0, 'AMER': 0, 'Unknown': 0, 'Total': 0},
            'outbound': {'APAC': 0, 'EMEA': 0, 'AMER': 0, 'Unknown': 0, 'Total': 0},
            'partnerships': {'APAC': 0, 'EMEA': 0, 'AMER': 0, 'Unknown': 0, 'Total': 0},
            'new_sales': {'Total': 0},
            'existing_business': {'Total': 0},
            'total_pipeline': 0,
            'raw_results': []
        }
        
        print(f"\n{'='*80}")
        print("BIGQUERY RESULTS")
        print(f"{'='*80}")
        print(f"\n{'Source':<15} {'Theater':<10} {'Type':<15} {'Count':<10} {'Pipeline ACV':<15}")
        print(f"{'-'*70}")
        
        for row in results:
            source = row.source_mapped.lower() if row.source_mapped else 'unknown'
            theater = row.theater if row.theater else 'Unknown'
            opp_type = row.opportunity_type if row.opportunity_type else 'Unknown'
            count = row.opportunity_count
            acv = float(row.total_pipeline_acv) if row.total_pipeline_acv else 0
            
            bigquery_data['raw_results'].append({
                'source': row.source_mapped,
                'theater': theater,
                'type': opp_type,
                'count': count,
                'pipeline_acv': acv
            })
            
            print(f"{row.source_mapped:<15} {theater:<10} {opp_type:<15} {count:<10} ${acv:,.2f}")
            
            # Aggregate by source
            if source == 'inbound':
                bigquery_data['inbound'][theater] += acv
                bigquery_data['inbound']['Total'] += acv
            elif source == 'outbound':
                bigquery_data['outbound'][theater] += acv
                bigquery_data['outbound']['Total'] += acv
            elif source == 'partnerships':
                bigquery_data['partnerships'][theater] += acv
                bigquery_data['partnerships']['Total'] += acv
            
            # Aggregate by type
            if opp_type and ('new' in opp_type.lower() or 'new business' in opp_type.lower()):
                bigquery_data['new_sales']['Total'] += acv
            elif opp_type and ('existing' in opp_type.lower() or 'renewal' in opp_type.lower() or 'upsell' in opp_type.lower()):
                bigquery_data['existing_business']['Total'] += acv
        
        # Calculate totals
        bigquery_data['new_sales']['Total'] = (
            bigquery_data['inbound']['Total'] +
            bigquery_data['outbound']['Total'] +
            bigquery_data['partnerships']['Total']
        )
        bigquery_data['total_pipeline'] = (
            bigquery_data['new_sales']['Total'] +
            bigquery_data['existing_business']['Total']
        )
        
        print(f"\n{'='*80}")
        print("BIGQUERY AGGREGATED TOTALS")
        print(f"{'='*80}")
        print(f"\nInbound Pipeline: ${bigquery_data['inbound']['Total']:,.2f}")
        print(f"Outbound Pipeline: ${bigquery_data['outbound']['Total']:,.2f}")
        print(f"Partnerships Pipeline: ${bigquery_data['partnerships']['Total']:,.2f}")
        print(f"New Sales Pipeline: ${bigquery_data['new_sales']['Total']:,.2f}")
        print(f"Existing Business Pipeline: ${bigquery_data['existing_business']['Total']:,.2f}")
        print(f"Total Pipeline: ${bigquery_data['total_pipeline']:,.2f}")
        
        return bigquery_data
        
    except Exception as e:
        print(f"\n❌ Error querying BigQuery: {e}")
        import traceback
        traceback.print_exc()
        return None

def compare_results(excel_data, bigquery_data):
    """
    Compare Excel values with BigQuery results.
    """
    print(f"\n{'='*80}")
    print("COMPARISON: EXCEL vs BIGQUERY")
    print(f"{'='*80}")
    
    # Map Excel rows to expected values
    # Based on documentation:
    # Row 13: Total Inbound Pipeline
    # Row 14: Total Outbound Pipeline
    # Row 15: Total Partnerships Pipeline
    # Row 16: Total New Sales Pipeline (13 + 14 + 15)
    # Row 17: Total Existing Business Pipeline
    # Row 18: Total Pipeline (16 + 17)
    # Row 23: Also Total Pipeline
    
    comparison = {
        'excel_values': {},
        'bigquery_values': {},
        'differences': {},
        'variances': {}
    }
    
    # Map rows to expected metrics
    row_mapping = {
        13: ('inbound', 'Total', 'Total Inbound Pipeline'),
        14: ('outbound', 'Total', 'Total Outbound Pipeline'),
        15: ('partnerships', 'Total', 'Total Partnerships Pipeline'),
        16: ('new_sales', 'Total', 'Total New Sales Pipeline'),
        17: ('existing_business', 'Total', 'Total Existing Business Pipeline'),
        18: ('total_pipeline', None, 'Total Pipeline'),
        23: ('total_pipeline', None, 'Total Pipeline (Row 23)')
    }
    
    print(f"\n{'Row':<5} {'Label':<35} {'Excel Value':<20} {'BigQuery Value':<20} {'Difference':<20} {'Variance %':<15}")
    print(f"{'-'*115}")
    
    for row in sorted(excel_data.keys()):
        excel_row = excel_data[row]
        label = excel_row.get('label') or f'Row {row}'
        excel_value = excel_row.get('value', 0)
        
        # Skip rows with #REF! errors
        if excel_value == '#REF!' or excel_value is None:
            print(f"{row:<5} {label[:35]:<35} {'#REF! Error':<20} {'N/A':<20} {'N/A':<20} {'N/A':<15}")
            continue
        
        # Get expected BigQuery value
        if row in row_mapping:
            source_key, theater_key, _ = row_mapping[row]
            if source_key == 'total_pipeline':
                bq_value = bigquery_data.get('total_pipeline', 0)
            else:
                bq_value = bigquery_data.get(source_key, {}).get(theater_key, 0)
        else:
            bq_value = 0
        
        # Convert to float for comparison (skip #REF! and None)
        try:
            if excel_value == '#REF!' or excel_value is None:
                continue
            excel_float = float(excel_value) if excel_value else 0
        except (ValueError, TypeError):
            continue
        
        bq_float = float(bq_value) if bq_value else 0
        difference = bq_float - excel_float
        variance_pct = (difference / excel_float * 100) if excel_float != 0 else 0
        
        comparison['excel_values'][row] = excel_float
        comparison['bigquery_values'][row] = bq_float
        comparison['differences'][row] = difference
        comparison['variances'][row] = variance_pct
        
        print(f"{row:<5} {label[:35]:<35} ${excel_float:>18,.2f} ${bq_float:>18,.2f} ${difference:>18,.2f} {variance_pct:>13.2f}%")
    
    return comparison

def main():
    print("="*80)
    print("PIPELINE VALIDATION: EXCEL vs BIGQUERY - OCTOBER 2025")
    print("="*80)
    print(f"Target: Pipeline Sheet, Column C, Rows 13-23")
    print(f"Month: {TARGET_MONTH}")
    
    # Load Excel files
    print(f"\nLoading Excel file: {EXCEL_FILE}")
    wb_values = openpyxl.load_workbook(EXCEL_FILE, data_only=True)
    wb_formulas = openpyxl.load_workbook(EXCEL_FILE, data_only=False)
    
    # Determine ACT column for October 2025
    target_col_idx, target_col_letter = get_act_column_for_month(wb_values, wb_formulas, TARGET_MONTH)
    
    if not target_col_idx:
        print("\n❌ Could not determine ACT column for October 2025")
        return
    
    print(f"\n✅ Using ACT column {target_col_letter} for October 2025")
    
    # Extract Excel values (rows 13-23) from the ACT column
    target_rows = list(range(13, 24))  # Rows 13-23
    excel_data = extract_excel_values(wb_values, wb_formulas, target_col_idx, target_rows)
    
    # Also extract from column C for comparison (even if it has #REF! errors)
    print(f"\n{'='*80}")
    print("ALSO EXTRACTING FROM COLUMN C (FOR REFERENCE)")
    print(f"{'='*80}")
    excel_data_c = extract_excel_values(wb_values, wb_formulas, 3, target_rows)
    
    # Backtrack formulas
    excel_data = backtrack_formulas(wb_values, wb_formulas, excel_data)
    
    # Query BigQuery
    bigquery_data = query_bigquery_pipeline(TARGET_MONTH)
    
    if not bigquery_data:
        print("\n❌ Could not retrieve BigQuery data")
        return
    
    # Compare results
    comparison = compare_results(excel_data, bigquery_data)
    
    # Save results
    output = {
        'validation_date': datetime.now().isoformat(),
        'target_month': TARGET_MONTH,
        'excel_column': target_col_letter,
        'excel_data': excel_data,
        'bigquery_data': bigquery_data,
        'comparison': comparison
    }
    
    with open(OUTPUT_FILE, 'w') as f:
        json.dump(output, f, indent=2, default=str)
    
    print(f"\n{'='*80}")
    print(f"✅ Validation complete. Results saved to: {OUTPUT_FILE}")
    print(f"{'='*80}")

if __name__ == "__main__":
    main()

