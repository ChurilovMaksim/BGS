"""Finite independent search for causal Cayley mountain exceptions."""
if not __debug__:
    raise RuntimeError("Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.")

from itertools import product
from collections import Counter
import cmath


def data(up, down, mid, start, end):
    d=dict()
    word=[]
    def emit(a,k):
        for _ in range(abs(k)):
            t=(a, 1 if k>0 else -1)
            if word and word[-1]==(a,-t[1]): word.pop()
            else: word.append(t)
    h=start;emit(0,start)
    for n in up:
        emit(1,1); d[h]=d.get(h,0)+1
        emit(0,n); h+=n
    emit(1,1); d[h]=d.get(h,0)+1;emit(0,mid);h+=mid
    for n in down:
        emit(1,-1); d[h]=d.get(h,0)-1
        emit(0,n); h+=n
    emit(1,-1); d[h]=d.get(h,0)-1
    emit(0,end);h+=end
    return h,all(x==0 for x in d.values()),len(word)==0


def main():
    test=surv=0;badmut=0
    for u in range(1,5):
        for d in range(1,5):
            for up in product(range(3),repeat=u-1):
                for raw in product(range(3),repeat=d-1):
                    down=tuple(-v for v in raw)
                    for mid in range(-2,3):
                        # For each possible outside monomial choose net cat zero.
                        a=1; b=-a-sum(up)-sum(down)-mid
                        net,bal,ident=data(up,down,mid,a,b)
                        assert net==0 and bal==ident
                        surv+=int(bal)
                        test+=1
                        if u==d==3:
                            _,bal2,id2=data(up,tuple(reversed(raw)),mid,a,-a-sum(up)-sum(raw)-mid)
                            badmut+=int(bal2 and not id2)
    assert (test,surv)==(8000,40)
    # Dropping ordered increments allows a neutral non-free word.
    witness=data((1,), (1,), -1, 0, -1)
    assert witness==(0,True,False)
    eps=.07
    checks=0
    for u in (.99,.9999,.9999999):
        for k in range(251):
            lam=cmath.exp(2j*cmath.pi*(k+.017)/251)
            if abs(1+lam)<eps:continue
            cay=lambda l: 1j*(1-l)/(1+l)
            assert abs(cay(lam)-cay(u*lam))<=4*(1-u)/eps**2
            assert cay(u*lam).imag>0
            checks+=1
    print(f"PASS: {test} independent zero-cat-charge ordered words, {surv} balanced all freely trivial, "
          "unoriented neutral nonidentity commutator witnessed; "
          f"{checks} good-chart radius/cut checks.")
if __name__=="__main__": main()
