"""Refine exact finite dark two-switch sign into same/change coarse physical residues."""
from fractions import Fraction as F
import contextlib,io
with contextlib.redirect_stdout(io.StringIO()):
    import replay_native_41_dark_two_switch_leading as leading
    import replay_native_41_dark_two_switch_certified as certified
raw, edges, samer = leading.raw, leading.edges, leading.samer
coeff, partners = leading.coeff, leading.partners
add, mul, scale = leading.add, leading.mul, leading.scale
p, T, s, a2 = certified.p, certified.T, certified.s, certified.a2
bound, exp_enclosure = certified.bound, certified.exp_enclosure
cross=same=(0,0)
for w in raw:
    l,b,_,_=w
    Z=mul(coeff(l,b),coeff(-l,-b))
    cross=add(cross,scale(-(len(edges[w])-len(samer[w])),Z))
    same=add(same,scale(-len(samer[w]),Z))
    for l2,b2,*_ in partners[w]:
        same=add(same,scale(13*p*len(samer[w]),mul(coeff(l,b),coeff(l2,b2))))
if cross!=(-7925304600,0) or same!=(108944361120,0):raise ArithmeticError('integer sums')
m=13*T
err_bound=bound(13)[2]
u,v=exp_enclosure(-(m-2)*s*s*a2/2)
# Reuse an independent upper on the tiny replacement contribution for the split
# (the largest prefactor is <2; using 2*m*(s a)^3/6 charges it once more).
extra=2*m*(s*F(593,500))**3/6
centers=[F(92948977560330593592049,10**24),-F(1277713285249305468319309,10**24)]
for pair,C in zip((cross,same),centers):
    t=-m*s*s*F(pair[0],2*p*p*4000**2)
    if max(abs(t*u-C),abs(t*v-C))+err_bound+extra >= F(2,10**22):
       raise ArithmeticError('strict split disk')
print('k13 phase-changing switch real center +0.092948977560330593592049, complex radius <2e-22')
print('k13 phase-preserving switch real center -1.277713285249305468319309, complex radius <2e-22')
