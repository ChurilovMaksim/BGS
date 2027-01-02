import json,numpy as np
rng=np.random.default_rng(20270102)
counts={};errors={}
def chk(k,e,tol=1e-9):
    counts[k]=counts.get(k,0)+1;errors[k]=max(errors.get(k,0),float(e));assert e<=tol,(k,e)
for N in (5,9,17):
    for trial in range(3):
        theta=rng.uniform(-np.pi,np.pi,N);U=lambda k:np.diag(np.exp(1j*k*theta))
        G=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));V,_=np.linalg.qr(G)
        Q=(V*rng.uniform(.05,.95,N))@V.conj().T;D=Q@U(1);ell=4;T=3
        F=[];E=[]
        for a in range(ell+1):
            Da=np.linalg.matrix_power(D,a)
            F.append(U(a)@Da.conj().T@Da@U(-a))
            if a<ell:E.append(Da.conj().T@(np.eye(N)-D.conj().T@D)@Da)
        S=sum(F[1:ell]);H=U(-1)@F[ell]@U(1)
        C=S-U(-1)@S@U(1)
        ET=sum(U(a)@E[a]@U(-a) for a in range(ell))
        chk('entry_telescoping',np.linalg.norm(ET-(np.eye(N)+C-H),'fro'))
        CT=(U(T-1)@S@U(-T+1)-U(-1)@S@U(1))/T
        HT=sum(U(t)@H@U(-t) for t in range(T))/T
        WT=sum(U(t)@ET@U(-t) for t in range(T))/T
        chk('delay_telescoping',np.linalg.norm(WT-(np.eye(N)+CT-HT),'fro'))
        chk('delay_HS',max(0,np.linalg.norm(CT,'fro')-2*np.linalg.norm(S,'fro')/T))
        for m,n in ((5,8),(10,7)):
            explicit=0j
            for t1 in range(T):
              for t2 in range(T):
                for a in range(ell):
                  for b in range(ell):
                    d=m+b-a+t2-t1
                    explicit+=np.trace(E[a]@U(d)@E[b]@U(m+n-d))/T**2
            chk('clock_alignment',abs(explicit-np.trace(WT@U(m)@WT@U(n))))
            chk('linear_zero',abs(np.trace(CT@U(m))))
        tr=[np.trace(x).real for x in F]
        for a in range(ell):
            chk('survival_monotone',max(0,tr[a+1]-tr[a]))
        q=np.exp(-2/N);I=range(3,10);J=range(4,8)
        p=lambda m:np.trace(U(m))
        mi=sum(q**m*p(m)*np.exp(-1j*m*theta) for m in I)
        mj=sum(q**m*p(m)*np.exp(-1j*m*theta) for m in J)
        expr1=sum(q**(m+n)*p(m)*p(n)*np.conj(np.trace(CT@U(m)@CT@U(n))) for m in I for n in J)/N**3
        expr2=np.sum(abs(CT)**2*np.outer(mi,mj))/N**3
        chk('balanced_cubic',abs(expr1-expr2))
        chk('HS_Palm_bound',max(0,abs(expr2)-np.max(abs(mi))*np.max(abs(mj))*np.linalg.norm(CT,'fro')**2/N**3))
        for i in range(N):
            geom=2*np.sum(1/abs(1-q*np.exp(1j*(theta-theta[i]))))
            chk('partial_geometric_bound',max(0,abs(mi[i])-geom))
print(json.dumps({'counts':counts,'max_error':errors},sort_keys=True))
