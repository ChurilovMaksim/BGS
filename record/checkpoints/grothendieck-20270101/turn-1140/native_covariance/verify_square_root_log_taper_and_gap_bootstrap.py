"""Finite scalar taper and matrix-bootstrap constituent controls; no native rounding claim."""
if not __debug__:
    raise RuntimeError("refuse optimized mode")
import numpy as np,json
from pathlib import Path
rng=np.random.default_rng(92)
def taper(t,h,c=.05):
    u=np.minimum(t,1-t);z=np.zeros_like(u)
    low=(u>0)&(u<h);mid=(u>=h)&(u<c);high=u>=c
    z[low]=u[low]/np.sqrt(c*h);z[mid]=np.sqrt(u[mid]/c);z[high]=1
    return z
def norm2(x):return float(np.linalg.norm(x,'fro')**2/len(x))
def tr(x):return np.trace(x)/len(x)
def adj(x):return x.conj().T
def Ephase(l,tau,w,h):
    j=np.floor((l-tau)/w).astype(int);v=taper((l-tau-j*w)/w,h)
    return j,v
settings=[]
# Fixed log-bin partition, simultaneous average over all j via at most two nonzero entries.
for N in (31,1009,100003):
    w=np.log(N)**.9;h=N**-2.;shifts=(np.arange(100000)+.5)/100000*w
    Cder=2/.05+np.log(.05/h)/(2*.05)
    for s,t in ((.8,.79),(.5,.5000001),(.2,.19),(.03,.001),(.71,0.)):
        j1,v1=Ephase(-2*np.log(s),shifts,w,h)
        if t==0:
            val=np.mean((s*v1)**2)
        else:
            j2,v2=Ephase(-2*np.log(t),shifts,w,h)
            val=np.mean(np.where(j1==j2,(s*v1-t*v2)**2,(s*v1)**2+(t*v2)**2))
        ratio=val/(s-t)**2
        upper=16*(1+Cder/w**2)
        assert ratio<=upper+1e-7
        settings.append(dict(N=N,s=s,t=t,ratio=float(ratio),derivative_bound=float(upper)))
matrix=[]
for a,b in ((3,4),(5,3),(7,2)):
    n=a*b
    z=rng.normal(size=(a,a))+1j*rng.normal(size=(a,a));z=(z+adj(z))/2;z-=tr(z)*np.eye(a);z/=np.sqrt(norm2(z))
    # Exact Weyl local product design, perturb full U by small dense unitary, compare positive second moments.
    q=np.arange(a);S=np.roll(np.eye(a),1,axis=0);W=np.diag(np.exp(2j*np.pi*q/a))
    B=np.zeros((a,a),complex);first=np.zeros((a,a),complex);err=np.zeros_like(B);eps2=0.
    ys=[]
    def E_A(M):return np.trace(M.reshape(a,b,a,b),axis1=1,axis2=3)/b
    for i in range(a):
      for j in range(a):
        v=np.linalg.matrix_power(S,i)@np.linalg.matrix_power(W,j)
        prod=np.kron(v,np.eye(b));r=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n));r=(r+adj(r))/2
        l,u=np.linalg.eigh(r);U=prod@((u*np.exp(.01j*l)[None,:])@adj(u))
        A=np.kron(z@z,np.eye(b));d=prod-U
        B+=v@z@z@adj(v)/a**2;first+=E_A(U@A@adj(U))/a**2
        err+=2*E_A(d@A@adj(d))/a**2;eps2+=norm2(d)/a**2
        ys.append(v@z@adj(v))
    inequality=float(np.linalg.eigvalsh(2*first+err-B)[0]);trace_bound=float(tr(err).real)
    assert inequality>=-1e-11 and trace_bound<=2*a*eps2+1e-11
    # Deliberately skew orbit moment, test compression identity and centered loss.
    p=np.array([.85]+[.15/(len(ys)-1)]*(len(ys)-1))
    Bsk=sum(w*y@y for w,y in zip(p,ys));l,V=np.linalg.eigh(Bsk);R=V[:,l<=1.5]@adj(V[:,l<=1.5]);P=np.eye(a)-R
    lost=0.;bound=0.;Bprime=np.zeros((a,a),complex)
    for w,y in zip(p,ys):
        yp=R@y@R;ypp=yp-tr(yp)*np.eye(a)
        lost+=w*norm2(y-ypp);bound+=w*tr(P@y@y).real
        Bprime+=w*ypp@ypp
    assert lost<=6*bound+1e-11 and np.linalg.eigvalsh(Bprime)[-1]<=3+2*bound+1e-11
    matrix.append(dict(a=a,b=b,positive_ineq_min=inequality,trace_error=trace_bound,trace_bound=2*a*eps2,compression_loss=float(lost),compression_bound=float(6*bound)))
out={'scope':'Finite scalar and matrix constituent controls, not evidence of exact native factor','taper':settings,'compression':matrix,'status':'PASS'}
Path(__file__).with_name('square_root_log_taper_and_gap_bootstrap_finite.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','taper':len(settings),'compression':matrix},indent=2))
