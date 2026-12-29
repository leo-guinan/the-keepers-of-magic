"""Independent extensional checks against finite hand-transcribed events."""
import itertools,csv
from collections import Counter
faces=range(1,7)
coins=list(itertools.product('HT',repeat=4))
def solve(domain,evalPair):
    count=0
    for x in domain:
        count+=1
        a,b=evalPair(x)
        if a and b:return False,count
    return True,count
examples=[
    ('die parity',list(faces),lambda x:(x%2==0,x%2!=0),lambda x:(x in {2,4,6},x in {1,3,5}),True),
    ('die threshold',list(faces),lambda x:(x%2==0,x<4),lambda x:(x in {2,4,6},x in {1,2,3}),False),
    ('four tosses',coins,lambda x:(x.count('H')>=2,x.count('T')<3),lambda x:(Counter(x)['H'] in {2,3,4},Counter(x)['T'] in {0,1,2}),False)]
rows=[]
for name,domain,source,check,expected in examples:
    assert all(source(x)==check(x) for x in domain)
    for order in itertools.permutations(domain) if len(domain)==6 else [coins[j:]+coins[:j] for j in range(16)]:
        result,work=solve(order,source)
        assert result==expected
        # Accept a checked finite universal result, or recheck a supplied overlap witness.
        if expected:
            assert all(not all(check(x)) for x in domain)
            inherited=0
        else:
            witness=2 if len(domain)==6 else tuple('HHTT')
            assert all(check(witness))
            inherited=1
        rows.append([name,work,inherited,work-inherited])
with open('proof/replay.csv','w') as f:
    w=csv.writer(f);w.writerow(['case','fresh','inherited','saved']);w.writerows(rows)
for name,*_ in examples:
    sub=[x for x in rows if x[0]==name]
    print(name,len(sub),*[sum(x[j] for x in sub)/len(sub) for j in [1,2,3]])
assert solve([x for x in faces if x!=2],examples[1][2])[0] and not solve(faces,examples[1][2])[0]
