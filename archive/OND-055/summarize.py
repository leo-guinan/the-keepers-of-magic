from util import *
rows=list(csv.DictReader(open('ledger.csv')))
out=[]
for cap in (16,32):
    for a in range(15):
        s=[x for x in rows if int(x['cap'])==cap and int(x['arm'])==a]
        out.append(dict(cap=cap,arm=a,**{k:np.mean([float(x[k]) for x in s]) for k in list(s[0])[4:]}))
save('summary',out)
assert all(float(x['net'])<=float(x['service'])+1e-8 for x in rows)
assert all(abs(float(x['service'])-sum(float(x[k]) for k in 'search verification displaced storage monitor rebuild'.split())-float(x['net']))<1e-8 for x in rows)
