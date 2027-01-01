if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from itertools import product, combinations
from pathlib import Path
import hashlib, json, numpy as np
R=np.random.default_rng(413817)
proof=Path(__file__).resolve().parents[2]/'root_bott/native_exact_three_clock_algebraic_observable_rank_hierarchy.md';sha='70316034cd1bc9054a256cf810ff618f219265f960d358ec9256315aa3ca3ba6';assert hashlib.sha256(proof.read_bytes()).hexdigest()==sha
p=1000003

def rankmod(A):
    A=np.array(A,dtype=np.int64)%p;n,m=A.shape;r=0
    for j in range(m):
        c=next((k for k in range(r,n) if A[k,j]),None)
        if c is None:continue
        A[[r,c]]=A[[c,r]];A[r]=A[r]*pow(int(A[r,j]),-1,p)%p
        for k in range(r+1,n):
            if A[k,j]:A[k]=(A[k]-A[k,j]*A[r])%p
        r+=1
        if r==n:break
    return r

def grouped(B,m):
    n=len(B);rows={}
    for t in product(range(n),repeat=m):
        key=tuple(sorted(t));e=[(t[i],t[(i+1)%m]) for i in range(m)];row=rows.setdefault(key,np.zeros(n*n,dtype=np.int64))
        for j,(a,b) in enumerate(e):
            val=1
            for i,(u,v) in enumerate(e):
                if i!=j:val*=B[u,v]
            row[a*n+b]+=val
    return rows

def generic(n,symmetric=False):
    while True:
        B=R.integers(1,80,size=(n,n),dtype=np.int64)
        if symmetric:B=np.triu(B)+np.triu(B,1).T
        if rankmod(B)!=n:continue
        if symmetric or all(int(B[i,j]*B[j,k]*B[k,i]-B[i,k]*B[k,j]*B[j,i])%p for i,j,k in combinations(range(n),3)):return B
ranks=coeffs=nulls=adverse=0
for n in range(2,10):
    for it in range(10):
        B=generic(n)
        for m in (1,2,3):
            rr=grouped(B,m);A=np.array(list(rr.values()));expected={1:n,2:n*(n+1)//2,3:n*n-n+1}[m]
            assert rankmod(A)==expected;ranks+=1;coeffs+=len(rr)
            if m==1:
                for i,j in product(range(n),repeat=2):
                    if i!=j:assert np.all(A[:,i*n+j]==0);nulls+=1
            elif m==2:
                for i,j in combinations(range(n),2):
                    v=np.zeros((n,n),dtype=np.int64);v[i,j]=B[i,j];v[j,i]=-B[j,i]
                    assert np.all(A@v.ravel()==0);nulls+=1
            else:
                for r in range(1,n):
                    v=np.array([[(int(i==r)-int(j==r))*B[i,j] for j in range(n)] for i in range(n)])
                    assert np.all(A@v.ravel()==0);nulls+=1
                # Explicit independently computed coefficient rows at repetitions.
                for i,j in product(range(n),repeat=2):
                    if i==j:
                        v=np.zeros(n*n,dtype=np.int64);v[i*n+i]=3*B[i,i]**2;assert np.array_equal(rr[(i,i,i)],v)
                    else:
                        v=np.zeros(n*n,dtype=np.int64);v[i*n+i]=3*B[i,j]*B[j,i];v[i*n+j]=3*B[i,i]*B[j,i];v[j*n+i]=3*B[i,i]*B[i,j]
                        assert np.array_equal(rr[tuple(sorted((i,i,j)))],v)
    if n>=3:
        B=generic(n,True);A=np.array(list(grouped(B,3).values()));assert rankmod(A)==n*(n+1)//2 < n*n-n+1;adverse+=1
nonzero_frequency=0
for m in range(1,10001):
    assert ((180*m)%41!=0)==(m%41!=0)
    nonzero_frequency+=1
support_checks=0
for n in range(2,10):
    for mask in product((0,1,2),repeat=n):
        rows={i for i,t in enumerate(mask) if t==1};cols={i for i,t in enumerate(mask) if t==2}
        if not rows or not cols:continue
        supp={(i,j) for i in rows for j in cols};assert not (supp & {(j,i) for i,j in supp}) and supp
        support_checks+=1
out=dict(exact_rank_one_support_controls=support_checks,exact_nonzero_occupation_residue_cases=nonzero_frequency,proof_sha256=sha,exact_grouped_rank_controls=ranks,exact_grouped_occupation_rows=coeffs,exact_kernel_vector_controls=nulls,symmetric_orientation_adverse=adverse,scope='independent integer coefficient and rank mod prime lower bounds, exact rational nullspaces; actual Sidon and actual triangle proof external')
print(json.dumps(out,sort_keys=True));Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n')
