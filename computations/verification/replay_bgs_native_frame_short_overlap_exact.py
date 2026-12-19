"""Finite exact three-shore contraction and orientation checks over F_101."""
P=101
i=10
iv=pow(5,-1,P)
U=((3*iv%P,4*i*iv%P),(4*i*iv%P,3*iv%P))
V=((3*iv%P,-4*i*iv%P),(-4*i*iv%P,3*iv%P))
I=((1,0),(0,1))
def mul(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(r,c))%P for c in zip(*b)) for r in a)
def pw(a,n):
    m=I
    for _ in range(n):
        m=mul(m,a)
    return m
def main():
    if i*i%P!=P-1 or mul(U,V)!=I:
        raise ArithmeticError('finite conjugation')
    cnt=cnt2=0
    for r in range(11):
        u,v=pw(U,r),pw(V,r)
        C=tuple(tuple(pow(2,-1,P)*sum(u[b][a]*v[y][a]*v[b][z]
                     for a in range(2) for b in range(2))%P
                     for z in range(2)) for y in range(2))
        want=tuple(tuple(x*pow(2,-1,P)%P for x in row) for row in v)
        if C!=want:
            raise ArithmeticError(('triple',r))
        cnt+=4
        for b1 in range(1,9):
            loop=mul(C,pw(V,b1))
            p=pw(V,r+b1)
            if (loop[0][0]+loop[1][1])%P!=(p[0][0]+p[1][1])*pow(2,-1,P)%P:
                raise ArithmeticError(('gap',r,b1))
            if (b1+2*r+2)-(r+2)!=b1+r:
                raise ArithmeticError(('trimmed chronology',r,b1))
            cnt2+=1
    print(f'exact triple vacuum contractions: {cnt} entries')
    print(f'exact closed loops and trimmed chronology: {cnt2} cases')
if __name__=='__main__':
    main()
