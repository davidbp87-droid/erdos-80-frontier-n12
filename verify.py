#!/usr/bin/env python3
"""Independent witness check (stdlib only): edge counts and book sizes."""
import json, sys
W=json.load(open('witnesses.json')); n=W['n']
expect={'k2_M36':(36,2),'k3_M40':(40,3),'k4_M48_K444':(48,4),
        'k8_M60_K12_minus_matching':(60,8),'k9_M60_K12_minus_matching':(60,9)}
ok=True
for name,E in W['witnesses'].items():
    adj=[set() for _ in range(n)]
    for i,j in E:
        assert 0<=i<j<n and j not in adj[i]
        adj[i].add(j); adj[j].add(i)
    books=[len(adj[i]&adj[j]) for i,j in E]
    m,k=expect[name]
    good = len(E)==m and all(1<=b<=k for b in books)
    ok &= good
    print(name,'edges',len(E),'degrees',sorted(len(a) for a in adj),
          'book min/max',min(books),max(books),'OK' if good else 'FAIL')
print('ALL WITNESSES OK' if ok else 'FAILURE'); sys.exit(0 if ok else 1)
