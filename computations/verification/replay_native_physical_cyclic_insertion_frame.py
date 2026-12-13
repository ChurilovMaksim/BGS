"""Exact finite checks for the cyclic one-insertion frame B6--B10.

Uses integer phases modulo 2N, ordinary-half Weyls and nonvanishing
sine ratios. Checks sampled closed Lie words of genuine axial modes
and all centered insertion pairs of finite bare flights. No floating
summation, no numerical claim about the full physical plateau.
"""
from fractions import Fraction as F
from random import Random


def require(test, label):
    if not test:
        raise ArithmeticError(label)


def add(a,b):
    return a[0]+b[0], a[1]+b[1]


def neg(a):
    return -a[0],-a[1]


def scale(k,a):
    return k*a[0],k*a[1]


def wedge(a,b):
    return a[0]*b[1]-a[1]*b[0]


def flight(v):
    x,y=v
    return 3*x+2*y,4*x+3*y


def repeat(v,j):
    for _ in range(j):
        v=flight(v)
    return v


def center(x,N):
    return ((x[0]+N//2)%N-N//2,(x[1]+N//2)%N-N//2)


def nonzero(x,N):
    return x[0]%N!=0 or x[1]%N!=0


def labels(N):
    return [(x,y) for x in range(-(N//2),N//2+1)
                  for y in range(-(N//2),N//2+1) if x or y]


def band(N):
    return range((5*N+3)//4,7*N//4+1)


def component_walk(current,target,axis):
    delta=target[axis]-current[axis]
    step=1 if delta>=0 else -1
    e=(step,0) if axis==0 else (0,step)
    return [e]*abs(delta)


def route(a,b,N):
    """Axial insertions: leave one coordinate nonzero mod N on every leg."""
    require(nonzero(a,N) and nonzero(b,N),"noncentral endpoints")
    out=[]
    v=a
    # a -> (1,1), then (1,1) -> b.
    for target,order in [((1,1),(0,1) if a[1]%N else (1,0)),
                         (b,(1,0) if b[1]%N else (0,1))]:
        for axis in order:
            for e in component_walk(v,target,axis):
                require(wedge(e,v)%N!=0,"zero Lie sine")
                out.append(e)
                v=add(v,e)
    require(v==b,"ordered route")
    return out


def evaluate(start,n,np,j,words,N):
    """Track only signs of Lie sines, not common non-sign magnitudes."""
    v=start
    phase=0
    residues=[]
    for i,word in enumerate(words):
        if i==j:
            phase-=wedge(n,v)                # left E_n
            v=add(n,v)
        v=flight(v)
        for e in word:
            h=wedge(e,v)%(2*N)
            require(h%N!=0,"zero sampled coefficient")
            phase+=N*(h>N)
            residues.append(h)
            v=add(v,e)
    phase+=wedge(v,np)                      # right E_{-np}
    v=add(v,neg(np))
    return v,phase%(2*N),residues


def ordered_trial(N,m,j,rng):
    lab=labels(N)
    n=rng.choice(lab)
    np=rng.choice(lab)
    while True:
        v=rng.choice(lab)
        if nonzero(add(v,np),N) and nonzero(add(v,n),N):
            break
    # Rebase a genuine closed path starting outside the centered square.
    l=rng.choice([(1,0),(-1,0),(0,1),(1,-1),(-1,2)])
    start=add(v,scale(-N,l))
    current=start
    words=[]
    for i in range(m):
        if i==j:
            current=add(current,n)
        if i==m-1:
            target=add(start,np)
        else:
            target=rng.choice(lab)
            while i+1==j and not nonzero(add(target,n),N):
                target=rng.choice(lab)
        words.append(route(flight(current),target,N))
        current=target
    v0,p0,r0=evaluate(start,n,np,j,words,N)
    v1,p1,r1=evaluate(v,n,np,j,words,N)
    require(v0==start and [h%N for h in r0]==[h%N for h in r1],"closed lift and unchanged sine moduli")
    w=add(repeat(l,m),neg(l))
    require(v1==add(v,scale(N,w)),"null deck class")
    alias=N*(v[0]*w[1]+v[1]*w[0]+N*w[0]*w[1])
    require((p1+alias-p0)%(2*N)==0,"exact telescope with exterior products")
    require(alias%(2*N)==0,"T is identity mod two")
    return len(r0),sum(h!=k for h,k in zip(r0,r1))


def bare_pairs(N,m):
    """Solve the closed lifted equation directly, without Fourier approximation."""
    lab=labels(N)
    e1=repeat((1,0),m)
    e2=repeat((0,1),m)
    a,b,c,d=e1[0]-1,e2[0],e1[1],e2[1]-1
    det=a*d-b*c
    require(det<0,"hyperbolic resolvent")
    powers=[{n:repeat(n,j) for n in lab} for j in range(m+1)]
    count=zero_first=zero_second=0
    for j in range(m):
        for n in lab:
            x,y=powers[m-j][n]
            for np in lab:
                count+=1
                dx,dy=np[0]-x,np[1]-y
                vx,vy=d*dx-b*dy,a*dy-c*dx
                first=(np==(x,y))
                second=(n==powers[j][np])
                integer=(vx%det==0 and vy%det==0)
                require(integer==(first or second),"bare one-segment split")
                if not integer:
                    continue
                require(not (first and second),"no two-identity segment")
                v=(vx//det,vy//det)
                r=repeat(v,j)
                h=repeat(add(r,n),m-j)
                require(add(h,neg(np))==v,"direct closed endpoint")
                require((-wedge(n,r)+wedge(h,np))%(2*N)==0,"matching insertion phases")
                require((v==(0,0))==first and (add(r,n)==(0,0))==second,
                        "identity at prescribed segment")
                zero_first+=first
                zero_second+=second
    return count,zero_first,zero_second


def constants():
    # 141/100 < sqrt(2) < 71/50. Use e<11/4.
    lo,hi=F(141,100),F(71,50)
    require(lo**2<2<hi**2,"root bracket")
    lam_lo,lam_hi=3+2*lo,3+2*hi
    require(lam_hi*hi<9 and lam_hi+F(1,10)<6,"flight growth")
    require(1/lam_lo+F(1,10)<F(3,10) and
            1/(lam_lo-F(1,10))<F(3,10),"two-sided cone")
    require(F(3,10)*2+1<2 and F(3,10)*2<1,"supersolution")
    require(9*3*50*91<10**6 and F(11,4)**(18*9)<10**74,"Lie degree tail")
    require(-22*(6-4)+16*2==-12,"central exponent")
    require(-22+16*F(4,5)==F(-46,5),"two-segment exponent")
    require((8-F(1,7))*2*lo>22,"weighted hyperbolic drop")


def main():
    constants()
    rng=Random(1703)
    pairs=left=right=paths=jumps=negative=0
    for N in (3,5,7,9,11):
        for m in band(N):
            p,x,y=bare_pairs(N,m)
            pairs+=p
            left+=x
            right+=y
            for j in range(m):
                for _ in range(2):
                    a,b=ordered_trial(N,m,j,rng)
                    paths+=1
                    jumps+=a
                    negative+=b
    require(negative>0,"nonvacuous intermediate sine signs")
    print("PASS bare_pairs=%d first_identity=%d second_identity=%d "
          "closed_Lie_words=%d elementary_steps=%d changed_sine_signs=%d "
          "central_exponent=-12 all_nonzero_exponent=-46/5"
          %(pairs,left,right,paths,jumps,negative))


if __name__=="__main__":
    main()
