import openpyxl, glob, json, re, sys, os
from collections import Counter
D=sys.argv[1]; out=[]
for f in sorted(glob.glob(os.path.join(D,'*Results.xlsx'))):
    wb=openpyxl.load_workbook(f,read_only=True)
    ov={r[0]:r[1:] for r in wb['Overview'].iter_rows(values_only=True) if r[0]}
    qsheets=[n for n in wb.sheetnames if re.match(r'^\d+ ',n)]
    raw=list(wb['Raw Report Data'].iter_rows(values_only=True))[1:]
    robotf=f.replace('Results','Robot Run'); robot=None
    if os.path.exists(robotf):
        rr=list(openpyxl.load_workbook(robotf,read_only=True)['Raw Report Data'].iter_rows(values_only=True))[1:]
        robot={}
        for r in rr:
            if r[0] is None: continue
            robot.setdefault(r[0],[0,0]); robot[r[0]][1]+=1; robot[r[0]][0]+= r[12]=='Correct'
    title=list(wb[qsheets[0]].iter_rows(values_only=True))[0][0]
    qs=[]
    for n in qsheets:
        rows=list(wb[n].iter_rows(values_only=True))
        kv={r[0]:[c for c in r[1:] if c is not None] for r in rows if r[0]}
        num=int(n.split()[0]); typ=n.split(' ',1)[1]
        opts=kv['Answer options']; correct_flags=kv['Is answer correct?']
        rr=[r for r in raw if r[0]==num]
        status=Counter(r[12] for r in rr)
        cnt=Counter(); combos=Counter()
        for r in rr:
            a=r[11]
            if not a or r[12] not in ('Correct','Incorrect'): continue
            chosen=[o for o in opts if (', '+str(a)+', ').find(', '+str(o)+', ')>=0] if typ.startswith('Multiple') else [str(a)]
            for o in chosen: cnt[o]+=1
            if typ.startswith('Multiple'): combos[' + '.join(sorted(chosen))]+=1
        q=dict(num=num,type=typ,question=kv[n][0] if n in kv else rows[1][1],options=[str(o) for o in opts],
               correct=[str(o) for o,c in zip(opts,correct_flags) if c=='Yes'],
               pct_correct=kv['Players correct (%)'][0], duration=kv['Question duration'][0],
               status=dict(status), counts={str(o):cnt[str(o)] for o in opts}, combos=dict(combos.most_common()),
               robot=robot.get(num) if robot else None)
        qs.append(q)
    out.append(dict(file=os.path.basename(f),title=title,played_on=ov['Played on'][0],players=ov['Played with'][0],
                    overall_correct=ov['Total correct answers'][0],questions=qs))
json.dump(out,open(sys.argv[2],'w'),indent=1,ensure_ascii=False)
for z in out:
    print(z['title'],z['played_on'],z['players'],len(z['questions']))
