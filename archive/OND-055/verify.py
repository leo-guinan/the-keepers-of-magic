"""Independent finite-domain verifier for four-wire sorting networks."""
from itertools import product
def check(network):
    if not isinstance(network,list) or not all(isinstance(pair,list) and len(pair)==2 and all(type(x)==int for x in pair) and 0<=pair[0]<pair[1]<4 for pair in network):
        raise ValueError('expected ordered wire indices 0..3')
    for example in product(range(4),repeat=4):
        a=list(example)
        for i,j in network:
            if a[i]>a[j]:a[i],a[j]=a[j],a[i]
        if a!=sorted(example):return False,example
    return True,None
