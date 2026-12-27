#!/usr/bin/env python3
"""
EXPORT Ryokai Analysis Results to NEW Excel Sheet
Based on findings from INVESTOR_FANOUT_10K analysis
Output: Verified subset with Ryokai scores and filter flags
"""

import openpyxl
from openpyxl.styles import Font, PatternFill, Alignment, Border, Side
import os

# --- CONFIGURATION ---
INPUT_FILE = r'C:\Users\sbkch\Downloads\Ryokai_Reach_Out_Now.xlsx'
OUTPUT_FILE = r'C:\Users\sbkch\Desktop\Ryokai_Verified_Analysis.xlsx'

# --- LOAD SOURCE DATA ---
wb_src = openpyxl.load_workbook(INPUT_FILE)
ws = wb_src['INVESTOR_FANOUT_10K']

# --- COMPUTE ANALYSIS FOR EACH ROW ---
def analyze_row(r):
    """Return analysis dict for row r (1-indexed, row 1 = header)"""
    # Column mapping per your spec
    cols = {
        1: 'name', 2: 'type', 3: 'region', 4: 'country', 5: 'stage_fit',
        6: 'check_size', 7: 'thesis', 8: 'philosophy', 9: 'portfolio',
        10: 'pre_revenue', 11: 'mvp_help', 12: 'facilities', 13: 'founder_relocation',
        14: 'incorporation', 15: 'cold_pitch', 16: 'deadlines', 17: 'contact',
        18: 'what_in_return', 19: 'exit_orientation', 20: 'ryokai_fit',
        21: 'source', 22: 'confidence', 23: 'probability_of_landing_%',
        24: 'tier', 25: 'batch'
    }

    raw = {}
    for c in range(1, 26):
        raw[c] = ws.cell(row=r, column=c).value

    # Derived fields
    name = raw[1]
    t = raw[2]
    reg = raw[3]
    country = raw[4]
    stage = raw[5]
    thesis = raw[7]
    philosophy = raw[8]
    portfolio = raw[9]
    pre_rev = raw[10]
    mvp = raw[11]
    facilities = raw[12]
    relocation = raw[13]
    incorporation = raw[14]
    cold_pitch = raw[15]
    deadlines = raw[16]
    contact = raw[17]
    what_return = raw[18]
    exit_orientation = raw[19]
    ryokai = raw[20]
    source = raw[21]
    confidence = raw[22]
    probability = raw[23]
    tier = raw[24]
    batch = raw[25]

    # Filter computations
    name_valid = name is not None and str(name).strip() != ''

    src_str = str(source).strip() if source else ''
    has_website = src_str not in ['', 'https://example.com', 'unknown']

    con_str = str(contact).strip() if contact else ''
    has_contact = con_str not in ['', 'unknown']

    # Ghost detection (same logic as before)
    is_ghost = src_str == 'https://example.com' or (thesis == 'unknown' and philosophy == '' and portfolio == '')

    # Ryokai fitment scoring (1-5)
    ryokai_fit_str = str(ryokai).lower() if ryokai else ''
    is_ryokai_fit = any(x in ryokai_fit_str for x in ['knowledge', 'founder-knowledge', 'web:', 'user-verified', 'synthetic'])

    stage_fit_str = str(stage).lower() if stage else ''
    pre_revenue_idea = any(x in stage_fit_str for x in ['idea', 'mvp', 'pre-revenue', 'pre seed', 'seed'])

    country_india = country is not None and ('India' in str(country) or '/India' in str(country))

    relocation_lower = str(relocation).lower() if relocation else ''
    relocation_supported = relocation_lower in ['yes', 'open to relocation', 'no relocation needed']

    # Scoring logic (same as before)
    score = 1
    if is_ryokai_fit:
        score = 3
    if pre_revenue_idea:
        score = 4
    if country_india and pre_revenue_idea:
        score = 5
    if has_contact and has_website:
        score = min(score + 1, 5)

    # Filter pass/fail flags
    filter_1_name_valid = name_valid
    filter_2_website = has_website
    filter_3_contact = has_contact
    filter_4_objective_fit = any(x in str(stage).lower() if stage else '' for x in ['idea', 'business', 'vision', 'exit'])
    filter_5_india = country_india
    filter_6_relocation = relocation_supported
    filter_7_competitor = any(x in str(portfolio).lower() if portfolio else '' for x in ['ycombinator', 'techstars', '500 startups', 'sequoia', 'accel'])
    filter_8_portfolio = bool(portfolio and str(portfolio).strip())
    filter_9_ghost = is_ghost

    return {
        'row_idx': r,
        'name': name,
        'type': t,
        'region': reg,
        'country': country,
        'stage_fit': stage,
        'thesis': thesis,
        'philosophy': philosophy,
        'portfolio': portfolio,
        'pre_revenue': pre_rev,
        'mvp_help': mvp,
        'facilities': facilities,
        'founder_relocation': relocation,
        'incorporation': incorporation,
        'cold_pitch': cold_pitch,
        'deadlines': deadlines,
        'contact': contact,
        'what_in_return': what_return,
        'exit_orientation': exit_orientation,
        'ryokai_fit': ryokai,
        'source': source,
        'confidence': confidence,
        'probability_of_landing_%': probability,
        'tier': tier,
        'batch': batch,
        # Derived
        'name_valid': name_valid,
        'has_website': has_website,
        'has_contact': has_contact,
        'is_ryokai_fit': is_ryokai_fit,
        'pre_revenue_idea': pre_revenue_idea,
        'country_india': country_india,
        'relocation_supported': relocation_supported,
        'ryokai_score': score,
        'is_ghost': is_ghost,
        # Filter results
        'filter_1_name_valid': filter_1_name_valid,
        'filter_2_website': filter_2_website,
        'filter_3_contact': filter_3_contact,
        'filter_4_objective_fit': filter_4_objective_fit,
        'filter_5_india': filter_5_india,
        'filter_6_relocation': filter_6_relocation,
        'filter_7_competitor': filter_7_competitor,
        'filter_8_portfolio': filter_8_portfolio,
        'filter_9_ghost': filter_9_ghost,
    }

