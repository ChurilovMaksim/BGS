p=41
rows=((24,5,34,40,26,30),(24,7,34,40,22,30),(29,1,3,18,33,28),(29,4,3,18,5,28),(30,1,30,16,2,7),(30,4,30,16,9,7))
def guard(ok,detail):
    if not ok: raise ArithmeticError(detail)
def logdiv(z,ex):
    if z%p!=1: raise ArithmeticError('log branch')
    a=(z-1)//p; mod=p**ex
    return sum((-1)**(j+1)*p**(j-1)*pow(a,j,mod)*pow(j,-1,mod) for j in range(1,ex+1))%mod
cnt=0
for h in (2,3,4):
    R=p**h; P=p**(h-1); rho=17
    for j in range(1,h+1):
        dj=p**j
        rho+=dj*((((2-rho*rho)//dj)*pow(2*rho,-1,p))%p)
    lam=3+2*rho
    eta=logdiv(pow(lam,5,p*R),h); ei=pow(eta,-1,R)
    branch={pow(lam,e,p):e for e in range(5)}
    ilams=[pow(lam,-e,R) for e in range(5)]
    raw=[((-a-rho*b)%R,((a-rho*b)*pow(-2*rho,-1,R))%R) for a in (-1,0,1) for b in range(-9,10)]
    for res,_,ur,vr,start,exclude in rows:
        hit=[(u,v) for u,v in raw if u%p==ur and v%p==vr]
        guard(len(hit)==1,'native rail')
        u,v=hit[0]; S=set(); bad=0
        for b in range(P):
            r=res+p*b; x=start
            for j in range(1,h):
                dj=p**j; fx=v*x*(x+u)-r*u*ei
                x+=dj*(((-fx//dj)*pow(v*(2*x+u),-1,p))%p)
            guard((v*x*(x+u)-r*u*ei)%R==0,'stationary')
            ratio=(x+u)*pow(x,-1,R)%R
            e0=branch[ratio%p]
            d=(e0+5*logdiv(ratio*ilams[e0]%R,h-1)*ei)%P
            S.add(d); bad+=(d%p==0)
            guard((d%p==0)==(b%p==exclude),'excluded digit')
            cnt+=1
        guard(len(S)==P and bad==P//p,'permutation')
print(f'{cnt} exact native slope entries; all six maps permute Z/PZ for h=2,3,4')
