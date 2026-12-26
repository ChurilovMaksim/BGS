"""Exact no-argument finite-field certificate of native hyperelliptic level monodromy.
All polynomial arithmetic is modulo 1009; no external inputs.
"""
import sympy as s
import json
from collections import defaultdict
def require(cond, message):
    if not cond:
        raise ArithmeticError(message)
p=1009
ii=469
require(ii*ii%p==p-1, 'ii*ii%p==p-1')
inv=lambda x: pow(int(x)%p,-1,p)
rat=lambda a,b=1:a*inv(b)%p
z=(-3+4*ii)*inv(5)%p
d=z*z%p
def lin(a,b):
    c=defaultdict(int)
    for q,v in a.items():c[q]+=v
    for q,v in b.items():c[q]+=v
    return {q:v%p for q,v in c.items() if v%p}
def times(a,b):
    c=defaultdict(int)
    for (u,v),s in a.items():
        for (r,w),t in b.items():c[(u+r,v+w)]+=s*t
    return {q:v%p for q,v in c.items() if v%p}
def scl(a,c):return {q:v*c%p for q,v in a.items() if v*c%p}
one={(0,0):1}
c7={(7,0):inv(2),(-7,0):inv(2)}
c1={(1,0):inv(2),(-1,0):inv(2)}
s1={(1,0):inv(2*ii),(-1,0):-inv(2*ii)%p}
r=times(lin(one,scl(c7,-1)),lin(one,c1))
A=lin(lin(c7,scl(r,inv(10))),lin(scl(times(r,s1),inv(100)),scl(one,-inv(10))))
B=scl(times(lin(one,c7),lin(one,scl(c1,-1))),inv(100))
a=lin(A,times(B,{(0,1):inv(2*z),(0,-1):z*inv(2)%p}))

x,E=s.symbols('x E')
def mp(f):
    return s.Poly(f,x,modulus=p)
def poly(g):
    return mp(sum(int(c)*x**(u+9) for (u,v),c in g.items() if v==0))
def ctr(F):
    return [int(c) for c in F.all_coeffs()]
def norm(M,energy):
    F=M.monic(); n=F.degree()
    require(s.gcd(F,F.diff()).degree()==0,'squarefree quotient')
    mat=s.zeros(n); y=energy%F
    for j in range(n):
        pol=(y*mp(x**j))%F
        for k in range(n): mat[k,j]=int(pol.nth(k))%p
    return s.Poly(mat.charpoly(E).as_expr(),E,modulus=p)

def fail_unless(condition,message):
    if not condition: raise ArithmeticError(message)
def main():
    expected_D=[[1,-244,-488,487,-449,0,0,448,-419,0,306,448,0,0,-449,183,488,-313,1],
                [1,-342,188,-91,-449,0,0,448,61,0,-174,448,0,0,-449,-248,-188,-215,1]]
    expected_V=[[1,485,-261,-319,482,-241,-378,-448,433,243,-8,-69,257,-28,-484,-478,-442,-445,-355],
                [1,-37,226,370,438,-124,246,154,-302,-49,-181,-218,414,-272,-470,-417,329,68,-383]]
    Vs=[];Ds=[]
    for i,sign in enumerate((1,-1)):
        F=poly(lin(A,scl(B,sign)))
        fail_unless(F.degree()==18 and F.nth(0)!=0,'two order-nine poles')
        D=mp(x*s.diff(F.as_expr(),x)-9*F.as_expr()).monic()
        fail_unless(D.degree()==18 and D.nth(0)!=0,'degree-18 finite derivative zeros')
        fail_unless(s.gcd(D,D.diff()).degree()==0,'finite derivative zeros simple')
        Y=(F*s.invert(mp(x**9),D))%D
        V=norm(D,Y)
        fail_unless(V.degree()==18 and s.gcd(V,V.diff()).degree()==0,
                    'eighteen distinct finite critical values')
        fail_unless(ctr(D)==expected_D[i] and ctr(V)==expected_V[i],
                    'exact critical residues')
        Ds.append(ctr(D));Vs.append(V)
    G=s.gcd(Vs[0],Vs[1]).monic()
    fail_unless(ctr(G)==[1,202,110],'only the two rail critical values shared')
    # B has double zeros at X=1 and X^7=-1, and no others.
    expected_B=mp(-(x**7+1)**2*(x-1)**2*x*inv(400))
    fail_unless(poly(B)==expected_B,'exact Laurent B divisor')
    Q=mp(x**7+1).exquo(mp(x+1)).monic()
    fail_unless(Q.degree()==6 and s.gcd(Q,Q.diff()).degree()==0,'six distinct nonrail crossings')
    Y=(poly(A)*s.invert(mp(x**9),Q))%Q
    V=norm(Q,Y)
    fail_unless(ctr(V)==[1,207,337,227,374,-376,-135],
                'exact nonrail cross-value residues')
    fail_unless(s.gcd(V,V.diff()).degree()==0,'distinct nonrail crossing values')
    fail_unless(all(s.gcd(V,W).degree()==0 for W in Vs),
                'nonrail crossings isolated from either critical family')
    print(json.dumps(dict(prime=p,D=Ds,V=[ctr(w) for w in Vs],shared=ctr(G),
                     Q=ctr(Q),cross_values=ctr(V)),sort_keys=True,separators=(',',':')))
    print('PASS degree-18 simple critical maps and six isolated double-zero cross-collisions')

if __name__=='__main__':
    main()
