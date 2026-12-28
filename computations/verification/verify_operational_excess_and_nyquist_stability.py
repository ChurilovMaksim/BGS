#!/usr/bin/env python3
"""Finite critical frames and high-precision true square clocks; no Paley–Wiener limit or native law is inferred."""
from itertools import combinations
from math import factorial
import json
import numpy as np
import mpmath as mp
if not __debug__: raise RuntimeError("fail closed: run without -O/-OO")
c={}
def ck(b,k):
    if not b: raise ValueError(k)
    c[k]=c.get(k,0)+1
for n in range(5,11):
    for k in range(min(n-2,3)+1):
        m=n-k
        # Actual normalized critical sampled exponential columns, including a nonuniform arrangement.
        x=np.arange(n)+0.085*np.sin(1.7*np.arange(n)+.2)
        U=np.exp(2j*np.pi*np.arange(m)[:,None]*x[None,:]/n)/np.sqrt(m)
        for q in range(1,min(5,n)+1):
            for target in combinations(range(n),q):
                rem=[i for i in range(n) if i not in target]
                V=U[:,rem]; W=U[:,target]
                S=np.linalg.qr(V,mode='reduced')[0]; res=W-S@(S.conj().T@W)
                C=W.conj().T@res; ch=np.linalg.eigvalsh((C+C.conj().T)/2)
                ck(ch[0]>-1e-10 and np.max(np.abs(C-res.conj().T@res))<5e-13,"actual_critical_schur_positive")
                ck(np.sum(ch>1e-8)==max(q-k,0),"all_fixed_subsets_full_spark_excess_rank")
                if q==k+1:
                    for idx in range(q):
                        dual=res[:,idx]/C[idx,idx].real
                        response=dual.conj()@U
                        ck(abs(response[target[idx]]-1)<1e-10 and max([abs(response[i]) for i in rem]+[0])<1e-10,"exact_local_zero_filter")
                        ck(np.min(np.abs(response[list(target)]))>1e-6,"all_k_exempt_labels_mandatory_full_spark")
                        ck(abs(np.linalg.norm(dual)**2*C[idx,idx].real-1)<1e-9,"least_energy_of_residual_filter")
            if q>k:
                # A non-asymptotic negative control: a smaller observation window can leave strictly more rank.
                other=U[:,[q]] if q<n else U[:,:0]
                out=U[:,:q]-other@(other.conj().T@U[:,:q])
                if q-k<min(q,m-(1 if q<n else 0)):
                    ck(np.linalg.matrix_rank(out,1e-8)>q-k,"small_window_not_global_rank_negative_control")
mp.mp.dps=90
pi=mp.pi; tol=mp.mpf('1e-71'); alpha=mp.sqrt(3)/pi-mp.mpf(1)/4
def inspect(X,tag):
    X=sorted(map(mp.mpf,X)); n=len(X)
    z=[mp.expj(2*pi*x/n) for x in X]
    d=[]
    for j in range(n):
        co=[mp.mpc(1)]; deriv=mp.mpc(1)
        for i in range(n):
            if i==j: continue
            co=[(co[a-1] if a else 0)-(co[a]*z[i] if a<len(co) else 0) for a in range(len(co)+1)]
            deriv*=z[j]-z[i]
        val=abs(deriv)/mp.sqrt(n*sum(abs(a)**2 for a in co)); d.append(val)
        ck(0<val<1+tol,"true_cardinal_distance")
    E=sum(1/a for a in d)/n-1
    gaps=[X[j+1]-X[j] if j+1<n else X[0]+n-X[j] for j in range(n)]
    ck(sum(max(0,1-s)**2 for s in gaps)/n<=pi**2*E/2+tol,"gap_deficit_quadratic_budget")
    ck(sum(abs(1-s) for s in gaps)/n <= mp.sqrt(2)*pi*mp.sqrt(max(0,E))+mp.sqrt(tol),"gap_deficit_absolute_budget")
    for j,s in enumerate(gaps):
        if s<=mp.mpf(1)/4:
            ck(1/d[j]-1+tol>=alpha/s,"small_gap_reciprocal_charge")
    for t in (mp.mpf(0),mp.mpf('0.231'),mp.mpf('0.77')):
        a=[[] for _ in X]
        for j,x in enumerate(X):a[int(mp.floor(x-t))%n].append(j)
        budget=mp.mpf(0); high=0; m2=0
        for L in a:
            v=len(L)
            if not v: continue
            bound=max(1,factorial(v-1)/pi**(v-1))
            for j in L: ck(1/d[j]+tol>=bound,"individual_factorial_bin_budget")
            budget+=v*bound; m2+=v*v; high+=v*v if v>=10 else 0
        ck(budget/n<=E+1+tol,"aggregated_factorial_bin_cost")
        ck(mp.mpf(high)/n<=4*E/alpha+tol and mp.mpf(m2)/n<=9+4*E/alpha+tol,"squared_high_bin_ui_budget")
    V=mp.mpf(0)
    for h in range(n,2*n+1):
        a=max(0,1-4*abs(mp.mpf(h)/n-mp.mpf(3)/2))
        V+=16*a*a*abs(sum(zj**h for zj in z))**2/n**2
    if tag=='clock': ck(abs(E)<tol and V<tol,"regular_clock_zero_native_tent")
    return E,V
for n in (5,8,12,17):
    inspect(range(n),'clock')
    suite=[]
    for eps in ('0.05','0.005','0.0005'):
        a=mp.mpf(eps)
        X=[j+a*mp.sin(0.7+j*1.3) for j in range(n)]
        suite.append(inspect(X,'jitter'))
    ck(all(suite[i][0]>suite[i+1][0]>0 and suite[i][1]>suite[i+1][1]>0 for i in range(2)),"shrinking_true_clock_perturbations")
for n in (12,15,19):
    X=[mp.mpf(i)/60 for i in range(11)] + [mp.mpf(j)+mp.mpf('0.3') for j in range(11,n)]
    E,V=inspect(X,'crowded')
    ck(E>50 and mp.isfinite(V),"true_high_occupancy_activated")
for n in (7,13):
    X=[0,mp.mpf('0.000001')]+list(range(2,n))
    E,V=inspect(X,'rare_collision')
    ck(E>1000 and V<4,"rare_collision_large_cost_not_an_energy_lower_bound")
print(json.dumps({"pass":True,"checks":c,"scope":"finite kernels and true-frequency diagnostics only; no native or Paley-Wiener asymptotic proof"},sort_keys=True))
