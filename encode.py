#!/usr/bin/env python3
"""Erdos80/600 frontier: n vertices, >=E edges, every edge in 1..k triangles.
Optional case D=d(0)=max degree, N(0)={1..D} (WLOG relabelling), degree
ordering inside neighbour / non-neighbour blocks. Per-vertex: ceil(d/2)<=T_v<=d
(link is path/cycle cover of N(v)) via sorting-network threshold comparison.
Writes DIMACS to stdout-file arg; prints var map json sidecar."""
import itertools, sys, json
class IDPool:
    def __init__(self): self.top=0; self.map={}
    def id(self,key=None):
        if key is not None and key in self.map: return self.map[key]
        self.top+=1
        if key is not None: self.map[key]=self.top
        return self.top

def sort_network(pool, clauses, lits):
    n=len(lits); N=1
    while N<n: N*=2
    falsev=pool.id(('false',len(clauses))); clauses.append([-falsev])
    a=list(lits)+[falsev]*(N-n)
    def compare(i,j):
        x,y=a[i],a[j]; hi=pool.id(); lo=pool.id()
        clauses.extend([[-hi,x,y],[-x,hi],[-y,hi]])
        clauses.extend([[-lo,x],[-lo,y],[lo,-x,-y]])
        a[i],a[j]=hi,lo
    def merge(lo_,n_,r):
        step=r*2
        if step<n_:
            merge(lo_,n_,step); merge(lo_+r,n_,step)
            for i in range(lo_+r,lo_+n_-r,step): compare(i,i+r)
        else: compare(lo_,lo_+r)
    def sort(lo_,n_):
        if n_>1:
            m=n_//2; sort(lo_,m); sort(lo_+m,m); merge(lo_,n_,1)
    sort(0,N)
    return a[:n]

def build(n,k,E,D=None):
    pool=IDPool(); clauses=[]
    edges=[(i,j) for i in range(n) for j in range(i+1,n)]
    x={e:pool.id(('x',)+e) for e in edges}
    def X(i,j): return x[(i,j) if i<j else (j,i)]
    tri={}
    for a,b,c in itertools.combinations(range(n),3):
        t=pool.id(('t',a,b,c)); tri[(a,b,c)]=t
        for e in [(a,b),(a,c),(b,c)]: clauses.append([-t,X(*e)])
        clauses.append([t,-X(a,b),-X(a,c),-X(b,c)])
    for (u,v) in edges:
        ts=[tri[tuple(sorted((u,v,w)))] for w in range(n) if w not in (u,v)]
        clauses.append([-x[(u,v)]]+ts)
        for S in itertools.combinations(ts,k+1):
            clauses.append([-x[(u,v)]]+[-t for t in S])
    if k+3<=n:
        for S in itertools.combinations(range(n),k+3):
            clauses.append([-X(i,j) for i,j in itertools.combinations(S,2)])
    m=len(edges)
    # sum x>=E <=> at most m-E negated edges: sorting network, forbid (m-E+1)-th output
    if m-E < m:
        out=sort_network(pool,clauses,[-x[e] for e in edges])
        if m-E < len(out): clauses.append([-out[m-E]])
    # per-vertex counting + degree thresholds
    deg_out=[]
    for v in range(n):
        dlits=[X(v,j) for j in range(n) if j!=v]
        dout=sort_network(pool,clauses,dlits); deg_out.append(dout)
        tlits=[tri[t] for t in tri if v in t]
        tout=sort_network(pool,clauses,tlits)
        # T_v <= k*d_v/2 : T>=s => d>=ceil(2s/k)
        import math
        for s in range(1,len(tout)+1):
            need=math.ceil(2*s/k)
            if need-1 < len(dout):
                clauses.append([-tout[s-1],dout[need-1]])
        # T_v >= ceil(d_v/2): d>=2s-1 => T>=s  (s>=1)
        for s in range(1,len(tout)+1):
            if 2*s-2 < len(dout):
                clauses.append([-dout[2*s-2],tout[s-1]])
    if D is not None:
        for j in range(1,n):
            clauses.append([X(0,j)] if j<=D else [-X(0,j)])
        for i in range(1,n):  # d_i <= D
            if D < n-1: clauses.append([-deg_out[i][D]])
        blocks=[list(range(1,D+1)),list(range(D+1,n))]
    else:
        blocks=[list(range(n))]
    for block in blocks:
        for a,b in zip(block,block[1:]):
            for t in range(n-1):
                clauses.append([-deg_out[b][t],deg_out[a][t]])
    return clauses,x,pool.top

if __name__=='__main__':
    n,k,E=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3])
    D=int(sys.argv[4]) if len(sys.argv)>4 and sys.argv[4]!='-' else None
    out=sys.argv[5]
    clauses,x,top=build(n,k,E,D)
    with open(out,'w') as f:
        f.write(f"p cnf {top} {len(clauses)}\n")
        for c in clauses: f.write(' '.join(map(str,c))+' 0\n')
    with open(out+'.vars.json','w') as f:
        json.dump({'n':n,'k':k,'E':E,'D':D,'x':{f"{i},{j}":v for (i,j),v in x.items()}},f)
    print(out,top,len(clauses))
