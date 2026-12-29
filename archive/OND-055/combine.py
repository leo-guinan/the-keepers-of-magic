"""Offline event scorer. Referee supplies a private, precommitted continuation for regret."""
from verify import check
def score(first,forecast,budget,trials,continuation,transfer):
    assert 0<=budget<=12 and len(trials)<=budget and len(trials)+len(continuation)==12
    assert all(not check(x)[0] for x in first[:-1]) and check(first[-1])[0]
    original=len(first[-1])
    assert 0<=forecast<=original
    best=original
    path=[0.]
    structures={tuple(map(tuple,first[-1]))}
    for i,x in enumerate(trials+continuation,1):
        if check(x)[0]:
            best=min(best,len(x))
            if i<=len(trials):structures.add(tuple(map(tuple,x)))
        path.append(original-best-i*.12)
    # commuting disjoint adjacent comparisons are equivalent
    def canonical(x):
        levels=[0]*4
        out=[]
        for a,b in x:
            level=max(levels[a],levels[b])+1
            levels[a]=levels[b]=level
            out.append((level,a,b))
        return tuple(sorted(out))
    return dict(attemptsToCorrect=len(first),originalCost=original,finalCost=min(map(len,structures)),
        budget=budget,spent=.12*len(trials),forecastError=abs(forecast-(original-best)),
        structures=len({canonical(x) for x in structures}),transferReceipt=transfer,
        net=path[len(trials)],stoppingRegret=max(path)-path[len(trials)])
if __name__=='__main__':
    six=[[0,1],[1,2],[2,3],[0,1],[1,2],[0,1]]
    five=[[0,1],[2,3],[0,2],[1,3],[1,2]]
    assert not check(five[:-1])[0]
    for first,forecast,budget,n in [(six,1,1,1),(five,0,0,0),(five,0,12,12)]:
        print(score([first],forecast,budget,[five]*n,[five]*(12-n),None))
