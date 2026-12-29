from util import *
from decide import env
r=np.random.default_rng(611)
rows=[]
plans=iter(csv.DictReader(open('decisions.csv')))
for b,e in np.ndindex(128,10):
 event=r.random()<.35
 error=r.random()<.65
 caught=error and r.random()<.8
 loss=[0,20*event,8,12,7,14*error,-8,36*(r.random()<.45),0,0][e]
 shocks=r.normal(0,.32,10)
 for h,g in np.ndindex(2,3):
  x=next(plans); H=int(x['hours'])
  assert (int(x['id']),x['env'],int(x['control']),H)==(b,env[e],g,4+4*h)
  # stakeholder split of original delayed benefit
  share=[.5,.3,.85,.25,.6,.1,.9,.5,.5,.5][e]
  outcomes={}
  for a in range(-1,11):
   original=a==0
   detect=(e==5 and (error if original else caught if a==7 else False))
   retained=loss if original else (14*detect if e==5 else loss*[0,.25,.45,.65,.4,0,.25,0,0,0][e]) if a==7 else 0
   search=access=work=yield_now=yield_later=0
   who=0
   if a>0:
    search=[.15,.1,.35][g]
    access=.1 if a<=3 else .5
    work=H*.25 if a==7 else H-search-access
    productivity=max(0,float(x['o'+str(a)])+shocks[a-1])
    if a in (1,3,7):productivity={1:.85,3:.7,7:0}[a]
    gross=work*productivity
    later=[.45,0,.25,.6,.85,.75,0,.8,.8,.65][a-1]
    yield_now=gross*(1-later)
    yield_later=gross*later
    who=np.clip([1,.15,1,.7,.5,.5,.5,.25,.6,.5][a-1]+[-.12,.12,0][g],0,1)
   effort=work*(0 if a in (1,3) else .24)
   tool=0 if original else .6
   extra=yield_now+.9*yield_later
   person=who*extra-effort+.9*retained*share
   firm=20-tool+(1-who)*extra+.9*retained*(1-share)
   outcomes[a]=dict(required=20,process=10 if original else 10-H,tool=tool,search=search,access=access,activity=work,idle=0 if original else H-search-access-work,effort=effort,now=yield_now,later=yield_later,incidental=retained,detect=int(detect),person=person,firm=firm,W=person+firm)
  for a in range(-1,13):
   action=int(x['choice']) if a==11 else max(outcomes,key=lambda j:outcomes[j]['W']) if a==12 else a
   d=outcomes[action].copy()
   if a==11:
    d['firm']-=.2;d['W']-=.2
   A=outcomes[0];B=outcomes[-1]
   rows.append(dict(id=b,env=env[e],hours=H,control=g,arm=a,action=action,**d,elimination=B['W']-A['W'],reallocation=d['W']-B['W'],transformation=d['W']-A['W'],dp=d['person']-A['person'],df=d['firm']-A['firm']))
report('histories',rows,['env','hours','control','arm'])
