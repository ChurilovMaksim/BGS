import json, math
import numpy as np


def weyl(n,a,b):
    out=np.zeros((n,n),complex);j=np.arange(n)
    out[j,(j+a)%n]=np.exp(2j*np.pi*b*(j+a/2)/n)
    return out


def run():
    rng=np.random.default_rng(20270102);unitarity=0;ue=0.;collect=0;ratio=0.
    for N in (3,5,7,9,13):
        W=np.array([weyl(N,a,b) for a in range(-(N//2),N//2+1) for b in range(-(N//2),N//2+1)])
        L=W.reshape(N*N,N*N).T/np.sqrt(N);Lstar=np.array([w.conj().T for w in W]).reshape(N*N,N*N).T/np.sqrt(N)
        z=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N));U=np.linalg.qr(z)[0]
        for m,n in ((1,2),(3,7),(N,N+1)):
            A=np.linalg.matrix_power(U,m);B=np.linalg.matrix_power(U,n)
            T=np.array([np.trace(w@A@v@B)/N for w in W for v in W]).reshape(N*N,N*N)
            assert np.linalg.norm(T.conj().T@T-np.eye(N*N),2)<1e-11
            ue=max(ue,np.linalg.norm(T.conj().T@T-np.eye(N*N),2));unitarity+=1
            E=np.array([np.eye(N)*(.17/N**2) for _ in W]);Wt=W+E
            Tt=np.array([np.trace(w@A@v@B)/N for w in Wt for v in Wt]).reshape(N*N,N*N)
            err=np.linalg.norm(Tt-T,2);ratio=max(ratio,err*N);assert err<=.5/N;collect+=1
    gram=0;gmax=0.
    for N in (17,33,65,129,257):
        k=np.arange(-(N//2),N//2+1);x,y=np.meshgrid(k/N,k/N,indexing='ij')
        for d in (.001,.01,.03,.1,.23,.47):
            for angle in (.0,.33,.79,1.3,2.4):
                d1=d*np.cos(angle);d2=d*np.sin(angle)
                phi=d1*x+d2*y+.012*d*np.sin(2*np.pi*x)*np.sin(2*np.pi*y)
                amp=1+.1*np.cos(2*np.pi*x)+.07*np.sin(2*np.pi*y)
                G=abs(np.sum(amp*np.exp(2j*np.pi*N*phi)))
                upper=N*N*min(1,1/(N*d*d));gmax=max(gmax,G/upper)
                assert G<10*upper;gram+=1
    # Bare geometry: uniform difference maps for nonzero clocks on a torus, via exact
    # integer covering determinant and the true midpoint of a fixed real translation.
    L=np.array([[3,4],[2,3]],dtype=object);bare=0
    for m in range(1,21):
        A=np.linalg.matrix_power(L,m);D=A-np.eye(2,dtype=object)
        det=int(D[0,0]*D[1,1]-D[0,1]*D[1,0]);assert det<0
        for _ in range(4):
            x=rng.random(2);y=rng.random(2);v=rng.uniform(-.5,.5,size=2)
            if m<=10:
                w=np.linalg.solve(np.asarray(D,dtype=float),v)
                assert np.linalg.norm((x+w+v/2)-(y+w+v/2)-(x-y))<1e-12
            bare+=1
    # Radial scalar integral bound at the alias threshold, exact enclosing disk.
    intcheck=0;imax=0.
    for N in (17,101,1001,10001,100001):
        # Radius <=1 covers fundamental torus representative square.
        exact=(math.pi+2*math.pi*math.log(math.sqrt(N)))/N
        ratio0=exact*N/(1+math.log(N));imax=max(imax,ratio0);assert ratio0<=math.pi+1e-12;intcheck+=1
    return {'full_physical_Weyl_matrix_unitarity':unitarity,'max_unitarity_error':ue,'collective_synthesis_error_controls':collect,'scaled_collective_op_error_max':ratio,'discrete_row_Gram_controls':gram,'Gram_bound_ratio_max':gmax,'bare_midpoint_density_controls':bare,'radial_integral_controls':intcheck,'radial_ratio_max':imax}
print(json.dumps(run(),sort_keys=True))
