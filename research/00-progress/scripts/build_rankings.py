"""Build deliverable 02 (Master Business Opportunity Rankings) as a sortable .xlsx plus a CSV/markdown copy.

Score pipeline:
1. agent_scores.json  - sub-scores (0-10) from the six competitive-research agents
2. overrides.json     - red-teamed sub-scores / ratings (top-20 profile writers) and lead-analyst adjustments, each with a reason
3. weighted score     - sum(score_i * weight_i / 10), weights 15,15,15,10,10,10,10,5,5,5 (max 100)
"""
import json, os, csv
from openpyxl import Workbook
from openpyxl.styles import Font, PatternFill, Alignment
from openpyxl.utils import get_column_letter
from openpyxl.formatting.rule import ColorScaleRule
from idea_meta import M

H = os.path.dirname(os.path.abspath(__file__))
P = H + '/../'
D = H + '/../../deliverables/'
W = [15, 15, 15, 10, 10, 10, 10, 5, 5, 5]
CRIT = ['Problem severity', 'Willingness to pay', 'Market size & growth', 'Competitive opportunity', 'MVP speed & feasibility',
        'Acquisition feasibility', 'Margins & recurring revenue', 'Timing', 'Defensibility', 'Capital efficiency']
agent = json.load(open(P + 'agent_scores.json'))
fields = json.load(open(P + 'fields.json'))
ov = json.load(open(P + 'overrides.json')) if os.path.exists(P + 'overrides.json') else {}

import statistics
drops = [round(sum(x*w/10 for x,w in zip(agent[k]['scores'],W)) - sum(x*w/10 for x,w in zip(ov[k]['scores'],W)),1) for k in ov]
HAIRCUT = round(statistics.median(drops), 1)
print('red-teamed:', len(ov), 'median drop', HAIRCUT, 'range', min(drops), max(drops))
import glob as _g
_prof = {os.path.basename(f).split('-')[1]: os.path.basename(f) for f in _g.glob(H + '/../../deliverables/03-top-20-opportunity-reports/[0-9]*.md')}
rows = []
for k, a in agent.items():
    s = list(a['scores']); rat = list(M[k][9]); note = ''
    if k in ov:
        s = ov[k].get('scores', s); rat = ov[k].get('ratings', rat); note = ov[k].get('reason', '')
    ws = round(sum(x * w / 10 for x, w in zip(s, W)), 1)
    aw = round(sum(x * w / 10 for x, w in zip(a['scores'], W)), 1)
    if k in ov:
        status = 'Full red-team (top-20 profile)' if 'profile' in ov[k] else 'Light red-team'
    else:
        status = f'Not red-teamed: median red-team haircut of -{HAIRCUT} applied'
        ws = round(ws - HAIRCUT, 1)
        note = f'Raw competitive-research score {aw}; calibrated by the median drop ({HAIRCUT}) seen when 30 other ideas were red-teamed.'
    m = M[k]
    clean = lambda t: t.replace('**', '').strip()
    verdict = fields[k]['verdict']
    if k in ov and 'profile' in ov[k]:
        import re as _re
        pt = open(H + '/../../deliverables/03-top-20-opportunity-reports/' + _prof[k]).read()
        mm = _re.search(r'Verdict in one sentence:\*\*\s*(.+)', pt)
        if mm: verdict = mm.group(1)
    elif k in ov:
        import re as _re
        rt = open(H + '/../../02-competitive-research/redteam-ranks-21-30.md').read()
        sec = _re.split(r'\n(?=## Idea \d{2})', rt)
        for sct in sec:
            if sct.startswith(f'## Idea {k}'):
                vs = _re.findall(r'(?:One-line verdict|Verdict)[^\n]*?[:*]+\s*(.+)', sct)
                if vs: verdict = vs[-1].strip(' *')
    rows.append(dict(id=k, name=m[0], category=m[1], customer=m[2], price=m[3] if m[3] else clean(fields[k]['pricing']),
                     weeks=m[4], cost=m[5], sam=m[6], competitors=m[7], crowding=clean(fields[k]['crowding']).split('.')[0],
                     sources=m[8], verdict=clean(verdict), scores=s, weighted=ws, agent_weighted=aw,
                     ratings=rat, fit=m[10], note=note, file=a['file'], status=status))
rows.sort(key=lambda r: (-r['weighted'], -r['ratings'][4]))
for i, r in enumerate(rows, 1): r['rank'] = i

wb = Workbook(); sh = wb.active; sh.title = 'Rankings'
hdr = ['Rank', 'Idea ID', 'Business idea', 'Category', 'Target customer', 'Weighted score /100'] + [f'{c} (w{w})' for c, w in zip(CRIT, W)] + \
      ['Overall attractiveness /10', '$1M ARR potential /10', '$100M potential /10', '$1B potential /10', 'Evidence confidence /10', 'Founder fit /10 (not in score)',
       'Crowding verdict', 'Main competitors', 'Entry pricing', 'Our serviceable-market estimate', 'MVP time (weeks)', 'MVP cost (USD)',
       'Supporting sources (see 06 library IDs)', 'One-line verdict', 'Score adjustment note', 'Score before red-team', 'Red-team status', 'Competitive research file']
