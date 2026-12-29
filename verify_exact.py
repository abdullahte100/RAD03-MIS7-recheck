#!/usr/bin/env python3
"""Independent numerical verifier of the fixed rational witness.
No optimizer, workspace imports, generated coefficient tables or floating-point acceptance.
All recurrences are transcribed as formulas from arXiv:1312.6260v1.
"""
from fractions import Fraction as Q
from itertools import combinations_with_replacement, product
from collections import Counter
import json
from pathlib import Path

def exp_bounds(t, n=42):
    assert 0 <= t < n+2
    s = a = Q(1)
    for j in range(1,n+1):
        a *= t/j
        s += a
    return s, s + a*t/(n+1)/(1-t/(n+2))

def log_bounds(t, n=32):
    assert t >= 1
    z = (t-1)/(t+1)
    lo = 2*sum(z**(2*j+1)/Q(2*j+1) for j in range(n+1))
    hi = lo+2*z**(2*n+3)/((2*n+3)*(1-z*z))
    # Round outward to a rational grid to keep subsequent powers small.
    p = 10**30
    return Q((lo*p).__floor__(),p), Q((hi*p).__ceil__(),p)

def branch(a,b):
    assert a>0 and b>0
    l1,u1 = exp_bounds(a)
    l2,u2 = exp_bounds(b)
    return 1/u1+1/u2, 1/l1+1/l2

def outward(v,n=18,upper=True):
    p=10**n
    k=(v*p).__ceil__() if upper else (v*p).__floor__()
    return f"{k//p}.{k%p:0{n}d}"

def weights(vals,k):
    w={i:Q(0) for i in range(3)}
    w.update({i:Q(v) for i,v in enumerate(vals,3)})
    assert len(vals)==k-2
    for i in range(k+1,2*k+1):
        w[i]=w[k]+(i-k)*(w[k]-w[k-1])
    return w

def compositions(total, degrees):
    for ns in combinations_with_replacement(degrees,total):
        c=Counter(ns)
        yield tuple(c[d] for d in degrees)

def recurrence7(w):
    d=lambda i:w[i]-w[i-1]
    z=d(7)
    R={}
    for i in range(3,9):
        R[f"21-{i}"]=(w[8]+8*d(i),w[8]+8*w[i]+14*z)
    for i in range(4,8):
        R[f"22-{i}"]=(2*w[7]+5*(w[i]-w[i-2])+2*z,2*w[7]+5*w[i]+4*z)
    R["23"]=(2*w[7]+10*w[3]+2*z,2*w[7]+5*w[3]+4*z)
    for i,j in product(range(4,8),range(3,8)):
        p=4 if i==7 else 0
        R[f"24-{i}-{j}"]=(2*w[7]+4*(w[i]-w[i-2])+4*d(j),2*w[7]+4*w[i]+(4+p)*z-4*d(j+1))
    for j in range(3,8):
        R[f"25-{j}"]=(2*w[7]+8*w[3]+4*d(j),2*w[7]+4*w[3]+4*z-4*d(j+1))
    for i in range(3,7):
        R[f"28-{i}"]=(w[7]+7*d(i),w[7]+7*w[i]+14*z)
    for i,label,c in [(3,"29-3",20),(4,"30-4",21),(5,"31-5",22),(6,"31-6",23)]:
        R[label]=(w[7]+6*z+d(i),7*w[7]+w[i]+c*z)
    R["32"]=(w[7]+7*z,8*w[7]+26*z)
    return R

def linear7(w):
    d=lambda i:w[i]-w[i-1]
    return ([d(i)-d(i+1) for i in range(3,8)]+[d(6)-2*d(7),d(7),w[3]-18*d(7)]
        +[w[i]+w[j]-w[i+j-2] for i,j in combinations_with_replacement(range(3,8),2)])

def mix28(w):
    d=lambda i:w[i]-w[i-1]
    rows=[]
    for k in compositions(7, tuple(range(3,8))):
        if k[-1]>5:continue
        a=w[7]+sum(n*d(i) for i,n in enumerate(k,3))
        b=w[7]+sum(n*w[i] for i,n in enumerate(k,3))
        lower=14+k[-1]
        # f = sum neighbor degrees - 7 - 2e, so f has known parity.
        parity=(sum(i*n for i,n in enumerate(k,3))-7)%2
        f=lower+((parity-lower)%2)
        loose=branch(a,b+lower*d(7))
        fixed=branch(a,b+f*d(7))
        if k==(0,0,0,2,5):
            assert loose[0]>1 and fixed[1]<1 and f==20
            print("Eq28 exceptional loose lower:",outward(loose[0],upper=False))
            print("Eq28 exceptional corrected upper:",outward(fixed[1]))
        else:
            assert loose[1]<1
        assert fixed[1]<1
        rows.append({"k":list(k),"f_lower":f,"loose_upper":outward(loose[1]),"corrected_upper":outward(fixed[1])})
    assert len(rows)==325 and len({tuple(a["k"]) for a in rows})==325
    assert len([a for a in rows if Q(a["loose_upper"])>=1])==1
    return rows

