#!/usr/bin/env python3
import random, itertools, sys
n,k=int(sys.argv[1]),int(sys.argv[2]); seed=int(sys.argv[3]) if len(sys.argv)>3 else 1
rng=random.Random(seed)
edges=[(i,j) for i in range(n) for j in range(i+1,n)]
def books(E):
    adj=[set() for _ in range(n)]
    for i,j in E: adj[i].add(j); adj[j].add(i)
    return {(i,j):len(adj[i]&adj[j]) for i,j in E},adj
def score(E):
    b,_=books(E); bad=sum(1 for v in b.values() if v<1 or v>k)
    excess=sum(max(0,v-k)+ (1 if v<1 else 0) for v in b.values())
    return len(E)-8*bad-3*excess, bad
best=None
for restart in range(25):
    E=set(e for e in edges if rng.random()<0.55)
    cur,_=score(E); T=2.0
    for step in range(20000):
        e=rng.choice(edges); E2=set(E); E2.symmetric_difference_update({e})
        s,bad=score(E2)
        if s>=cur or rng.random()<2.71828**((s-cur)/max(T,1e-9)):
            E,cur=E2,s
            if bad==0 and (best is None or len(E)>len(best)): best=set(E); print('feasible',len(E),sorted(E),flush=True)
        T*=0.9995
    if best and len(best)>=45: break
print('BEST',len(best) if best else None,sorted(best) if best else None)
