"""Finite exact crossing/monodromy control with repeated ordered lifts."""
from fractions import Fraction as F

def require(v,label):
    if not v:raise RuntimeError(label)
def saw(x):
    s=x-x//1
    return min(s,1-s)
def model(N,offs):
    d=len(offs); mu=F(N,d); eps=F(1,10)
    lift=lambda j:offs[j%d]+j//d
    value=lambda j,x:mu*x+lift(j)+eps*saw(x)
    def root(j,level):
        w=level-lift(j); shift=w//mu; t=w-shift*mu
        s=t/(mu+eps) if t<=(mu+eps)/2 else (t-eps)/(mu-eps)
        return shift+s
    def integral(a,b):
        if a>b:raise RuntimeError('backwards interval')
        knots=[a]+[F(i,2) for i in range((2*a)//1+1,(2*b)//1+1) if F(i,2)<b]+[b]
        return sum((y-x)*(mu+eps if ((x+y)//1)%2==0 else mu-eps)
                   for x,y in zip(knots,knots[1:]))
    count=0
    for level in (F(0),F(1,17),F(3,8),F(15,16)):
        roots=[j for j in range(-N-d,N+d) if 0<=root(j,level)<1]
        require(len(roots)==N,'degree with multiplicity')
        for j in roots:
            x=root(j,level)
            require(value(j,x)==level,'root equation')
            require(value(j,x+1)==value(j+N,x),'monodromy')
            for k in (1,2,3):
                y=root(j-k,level)
                require(y>=x,'ordered crossing')
                require(value(j,x)-value(j-k,x)==integral(x,y),'neighbor coarea gap')
                count+=1
    return count
if __name__=="__main__":
    count=model(7,[F(j,4) for j in range(4)])+model(19,[F(j,10) for j in range(10)])+model(6,[F(0),F(0),F(1,2),F(1,2)])
    print(f'{count} exact ordered crossing integral and monodromy cases')
