from util import *
r=np.random.default_rng(612)
rows=[]; repairs=[]
for b in range(128):
 # Learn an instrument with four unknown gains. Same observations by index.
 truth=r.normal(size=4)
 def inputs(n,scale):
  return r.normal(size=(n,4))*scale
 easy=[1,1,.12,.12]
 normal=inputs(60,easy)
 hard=inputs(60,[.3,.3,1,1])
 noise=r.normal(0,.18,60)
 familiar=inputs(100,easy); changed=inputs(100,[.25,.25,1,1])
 fault=truth.copy();fault[b%4]+=1.5
 for a in range(9):
  manual,auto,study=[(15,0,0),(0,60,0),(8,28,0),(0,30,30),(6,36,0),(0,24,36),(0,12,48),(6,24,12),(0,20,40)][a]
  X=normal[:manual]
  if a==3:X=normal[:15]
  if a==5:X=np.eye(4).repeat(3,axis=0)
  if a==6:X=np.vstack([np.eye(4)*2,hard[:8]])
  if a==7:X=np.vstack([X,np.eye(4)])
  if a==8:X=np.vstack([normal[:5],hard[:15]])
  y=X@truth+noise[:len(X)]
  def fit(x,y):
   return np.linalg.solve(x.T@x+.08*np.eye(4),x.T@y)
  model=fit(X,y)
  def accuracy(t,m):return np.mean(abs(t@(m-truth))<.35)
  def alarm(m):return np.mean(abs(changed@(model-m))>.45)
  fixed=fault.copy(); j=np.argmax(abs(model-fault));fixed[j]=model[j]
  # design an input from a novel menu and teach a second learner
  menu=changed[:12]
  example=np.eye(4)
  student=fit(example,example@model+noise[-4:])
  rows.append(dict(id=b,arm=a,production=manual+auto,independent=accuracy(familiar,model),transfer=accuracy(changed,model),detect=alarm(fault),false_alarm=alarm(truth),repair=accuracy(changed,fixed),invention=int(np.argmax(menu@model)==np.argmax(menu@truth)),teach=accuracy(changed,student),time=manual*4+auto+study,machine=auto,expense=60+.2*auto))
 interest=r.random();quality=r.uniform(.6,1.4)
 for a,t in enumerate([20,0,1/3,6,9,8*interest,12*(interest>.5)]):
  labor=20 if a==0 else 1/3
  joint=t if a in (0,1,2) else t+labor
  spare=20-max(joint,labor)
  skill=quality*(1-np.exp(-t/5))*[1,0,.4,1.5,1,1.35,1][a]
  bond=np.sqrt(joint)*(.4+interest)-.12*joint*(1-interest)
  repairs.append(dict(id=b,arm=a,repair=labor,joint=joint,unused=spare,economic=20+spare*.5-(a!=0)*.4-.15*t,development=skill,relationship=bond))
report('training',rows,['arm']);report('repair',repairs,['arm'])
