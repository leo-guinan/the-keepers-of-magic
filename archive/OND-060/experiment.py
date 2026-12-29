from util import *
import hashlib
with open('prior.csv','rb') as f: assert hashlib.sha256(f.read()).hexdigest()==open('lock').readlines()[2].split()[0]
with open('prior.csv') as f: rows=list(csv.DictReader(f))
def col(key):return np.array([float(x[key]) for x in rows])
r=np.random.default_rng(601)
N=len(rows)
def noise():return r.normal(size=N)
c,s,k,m,i,p=map(col,'level stage price expected_end intent preference'.split())
u,v,w,z=r.random((4,N))
# shared shocks within twins. Recording a plan sometimes induces follow-through.
def world(record):
 start=u<np.minimum(.995,.41+.105*s+.25*p+.13*record+.22*(c==1))
 change=v<np.choose(c.astype(int)-1,[.04,.45,.8])
 path=np.where(~start,0,np.where(~change,1,2+(w*4).astype(int)))
 cost=np.choose(path,[0,m,np.ceil(m*.25),np.ceil(m*.4),m+8,np.full(N,12)])
 output=np.choose(path,[0,14,0,14,4,21])
 extra=(cost>=7)*(z<.16)*25
 return path,cost,output,extra
path,base,out,bonus=world(1)
plain=world(0)[1]
actual=np.where(c==1,1,np.where(c==2,3+np.floor(5*p),5+np.floor(8*p)))
new=np.where(c==1,14,np.where(c==2,16,22))+np.round(noise()*(c-1)*4)
y=base-actual
value=y+new-out-bonus
T=slice(0,4608); K=slice(4608,9216); E=slice(9216,None)
# independent delayed and matched samples, one control per record per design
def controls(seed,shift):
 global u,v,w,z
 u,v,w,z=np.random.default_rng(seed).random((4,N))
 u=np.clip(u+shift,0,1)
 return world(1)[1]
matched=controls(602,.075)
delay=controls(603,0)
# No evaluation twin outcomes passed into forecasting
def forecast(hist,cal,observed,match,late):
 def fit(*features):
  X=np.column_stack([np.ones(N),*features])
  return X@np.linalg.lstsq(X[T],hist,rcond=None)[0]
 a=observed
 history=fit(m,c)
 F=fit(m,c,s,p,s*m,c*m,i)
 combined=.8*F+.1*match+.1*late-a
 rad=np.zeros(N)
 for j in (1,2,3):
  errors=abs(cal-combined[K])[c[K]==j]
  rad[c==j]=np.sort(errors)[int(np.ceil(.9*(len(errors)+1)))-1]
 retrospective=i+3+4*noise()-a
 arms=[0*a,m+5-a,retrospective,i-a,m-a,history-a,match-a,late-a,m-a,F-a,combined]
 B=[fit(),fit(i),fit(m),fit(col('allocated')),fit(i,s,i*s),fit(col('sunk'),m),m,match]
 return arms,B,rad
A,B,h=forecast(base[T],y[K],actual,matched,delay)
# Executable replay charges each planned step. Here every step has unit cost.
def replay(n):return sum(1 for _ in range(int(n)))
A[8]=np.array(list(map(replay,m)))-actual
lo=A[10]-h; hi=A[10]+h
def ledger(name,items):
 records=[]
 for arm,fields in enumerate(items):
  vectors={j:x[E].reshape(128,3,6,2) for j,x in fields.items()}
  for b,l,d in np.ndindex(128,3,2):
   records.append(dict(id=b,level=l+1,price=d,arm=arm,**{j:x[b,l,:,d].mean() for j,x in vectors.items()}))
 report(name,records,['level','price','arm'])
rate=1+5*k
fees=[0,.1,.25,.2,.45,.6,2,3,.1+.055*m,.9,1.5+2+3,0]
ledger('arms',[dict(mae=abs(x-y),bias=x-y,measurement=rate*fees[j],welfare=value-rate*fees[j]) for j,x in enumerate(A+[y])])
ledger('signals',[dict(mae=abs(x-base),bias=x-base) for x in B])
save('stages',[dict(stage=j,remaining=base[E][s[E]==j].mean(),avoided=y[E][s[E]==j].mean(),recording_delta=(base-plain)[E][s[E]==j].mean()) for j in range(6)])
save('twins',[dict(row=j,early=rows[j]['early'],revision=['reuse','redirect','new goal'][int(c[j])-1],actual=actual[j],output=new[j],delayed_path=path[j],remaining=base[j],baseline_output=out[j],incidental=bonus[j],no_record=plain[j],saved=y[j],net=value[j],low=lo[j],high=hi[j],reallocation=max(0,y[j])) for j in range(9216,N)])
pad=8
fake=.3*(np.maximum(m+pad-actual,0)-np.maximum(m-actual,0))
audit=(r.random(N)<.8)*(r.random(N)<.9)
cost=rate*(.8*.35+.65*audit)
ledger('checks',[dict(coverage=(lo<=y)&(y<=hi),ambiguous=(lo<=0)&(hi>=0),lost=bonus>0,
 inflation=fake-.5,audit_net=fake*audit-cost,after=fake*(1-audit)-.5-3*audit,
 reactive=base-plain)])
# pooled per-case funding, no transfer counted twice
for design,x,fee in [('combined',lo,6.5),('plan',A[4],.45)]:
 if design=='plan':
  x=x.copy()
  for j in (1,2,3):
   x[c==j]-=np.quantile((x-y)[K][c[K]==j],.91,method='higher')
 charge=.5*np.maximum(x,0)
 admin=rate*fee+.3
 ledger(design,[dict(royalty=.4*charge,recipient=value-charge,fund=.6*charge-admin,collective=value-admin,over=(charge>0)&(y<=0))])
