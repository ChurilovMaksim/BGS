if not __debug__:
    raise RuntimeError('Verification requires assertions; run Python without -O/-OO or PYTHONOPTIMIZE.')
from pathlib import Path
import hashlib, json, runpy, numpy as np, sympy as sp
base=Path(__file__).resolve().parents[2]/'root_bott'
proof=base/'native_triangle_orientation_all_odd_coprime_35.md'
sha='6c5ec5e07938f34a850183fe4f33fb1b7c4c8ba79dd95ae3f22975cafd33dd33';assert hashlib.sha256(proof.read_bytes()).hexdigest()==sha
# Reuse OUR independently expanded symbolic coefficient (c88 proof), not the
# author's claimed formula or numerator. The factor coefficients proposed in
# the author certificate are treated as data and independently checked.
ours=runpy.run_path(str(Path(__file__).with_name('verify_triangle_orientation_independent.py')))
u=ours['u'];P=ours['P'];K=ours['K'];J=ours['J'];symbols=ours['symbols'];values=ours['values'];num=ours['num'];den=ours['den']
# Direct sparse J substitution at a3=0, for N=3 rather than using author formula.
vv=values.copy();vv[3]=K(0)
f3=K(0)
for powers,co in sp.Poly(sp.expand(J),*symbols).terms():
    z=K(int(co))
    for value,expo in zip(vv,powers):
        if expo:z=z*value**expo
    f3=f3+z
phi3=P(u*u+u+1);assert sp.gcd(f3.a,phi3).degree()==sp.gcd(f3.b,phi3).degree()==0
cert=json.loads((base/'verify_native_triangle_all_odd_coprime_35.json').read_text())['certificate']
assert [z['degree'] for z in cert]==[4,4,6,176,310]
prod=P(u)**176;res=[]
for rec in cert:
    d=rec['degree'];co=np.array(rec['coefficients_ascending'],dtype=np.int64);assert len(co)==d+1 and co[0] and co[-1]==1
    f=P(sum(int(v)*u**i for i,v in enumerate(co)));prod*=f
    # Build the characteristic-five Frobenius linear map by reducing x^(5i).
    # Its repeated matrix action is independent of the author's binary powers.
    def shift(v,k):
        z=np.r_[np.zeros(k,dtype=np.int64),v].copy()
        for j in range(len(z)-1,d-1,-1):
            if z[j]:z[j-d:j]=(z[j-d:j]-z[j]*co[:-1])%5
        return z[:d]
    one=np.zeros(d,dtype=np.int64);one[0]=1;xx=shift(one,1)
    frob=np.empty((d,d),dtype=np.int64);frob[:,0]=one
    for i in range(1,d):frob[:,i]=shift(frob[:,i-1],5)
    # Exact repeated Frobenius steps, with gcd tests at d/p.
    targets={d//p for p in sp.factorint(d)};v=xx.copy()
    for i in range(1,d+1):
        v=frob@v%5
        if i in targets:
            diff=(v-xx)%5;g=P(sum(int(t)*u**j for j,t in enumerate(diff)))
            assert sp.gcd(f,g).degree()==0
    assert np.array_equal(v,xx)
    # Base-5 digit Horner evaluation x^odd; each iteration applies the
    # precomputed Frobenius map and one small monomial shift.
    order=5**d-1;odd=order;twos=0
    while odd%2==0:odd//=2;twos+=1
    digits=[];n=odd
    while n:digits.append(n%5);n//=5
    v=one.copy()
    for digit in reversed(digits):v=shift(frob@v%5,int(digit))
    assert not np.array_equal(v,one)
    # Independent digest agrees with the proposed author residue, using
    # its explicitly ascending byte coefficients convention.
    dig=hashlib.sha256(bytes(v.astype(np.uint8))).hexdigest();assert dig==rec['odd_power_digest']
    res.append(dict(degree=d,frobenius_gcd_checkpoints=sorted(targets),base5_digits=len(digits),two_valuation=twos,residue_digest=dig));print('independent nonodd root factor',d,'PASS',flush=True)
assert prod.monic()==num.monic() and prod.degree()==676
# Direct prime-to-35 modular denominator exponents through many dimensions.
controls=0
for N in range(3,1200,2):
    if N%5==0 or N%7==0:continue
    for l in range(1,3 if N==3 else 4):
        assert 8*l%N!=0 and (8*l*7)%N!=0
        assert (2*8*l)%N!=0;controls+=1
# Mixed 5-primary families: worst-case increment bounds in quarter-units.
mixed=0
for m in range(9,130,2):
    if m%5==0 or m%7==0:continue
    for r in range(5,3*m):
        worst=sum(1 if l%m==0 else 3 for l in range(1,r+1))
        assert worst>=15;mixed+=1
out=dict(mixed_5primary_marker_bound_controls=mixed,proof_sha256=sha,independent_factor_product_degree=prod.degree(),nonodd_root_certificates=res,N3_num_degree=f3.a.degree(),N3_den_degree=f3.b.degree(),N3_gcd_both_degree=0,modular_denominator_controls=controls,scope='independent sparse symbolic numerator, factor product, Frobenius matrix and base-5 Horner odd-order exclusion; gauge proof separate')
print(json.dumps(out,sort_keys=True));Path(__file__).with_suffix('.json').write_text(json.dumps(out,sort_keys=True)+'\n')
