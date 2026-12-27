"""Independent exact finite-field audit: original ordered pairs, subgroup products,
Cayley counts, ratio collisions. No proof of external point-counting inputs."""
if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from collections import Counter
from math import gcd,isqrt
import json
def prime(n):
    return n>=2 and all(n%d for d in range(2,isqrt(n)+1))
def subgroup(p,k):
    H=[a for a in range(1,p) if pow(a,k,p)==1]
    assert len(H)==k
    return H
def inv(x,p):
    return pow(x%p,-1,p)
def icbrt(n):
    b=0
    while (b+1)**3<=n:b+=1
    return b

def check(p,k):
    H=subgroup(p,k); S=set(H)
    # Count original admissible pairs, not pair-key reconstruction.
    pairs=[(x*inv(y,p)%p,(x-1)*inv(y-1,p)%p,(x-y)%p)
           for x in range(2,p) for y in range(2,p)]
    C=Counter(d for u,v,d in pairs if u in S and v in S and d)
    assert sum(C.values())==(k-1)*(k-2)
    # Couple all ordered pairs using independently grouped multiplicative coset classes.
    coset={a: min(a*h%p for h in H) for a in range(1,p)}
    G=Counter((coset[u],coset[v]) for u,v,d in pairs)
    V=sum(n*G[coset[inv(a,p)],coset[inv(b,p)]] for (a,b),n in G.items())
    assert V==(k*k+1)*p*p-(6*k*k+3*k)*p+13*k*k-3*k
    A=[(h+1)*inv(h-1,p)%p for h in H if h!=1]
    D=Counter((a-b)%p for a in A for b in A if a!=b)
    assert C==Counter({2*inv(t,p)%p:n for t,n in D.items()})
    ec=sum(n*n for n in C.values())
    if k>=2:
        rows={r:Counter(((r*x-1)*(x-1)*inv((1-r)*x,p))%p for x in H) for r in H if r!=1}
        total=sum(sum(n*b.get(t,0) for t,n in a.items()) for a in rows.values() for b in rows.values())
        diag=sum(sum(n*n for n in a.values()) for a in rows.values())
        assert total-4*(k-1)**2==ec
        assert diag==2*k*(k-1)-k+gcd(2,k)
        B=min(2*k,max(4,icbrt(864*k*k),(48*k*k)//p))
        assert ec<=2*k*k-7*k+4+gcd(2,k)+(k-1)*(k-2)*(B-4)
    return p,k,ec,V

def main():
    rows=[check(p,k) for p in range(3,80,2) if prime(p) for k in range(1,p) if (p-1)%k==0]
    print(json.dumps({"scope":"finite exact replay, not external point-counting theorem","designs":len(rows),"max_prime":max(r[0] for r in rows),"max_K":max(r[1] for r in rows),"includes_K1_K2":True,"status":"PASS"}))
if __name__=="__main__": main()
