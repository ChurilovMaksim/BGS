"""Finite orientation/localization/translation controls for the graph-packet estimate.
These are non-native smooth graph toy models, not verification of the literal BGS asymptotic."""
if not __debug__:
    raise RuntimeError('refuse optimized mode')
import numpy as np, json
from pathlib import Path
PI2=2*np.pi
e=lambda z: np.exp(PI2*1j*z)

# Mean level t, small periodic graph shape, and exact periodic primitive.
def F(q,t):
    return t + .022*np.sin(PI2*q)+.045*t*np.cos(PI2*q)
def S(q,t):
    return -.022/PI2*np.cos(PI2*q)+.045*t/PI2*np.sin(PI2*q)
def G(p,v):
    return v - .019*np.sin(PI2*p)+.031*v*np.cos(PI2*p)
def T(p,v):
    return .019/PI2*np.cos(PI2*p)+.031*v/PI2*np.sin(PI2*p)
def Fprime(q,t):
    return PI2*(.022*np.cos(PI2*q)-.045*t*np.sin(PI2*q))
def Gprime(p,v):
    return PI2*(-.019*np.cos(PI2*p)-.031*v*np.sin(PI2*p))

def gauges(N,t,v, aq=0.,ap=0.):
    grid=np.arange(N)/N
    U=e(N*S(grid+aq,t))[:,None]*e(N*grid[:,None]*grid[None,:])/np.sqrt(N)
    P=e(N*grid[:,None]*grid[None,:])/np.sqrt(N)
    V=(P*e(-N*T(grid+ap,v))[None,:])@P.conj()
    return U,V

def phi_and_amp(xi,eta,t,v):
    q=np.array(eta+np.zeros_like(xi),copy=True)
    p=np.array(xi+np.zeros_like(eta),copy=True)
    for _ in range(24):
        p=xi+F(q,t)-t
        q=eta+G(p,v)-v
    err=max(np.max(np.abs(p-F(q,t)+t-xi)),np.max(np.abs(q-G(p,v)+v-eta)))
    assert err<1e-12
    val=q*p-S(q,t)-T(p,v)-xi*q-eta*p
    amp=(1-Fprime(q,t)*Gprime(p,v))**(-.5)
    return val,amp

def dist(x,y):
    return np.abs((x-y+.5)%1-.5)

def saw(z):
    return (z%1)-.5
# positive convolution with Fejer kernel, exact finite band-limited saw.
def saw_R(z,R):
    d=np.arange(1,R+1,dtype=float)
    return np.sum(-np.sin(PI2*np.asarray(z)[...,None]*d)/(np.pi*d)*(1-d/(R+1)),axis=-1)

def weighted_coarea(N,levels):
    R=int(N**.6)
    q=np.arange(N)/N
    P=e(N*q[:,None]*q[None,:])/np.sqrt(N)
    B=np.zeros((N,N),complex);C=B.copy()
    for t in levels:
        U=e(N*S(q,t))[:,None]*P
        B+=(U*saw_R(q-t,R)[None,:])@U.conj().T/len(levels)
    # diagonalize all G in p gauge using one Fourier transform
    CP=np.zeros_like(B)
    for v in levels:
        Vp=e(-N*T(q,v))[:,None]*P.conj()
        CP+=(Vp*saw_R(q-v,R)[None,:])@Vp.conj().T/len(levels)
    C=P@CP@P.conj().T
    return B,C

