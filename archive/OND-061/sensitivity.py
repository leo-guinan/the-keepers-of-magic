# Descriptive extra run after primary outcomes. Vary visibility of automated cases.
from util import *
r=np.random.default_rng(613)
rows=[]
for b in range(128):
 w=r.normal(size=4)
 X=r.normal(size=(60,4))*[1,1,.12,.12]
 y=X@w+r.normal(0,.18,60)
 easy=r.normal(size=(100,4))*[1,1,.12,.12]
 hard=r.normal(size=(100,4))*[.25,.25,1,1]
 for count in [0,6,15,30,60]:
  Z=X[:count]
  m=np.linalg.solve(Z.T@Z+.08*np.eye(4),Z.T@y[:count])
  rows.append(dict(id=b,seen=count,familiar=np.mean(abs(easy@(m-w))<.35),transfer=np.mean(abs(hard@(m-w))<.35),extra_review=count*.2))
print(report('visibility',rows,['seen']))