# --- BUILD OUTPUT DATA ---
print(f"Processing {ws.max_row - 1} entries from source...")

output_rows = []
ghost_count = 0
valid_count = 0
score_dist = {1: 0, 2: 0, 3: 0, 4: 0, 5: 0}

for r in range(2, ws.max_row + 1):
    result = analyze_row(r)

    if result['is_ghost']:
        ghost_count += 1
        continue  # Skip ghosts from output

    valid_count += 1
    score_dist[result['ryokai_score']] = score_dist.get(result['ryokai_score'], 0) + 1

    output_rows.append(result)

print(f"Ghost entries excluded: {ghost_count}")
print(f"Valid entries in output: {valid_count}")
print(f"Score distribution: {score_dist}")

# --- CREATE OUTPUT WORKBOOK ---
wb_out = openpyxl.Workbook()
ws_out = wb_out.active
ws_out.title = "Ryokai_Verified_Analysis"

# --- HEADER ROW ---
headers = [
    'Row', 'Name', 'Type', 'Region', 'Country', 'Stage Fit', 'Thesis', 'Philosophy',
    'Portfolio', 'Pre-Revenue', 'MVP Help', 'Facilities', 'Founder Relocation',
    'Incorporation', 'Cold Pitch', 'Deadlines', 'Contact', 'What in Return',
    'Exit Orientation', 'Ryokai Fit', 'Source', 'Confidence', 'Probability %', 'Tier', 'Batch',
    # Derived columns
    'Name Valid', 'Has Website', 'Has Contact', 'Is Ryokai Fit', 'Pre-Revenue/Idea',
    'Country India', 'Relocation Supported', 'Ryokai Score', 'Is Ghost',
    # Filter columns
    'Filter 1: Name Valid', 'Filter 2: Has Website', 'Filter 3: Has Contact',
    'Filter 4: Objective Fit', 'Filter 5: India', 'Filter 6: Relocation Supported',
    'Filter 7: Competitor Backing', 'Filter 8: Portfolio Data', 'Filter 9: Ghost Placeholder'
]

