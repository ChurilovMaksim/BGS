#!/usr/bin/env python3
"""Integer cyclotomic verification of norm-fiber Fourier actions.
No floating-point evaluation of the small trace differences is used.
The asymptotic pair/form-factor theorem is an analytic proof.
"""
from array import array
from math import gcd


def require(c,label):
    if not c:
        raise RuntimeError(label)


def mul(a,b,q):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2))%q
                 for i in range(2) for j in range(2))


def mpow(a,m,q):
    r=(1,0,0,1)
    while m:
        if m&1:r=mul(r,a,q)
        a=mul(a,a,q);m//=2
    return r


def replay(p,l):
    P=p**l
    A=(1,2,2,5)
    T=(p+1)*p**(l-1)
    require(mpow(A,T,P)==(1,0,0,1),'base period')
    for prime in (2,3,p):
        if T%prime==0:require(mpow(A,T//prime,P)!=(1,0,0,1),'exact period')
    unit_rows={t:array('i',[0])*P for t in range(1,P) if t%p}
    sq8=[8*b*b%P for b in range(P)]
    for a in range(P):
        aa=a*a%P
        e=2*a%P
        for b in range(P):
            t=(aa-sq8[b])%P
            if t%p:unit_rows[t][e]+=1
    roots={r*r%P:r for r in range(1,P) if r%p and pow(r%p,(p-1)//2,p)==1}
    require(len(roots)==len(unit_rows)//2,'chosen root count')
    stride=P//p
    for t,coeff in unit_rows.items():
        require(sum(coeff)==T,'norm-one orbit count')
        if t in roots:
            r=roots[t];h=l//2
            if l%2==0:
                coeff[2*r%P]-=p**h
                coeff[-2*r%P]-=p**h
            else:
                # predicted -p^h * g_p(1) * (e_P(2r)-e_P(-2r)).
                for u in range(p):
                    coeff[(stride*(u*u%p)+2*r)%P]+=p**h
                    coeff[(stride*(u*u%p)-2*r)%P]-=p**h
        # A polynomial of degree <P vanishes at a primitive P-th root iff
        # its coefficient array is constant in each residue class mod P/p.
        for r in range(stride):
            c=coeff[r]
            require(all(coeff[r+j*stride]==c for j in range(1,p)), 'cyclotomic norm action')
    print(f'p={p}, l={l}, P={P}, T={T}, unit norms={len(unit_rows)}: PASS')


def main():
    p=11
    require(pow(8,(p-1)//2,p)==p-1 and pow((-4)%p,(p-1)//2,p)==p-1,
            'inert and opposite norm classes')
    for l in (2,3):replay(p,l)
    print('PASS: every unit norm fiber at 121 and 1331; exact even/odd action formula')


if __name__=='__main__':
    main()
