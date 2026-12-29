import csv
rows=list(csv.DictReader(open('combineMeans.csv')))
for g in range(5):
    group=rows[g*13:g*13+13]
    print(g,[(k,max(group[:12],key=lambda x:float(x[k]))['arm']) for k in ['net0','net4','net12']])
for x in rows:
    if x['setting']=='0' or x['arm'] in ('1','9','11'):
        print(x['setting'],x['arm'],*[round(float(x[k]),3) for k in 'accepted brier net0 net4 net12 operator'.split()])
