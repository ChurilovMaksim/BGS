"""Finite exact centering, cubic coloring and cyclic Gram mask controls for TRACE-751.

These test only stated finite identities, not the actual long-time primitive limit.
"""

def replay_dense_position_primitive_exact():
    from fractions import Fraction as Q
    import itertools

    def require(test, label):
        if not test: raise ArithmeticError(label)
    def tr(X): return tuple(zip(*X))
    def mm(X,Y): return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in tr(Y)) for row in X)
    def eye(n): return tuple(tuple(Q(x==y) for y in range(n)) for x in range(n))
    def scal(X,c): return tuple(tuple(z*c for z in row) for row in X)
    def sub(X,Y): return tuple(tuple(a-b for a,b in zip(x,y)) for x,y in zip(X,Y))
    def trace(X): return sum(X[k][k] for k in range(len(X)))/len(X)
    def frob(X,Y): return sum(a*b for xx,yy in zip(X,Y) for a,b in zip(xx,yy))/len(X)
    def proj(n,i): return tuple(tuple(Q(x==i and y==i) for y in range(n)) for x in range(n))
    def givens(a,b,c,s,n):
        X=[list(row) for row in eye(n)]
        X[a][a]=X[b][b]=c
        X[a][b]=-s
        X[b][a]=s
        return tuple(map(tuple,X))
    checks=0
    transposition_witnesses=0
    for n in (3,5,7,9):
        U=eye(n)
        for k in range(n-1):
            U=mm(U,givens(k,k+1,Q(3,5),Q(4,5),n))
        require(mm(tr(U),U)==eye(n),'orthogonality')
        P={0:eye(n)}
        for k in range(1,8):
            P[k]=mm(P[k-1],U);P[-k]=tr(P[k])
        a=[U[x][x]/n for x in range(n)]
        A=[sub(mm(proj(n,x),tr(U)),scal(eye(n),a[x])) for x in range(n)]
        for m in range(0,7):
            z=trace(P[m+1])
            for x in range(n):
                require(trace(mm(P[m+1],A[x]))==P[m][x][x]/n-a[x]*z,'marked rank-one reading')
                checks+=1
        for j in range(-4,5):
            row=[]
            Gamma=tuple(tuple(Q(((2*x+3*y)%7)-2,1+x+2*y) for y in range(n)) for x in range(n))
            for x,y in itertools.product(range(n),repeat=2):
                readout=frob(A[x],mm(mm(P[j],A[y]),P[-j]))
                require(readout==P[j][x][y]**2/n-a[x]*a[y],'centered physical transfer')
                row.append(Gamma[x][y]*(readout+a[x]*a[y]))
                checks+=1
            T=tuple(tuple(u*u for u in row_) for row_ in P[j])
            require(sum(row)==trace(mm(tr(Gamma),T)),'oriented mask contraction')
            if sum(row)!=trace(mm(Gamma,T)):
                transposition_witnesses+=1
            checks+=1
    require(transposition_witnesses>0,'nontrivial transpose control')
    print('exact dense-position centering checks:',checks,'transpose witnesses:',transposition_witnesses)


def replay_position_coloring_exact():
    from itertools import product

    def require(test, label):
        if not test: raise ArithmeticError(label)
    def mul(a,b):
        v=0
        while b:
            if b&1:v^=a
            a<<=1
            if a&8:a^=11
            b>>=1
        return v
    N=7
    A=tuple(tuple((3*i+5*j+i*j)%13-6 for j in range(N)) for i in range(N))
    T=sum(map(sum,A)); D=sum(A[x][x] for x in range(N))
    w2=sum((A[x][y]+A[y][x])**2 for x in range(N) for y in range(x+1,N))+D*D
    n=len(range(8))**4
    for d in (1,2,3):
        q=1<<d
        total=0
        for p in product(range(8),repeat=4):
            colors=[(mul(mul(mul(p[3],x)^p[2],x)^p[1],x)^p[0])&(q-1) for x in range(N)]
            bins=[0]*q
            for x,y in product(range(N),repeat=2):
                bins[colors[x]^colors[y]]+=A[x][y]
            require(sum(bins)==T,'partition')
            total+=sum((q*z-T)**2 for z in bins)
        require(total==n*q*(q-1)*w2,'exact centered bin covariance')
    print('dense coloring identity: 12288 cubic tests for q=2,4,8')


def replay_position_window_gram_exact():
    def require(test, label):
        if not test: raise ArithmeticError(label)
    count=0
    for N in range(3,60,2):
        for L in range(1,N//2+1):
            intervals=[sum(1<<((y+j)%N) for j in range(L)) for y in range(N)]
            for x in range(N):
                row=0
                for y in range(N):
                    d=min((x-y)%N,(y-x)%N)
                    expr=(intervals[x]&intervals[y]).bit_count()
                    require(expr==max(0,L-d),'cyclic overlap')
                    row+=expr;count+=1
                require(row==L*L,'spatial mean ℓ/N after division by ℓ')
            # PSD quadratic identity after integer scaling by L, for a signed test.
            b=[(13*x-7*x*x)%19-9 for x in range(N)]
            lhs=sum(b[x]*b[y]*(intervals[x]&intervals[y]).bit_count()
                    for x in range(N) for y in range(N))
            rhs=sum(sum(b[x] for x in range(N) if intervals[x]&(1<<y))**2 for y in range(N))
            require(lhs==rhs and lhs>=0,'positive Gram on signed test')
    print('exact cyclic position overlap entries:',count)


if __name__ == "__main__":
    replay_dense_position_primitive_exact()
    replay_position_coloring_exact()
    replay_position_window_gram_exact()
