"""Finite exact recurrence validation for the native fixed-pair shear identity."""
from fractions import Fraction as Q

def mul(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(r,c))
                       for c in zip(*b)) for r in a)
def difference(a,b):
    return tuple(tuple(x-y for x,y in zip(r,s)) for r,s in zip(a,b))
def determinant(a):
    return a[0][0]*a[1][1]-a[0][1]*a[1][0]
def shear(k):
    return ((3,-4),(3*k-2,3-4*k))
def main():
    n=0
    for p in (12,36,80):
        j=Q(1,10**p) # rational test specialization of the common tau*pi factor
        kx,ky=(-Q(9803,125)*j,Q(12153,125)*j)
        xx,yy=3-2*kx,3-2*ky
        m1,m2=shear(kx),shear(ky)
        a,b=((1,0),(0,1)),((1,0),(0,1))
        ux,uy,tx,ty=0,0,1,1
        ux_old,uy_old,tx_old,ty_old=-1,-1,xx,yy
        for t in range(1,41):
            a,b=mul(a,m1),mul(b,m2)
            ux_old,ux=ux,2*xx*ux-ux_old
            uy_old,uy=uy,2*yy*uy-uy_old
            tx_old,tx=tx,2*xx*tx-tx_old
            ty_old,ty=ty,2*yy*ty-ty_old
            actual=determinant(difference(b,a))
            target=2*((xx*yy-1)*ux*uy-tx*ty+1)
            if actual!=target or (actual!=0 if t==1 else actual<=0):
                raise ValueError((p,t))
            n+=1
    print(f'exact Cayley recurrence and composite chord determinant: {n} controls')
if __name__=='__main__':
    main()