def recurrence6(w):
    d=lambda i:w[i]-w[i-1]
    z=d(6);sigma=Q("0.10647")
    R={}
    for i in range(3,8):R[f"7-{i}"]=(w[7]+7*d(i)-sigma,w[7]+7*w[i]+12*z-sigma)
    for i in range(4,7):R[f"8-{i}"]=(2+4*(w[i]-w[i-2])+2*z,2+4*w[i]+4*z)
    R["9"]=(2+8*w[3]+2*z,2+4*w[3]+4*z)
    for i,j in product(range(4,7),range(3,7)):
        # Eq10: three common vertices, not four. Use conservative p=3.
        if (i,j)==(6,6):
            R[f"10-{i}-{j}"]=(1+w[5]+3*(1-w[4])+3*z,4+w[5]+5*z+sigma)
        else:
            R[f"10-{i}-{j}"]=(1+w[5]+3*(w[i]-w[i-2])+2*z+d(j),1+w[5]+3*w[i]+(3+(3 if i==6 else 0))*z-d(j+1))
        if (i,j)==(6,6):
            R[f"12-{i}-{j}"]=(2+3*(1-w[4])+4*z,5+2*z+sigma)
        else:
            R[f"12-{i}-{j}"]=(2+3*(w[i]-w[i-2])+4*d(j),2+3*w[i]+(3+(3 if i>=5 else 0))*z-4*d(j+1))
    for j in range(3,7):
        R[f"11-{j}"]=(1+w[5]+6*w[3]+2*z+d(j),1+w[5]+3*w[3]+3*z-d(j+1))
        R[f"13-{j}"]=(2+6*w[3]+4*d(j),2+3*w[3]+3*z-4*d(j+1))
    for k in compositions(6,tuple(range(3,7))):
        a,b,c,e=k
        if e<=3 and a+b>=2: L=min((12+e)*z,w[3]+6*z)
        elif e<=3 or (e==4 and a+b>=1): L=(6+c+2*e)*z
        elif e==4: assert c==2; L=17*z
        elif e==5: L=(16+2*b+3*c)*z
        else: assert e==6; L=22*z
        R["16-"+",".join(map(str,k))]=(1+sum(n*d(i) for i,n in enumerate(k,3)),1+sum(n*w[i] for i,n in enumerate(k,3))+L)
    assert len(R)==125
    assert all(d(i)>=d(i+1)>=0 for i in range(3,7))
    assert d(5)>=2*z and w[3]>=6*z and 0<=sigma<=2*z
    assert all(w[i]+w[j]>=w[i+j-2] for i,j in combinations_with_replacement(range(3,7),2))
    return R

def verify():
    # Fixed rational feasibility witness from audit, not rounded normalized weights.
    x=weights(["0.1164532909577558","0.1413659759671772","0.1601314116507670","0.1732976317622870","0.1796985259403913"],7)
    w6=weights([".49969",".76163",".92401","1"],6)
    q=Q("1.18922")
    lo6,hi6=log_bounds(q)
    R=recurrence7(x); L=linear7(x)
    assert len(R)==45 and len(L)==23 and min(L)>=0
    sums={k:branch(a,b)[1] for k,(a,b) in R.items()}
    assert max(sums.values())<1
    assert all(x[i]>w6[i]*hi6 for i in range(3,7))
    cap=exp_bounds(x[7])[1]
    assert cap<Q("1.19685649")
    print("MIS7: 45 branching + 23 homogeneous linear + 4 transfers = 72 PASS")
    print("MIS7 max sum upper:",outward(max(sums.values()),15),"case",max(sums,key=sums.get))
    print("MIS7 base upper:",outward(cap,15))
    rows=mix28(x)
    print("Mixed degree distributions: 325 PASS (324 uncorrected + 1 parity correction)")
    R6=recurrence6(w6)
    sums6={k:branch(a*lo6,b*lo6)[1] for k,(a,b) in R6.items()}
    assert max(sums6.values())<1
    _,hi5=log_bounds(Q("1.17366"))
    assert all(w6[i]*lo6>v*hi5 for i,v in enumerate(map(Q,[".50907",".82427","1"]),3))
    print("MIS6: 125 branching PASS; upper",outward(max(sums6.values())), "case",max(sums6,key=sums6.get))
    # Fallback using Lemma 9 of Kyoto TR 2013-003, not reoptimization.
    lo6b,hi6b=log_bounds(Q("1.18928"))
    _,hi5b=log_bounds(Q("1.1737"))
    assert all(w6[i]*lo6b>v*hi5b for i,v in enumerate(map(Q,[".5091",".8243","1"]),3))
    r=Q("1.00030")
    assert r>1 and lo6b>hi6
    assert all(r*x[i]>w6[i]*hi6b for i in range(3,7))
    cb=exp_bounds(r*x[7])[1]
    assert cb<Q("1.196922")<Q("1.19698")
    print("Conservative MIS5 transfer: 3+4 PASS")
    print("Conservative MIS7 base upper:",outward(cb))
    out={"mis7_sums_upper":{k:outward(v) for k,v in sums.items()},
         "mis6_sums_upper":{k:outward(v) for k,v in sums6.items()},
         "mixed28":rows,"base_upper":outward(cap,15),"conservative_upper":outward(cb)}
    Path("verification-results.json").write_text(json.dumps(out,indent=2)+"\n")
if __name__=="__main__": verify()
