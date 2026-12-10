"""Validator file soal latihan-kahoot. Pakai: python3 cek_soal.py soal/kuis5.json [...]"""
import json, sys

TYPES = {'quiz': (2, 4), 'truefalse': (2, 2), 'multi': (3, 4)}

def cek(path):
    err = []
    try:
        d = json.load(open(path, encoding='utf-8'))
    except Exception as e:
        return [f'JSON tidak valid: {e}']
    for k in ('id', 'title', 'questions'):
        if k not in d: err.append(f'field wajib "{k}" tidak ada')
    qs = d.get('questions', [])
    if not qs: err.append('questions kosong')
    ids = set()
    for n, q in enumerate(qs, 1):
        w = f'soal #{n} ({q.get("id", "?")})'
        for k in ('id', 'type', 'question', 'options', 'answer', 'explanation'):
            if k not in q: err.append(f'{w}: field "{k}" tidak ada')
        if q.get('id') in ids: err.append(f'{w}: id dobel')
        ids.add(q.get('id'))
        t = q.get('type')
        if t not in TYPES: err.append(f'{w}: type "{t}" tidak dikenal'); continue
        opts, ans = q.get('options', []), q.get('answer', [])
        lo, hi = TYPES[t]
        if not lo <= len(opts) <= hi: err.append(f'{w}: jumlah options {len(opts)} (harus {lo}-{hi})')
        if len(set(opts)) != len(opts): err.append(f'{w}: options dobel')
        if not isinstance(ans, list) or not ans: err.append(f'{w}: answer harus list index'); continue
        if any(not isinstance(a, int) or not 0 <= a < len(opts) for a in ans): err.append(f'{w}: index answer di luar range')
        if t != 'multi' and len(ans) != 1: err.append(f'{w}: type {t} harus tepat 1 answer')
        if t == 'multi' and len(ans) < 2: err.append(f'{w}: type multi minimal 2 answer')
        if t == 'truefalse' and opts != ['True', 'False']: err.append(f'{w}: truefalse options harus ["True","False"]')
        tl = q.get('time', d.get('timeLimit', 30))
        if not isinstance(tl, int) or not 5 <= tl <= 240: err.append(f'{w}: time {tl} tidak valid')
        if q.get('points', 'standard') not in ('standard', 'double', 'none'): err.append(f'{w}: points tidak valid')
    return err

if __name__ == '__main__':
    bad = 0
    for p in [a for a in sys.argv[1:] if not a.endswith('daftar.json')]:  # daftar.json = list file, bukan kuis
        e = cek(p)
        d = json.load(open(p, encoding='utf-8')) if not e or 'JSON' not in e[0] else {}
        if e:
            bad = 1; print(f'GAGAL {p}'); [print('  -', x) for x in e]
        else:
            qs = d['questions']; from collections import Counter
            pos = Counter(a for q in qs if q['type'] == 'quiz' for a in q['answer'])
            print(f'OK {p}: {len(qs)} soal, type {dict(Counter(q["type"] for q in qs))}, '
                  f'origin {dict(Counter(q.get("origin","-") for q in qs))}, posisi kunci quiz {dict(sorted(pos.items()))}')
    sys.exit(bad)
