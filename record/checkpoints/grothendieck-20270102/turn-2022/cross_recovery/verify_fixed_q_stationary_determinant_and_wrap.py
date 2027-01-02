import json
import numpy as np


def need(x, why):
    if not x:
        raise RuntimeError(why)


def sign(x):
    return -1 if x%2 else 1


def sigma(k,l):
    return k[0]*l[1]-k[1]*l[0]


def wrap_case(rng,N,q):
    ks=[tuple(int(z) for z in rng.integers(-N//2,N//2+1,size=2)) for _ in range(q-1)]
    ks.append(tuple(-sum(k[j] for k in ks) for j in [0,1]))
    aa=[tuple(int(z) for z in rng.integers(-3,4,size=2)) for _ in range(q-1)]
    aa.append(tuple(-sum(k[j] for k in aa) for j in [0,1]))
    kp=[tuple(k[j]+N*a[j] for j in [0,1]) for k,a in zip(ks,aa)]
    S=lambda arr:sum(sigma(arr[i],arr[j]) for i in range(q) for j in range(i+1,q))
    diff=S(kp)-S(ks)
    need(diff%N==0,'continued ordinary cocycle difference integer')
    cocycle=sign(diff//N)
    wrap_sign=1
    for (x,y),(a,b) in zip(ks,aa):
        sc=sign((x+N*a)*(y+N*b)-x*y)
        sc_inv=sign((-x-N*a)*(-y-N*b)-(-x)*(-y))
        need(sc==sc_inv,'inverse ordinary sign')
        wrap_sign*=sc
    need(cocycle==wrap_sign,'reverse product cocycle sign')
    need(cocycle*wrap_sign==1,'combined ordinary wrap')


def case(rng,q):
    J=np.array([[0.,1.],[-1.,0.]])
    I=np.eye(2)
    As=[]
    for _ in range(q):
        # Symplectic near diagonal matrix; exact determinant up to fp.
        r=float(rng.uniform(1.6,2.4))
        a,b=rng.uniform(-.02,.02,size=2)
        A=np.array([[1.,a],[0.,1.]])@np.diag([r,1/r])@np.array([[1.,0.],[b,1.]])
        As.append(A)
    Ss=[np.linalg.inv(A-I) for A in As]
    H=np.zeros((2*(q-1),2*(q-1)))
    for i in range(q-1):
        for j in range(q-1):
            H[2*i:2*i+2,2*j:2*j+2]=(Ss[i]@J if i==j else 0)+Ss[-1]@J+(J if j>=i else 0)
    need(np.max(np.abs(H-H.T))<1e-12,'off-root symmetric block Hessian')
    comp=I.copy()
    for A in As:
        comp=A@comp
    ratio=np.linalg.det(comp-I)/np.prod([np.linalg.det(A-I) for A in As])
    det=np.linalg.det(H)
    need(abs(det-ratio)<1e-8*max(1,abs(det),abs(ratio)),'signed determinant quotient')
    ev=np.linalg.eigvalsh(H)
    need(np.count_nonzero(ev>0)==q-1 and np.count_nonzero(ev<0)==q-1,'balanced signature')
    eig=lambda A:max(np.linalg.eigvals(A).real)
    la=[eig(A) for A in As]
    lm=eig(comp)
    D=lm/np.prod(la)*((1-1/lm)/np.prod([1-1/a for a in la]))**2
    need(abs(D-(-1)**(q-1)*det)<1e-8*max(1,abs(D),abs(det)),'positive analytic multiplier ratio')
    return (abs(det-ratio)/max(1,abs(det)),np.min(np.abs(ev)))


rng=np.random.default_rng(411)
checks=0
maxerr=0.
mins=1.
for q in range(2,11):
    for _ in range(70):
        er,mn=case(rng,q)
        maxerr=max(maxerr,float(er)); mins=min(mins,float(mn));checks+=1
wrap=0
for N in [5,7,41,1681]:
    for q in range(2,11):
        for _ in range(50):
            wrap_case(rng,N,q);wrap+=1
print(json.dumps(dict(determinants=checks,wrap_exact=wrap,max_relative_error=maxerr,min_abs_eig=mins,
                      scope='finite symplectic matrix determinant/signature and exact integer ordinary gauge; not analytic cone formalization'),indent=2))