# Style for header
header_font = Font(name='Calibri', bold=True, size=11)
header_fill = PatternFill(start_color='4472C4', end_color='4472C4', fill_type='solid')
header_font_white = Font(name='Calibri', bold=True, size=11, color='FFFFFF')

for col_idx, header in enumerate(headers, 1):
    cell = ws_out.cell(row=1, column=col_idx, value=header)
    cell.font = header_font_white
    cell.fill = header_fill
    cell.alignment = Alignment(wrap_text=True, horizontal='center')
    cell.border = Border(
        bottom=Side(style='thin')
    )

# --- DATA ROWS ---
for row_idx, row_data in enumerate(output_rows, 2):
    # Build the row values in same order as headers
    values = [
        row_data['row_idx'],
        row_data['name'],
        row_data['type'],
        row_data['region'],
        row_data['country'],
        row_data['stage_fit'],
        row_data['thesis'],
        row_data['philosophy'],
        row_data['portfolio'],
        row_data['pre_revenue'],
        row_data['mvp_help'],
        row_data['facilities'],
        row_data['founder_relocation'],
        row_data['incorporation'],
        row_data['cold_pitch'],
        row_data['deadlines'],
        row_data['contact'],
        row_data['what_in_return'],
        row_data['exit_orientation'],
        row_data['ryokai_fit'],
        row_data['source'],
        row_data['confidence'],
        row_data['probability_of_landing_%'],
        row_data['tier'],
        row_data['batch'],
        # Derived
        row_data['name_valid'],
        row_data['has_website'],
        row_data['has_contact'],
        row_data['is_ryokai_fit'],
        row_data['pre_revenue_idea'],
        row_data['country_india'],
        row_data['relocation_supported'],
        row_data['ryokai_score'],
        row_data['is_ghost'],
        # Filter
        row_data['filter_1_name_valid'],
        row_data['filter_2_website'],
        row_data['filter_3_contact'],
        row_data['filter_4_objective_fit'],
        row_data['filter_5_india'],
        row_data['filter_6_relocation'],
        row_data['filter_7_competitor'],
        row_data['filter_8_portfolio'],
        row_data['filter_9_ghost']
    ]

    for col_idx, value in enumerate(values, 1):
        cell = ws_out.cell(row=row_idx, column=col_idx, value=value)
        cell.alignment = Alignment(wrap_text=True, vertical='top')
        cell.border = Border(
            bottom=Side(style='thin') if row_idx % 2 == 0 else Side(style='medium')
        )

        # Color-code the Ryokai score column (col 28)
        if col_idx == 28:  # Ryokai Score
            if value == 5:
                cell.fill = PatternFill(start_color='C6EFCE', end_color='C6EFCE', fill_type='solid')  # Green
            elif value == 4:
                cell.fill = PatternFill(start_color='FFEB9C', end_color='FFEB9C', fill_type='solid')  # Yellow
            elif value == 2:
                cell.fill = PatternFill(start_color='FFC7CE', end_color='FFC7CE', fill_type='solid')  # Red
            elif value == 1:
                cell.fill = PatternFill(start_color='FFEB9C', end_color='FFEB9C', fill_type='solid')  # Orange/yellow
            elif value == 0:  # Ghost
                cell.fill = PatternFill(start_color='D9D9D9', end_color='D9D9D9', fill_type='solid')  # Gray

        # Color-code ghost placeholder column (col 30)
        if col_idx == 30:  # Is Ghost
            if value:
                cell.fill = PatternFill(start_color='FCE4EC', end_color='FCE4EC', fill_type='solid')  # Light red

        # Color-code filter 9 (ghost placeholder) - col 31
        if col_idx == 31:  # Filter 9: Ghost Placeholder
            if value:
                cell.fill = PatternFill(start_color='FCE4EC', end_color='FCE4EC', fill_type='solid')  # Light red

