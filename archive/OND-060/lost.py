from util import *
r=np.random.default_rng(604)
rows=[]
for b in range(128):
 for env in ['sterile','seventh','sparse','changing']:
  shape=(128,17)
  changed=r.random(shape)<(.2 if env=='changing' else .04)
  gaps=r.random(shape)<.15
  error=changed&(r.random(shape)<.6)&(env=='changing')
  find=r.random(shape)<(.004+.09*gaps)
  if env in ['sterile','seventh']:
   find[:]=False
   find[:,6]=env=='seventh'
  invent=find&(r.random(shape)<(.65 if env!='seventh' else 1))
  score=r.random(shape)+.65*gaps+.35*changed
  masks=[np.zeros(shape,bool),np.ones(shape,bool),r.random(shape)<2/17,changed,gaps,score>=np.sort(score)[:,[-2]]]
  for a,M in enumerate(masks):
   count=lambda x:(M&x).sum()/128
   time=M.sum()/128
   verification=count(error)*10
   discovery=count(find)*2+count(invent)*30
   rows.append(dict(id=b,env=env,arm=a,time=time,verification=verification,detected=count(error),missed=error.sum()/128-count(error),discovery=discovery,inventions=count(invent),net=verification+discovery-time))
report('lost',rows,['env','arm'])