sh.append(hdr)
for r in rows:
    sh.append([r['rank'], r['id'], r['name'], r['category'], r['customer'], r['weighted']] + r['scores'] + r['ratings'] + [r['fit'],
              r['crowding'], r['competitors'], r['price'], r['sam'], r['weeks'], r['cost'], r['sources'], r['verdict'], r['note'],
              r['agent_weighted'], r['status'], 'research/02-competitive-research/' + r['file']])
bold = Font(bold=True, color='FFFFFF'); fill = PatternFill('solid', fgColor='1F3864')
for c in sh[1]: c.font = bold; c.fill = fill; c.alignment = Alignment(wrap_text=True, vertical='top')
widths = [6, 7, 38, 18, 34, 10] + [9] * 10 + [9] * 6 + [22, 40, 26, 22, 8, 9, 45, 70, 50, 10, 24, 40]
for i, w in enumerate(widths, 1): sh.column_dimensions[get_column_letter(i)].width = w
sh.freeze_panes = 'D2'; sh.auto_filter.ref = sh.dimensions
sh.row_dimensions[1].height = 60
sh.conditional_formatting.add(f'F2:F{len(rows)+1}', ColorScaleRule(start_type='min', start_color='F8696B', mid_type='percentile', mid_value=50, mid_color='FFEB84', end_type='max', end_color='63BE7B'))
for row in sh.iter_rows(min_row=2):
    for c in row: c.alignment = Alignment(wrap_text=True, vertical='top')

m2 = wb.create_sheet('Method')
for line in [
    ['Scoring method'], [''],
    ['Each idea receives 10 sub-scores from 0 (worst) to 10 (best). Weighted score = sum(sub-score x weight / 10). Maximum 100.'],
    ['Weights: ' + ', '.join(f'{c} {w}' for c, w in zip(CRIT, W))],
    ['Sub-scores were first proposed by six independent competitive-research agents (one per idea group) and then red-teamed for the top 20 by separate profile writers. Changes are explained in the "Score adjustment note" column.'],
    ['Red-team calibration: 30 ideas (the original top 30) were red-teamed by separate analysts looking for missed competitors and incumbent features; every one lost points. The remaining 35 ideas were not red-teamed, so the median drop observed is subtracted from their raw score to keep the ranking comparable. See the "Red-team status" column.'],
    ['"Competitive opportunity" is high when competition is weak or beatable; "Capital efficiency" is high when the business can be started and run cheaply.'],
    ['The five /10 ratings (attractiveness, $1M, $100M, $1B potential, evidence confidence) are separate judgments and do not feed the weighted score.'],
    ['Founder fit reflects the founder\'s stated background (e-commerce, digital marketing, AI-assisted software, business operations). It is NOT part of the weighted score.'],
    ['Serviceable-market figures are rough [Our estimate] values for the realistic market this product could address, not total industry size.'],
    ['Be conservative: the scores span a narrow band (most ideas 50-70). Differences of 1-3 points are within the margin of judgment; validation evidence should decide between close ideas.'],
    [''], ['Score labels'], ['Severity: how painful/expensive is the problem'], ['Willingness to pay: evidence customers already pay for solutions'],
    ['Market: size and growth of the realistic market'], ['Competitive opportunity: room for a new entrant'], ['MVP: speed/feasibility of a useful MVP in 7-30 days'],
    ['Acquisition: can we reach customers cheaply via ads, SEO, outbound, partners'], ['Margins: gross margin and recurring revenue'], ['Timing: is there a "why now"'],
    ['Defensibility: can we build a moat over time'], ['Capital efficiency: low cash needs, simple operations']]:
    m2.append(line)
m2.column_dimensions['A'].width = 160
wb.save(D + '02-master-business-opportunity-rankings.xlsx')

with open(D + '02-master-business-opportunity-rankings.csv', 'w', newline='') as fh:
    w = csv.writer(fh); w.writerow(hdr)
    for r in rows:
        w.writerow([r['rank'], r['id'], r['name'], r['category'], r['customer'], r['weighted']] + r['scores'] + r['ratings'] + [r['fit'], r['crowding'], r['competitors'], r['price'], r['sam'], r['weeks'], r['cost'], r['sources'], r['verdict'], r['note'], r['agent_weighted'], r['status'], r['file']])
json.dump(rows, open(P + 'final_rankings.json', 'w'), indent=1)
for r in rows: print(r['rank'], r['id'], r['weighted'], r['name'][:50], r['ratings'])
