"""Finite exact seam uniqueness and common port charge controls."""
from itertools import product

def require(test,label):
    if not test:raise RuntimeError(label)
def rotate(w,i):
    return w[i:]+w[:i]
def primitive(w):
    return all(rotate(w,i)!=w for i in range(1,len(w)))
def edges(w):
    return {(w[j],w[(j+1)%len(w)]) for j in range(len(w))}
count=0
for m,n in product((2,3,4),repeat=2):
    if m+n>7:continue
    for x,z in product(product(range(3),repeat=m),product(range(3),repeat=n)):
        if not (primitive(x) and primitive(z)):continue
        X,Z=edges(x),edges(z)
        for i,j in product(range(m),range(n)):
            if x[i]!=z[j]:continue
            u,v=rotate(x,i),rotate(z,j)
            if (u[0],u[1]) in Z or (v[-1],v[0]) in X:continue
            y=u+v
            require(primitive(y),'split-join y must be primitive')
            all_candidates=[]
            for r in range(m+n):
                w=rotate(y,r)
                if w[0]!=w[m]:continue
                for a,b in product(range(m),range(n)):
                    if w[:m]==rotate(x,a) and w[m:]==rotate(z,b):
                        all_candidates.append((r,a,b))
            require(all_candidates==[(0,i,j)],'exclusive adjacent seam unique')
            for P in ({0},{1},{0,2}):
                require(sum(a in P for a in x)+sum(a in P for a in z)==sum(a in P for a in y),'common port visits cancel')
            count+=1
print(f'{count} exact exclusive seam joins and port charge tests')
