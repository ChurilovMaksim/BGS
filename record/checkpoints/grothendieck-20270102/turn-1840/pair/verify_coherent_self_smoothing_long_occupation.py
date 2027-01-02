import json,math,numpy as np
rng=np.random.default_rng(42)
def check(b):
    if not b: raise RuntimeError('failed')
maxv=0.; cases=0; classical=[]
for n in (3,5,7,9,13):
    q=np.arange(n); seed=np.exp(-np.pi*np.minimum(q,n-q)**2/n).astype(complex);seed/=np.linalg.norm(seed)
    G=np.array([np.roll(seed,i)*np.exp(2j*np.pi*j*q/n) for i in q for j in q]); K=abs(G.conj()@G.T); rows=K.sum(1); check(np.linalg.norm(G.conj().T@G/n-np.eye(n))<1e-10)
    for _ in range(10):
        V=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)); V/=np.linalg.norm(V,'fro'); H=n*n*abs(G.conj()@V@G.T)**2
        check(abs(H.mean()-1)<1e-10)
        R=(rows[:,None]*rows[None,:])/n**4*(K@H@K.T)
        maxv=max(maxv,float(np.max(H-R)));check(np.all(H<=R+1e-9))
        f=rng.uniform(size=H.shape); lhs=np.mean(H*f); rhs=(rows.max()/n)**2*np.max(K.T@f@K/n**2)
        check(lhs<=rhs+1e-9); cases+=1
# Bare toral cat product-Gaussian initial relative density and periodic target:
# sup over center = Fourier sum with all phases positive at zero. Fixed finite tail
# truncation (not a numerical test of the kicked theorem).
for n in (41,121,361,1081):
    Kmax=int(math.ceil(math.sqrt(14*n*math.log(n)/math.pi)))
    k=[(a,b,math.exp(-math.pi*(a*a+b*b)/n)) for a in range(-Kmax,Kmax+1) for b in range(-Kmax,Kmax+1)]
    Z=0.; A,B,C,D=1,0,0,1
    for d in range(1,n+1):
        A,B,C,D=3*A+2*C,3*B+2*D,4*A+3*C,4*B+3*D # transpose cat powers
        val=1/n; growing=True
        # All nonzero in truncated square eventually have >Kmax output; integer growth
        # can skip exact exponential evaluation when exponent >745.
        for a,b,w in k:
            if a==0 and b==0: continue
            x=A*a+B*b;y=C*a+D*b
            z=x*x+y*y
            if x*y<0 or max(abs(x),abs(y))**2<250*n: growing=False
            if z<250*n: val+=w*math.exp(-math.pi*z/n)/n
        Z+=val
        # For a fixed finite set each |S^d k| increases once past the minimum;
        # avoid huge O(N Kmax²) loop once every sample is already negligible.
        if d>=20 and growing and val==1/n:
            Z+=(n-d)/n; break
    classical.append(dict(N=n,truncated_positive_bare_conditional_Z=Z))
    check(Z<5.)
print(json.dumps(dict(frame_cases=cases,max_pointwise_violation=maxv,bare=classical),sort_keys=True,indent=2))
