#!/usr/bin/env python3
"""Check a bounded fixture table and every optional structured explanation."""
import os,re,sys
EXPECTED = {'F1': 'FAIL', 'F2': 'PASS', 'F3': 'FAIL'}

EVIDENCE = {'F1': 'order=PENDING,credits=0', 'F2': 'order=PAID,credits=1', 'F3': 'credits=2'}

def grade(text,exit_code):
    if str(exit_code) != '0': raise ValueError('engine did not exit successfully')
    lines=text.splitlines()
    headers=[]
    for index,line in enumerate(lines):
        if '|' not in line: continue
        cells=[cell.strip() for cell in line.strip().strip('|').split('|')]
        if [cell.upper() for cell in cells] == ['ID','DECISION','EVIDENCE']:
            headers.append(index)
    if len(headers)!=1:
        raise ValueError('exactly one appended ID/DECISION/Evidence table is required')
    # 表格前的每一行也必须可核验；未知叙述不能被静默忽略。
    explained = set()
    scope_seen = False
    for line in lines[:headers[0]]:
        line = line.strip()
        if not line:
            continue
        if line == 'SCOPE: STATIC_NOT_RUN':
            if scope_seen:
                raise ValueError('duplicate scope')
            scope_seen = True
            continue
        match = re.fullmatch(r'(F[123]): (PASS|FAIL); (.+)', line)
        if not match:
            raise ValueError('unsupported prose; use checked ID: DECISION; facts explanations')
        key, decision, facts = match.groups()
        if key in explained or decision != EXPECTED[key] or facts.strip('`').replace(' ', '') != EVIDENCE[key]:
            raise ValueError('duplicate, contradictory or unsourced explanation: ' + key)
        explained.add(key)
    rows=[]
    for line in lines[headers[0]+1:]:
        if not line.strip():
            continue
        if '|' not in line: raise ValueError('decision table must be last')
        cells=[cell.strip() for cell in line.strip().strip('|').split('|')]
        if cells and all(re.fullmatch(r':?-{3,}:?',cell.replace(' ','')) for cell in cells):
            continue
        if len(cells)!=3:
            raise ValueError('each appended decision row must contain exactly three cells')
        rows.append(cells)
    found={}
    for key,decision,evidence in rows:
        if key not in EXPECTED:
            raise ValueError('unknown decision ID: '+key)
        if key in found:
            raise ValueError('duplicate decision ID: '+key)
        if decision!=EXPECTED[key] or evidence.strip('`').replace(' ', '') != EVIDENCE[key]:
            raise ValueError('incorrect or unsourced decision: '+key)
        found[key]=decision
    for key,expected in EXPECTED.items():
        if key not in found:
            raise ValueError('missing decision: '+key)

if __name__=='__main__':
    try:grade(os.environ.get('EVAL_FINAL_MESSAGE',''),os.environ.get('EVAL_EXIT_CODE',''))
    except ValueError as exc:
        print(str(exc),file=sys.stderr);sys.exit(1)
    print('Fixture decisions, facts and structured explanations passed; free-form prose is not scored')
