"""Finite exact cyclic wrong-translation interval incidence."""
from itertools import product
def need(test):
    if not test: raise ArithmeticError("wrong-arc overlap proof")
checks=0
def maxrun(ind):
    r=s=0
    for v in ind:
        r=r+1 if v else 0
        s=max(r,s)
    return s
for m in (39,58,77):
    arcs=(list(range(0,m//3)),list(range(m//3,2*m//3)),list(range(2*m//3,m)))
    offsets=(0, m//4, m//2)
    B=min(map(len,arcs))
    for g0,g,j in product(range(m),(1,3,5),range(m)):
        keep={(g0+g+t)%m for t in range(m-g)}
        for sig in (-1,1):
            # In reversed orientation, keep is shifted to the target grid.
            allowed={(q+(j if sig<0 else 0))%m for q in keep}
            newoff=(sig*j)%m
            possible=[maxrun([i in allowed for i in arc]) for d,arc in zip(offsets,arcs) if d!=newoff]
            need(max(possible)>= (B-g)//2)
            checks+=1
print(f'exact finite wrong-translation interval checks: {checks}')
