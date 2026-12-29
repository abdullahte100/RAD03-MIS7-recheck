"""Independent stars-and-bars coverage check, comparison to archived identifiers, and witness audit."""
from itertools import combinations
from pathlib import Path
import json, math
P=Path(__file__).parent
K=set()
for bars in combinations(range(11),4):
    p=(-1,)+bars+(11,)
    k=tuple(p[i+1]-p[i]-1 for i in range(5))
    if k[-1]<=5:K.add(k)
A={tuple(map(int,line.split(","))) for line in (P/"evidence/audited-325.txt").read_text().splitlines()}
assert len(K)==math.comb(11,4)-5==325 and K==A
print("Degree distribution IDs: 325/325 exactly match archived coverage")
d=json.load(open("verification-results.json"))
assert {tuple(r["k"]) for r in d["mixed28"]}==K
print("Exact verifier's degree distributions: 325/325")
ways=[1]+[0]*6
for size in (1,2,3,3,4,4,5,6):
    for n in range(size,7):ways[n]+=ways[n-size]
c=json.loads((P/"evidence/census-summary.json").read_text())
assert ways[6]==len(c["survivors"])==17 and c["unlabeled_total"]==156
print("Six-vertex classification: 17 component multisets; archived 156 atlas entries")
g=json.loads((P/"evidence/witness37.json").read_text());N=[set() for _ in range(g["vertices"])]
for a,b in g["edges"]:
    assert a!=b and b not in N[a]
    N[a].add(b);N[b].add(a)
assert len(N)==37 and len(g["edges"])==129 and len(N[0])==6
assert all(len(N[i])==7 for i in N[0])
for v in sorted(N[0]):
    e=sum(b in N[a] for a,b in combinations(sorted(N[v]),2))
    outside=[N[a]-N[v]-{v} for a in N[v]]
    f=sum(map(len,outside))
    n2=len(set().union(*outside));c=f-n2
    assert e==10 and f==21 and c>1
    print(f"Witness v={v}: e={e}, f={f}, |N2|={n2}, c={c}")
