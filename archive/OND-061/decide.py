from util import *
env='redundancy discovery learning maintenance relationships verification damage unknown abundant scarce'.split()
def decisions():
 r=np.random.default_rng(610)
 rows=[]
 for b,e in np.ndindex(128,10):
  demand=[1,1,1,1,1,1,1,1,1.6,.15][e]
  need=[0,4,7,11,6,8,-6,0,0,0][e]
  signal=need+r.normal(0,2)
  offers=np.maximum(0,demand*r.uniform(.3,1.7,10)+r.normal(0,.2,10))
  for h,g in np.ndindex(2,3):
   hours=4+4*h
   score=offers.copy()
   score[0]=.55
   score[6]=.15+max(0,signal)*.6/hours
   score*=np.array([[.2,1.5,.1,1,.6,1,1,1.3,.6,1],[1.7,.4,1.7,1,.9,1,1,.6,1,1],[1]*10])[g]
   best=int(score.argmax()+1)
   choice=0 if signal>score.max()*hours-1 else (-1 if score.max()*hours<2 else best)
   rows.append(dict(id=b,env=env[e],hours=hours,control=g,signal=signal,choice=choice,**{f'o{i+1}':a for i,a in enumerate(offers)}))
 save('decisions',rows)
if __name__=='__main__':decisions()
