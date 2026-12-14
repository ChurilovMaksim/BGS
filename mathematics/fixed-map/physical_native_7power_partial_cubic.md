# Third-order partial seven-power energy with quartic chronological error

**BGS-TRACE-744.** Analytic chronological bounds with exact finite guards.
This is not a full-band claim. Keep [TRACE-743's notation](physical_native_7power_partial_quadrature.md):
N=7^n, n>=3, m=3sN/49 with 22<=s<=27, t=Nτ, κ=|t|√N,
d=n+1, H=bare-phase-corrected normalized trace. All Schatten norms are
normalized; D_v denotes the terminal bare dilation. This argument uses
the six signed curvatures in TRACE-743, *including incomplete tails*.
It does not require a common sign for cubic trace terms.

## 1. Quartic error of a third-order ordered product

Consider an arbitrary finite ordered product P of exp(B_j) with anti-Hermitian
B_j. For each contiguous subinterval I of length L use the homogeneous
Taylor terms in the common scaling parameter at 1:
X=sum B_j, Y=(1/2)sum_{i<j}[B_i,B_j], Z=X²/2+Y, C=true ordered cubic.
Write Q2=1+X+Z, Q3=Q2+C, R=P-Q3, E=P-Q2 for this interval.
Assume for every such I that
  ‖X‖₄ ≤ D, ‖Y‖₂ ≤ D², D²=z L/m,
with m the full length and z>=0. Then
  ‖P-Q3‖₁ ≤ 49 z².
No operator norm smallness of X or Y is required.

Proof. Use a binary tree with left child length floor(L/2); split only L≥2.
Let p=D_left, q=D_right, D²=p²+q², p≤q. The sums over the tree of D³
and D⁴ including the root and leaves are ≤3.8 D_root³ and 2 D_root⁴.
Indeed α=left fraction belongs to [1/3,1/2], and
α^(3/2)+(1−α)^(3/2)<1−1/3.8. For the square-of-length estimate, induction
shows that the full sum of squared lengths is 2m²−m plus the number of
odd internal nodes, hence ≤2m².

Compare P to the unitary W=e^X e^Y. At a join abbreviate A=X_L, B=X_R,
F=Y_L, G=Y_R, J=[A,B]/2. Then Y=F+G+J. In S_{4/3}:
* Move e^F past e^B in W_L W_R, costing at most 2 p² q by Duhamel and
  Hölder.
* Replace e^A e^B by e^(A+B) e^J for at most (2p/3+4q/3)pq. Indeed
  V(r)=e^(-r(A+B)) e^(rA) e^(rB) has right logarithmic derivative
  V'V*=∫_0^r Ad(e^(-r(A+B)) e^(uA))[A,B] du. Compare with r[A,B],
  the generator of e^(r²J). For K=[A,B], the integrand minus K has
  norm ≤2[(r−u)(p+q)+u q]‖K‖₂. To see this split off e^(-(r−u)(A+B))
  and differentiate Ad(e^(-u(A+B)) e^(uA)) K: the A contributions
  cancel, leaving the commutator of −B with Ad(e^(uA))K inside
  unitary conjugation. Integrate 0≤u≤r≤1 and use ‖K‖₂≤2pq.
* Replace e^F e^G by e^(F+G), then e^J e^(F+G) by e^(J+F+G), costing
  respectively ≤√2 p²q and ≤√2 pq D. For anti-Hermitian U,V, the
  defect e^U e^V−e^(U+V) has S₁ norm ≤‖U‖₂‖V‖₂ by the integrated
  commutator, and S₂ norm ≤2 min(‖U‖₂,‖V‖₂) by unitary Lipschitz;
  interpolate with equal weights.
The total is at most (1+3√2)D³/2: bound pq≤D²/2 and maximize
(8/3+√2)p+4q/3 with p≤q at p=q. Unitary telescoping, with W=P on
singletons, gives ‖P−W‖_{4/3}≤10D³ on every subtree.

Now ‖W−Q2‖_{4/3}≤(1/6+1+1)D³ by separate scalar exponential Taylor
estimates and the mixed term (e^X−1)(e^Y−1); use
|e^(iy)−1−iy|≤min(y²/2,2|y|)≤|y|^(3/2).
Thus ‖E‖_{4/3}≤(73/6)D³. Interpolating P−W against its op bound 2,
‖P−1‖₄≤(1+√2+40^(1/3))D<6D,
‖P−1−X‖₂≤(3/2+200^(1/3))D²<7.5D².
Here ‖e^Y−1‖₄≤√2 D follows by interpolation. Non-strict versions apply
when D=0. At the next join the exact identity
  R_I=R_L+R_R+E_L(P_R−1)+Z_L(P_R−1−X_R)+X_L E_R
follows by subtracting the degree ≤3 terms. By Hölder the last three
terms have total trace norm ≤
  (73/6)(6p³q+pq³)+(3/2)(7.5)p²q²
  ≤ [(73/6)·7+(3/2)·7.5]D⁴/4.
The singleton error is ≤D⁴/24. Summing proves the bound 49 z².

## 2. Direct pair collision control on the literal seven-power support

Use the split unit action (a,b)→(ua,u^(-1)b) and the literal 32 labels.
After removing 7-content from either primitive or dominant labels both
coordinates are units. The sums of absolute coefficients over the primitive
and dominant labels are at most b₀=.251, c₀=.9 respectively (ordinary
modulus, not Gaussian L1). Let T_P=3P/7 for P a positive power of seven.
The orders of u and u² modulo P both equal T_P. Set
  f(x,y)=√(2(1+x)(5/6+2y)),  v=s/7,
  Z_s=(3s/49)[b₀² f(v,v)+2b₀c₀ f(v,s)+c₀² f(s,s)].
For s=22,...,27, respectively, Z_s is bounded above by
  B_s=62,68,74,80,86,93.
Then §1 applies with z=B_s κ²√d to B_j=it A_j, A_j=M^j A M^(-j).

Proof. For one ordered pair of labels reorder the names (and associated
dates) so their 7-orders are p≤q in {0,1}. Write P=N/7^p, R=N/7^q,
h=7^(q−p), and e=log_7 R. Work after stripping the two contents.
At dates i,j in the interval of length L let (a,b) mod P, (x,y) mod R be
the rotated primitive split labels. Write A=ab, B=xy, invariant units
in their respective rings. Given output
  (U,V)=(a+h x,b+h y) mod P
one obtains
  g(x)=V x²+[(A−UV−h²B)/h]x+B U=0 mod R
by expanding (U−hx)(V−hB/x)=A. The bracket is well-defined mod R
on outputs actually attained. At the chosen pair
  g'(x)=b x−a y mod R.
Set ν=min(v7(g'(x)),e). All roots of g mod R lie in at most two classes
mod R/7^ν. Indeed for another root x+w,
  w(g'(x)+Vw)=0 mod R.
Unless w=0 mod R/7^ν, one has l=v7(w)<e−ν and hence v7(V)+l=ν;
the resulting condition Vw≡−g'(x) mod 7^(e−l) determines a single
other class of w mod 7^(e−ν). The assertion is automatic if ν=e.

Since a unit coordinate specifies a clock mod the corresponding period,
the number of date pairs giving this output is ≤
  2(1+L/T_P)(1+7^ν L/T_R).
Indeed each admissible x-class restricts j, and for each j the coordinate
a=U−h x prescribes i modulo T_P. For ν=e use the trivial L choices
for j, still within the displayed bound. For fixed i, ν≥k is equivalent
to one condition on (u²)^j modulo 7^k; it has at most 1+L/T_(7^k)
solutions. The mean of 7^ν over j is thus at most
  1+sum_{k=1}^e 6·7^(k−1)(1/L+1/T_(7^k))=1+2e+(R−1)/L.
Orthogonality of Weyls, or just the sum of squared output multiplicities,
bounds the S₂ norm of the pair sum (arbitrary weights of modulus ≤1,
including ordered restrictions) by
  L √[2(1+m/T_P)(10/3+(1+2e)m/T_R)].
Because d≥4, e≤n, this is ≤ L√d f(m/T_P,m/T_R).
Apply to X² and Y (the factor 1/2 in Y absorbs both commutator terms);
multiply by t² and sum with the label weights. For a primitive clock
m/T_N=v; for a dominant clock m/T_(N/7)=s. This gives the claimed z
since ‖X‖₄²=‖X²‖₂ and t² m=κ²(3s/49).

## 3. The actual cubic contribution at a partial clock

Let Q=N/7, m=s T_Q. With normalized trace,
  |tr(C D_v)|≤ κ³(3s/49) s²/21
    · [b₀³/√7 + 3 c₀ b₀² + 49 c₀³/√N].
Here D_v denotes the terminal dilation, not the earlier scalar parameter v.
This estimate does not assume that cubic terms are imaginary or cancel.

Expand the homogeneous cubic using three labeled dates and a factor 1/6,
sorting their product chronologically. Ties are counted by the exponential
multiplicities. The affine trace vanishes unless the sum of the three
labels is 0 mod Q and otherwise has modulus 1/7. In any triple of labels,
anchor one date (m choices), and rotate the support relation back by
that date. If the other two labels are primitive, let (a,b) denote the
anchor coordinates, (x,q₂/x) the second, and force the third to be
(−a−x,−b−q₂/x), of product q₃. Necessarily
  b x²+(ab+q₂−q₃)x+a q₂=0 mod Q.
For all primitive labels this gives ≤2√Q roots: the leading coefficient
is a unit and a square congruence modulo an odd prime power L has at
most 2√L solutions, by valuation and lifting (including zero). Each
root gives ≤s² date pairs from the period T_Q. For one dominant label,
choose it as anchor. Then q₂≡q₃ mod 7 is necessary, and dividing by 7
leaves a unit leading coefficient mod Q/7. There are ≤2√(7Q) roots
mod Q. Two dominant and one primitive is impossible modulo 7. For three
dominant labels reduce all by 7, working modulo Q/7; the reduced
products all equal the same unit g, so the discriminant is −3g², a
unit, giving ≤2 roots with ≤(7s)² date pairs each. Combining these
counts with |t|³ m/(6·7) proves the bound. The conclusion is uniform
O(κ³) instead of O(κ³√d).

## 4. Finite consequence at the literal coupling

Put K_s=(|H|²)''(0)/(N m²), obtained from the incomplete signed quadratic
calculation. The needed inputs for all n≥3 are
  sign K_s = (−,−,+,+,−,−), |K_s|(3s/49)^2/2 > .0005,
  sum_s w_s K_s (3s/49)²/2 < −.01263,  w_s=16(1−4|3s/49−3/2|)^2,
  |H''(0)|/(N m²) < 6.638, H(0)=1/7, H'(0)=0.
No inference is made by counting incomplete primitive periods as complete.

For literal τ=10^−80 and 3≤n≤59, κ<6.183·10^−6=:k. In §3, after dividing
by κ² the terms proportional to κ and κ/√N=|τ| N are increasing with n;
at n=59 the bracketed coefficient times (3s/49)s²/21 is <11.
Therefore with E_s=11k+49·60·B_s² k²,
  |H−H(0)−τ²H''(0)/2|≤E_s κ²,  |H−H(0)|≤11 κ²,
  ||H|²−1/49−K_s(3s/49)²κ²/2| ≤ [(2/7)E_s+121k²]κ².
The bracket is <.000298 at each clock and its w_s-weighted sum <.009.
Thus the individual six signs persist and the total weighted change
is <−.00363 κ². This compares only six selected clock terms to their
bare values, not the full weighted sum and not the fixed-coupling limit.
For arbitrary n the same argument gives uniform complex Taylor error
O(κ³+κ⁴d) under these support hypotheses; the constants at n=59 do
not assert validity of the signed conclusion at n=60 or beyond.

The [exact arithmetic replay](../../computations/verification/replay_native_partial_7power_cubic.py)
checks finite pair and triangle congruences, the local norm constants and
outward error budgets. It does not formalize the operator inequalities.
