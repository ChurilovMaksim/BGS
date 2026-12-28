from pathlib import Path
from itertools import permutations
import ast, sys, re
def require(ok, message):
    if not ok:
        raise RuntimeError(message)
src=Path(sys.argv[1]).read_text()
cand=Path(sys.argv[2]).read_text()
P=ast.literal_eval(src.split('def exactPoints : List (AB × AB) :=',1)[1].split('def moments',1)[0].strip())
Aexact=ast.literal_eval(cand.split('private def momentsExact : Array (Array AB) :=',1)[1].split('private theorem moments_exact',1)[0].strip().replace('#[','['))
Dexact=ast.literal_eval(cand.split('private def dpExact : List AB :=',1)[1].split('private def prefixDP',1)[0].strip())
det=int(re.search(r'def detNum : Int := (\d+)',src)[1])
def ad(a,b): return (a[0]+b[0],a[1]+b[1])
def mu(a,b): return (a[0]*b[0]+2*a[1]*b[1],a[0]*b[1]+a[1]*b[0])
def pw(a,n):
    # Independent exponentiation by squaring.
    r=(1,0)
    while n:
        if n&1:r=mu(r,a)
        a=mu(a,a)
        n//=2
    return r
A=[[ad(pw(x,j+1),pw(y,j+1)) for j in range(8)] for x,y in P]
require(A==Aexact,'moment matrix differs')
checked_terms=0
for m in range(256):
    cols=[j for j in range(8) if m>>j&1]
    r=(0,0)
    for p in permutations(cols):
        term=(1,0)
        for i,j in enumerate(p):term=mu(term,A[i][j])
        sign=(-1)**sum(p[i]>p[j] for i in range(len(p)) for j in range(i+1,len(p)))
        r=ad(r,(sign*term[0],sign*term[1]))
        checked_terms+=1
    require(r==Dexact[m],f'Leibniz minor differs at mask {m}')
require(Dexact[-1]==(det,0),'final determinant differs')
require(len(Dexact)==256,'unexpected table length')
print(f'PASS exact 64 moments; all 256 minors including empty determinant; {checked_terms} independent signed permutation terms; final (detNum,0)')
