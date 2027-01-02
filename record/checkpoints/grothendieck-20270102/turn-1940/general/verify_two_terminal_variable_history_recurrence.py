import json, itertools, math
import numpy as np


def run():
    rng=np.random.default_rng(20270102)
    charge=0; ratio=0.;rho=.4
    cap=sum((b**3)*rho**max(b-4,0) for b in range(2,200))
    for m in (8,17,31,64,127):
        for _ in range(20):
            active=rng.random(m)<.25;active[rng.integers(m)]=True
            L=np.ones(m);L[active]=np.exp(rng.uniform(0,8,size=np.sum(active)))
            total=0.;marked=float(np.sum(L[active]**2))
            for i in range(m):
                for j in range(i+1,m):
                    if not np.any(active[i:j+1]):continue
                    b=j-i+1
                    total+=rho**max(b-4,0)*b*np.sum(L[i:j+1]**2)
            ratio=max(ratio,total/marked);assert total<=cap*marked*(1+1e-12);charge+=1
    subset=0; subset_ratio=0.; taylor=0; taylor_ratio=0.
    for n in (4,7,10):
        for _ in range(12):
            x=rng.uniform(-np.pi,np.pi,size=n)
            t=np.arange(n)
            b=.8*.45**abs(t-1)+.6*.45**abs(t-(n-2));c=.3*b*b
            for eps in (.03,.015,.0075):
                a=.5+.4*np.cos(x);shift=.5+.4*np.cos(x+eps*b+eps*eps*c);delta=shift-a
                B=np.sum(abs(delta))
                for J in (1,2,3):
                    trunc=0.;tailabs=0.
                    for S in itertools.product((0,1),repeat=n):
                        v=float(np.prod(np.where(S,delta,a)));sz=sum(S)
                        if sz<=J:trunc+=v
                        else:tailabs+=abs(v)
                    upper=B**(J+1)*math.exp(B)/math.factorial(J+1)
                    assert abs(np.prod(shift)-trunc)<=tailabs+1e-14
                    assert tailabs<=upper+1e-14
                    if upper>0:subset_ratio=max(subset_ratio,tailabs/upper)
                    subset+=1
                    # Polynomial expansion of exp(i(eps*b+eps²*c)) and product.
                    pol=np.array([1.]+[0.]*J)
                    for xj,bj,cj in zip(x,b,c):
                        e=np.zeros(J+1,dtype=complex);e[0]=1
                        for k in range(1,J+1):
                            e[k]=1j*bj*e[k-1]/k+(2j*cj*e[k-2]/k if k>=2 else 0)
                        coeff=.4*np.real(np.exp(1j*xj)*e);coeff[0]+=.5
                        pol=np.convolve(pol,coeff)[:J+1]
                    er=abs(np.polyval(pol[::-1],eps)-np.prod(shift));rat=er/(eps**(J+1));taylor_ratio=max(taylor_ratio,rat)
                    assert rat<10;taylor+=1
    cluster=0;cluster_ratio=0.;trace=0;trace_ratio=0.
    for _ in range(10):
        n=2;U=np.diag(np.exp(1j*rng.uniform(-np.pi,np.pi,size=n)));D=.2*np.eye(n)
        H=.07*(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
        E0=np.block([[U,np.zeros((n,n))],[np.zeros((n,n)),D]])
        E2=np.block([[np.zeros((n,n)),H],[H.conj().T,np.zeros((n,n))]])
        Y=[];Ms=[]
        for j in range(5):
            y=np.diag(rng.uniform(.25,.95,size=n));z=.1*(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
            Y.append(y);Ms.append((np.block([[y,np.zeros((n,n))],[np.zeros((n,n)),y]]),np.block([[np.zeros((n,n)),z],[z.conj().T,np.zeros((n,n))]])))
        phys=np.eye(n,dtype=complex)
        for y in Y:phys=y@U@phys
        C=np.concatenate((np.eye(n),np.zeros((n,n))),axis=1);J=C.T
        for eps in (.08,.04,.02,.01):
            E=E0+eps**2*E2
            eig,V=np.linalg.eig(E);Pi=V@np.diag(abs(eig)>.5)@np.linalg.inv(V)
            W=np.eye(2*n,dtype=complex)
            for M0,M1 in Ms:W=(M0+eps*M1)@E@W
            band=C@Pi@W@Pi@J@np.linalg.inv(C@Pi@J)
            ratio2=float(np.linalg.norm(band-phys,2)/eps**2);cluster_ratio=max(cluster_ratio,ratio2);assert ratio2<10;cluster+=1
            m=int(.3/eps**2);k=int(.4/eps**2)
            exact=np.trace(np.linalg.matrix_power(E,m)@W@np.linalg.matrix_power(E,k)@W)
            model=np.trace(np.linalg.matrix_power(U,m)@phys@np.linalg.matrix_power(U,k)@phys)
            ratio3=abs(exact-model)/eps**2;trace_ratio=max(trace_ratio,ratio3);assert ratio3<10;trace+=1
    return {'variable_return_charge_controls':charge,'variable_return_ratio_max':ratio,'summable_constant':cap,'subset_history_tail_controls':subset,'subset_tail_ratio':subset_ratio,'history_polynomial_controls':taylor,'history_taylor_scaled_error':taylor_ratio,'marked_band_cluster_controls':cluster,'cluster_h_scaled_error':cluster_ratio,'two_long_run_trace_controls':trace,'trace_h_scaled_error':trace_ratio}
print(json.dumps(run(),sort_keys=True))
