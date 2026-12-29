from util import *
data=np.genfromtxt('histories.csv',delimiter=',',names=True,dtype=None,encoding='utf8')
def get(k):return data[k].reshape(128,10,2,3,14)
v=get('transformation');d=get('detect')
assert np.allclose(v,get('elimination')+get('reallocation'))
assert np.allclose(v,get('dp')+get('df'))
assert np.allclose(sum(get(k) for k in ['process','search','access','activity','idle']),10)
assert (get('required')==20).all()
assert np.all(v[...,-1]>=v[...,:-1].max(-1)-1e-9)
t=np.genfromtxt('training.csv',delimiter=',',names=True)
assert (t['time']==60).all()
m=t['independent'].reshape(128,9)
tests=[]
def check(name,x):
 for i,z in enumerate(np.split(x.reshape(128,-1).mean(1),2)):
  low=z.mean()-2.7*z.std(ddof=1)/8
  tests.append(dict(test=name,half=i,mean=z.mean(),lower=low,passed=low>0))
check('H1',-v[:,3,...,0])
fixed=v[...,2:12]
dest=fixed.mean((1,2,3)).var(1); size=fixed.mean((1,3,4)).var(1)
print(dest.mean(),size.mean())
check('H2',dest-size)
check('H3',m[:,0]-m[:,1])
check('H4',d[:,5,...,8]-.7*d[:,5,...,1])
check('H5',fixed[:,8,...,1:]-fixed[:,9,...,1:])
opp=(get('dp')*get('df'))[...,3]<0
check('H6',opp*1.-.1)
check('H7',d[:,5,...,8]-d[:,5,...,0])
for j in range(12):check('H8vs'+str(j-1),v[...,12]-v[...,j])
save('tests',tests)
print(v.mean((0,1,2,3)).round(3),v.mean((0,2,3)).round(2))
print(d[:,5,...,8].mean()/d[:,5,...,1].mean(),opp.mean(),np.mean(v[...,13]==0))
print([(x['test'],x['half']) for x in tests if not x['passed']])
print(v[...,12].mean((0,1,2)),(get('elimination')[...,0]<0).mean(),((v[...,12]>0)&(get('elimination')[...,0]<0)).mean())
