import openpyxl

wb = openpyxl.load_workbook(r'C:\Users\sbkch\Downloads\Ryokai_Reach_Out_Now.xlsx')
ws = wb['INVESTOR_FANOUT_10K']

print('=== APPLYING RYOKAI FILTER CRITERIA ===')
print()

results = []
skipped = []
ryokai_match = []

for r in range(2, ws.max_row + 1):
    row = {}
    row['name'] = ws.cell(row=r, column=1).value
    row['type'] = ws.cell(row=r, column=2).value
    row['region'] = ws.cell(row=r, column=3).value
    row['country'] = ws.cell(row=r, column=4).value
    row['stage_fit'] = ws.cell(row=r, column=5).value
    row['check_size'] = ws.cell(row=r, column=6).value
    row['thesis'] = ws.cell(row=r, column=7).value
    row['philosophy'] = ws.cell(row=r, column=8).value
    row['portfolio'] = ws.cell(row=r, column=9).value
    row['pre_revenue'] = ws.cell(row=r, column=10).value
    row['mvp_help'] = ws.cell(row=r, column=11).value
    row['facilities'] = ws.cell(row=r, column=12).value
    row['founder_relocation'] = ws.cell(row=r, column=13).value
    row['incorporation'] = ws.cell(row=r, column=14).value
    row['cold_pitch'] = ws.cell(row=r, column=15).value
    row['deadlines'] = ws.cell(row=r, column=16).value
    row['contact'] = ws.cell(row=r, column=17).value
    row['what_in_return'] = ws.cell(row=r, column=18).value
    row['exit_orientation'] = ws.cell(row=r, column=19).value
    row['ryokai_fit'] = ws.cell(row=r, column=20).value
    row['source'] = ws.cell(row=r, column=21).value
    row['confidence'] = ws.cell(row=r, column=22).value
    row['probability'] = ws.cell(row=r, column=23).value
    row['tier'] = ws.cell(row=r, column=24).value
    row['batch'] = ws.cell(row=r, column=25).value

    name_valid = row['name'] is not None and str(row['name']).strip() != ''
    has_website = row['source'] is not None and str(row['source']).strip() not in ['', 'https://example.com', 'unknown']
    has_contact = row['contact'] is not None and str(row['contact']).strip() not in ['', 'unknown']

    ryokai_fit_str = str(row['ryokai_fit']).lower() if row['ryokai_fit'] else ''
    is_ryokai_fit = any(x in ryokai_fit_str for x in ['knowledge', 'founder-knowledge', 'web:', 'user-verified', 'synthetic'])

    stage_fit_str = str(row['stage_fit']).lower() if row['stage_fit'] else ''
    pre_revenue_idea = any(x in stage_fit_str for x in ['idea', 'mvp', 'pre-revenue', 'pre seed', 'seed'])

    country_india = row['country'] is not None and ('India' in str(row['country']) or '/India' in str(row['country']))

    relocation = row['founder_relocation'] is not None and str(row['founder_relocation']).lower() in ['yes', 'open to relocation', 'no relocation needed']

    is_ghost = row['source'] == 'https://example.com' or (row['thesis'] == 'unknown' and row['philosophy'] == '' and row['portfolio'] == '')

    ryokai_score = 1
    if is_ryokai_fit:
        ryokai_score = 3
    if pre_revenue_idea:
        ryokai_score = 4
    if country_india and pre_revenue_idea:
        ryokai_score = 5
    if has_contact and has_website:
        ryokai_score = min(ryokai_score + 1, 5)

    result = {
        'row_idx': r,
        'name': row['name'],
        'type': row['type'],
        'country': row['country'],
        'stage_fit': row['stage_fit'],
        'ryokai_fit': row['ryokai_fit'],
        'pre_revenue': row['pre_revenue'],
        'source': row['source'],
        'confidence': row['confidence'],
        'probability': row['probability'],
        'tier': row['tier'],
        'name_valid': name_valid,
        'has_website': has_website,
        'has_contact': has_contact,
        'is_ryokai_fit': is_ryokai_fit,
        'pre_revenue_idea': pre_revenue_idea,
        'country_india': country_india,
        'relocation': relocation,
        'is_ghost': is_ghost,
        'ryokai_score': ryokai_score
    }

    if is_ghost:
        skipped.append(result)
    else:
        results.append(result)
        if is_ryokai_fit or pre_revenue_idea:
            ryokai_match.append(result)

total = ws.max_row - 1
print(f'Total entries: {total}')
print(f'Ghost/placeholder entries (skipped): {len(skipped)}')
print(f'Valid entries to process: {len(results)}')
print(f'Ryokai/pre-revenue matches: {len(ryokai_match)}')

# Score distribution
scores = {}
for r in ryokai_match:
    s = r['ryokai_score']
    scores[s] = scores.get(s, 0) + 1
print(f'\n=== RYOKAI SCORE DISTRIBUTION ===')
for k in sorted(scores.keys()):
    print(f'  Score {k}: {scores[k]} entries')

# Show top ryokai matches
print(f'\n=== TOP RYOKAI MATCHES (first 20) ===')
for r in ryokai_match[:20]:
    print(f'  Row {r["row_idx"]}: {r["name"]} | {r["country"]} | {r["stage_fit"]} | Score: {r["ryokai_score"]} | Conf: {r["confidence"]} | Prob: {r["probability"]}')