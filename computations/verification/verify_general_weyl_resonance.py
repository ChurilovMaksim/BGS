#!/usr/bin/env python3
if not __debug__:
    raise RuntimeError('Run without -O/-OO/PYTHONOPTIMIZE.')
import math,json,numpy as np

def need(ok, tag):
    if not ok: raise RuntimeError(tag)

def cycles(N):
    l,u=np.indices((N,N));target=(((4*u+3*l)%N)*N+(3*u+2*l)%N).ravel()
    seen=np.zeros(N*N,dtype=np.bool_); groups=[]
    for i in range(N*N):
        if seen[i]:continue
        t=i;g=[]
        while not seen[t]:
            seen[t]=True;g.append(t);t=int(target[t])
        need(t==i,'cycle')
        groups.append(np.array(g,dtype=np.int64))
    return target,groups

rows=[]; checks=0
for N in (41,81,123,1681):
    target,groups=cycles(N); l,u=np.indices((N,N));u=(u+N//2)%N-N//2;l=(l+N//2)%N-N//2
    for power in (.33,.5,.61):
        R=N**power
        for peak,A,B,C,z0,z1 in ((.3,1.,.2,2.,.4,-.7),(.7,1.3,-.25,.8,-.4,.8)):
            x=u/R-z0;y=l/R-z1; quad=A*x*x+2*B*x*y+C*y*y
            b=peak*np.exp(-np.pi*quad); b=b.ravel();alpha=b.sum()/N**2
            ell=-np.log1p(-b);ellc=-np.log(1-b+alpha)
            eig_sq=0.;eig_sqc=0.; surv=0.;survc=0.;m=int(N*N/R**2)
            for g in groups:
                s=ell[g].mean();sc=ellc[g].mean(); eig_sq+=len(g)*s*s;eig_sqc+=len(g)*sc*sc
                surv+=len(g)*math.exp(-2*m*s);survc+=len(g)*math.exp(-2*m*sc)
            need(abs(float(ellc.sum()-ell.sum()+N*N*np.log1p(alpha)))<=2*float(alpha*ell.sum())+1e-8*N,'center log law')
            need(surv/(N*N)+1e-12>=np.exp(-2*m*ell.sum()/N**2),'survival Jensen')
            need(survc/(N*N)+1e-12>=np.exp(-2*m*ellc.sum()/N**2),'center survival Jensen')
            # Exact finite singular-log majorization for this bare permutation.
            acc=ell.copy();step=np.arange(N*N)
            for k in range(1,5):
                if k>1:step=target[step];acc+=ell[step]
                bound=np.dot(acc,acc);need(k*k*eig_sq<=bound+1e-8*max(1,bound),'singular log majorization');checks+=1
            scale=math.sqrt(A*C-B*B)
            cb=sum(peak**k/k**2 for k in range(1,120))/scale; ab=peak/scale
            rows.append({'N':N,'R':R,'power':power,'peak':peak,'damping/R²':float(ell.sum()/R**2),'target_c_b':cb,'centered_damping/R²':float(ellc.sum()/R**2),'target_centered':cb-ab,'eigenlog_square/R²':float(eig_sq/R**2),'centered_square/R²':float(eig_sqc/R**2),'m':m,'survival':float(surv/(N*N)),'centered_survival':float(survc/(N*N))});checks+=3
    print('N',N,'completed',flush=True)
print(json.dumps({'scope':'Finite bare weighted Weyl-permutation comparator; generic anisotropic shifted Schwartz multipliers, not proof of actual fixed-tau asymptotic.', 'checks':checks,'rows':rows},sort_keys=True))
