"""Exact 7-adic replay of the normalized phase permutation."""
def req(b):
    if not b:
        raise ArithmeticError("phase grid")
def root_at(x, n, start):
    r=start; m=7
    for _ in range(1,n):
        r=next(r+j*m for j in range(7) if ((r+j*m)**2-x)%(m*7)==0)
        m*=7
    return r
def log1(v,n):
    M=7**n
    out=0
    for j in range(1,n+4):
        order=0; denom=j
        while denom%7==0:
            denom//=7;order+=1
        z=pow(v,j,M*7**order)
        req(z%7**order==0)
        out+=(-1)**(j-1)*(z//7**order)*pow(denom,-1,M)
    return out%M
runs=0
for h in range(1,5):
    for k in (1,2,3):
        n=3*h+1+k; M=7**n;d=root_at(2,n,3)
        for q in (1,8,6):
            a=d*q%M; b=q*pow(2,-1,M)%M
            for z in (1,2,3):
                c0=(7**(2*h)*z*z-2*q*q)*pow(8*d,-1,M)%M
                D=[]
                for u in range(7**k):
                    c=(c0+7**(2*h+1)*u)%M
                    sq=(2*q*q+8*d*c)%M
                    req(sq%7**(2*h)==0)
                    delta=root_at(sq//7**(2*h),n-2*h,z)*7**h
                    rm=(-a-delta)*pow(2,-1,M)%M
                    rp=(-a+delta)*pow(2,-1,M)%M
                    zeta=(rp+a)*rm*pow(rp*(rm+a),-1,M)%M
                    D.append((b*delta+c*log1(zeta-1,n))%M)
                step=7**(3*h+1)
                req(all((y-D[0])%step==0 for y in D))
                req(len({(y-D[0])//step%7**k for y in D})==7**k)
                runs+=len(D)
print(f'PASS: exact Haar-grid permutation on {runs} protected-class active phases')
