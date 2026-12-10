# Generate rangkuman/tex/soal/kuis{4,5}.tex dari data kuis + pembahasan di alasan.py
import json, re, sys, os
H = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, H)
from alasan import A
ROOT = os.path.dirname(H)
d = json.load(open(f'{ROOT}/kuis/data/ringkasan-kuis.json'))
OUT = f'{ROOT}/rangkuman/tex/soal'
L = 'ABCD'

def esc(s):
    s = s.replace('\\', '\\textbackslash{}')
    for c in '&%$#_{}': s = s.replace(c, '\\' + c)
    s = s.replace('~', '\\textasciitilde{}').replace('^', '\\textasciicircum{}')
    s = re.sub(r'"([^"]*)"', r"``\1''", s)
    return s.replace('“', "``").replace('”', "''").replace('‘', "`").replace('’', "'")

for i, z in enumerate(d, 4):
    o = []
    for q in z['questions']:
        pct = q['pct_correct'].replace('%', '\\%')
        flag = f"\\sering{{{pct}}}" if float(q['pct_correct'][:-1]) < 75 else f"\\benar{{{pct}}}"
        typ = {'True or False': ' \\tipe{True/False}', 'Multiple-select Quiz': ' \\tipe{multi-select}'}.get(q['type'], '')
        keys = [L[q['options'].index(c)] for c in q['correct']]
        assert keys, (i, q['num'])
        why, wrong = A[(i, q['num'])]
        o.append(f"\\begin{{soal}}{{{q['num']}}}{{{flag}{typ}}}\n{esc(q['question'])}\n\\begin{{pilihan}}")
        o += [f"  \\opsi{{{L[k]}}}{{{esc(opt)}}}" for k, opt in enumerate(q['options'])]
        body = why + (f"\\kenapasalah{{{wrong}}}" if wrong else '')
        o.append(f"\\end{{pilihan}}\n\\jawaban{{{' dan '.join(keys)}}}{{{body}}}\n\\end{{soal}}\n")
    open(f'{OUT}/kuis{i}.tex', 'w').write('\n'.join(o))
print('ok')
