"""Exact periodic Green-coordinate and winding-cover replay."""
from fractions import Fraction as Q
import random

W = (0, -1, 1, 6)
Wi = (6, 1, -1, 0)
I = (1, 0, 0, 1)

def mul(A,B):
    a,b,c,d=A
    e,f,g,h=B
    return (a*e+b*g,a*f+b*h,c*e+d*g,c*f+d*h)

def vec(A,x):
    a,b,c,d=A
    x,y=x
    return (a*x+b*y,c*x+d*y)

def require(condition,*context):
    if not condition:
        raise SystemExit(context)

get=random.Random(422214)
cases=covariances=blank=0
for m in range(3,25):
    wp=[I]
    for _ in range(m):
        wp.append(mul(wp[-1],W))
    a,b,c,d=wp[m]
    a-=1; d-=1
    det=a*d-b*c

    def label(x):
        e=sum(t*A[0] for t,A in zip(x,wp))
        f=sum(t*A[2] for t,A in zip(x,wp))
        return Q(d*e-b*f,det),Q(a*f-c*e,det)

    for x in [[0]*m,[1]+[0]*(m-1),[0]*(m-1)+[-1]]+[[get.randrange(-3,3) for _ in range(m)] for _ in range(60)]:
        u,v=label(x)
        initial_left=u+6*v
        p,q=initial_left,v
        w=[]
        for t in x:
            w.append(q)
            p,q=q,6*q-p-t
        require(p==initial_left and q==v,m,x,w)
        require(max(map(abs,w))<=Q(3,4),m,x,w)
        cases+=1
        for j in range(m):
            g,h=label(x[j:]+x[:j])
            require(h==w[j] and g+6*h==w[j-1],m,x,j)
            require((u-g).denominator==1 and (v-h).denominator==1,m,x,j)
            u,v=vec(Wi,(u,v))
            covariances+=1
            if max(abs(w[j-1]),abs(w[j]),abs(w[(j+1)%m]))<Q(1,8):
                require(x[j]==0,m,x,j)
                blank+=1
print(f"PASS {cases} exact word inversions, {covariances} cyclic cover coordinates, {blank} interior small-coordinate blanks")
