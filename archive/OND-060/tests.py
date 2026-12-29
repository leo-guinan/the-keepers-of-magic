from util import *
tests=[]
def read(file,key='mae'):
 return np.array([float(x[key]) for x in csv.DictReader(open(file+'.csv'))])
def test(name,x):
 for j,d in enumerate(np.split(x.reshape(128,-1).mean(1),2)):
  bound=d.mean()-2.7*d.std(ddof=1)/8
  tests.append(dict(test=name,half=j,mean=d.mean(),lower=bound,passed=bound>0))
a=read('arms').reshape(12,128,3,2)
b=read('signals').reshape(8,128,3,2)
print(a.mean((1,3)).round(2),b.mean((1,2,3)).round(2))
test('H1',a[2]-a[4])
test('H2',b[1]-b[4])
test('H3',a[2,:,0]-a[8,:,0])
test('H4',a[10,:,2]-a[10,:,0])
test('H5',read('checks','inflation'))
for k in range(2):
 test('H6'+str(k),read('checks','audit_net').reshape(128,3,2)[:,:,k])
l=read('lost','net').reshape(128,4,6)
print(l.mean(0).round(2))
test('H7',l[:,1,1]-l[:,1,0])
for f in ['combined','plan']:
 for c,k in np.ndindex(3,2):
  for m in ['fund','collective','recipient','royalty']:
   test('H8'+f+str(c+1)+str(k)+m,read(f,m).reshape(128,3,2)[:,c,k])
save('tests',tests)
assert np.allclose(a[4],a[8]) and not a[11].any()
assert np.allclose(read('twins','remaining')-read('twins','actual'),read('twins','saved'))
for f in ['plan','combined']:
 assert np.allclose(read(f,'collective'),sum(read(f,j) for j in ['royalty','recipient','fund']))