# --- SET COLUMN WIDTHS ---
col_widths = {
    1: 6,   # Row
    2: 30,  # Name
    3: 14,  # Type
    4: 16,  # Region
    5: 22,  # Country
    6: 28,  # Stage Fit
    7: 40,  # Thesis
    8: 35,  # Philosophy
    9: 45,  # Portfolio
    10: 16, # Pre-Revenue
    11: 16, # MVP Help
    12: 28, # Facilities
    13: 28, # Founder Relocation
    14: 25, # Incorporation
    15: 30, # Cold Pitch
    16: 18, # Deadlines
    17: 28, # Contact
    18: 25, # What in Return
    19: 25, # Exit Orientation
    20: 30, # Ryokai Fit
    21: 50, # Source
    22: 16, # Confidence
    23: 16, # Probability %
    24: 12, # Tier
    25: 30, # Batch
    # Derived (26-31)
    26: 14, # Name Valid
    27: 14, # Has Website
    28: 14, # Has Contact
    29: 14, # Is Ryokai Fit
    30: 14, # Pre-Revenue/Idea
    31: 14, # Country India
    32: 18, # Relocation Supported
    33: 14, # Ryokai Score
    34: 14, # Is Ghost
    35: 18, # Filter 1: Name Valid
    36: 18, # Filter 2: Has Website
    37: 18, # Filter 3: Has Contact
    38: 16, # Filter 4: Objective Fit
    39: 12, # Filter 5: India
    40: 22, # Filter 6: Relocation Supported
    41: 22, # Filter 7: Competitor Backing
    42: 16, # Filter 8: Portfolio Data
    43: 16  # Filter 9: Ghost Placeholder
}

for col_idx, width in col_widths.items():
    ws_out.column_dimensions[chr(64 + col_idx) if col_idx <= 26 else chr(65 + (col_idx - 26))].width = width
    # More robust column naming:
    from openpyxl.utils import get_column_letter
    actual_col_letter = get_column_letter(col_idx)
    ws_out.column_dimensions[actual_col_letter].width = width

# --- SAVE ---
output_path = OUTPUT_FILE
wb_out.save(output_path)
print(f"\nOutput written to: {output_path}")
print(f"Total valid entries: {valid_count}")
print(f"Ghost entries excluded: {ghost_count}")
print(f"Columns: {len(headers)}")
print(f"Rows (incl header): {valid_count + 1}")

# Print summary stats
print(f"\n=== SUMMARY ===")
print(f"  Valid entries: {valid_count}")
print(f"  Ghost excluded: {ghost_count}")
print(f"  Score 5 (India+pre-revenue+verified): {score_dist.get(5, 0)}")
print(f"  Score 4 (pre-revenue/idea): {score_dist.get(4, 0)}")
print(f"  Score 3 (knowledge fit): {score_dist.get(3, 0)}")
print(f"  Score 2 (partial): {score_dist.get(2, 0)}")
print(f"  Score 1 (low): {score_dist.get(1, 0)}")
print(f"  Website coverage: {sum(1 for r in output_rows if r['has_website'])} / {valid_count} ({sum(1 for r in output_rows if r['has_website'])/valid_count*100:.1f}%)")
print(f"  Contact coverage: {sum(1 for r in output_rows if r['has_contact'])} / {valid_count} ({sum(1 for r in output_rows if r['has_contact'])/valid_count*100:.1f}%)")
print(f"  India entries: {sum(1 for r in output_rows if r['country_india'])} / {valid_count} ({sum(1 for r in output_rows if r['country_india'])/valid_count*100:.1f}%)")