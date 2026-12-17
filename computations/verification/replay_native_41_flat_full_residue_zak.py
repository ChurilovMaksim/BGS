from random import Random
p=41
rng=Random(202612170536)
rows=[(7,2,7),(7,5,6),(8,1,5),(8,4,7),(9,0,6),(9,2,3),(39,1,5),(39,4,7)]
def guard(ok,detail):
    if not ok: raise ArithmeticError(detail)
count=0; cells=0; echo=0
for n in (2,3,4):
    N=p**n; N0=N//p; D=N//(p*p)
    root=17
    for j in range(1,n):
        pj=p**j; root+=pj*((((2-root*root)//pj)*pow(2*root,-1,p))%p)
    lam=(3+2*root)%N; order=5*p**(n-1); A=pow(lam,5,N); hid=pow(2,-1,N)
    act=pow(lam,order//p,N)
    kappa=((act-1)//N0)%p; guard(kappa!=0 and (act-1)%N0==0,'top-digit dilation')
    orbit={}
    for x in range(1,p):
        if x in orbit:continue
        L=len(orbit)//5
        for j in range(5):orbit[x]=L;x=x*lam%p
    raw=[]
    for q in (-1,0,1):
        for b in range(-9,10):
            def rr(b): return {0:4,1:2,6:-1,7:-2,8:-1}.get(abs(b),0)
            if q==0:
                c=2000*(abs(b)==7)+100*rr(b)-400*(b==0);d=5*(rr(b+1)-rr(b-1))
            else:
                c=-3*rr(b);d=-4*q*rr(b)
            if c or d:
                raw.append(((-q-root*b)%N,((q-root*b)*pow(-2*root,-1,N))%N,c,d))
    guard(len(raw)==32,'full kick rails')
    for r,l1,l2 in rows:
        branches=[]
        for x0 in range(1,p):
            if orbit[x0] not in (l1,l2): continue
            ell=r*pow(kappa*x0,-1,p)%p
            for u,v,cr,ci in raw:
                Y0=(x0+u)%p
                if kappa*Y0*(ell-v)%p!=r:continue
                guard(Y0!=0 and orbit[Y0] in (l1,l2),'fully reducing cell pair inside residue')
                if orbit[x0]==l1:
                    branches.append((x0,Y0,ell,(ell-v)%p,u,v,cr,ci))
        guard(len(branches)==1,(r,l1,l2,branches))
        x0,y0,e1,e2,u,v,cr,ci=branches[0]
        guard(A%p==1 and (A-1)%p**2!=0,'primitive principal unit')
        def mon(scale,y,e):
            out=(scale*y)%N0
            j=(scale*y-out)//N0
            ee=e*pow(scale,-1,p)%p
            return out,ee,(ee*j*N0)%N
        def rail(y,e,u,v):
            out=(y+u)%N0; j=(y+u-out)//N0;ee=(e-v)%p
            return out,ee,(v*(y+u*hid)+ee*j*N0)%N
        def B2(y):
            y1,e,ph=rail(y,e1,u,v);guard(e==e2,'target character')
            y2,e,ph2=mon(A,y1,e)
            y3,e,ph3=rail(y2,e,-u,-v)
            guard(e==e1,'source character')
            return y3,(ph+ph2+ph3)%N
        for _ in range(37):
            y=rng.randrange(D)*p+x0;t=rng.randrange(p);x=y+N0*t
            yy,ee,ph=rail(y,e1,u,v); xx=(x+u)%N;tt=(xx-yy)//N0
            guard((-(e1*t)*N0+v*(x+u*hid)-ph+ee*tt*N0)%N==0,'W phase exact')
            yy,ee,ph=mon(lam,y,e1); xx=lam*x%N;tt=(xx-yy)//N0
            guard((-e1*t*N0-ph+ee*tt*N0)%N==0,'M phase exact')
            yy,ee,ph=mon(act,y,e1)
            guard(yy==y and ee==e1 and ph==(r*N0)%N,'return phase')
            y2,phase=B2(y)
            guard(y2==(A*(y+u)-u)%N0,'affine fiber F2')
            y12,_,_=mon(A,y2,e1)
            y21,_=B2(A*y%N0)
            guard((y12-y21-(A-1)**2*u)%N0==0,'noncommuting exact permutation')
            count+=5
        for _ in range(37):
            j,t=rng.randrange(2*D),rng.randrange(2*D)
            left=pow(A,j,N);right=pow(A,t,N)
            guard(((left-right)*u)%N0==0 if (j-t)%D==0 else ((left-right)*u)%N0!=0,'echo distinct shift iff index equal mod D')
            echo+=1
        cells+=1
guard(cells==24,'all selected rows and dimensions')
print(f'{count} exact Zak phases and fiber identities, {echo} exact echo closure checks; every selected r cell union reducing in its full phase residue')