rng=np.random.default_rng(42)
results=[]
for N in (41,101,257,509):
    q=np.arange(N)/N;t=.027;v=-.018
    U,V=gauges(N,t,v)
    O=U.conj().T@V
    phi,amp=phi_and_amp(q[:,None],q[None,:],t,v)
    exact_orientation=O-e(N*phi)*amp/np.sqrt(N)
    # packet D centered at a rounded relative F interval edge; eta0 fixes G band edge
    D=max(5,int(np.sqrt(N)))
    k0=int(round((.31+t)*N));l0=int(round((.57+v)*N));eta0=l0/N
    row=np.arange(N);x=(row-k0)/D
    win=np.zeros(N);idx=np.abs(x)<.95
    win[idx]=np.exp(-1/(1-(x[idx]/.95)**2))
    phim,_=phi_and_amp(q,np.array(eta0),t,v)
    z=win*e(N*phim)/np.sqrt(D);z=z/np.linalg.norm(z)
    y=O.conj().T@z
    widths=[min(.5,w/D) for w in (1,2,4,8)]
    tails=[float(np.sum(np.abs(y[dist(q,eta0)>w])**2)) for w in widths]
    # same F family bands separated by graph gap; both use fixed relative endpoint.
    t2=t+.18
    U2,_=gauges(N,t2,v)
    D0=max(1,int(N**.25))
    ind1=dist(q,.31+t)<=D0/N
    ind2=dist(q,.31+t2)<=D0/N
    projection_overlap=float(np.linalg.norm(U[:,ind1].conj().T@U2[:,ind2],2))
    # exact translated graph gauges, compare Weyl shift/multiplication.
    R=int(N**.6)
    aq=2/N;ap=-3/N
    B=(U*saw_R(q-t,R)[None,:])@U.conj().T
    C=(V*saw_R(q-v,R)[None,:])@V.conj().T
    Ux,Vx=gauges(N,t,v,aq,ap)
    Bx=(Ux*saw_R(q-t+ap,R)[None,:])@Ux.conj().T
    Cx=(Vx*saw_R(q-v+aq,R)[None,:])@Vx.conj().T
    # q shift S psi(j)=psi(j+2); p shift via M psi(j)=e(3j/N)psi(j)
    # M P M*=P-3/N, so ap=-3/N.
    W=np.zeros((N,N),complex); W[row,(row+2)%N]=e(3*q)
    err_B=np.linalg.norm(W@B@W.conj().T-Bx)/np.sqrt(N)
    err_C=np.linalg.norm(W@C@W.conj().T-Cx)/np.sqrt(N)
    # layercake exact on seam-free values (deterministic integration by sorted breakpoints)
    pts=rng.random(7);br=np.sort(np.r_[0,pts,1])
    integ=sum((b-a)*(pts>=((a+b)/2)) for a,b in zip(br[:-1],br[1:]))-.5
    sawerr=float(np.max(np.abs(integ-saw(pts))))
    result=dict(N=N,D=D,unitarity=float(np.max(np.abs(O@O.conj().T-np.eye(N)))),
        stationary_rel_max=float(np.max(abs(exact_orientation))*np.sqrt(N)),
        packet_G_tails=tails, same_family_band_overlap=projection_overlap,
        translate_B=float(err_B),translate_C=float(err_C),saw_layercake_error=sawerr)
    results.append(result)
    assert result['unitarity']<3e-11
    assert result['stationary_rel_max']<.02
    assert all(tails[i+1]<=tails[i]+1e-13 for i in range(len(tails)-1))
    assert max(err_B,err_C)<5e-11
    assert sawerr<1e-14

# Nontrivial coarea measure: 4-level Cantor mass, all chart gaps uniformly comparable.
# Algebraic control of (1), and finite raw commutator moment, no slope-fitting assertion.
digit_depth=5
levels=np.array([sum(2*((i>>j)&1)/3**(j+1) for j in range(digit_depth)) for i in range(2**digit_depth)])
levels=.20*(levels-.5)
d2=np.log(2)/np.log(3)
fractal=[]
for N in (41,101,181):
    B,C=weighted_coarea(N,levels)
    comm=B@C-C@B
    hs2=float(np.linalg.norm(comm,'fro')**2)
    fractal.append(dict(N=N,d2=float(d2),hs2=hs2,scale=float(hs2*N**d2),trace=float(abs(np.trace(comm)))))
    assert np.linalg.norm(comm+comm.conj().T)<1e-11
    assert abs(np.trace(comm))<1e-11
