"""Selector ablation, NOT the full Xiao-Nagamochi algorithm."""
import random, json, time, resource, functools, itertools
def solve(adj, improved):
    nodes=hits=changes=0
    @functools.lru_cache(None)
    def rec(S):
        nonlocal nodes,hits,changes
        nodes+=1
        if not S:return 0
        N={v:adj[v]&S for v in S}
        d={v:len(N[v]) for v in S}
        v=min(S,key=lambda x:(d[x],x))
        if d[v]<=1:return 1+rec(S-{v}-N[v])
        v=min(S,key=lambda x:(-d[x],x))
        # Necessary local conditions only; no claim of complete reduction.
        if max(d.values())==7 and min(d.values())>=3 and all(len(N[x]&N[y])<=3 for x in S for y in N[x] if d[x]==d[y]==7):
            old=[]; new=[]
            for x in sorted(S):
                if d[x]!=7:continue
                k=[sum(d[y]==i for y in N[x]) for i in range(8)]
                out=[N[y]-N[x]-{x} for y in N[x]]
                star=any(len(a)==1 for a in out)
                f=sum(map(len,out)); c=f-len(set().union(*out))
                ok=star or k[7]<=5 or (k[7]==6 and f+c>=22-2*k[3]-2*k[4]) or (k[7]==7 and f+c>=26)
                if ok:
                    old.append(x)
                    if star or not(k[7]==6 and k[6]==1 and f+c<23):new.append(x)
            if old:
                hits+=1
                if new and old[0]!=new[0]:changes+=1
                v=(new if improved and new else old)[0]
        return max(rec(S-{v}),1+rec(S-{v}-N[v]))
    t=time.perf_counter()
    a=rec(frozenset(adj))
    return dict(alpha=a,nodes=nodes,eligible_local=hits,selector_changes=changes,seconds=time.perf_counter()-t,rss_kib=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
def graph(n,seed):
    r=random.Random(seed); a={i:set() for i in range(n)}
    edges=list(itertools.combinations(a,2));r.shuffle(edges)
    for x,y in edges:
        if len(a[x])<7 and len(a[y])<7:a[x].add(y);a[y].add(x)
    return a
if __name__=='__main__':
    for n in (12,20,28,36):
        for seed in range(5):
            a=graph(n,seed)
            x=solve(a,False);y=solve(a,True)
            assert x['alpha']==y['alpha']
            if n==12:
                assert x['alpha']==max(len(s) for k in range(n+1) for s in itertools.combinations(a,k) if all(v not in a[u] for u,v in itertools.combinations(s,2)))
            print(json.dumps(dict(n=n,seed=seed,edges=[(u,v) for u in a for v in sorted(a[u]) if u<v],original=x,amended=y)),flush=True)
