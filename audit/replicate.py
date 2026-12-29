"""Secondary reconstruction from stored offers and fixed action payoffs. Standard library."""
import csv, hashlib, itertools, statistics, pathlib, sys
root=pathlib.Path(sys.argv[1]) if len(sys.argv)>1 else pathlib.Path(__file__).resolve().parents[1]/'archive'
n=0
for i in range(50,62):
 d=root/f'OND-{i:03}'
 for line in (d/'evidence.sha256').read_text().splitlines():
  digest,name=line.split(maxsplit=1)
  assert hashlib.sha256((d/name).read_bytes()).hexdigest()==digest,name
  n+=1
assert n==395
print('Manifest entries verified',n)
def read(name):
 with (root/'OND-061'/name).open() as f:yield from csv.DictReader(f)
def key(row): return tuple(row[k] for k in ('id','env','hours','control'))
plans={key(x):x for x in read('decisions.csv')}
weights=[[.2,1.5,.1,1,.6,1,1,1.3,.6,1],[1.7,.4,1.7,1,.9,1,1,.6,1,1],[1]*10]
results=[]
for k,group in itertools.groupby(read('histories.csv'),key):
 p=plans.pop(k)
 h,g=int(k[2]),int(k[3])
 s=float(p['signal'])
 values={i:float(p['o'+str(i)]) for i in range(1,11)}
 values.update({1:.55,7:.15+.6*max(0,s)/h})
 score={i:v*weights[g][i-1]*h for i,v in values.items()}
 best=max(score,key=score.get)
 forced=best if score[best]>=2 else -1
 choice=0 if s>score[best]-1 else forced
 assert choice==int(p['choice'])
 w={int(x['arm']):float(x['W']) for x in group}
 assert set(w)==set(range(-1,13))
 net=lambda a:w[a]-w[0]
 assert abs(w[choice]-.2-w[11])<1e-9 and abs(max(w[i] for i in range(-1,11))-w[12])<1e-9
 results.append([net(-1),net(forced)-.2,net(11),net(12),net(11)-net(forced)+.2,net(-1)<0<net(11),net(12)==0,choice==0,net(best)-.2])
assert not plans and len(results)==7680
for label,v in zip('idle mandatory adaptive oracle option reversal original_optimal declined always_active'.split(),zip(*results)):
 print(label, sum(v) if isinstance(v[0],bool) else round(statistics.mean(v),8))