# Adverse hard-edged Fourier packet has much larger tail than smooth one.
N=509;q=np.arange(N)/N;t=.027;v=-.018
U,V=gauges(N,t,v);O=U.conj().T@V;D=int(np.sqrt(N));k0=160;eta0=281/N
x=(np.arange(N)-k0)/D
phi,_=phi_and_amp(q,np.array(eta0),t,v)
hard=(abs(x)<.95).astype(float);smooth=np.zeros(N);inside=abs(x)<.95;smooth[inside]=np.exp(-1/(1-(x[inside]/.95)**2))
def tail(w):
    z=w*e(N*phi);z/=np.linalg.norm(z)
    return float(np.sum(abs(O.conj().T@z)[dist(q,eta0)>4/D]**2))
adverse={'hard_tail':tail(hard),'smooth_tail':tail(smooth)}
assert adverse['hard_tail']>adverse['smooth_tail']*2
# Low-width delta and unsymmetric D/E packet blocks; rank-one frame synthesis.
N=97;q=np.arange(N)/N
frame_controls=[]
for D,E in [(1,1),(1,11),(3,17),(12,5)]:
    us=[];ws=[];coeff=[]
    for j in range(9):
        t=-.04+.01*j;v=.015-.002*j;U,V=gauges(N,t,v)
        k0=int(round((.25+t)*N));l0=int(round((.61+v)*N));eta0=l0/N
        phi,_=phi_and_amp(q,np.array(eta0),t,v)
        def packet(width,center):
            u=(np.arange(N)-center)/width
            z=np.zeros(N);idx=np.abs(u)<1
            if width==1:z[center%N]=1.
            else:z[idx]=np.exp(-1/(1-u[idx]**2))
            z=z*e(N*phi)/np.sqrt(width)
            return U@z
        us.append(packet(D,k0));ws.append(packet(E,k0+2));coeff.append(rng.uniform()*e(rng.uniform()))
    L=np.column_stack(us)*np.sqrt(np.abs(coeff))[None,:]
    R=np.column_stack(ws)*np.conj(np.array(coeff)/np.abs(coeff))[None,:]*np.sqrt(np.abs(coeff))[None,:]
    A=L@R.conj().T;SL=L@L.conj().T;SR=R@R.conj().T
    A2=float(np.linalg.norm(A,'fro')**2)
    B2=float(np.linalg.norm(SL,'fro')*np.linalg.norm(SR,'fro'))
    gramdiff=float(abs(np.linalg.norm(SL,'fro')**2-np.sum(abs(L.conj().T@L)**2)))
    direct=sum((c*np.outer(u,w.conj()) for c,u,w in zip(coeff,us,ws)),np.zeros_like(A))
    directerr=float(np.linalg.norm(A-direct,'fro'))
    frame_controls.append(dict(D=D,E=E,Schatten2sq=A2,S4_bound=B2,Gram_error=gramdiff,rank_one_sum_error=directerr))
    assert A2<=B2+1e-12
    assert max(gramdiff,directerr)<1e-11
# Cross-cut projection decomposition exact, including one-index edge fragments
N=71;q=np.arange(N)/N;U,V=gauges(N,.022,-.011)
cut=(q>.22)&(q<.63);cut2=(q>.40)&(q<.75)
P=U[:,cut]@U[:,cut].conj().T;Q=V[:,cut2]@V[:,cut2].conj().T
C=P@Q@(np.eye(N)-P)
decomp=float(np.linalg.norm(P@Q-Q@P-(C-C.conj().T),'fro'))
assert decomp<1e-11
out={'scope':'Finite toy graph-gauge controls only; no literal BGS asymptotic proof or fitted exponent', 'settings':results,'finite_Cantor_coarea':fractal,'adverse_hard_cut':adverse,'frame_controls':frame_controls,'cross_cut_identity_error':decomp,'status':'PASS'}
Path(__file__).with_name('native_Renyi_graph_packets_finite.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
