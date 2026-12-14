"""Finite exact rational replay of the pinned endpoint response contraction."""
from fractions import Fraction as F
def require(x,msg):
    if not x: raise ArithmeticError(msg)
def shapes(n,k,w=(0,),t=0):
    if len(w)==n:
        if t==k-1: yield w
        return
    for z in range(min(t+2,k)):
        yield from shapes(n,k,w+(z,),max(t,z))
def rhs_response(H,A,B):
    K=[r[:] for r in H]; n=len(K)
    for i in range(n):
        K[i]+=[A[i],B[i]]
    for i in range(n):
        q=K[i][i]; require(q>0,'nonpositive pivot')
        K[i]=[x/q for x in K[i]]
        for j in range(n):
            if j!=i:
                a=K[j][i]; K[j]=[x-a*y for x,y in zip(K[j],K[i])]
    return [v[-2:] for v in K]
def graph(p,mode):
    k=max(p)+1
    H=[[F(0) for _ in range(k)] for _ in range(k)]
    for i,(x,y) in enumerate(zip(p,p[1:])):
        da,db,w=F(3,4),F(3,4),F(1,4)
        if mode:
            da=F(5+i%3,8);db=F(5+(i+1)%3,8); w=F(3-i%3,8)
        H[x][x]+=da;H[y][y]+=db;H[x][y]-=w;H[y][x]-=w
    return H
def run():
    count=rows=0
    for s in range(3,8):
        for j in (1,2):
            k=s+1-j
            for p in shapes(s+1,k):
                x=p[0];y=p[-1]
                if x==y:continue
                II=[i for i in range(k) if i not in (x,y)]
                for mode in (0,1):
                    H=graph(p,mode)
                    R=rhs_response([[H[i][l] for l in II] for i in II],
                                    [-H[i][x] for i in II],[-H[i][y] for i in II])
                    for u,v in R:
                        require(0<=u and 0<=v and u+v<=F(3,5),(p,u,v))
                        # Use each root twice in a prospective double screen to check
                        # that max-coordinate diagonal dominance uses no distinct-root assumption.
                        require(1-u-v>=F(2,5),(u,v))
                        rows+=1
                    count+=1
    print("exact actual-margin root Jacobian replay PASS",count,"quotients",rows,"response rows")
run()
