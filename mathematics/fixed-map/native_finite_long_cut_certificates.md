# A finite signed long-return diagnostic for the 41-dimensional map (BGS-TRACE-992)

## Statement and boundary

Set N=41 and use the original zero-character fixed-coupling propagator U_N
with tau=10^-80. On the four-fold space put V_1=U⊗bar(U)⊗I⊗I,
V_2=I⊗I⊗U⊗bar(U), and W=V_1 V_2. The sensor D projects onto the union of
the direct and crossed position matches; its rank is 41·81=3321. Let
D_j=W^(-j) D W^j and P_h=(I−D_(h−1))⋯(I−D_0). The ordered interval
[0,39] is divided into five blocks of length 8. Write P_[a,b) for the
same time-ordered product restricted to that block.

For a commuting terminal X define the signed connected cut
Delta(X)=Tr X[(I−P_40)−sum_{a=0}^4(I−P_[8a,8a+8))].
Define Delta_short as the exact resolvent contribution of cross-block
lags 1,...,4, not as the difference of two separately truncated
inverses. Define Delta_long=Delta−Delta_short. Every reported number is
this finite thresholded cut statistic, not the complete unmarked V_N,
the original CUE comparison, the full long signed complement at
Heisenberg scale, or a claim about a sequence of N.

For q=21 and integer base centers 51 and 72 define F_i(z)=sum_m a_i(m) z^m.
Two terminal conventions are kept separate:
  X_trans=F_1(V_1)F_2(V_2)(V_1^q+V_2^q),
  X_full=F_1(V_1)F_2(V_2)(1−V_1^q)(1−V_2^q).
For the rational base a_i(b_i+s)=s(9−|s|)/240 on |s|≤8, the
real long transverse cut belongs to [8.987799598186,8.987799605081].
For the explicit smooth cubic-tail base with L=41/4 and |s|≤10,
the real long cut belongs to [1017.36,1227.35] for X_trans and
[−2455.04,−2035.14] for X_full, raw before N^-4. The window shapes
and their normalizations are different, so these magnitudes must
not be compared without specifying the terminal.

## Exact reduction

Let C_j embed the marked sensor at time j by W^(-j), C be the
column synthesis operator, Γ=I+lower(C*C), and G=Γ^(-1). Here lower
means strictly lower time blocks. Write Γ_B for the block-diagonal
pinch and G_B for its inverse. Chronological multiplication gives the
connected operator C(G−G_B)C*. Both inverses have norm at most two,
since Re Γ=(I+C*C)/2 and the same statement holds on every block.
With E_short the entries of Γ−Γ_B of time difference 1,...,4,
  Delta_short=−Tr X C G E_short G_B C*.
The unmatched entries are not evaluated using a different inverse.

At zero coupling, the two-replica bare dynamics have period five.
On the 81-dimensional uniform origin fiber, put C_s=D W_0^s D
(compressed to that fiber), and G(z)=sum G_j z^j. The exact
recurrence is G(z)=(1−z^5)(I+C_1 z+⋯+C_4 z^4)^(-1).
For K_s=D X W_0^(-s)D compressed to this fiber,
the isolated/full trace is sum_{s=0}^{H−1}(H−s)tr(G_s K_s).
For a crossing index pair i>j, i−j≤4, let
A_{iu}=sum_{k>=i,k−i≡u}G_(k−i), and
B_{jv}=sum_{ℓ≤j,ℓ in j's block,j−ℓ≡v}G_(j−ℓ).
Its short contribution is
  −sum_{u,v mod5}tr(A_{iu} C_(i−j) B_{jv} K_(i−j+u+v)).
There are 40 crossing entries and 5300 ungrouped trace chains.
The five K_s are the only terminal-dependent matrices; group once
to get a universal 5×5 bare monomial table.

Every nonuniform fiber has Γ=(I−z^5)^(-1) and short cross blocks zero.
Its bare long coefficient is min(40,5)−5 min(8,5)=−20 times the
nonuniform terminal trace. The bare full table offdiagonal is
−4 if both residues are nonzero and −804 if one is zero. Indeed
the uniform compressed monomial and all five shifted copies agree
with the rank-one invariant direct contraction for distinct residues,
by the exact chirp origin sum. On that line G=I−Z, and the short term
vanishes because the full left factor is supported at time 39 and
the isolated right factor at block starts, with no eligible short edge.
The one-scalar nonuniform trace is 40 by the unit quadratic Gauss sum
and shared-label subtraction; both distinct nonzero residues give zero.
The two-scalar case has nonuniform trace 3240.
Consequently subtracting the additive matrix −4−800(1_{p=0}+1_{p'=0})
reduces every bilinear terminal contraction of two zero-sum residue
vectors to five diagonal entries. The full contrast gives zero residue
sums even for non-odd base cutoffs, provided clipping takes place
before the common shifts. The positive transverse sum does not
have that property for a general asymmetric cutoff.

## Reproducible interval and fixed-coupling transfer

The bare canonical position chirp phases are certified through exact
modular completion of squares (same coefficients as TRACE-990).
Machin/Taylor enclosures of the roots of unity and Gaussian-integer
fixed-point products enclose the 81×81 relative blocks.
A rational inverse approximation is checked through its exact residual.
The exact inverse bound of two converts the residual into the
entry-block error used in trace-product telescoping. The certified
universal table thus has half-width at most 3.2282·10^-6; its
offdiagonal values are also given by the exact invariant-line argument.

For the smooth truncation use η(t)=exp(−1/t) for t>0 and 0 otherwise,
χ(u)=η(2−u)/(η(2−u)+η(u−1)) on [1,2], equal to one below 1 and
zero above 2, and Ψ(x)=int_0^∞(1−χ(u))u^-3 sin(2πxu)du.
The sampled directed quadrature proves the centered residues
c_1 in [0.2590171095719047,0.2672591283694557] and
c_2 in [0.1265981567432256,0.1348298581454318] (use outward
rounded endpoints in the machine check), with c=(0,c_1,c_2,−c_2,−c_1).
The two anchor shifts and q=21 are applied as cyclic rotations.
Multiplying signed products and certified table entries gives both
strict signs. No spectral fitting is used.

For transfer to literal tau, put δ=||W−W_0||≤328·10^-80.
For any h, ||C−C_0||_HS≤(h−1)δ sqrt(h rank D),
||Γ−Γ_0||≤h(h−1)δ/2, and the same bound holds for the pinch.
The short cross error is ≤r(r+1)δ/2 in operator norm; telescoping
the two inverses and the synthesis operators bounds the short
trace difference. For each whole-time or isolated-block trace,
||P_h−P_{h,0}||≤h(h−1)δ and rank(I−P_h)≤h rank D;
the difference of the two defects has rank at most twice this.
Terminal perturbation uses the UNREDUCED absolute number and first
moment of the physical clock coefficients, not the smaller
period-five bare reductions. The independently reconstructed generic telescoping bound gives
transfer corrections <1.021·10^-67 (rational transverse) and
<1.227·10^-65 (smooth clipped terminals). The sharper rational
radius 2.721·10^-69 recorded historically is not re-established by
this generic estimate; all original printed intervals and signs
hold with the conservative radius. The common sign of the physical
phase-conjugation symmetry makes the scalar real; the intervals
already certify its real part without requiring that symmetry.

## Optional all-integer comparison only

If the cubic weights are sampled over all integer clocks without
the positive-time requirement, every nonzero sample j/5 of the
sampled Fourier profile and its aliases lies on the exact cubic
tail since L/5=41/20>2. Poisson and the five-point inverse transform
give c=(0,2b,b,−b,−2b), b=2π³/(5L²), before the anchor rotations.
This aperture is not the physical forward-only sample. Its
terminal series converges absolutely with finite first absolute clock
moment. For clarity, differentiate exp(−1/t) on (0,1] and use
sup_y y^k exp(−y)=(k/e)^k; the first four derivative magnitudes of η are
bounded by 1, 8, 300, and 20000. The denominator of χ is at least e^-2>1/8.
The quotient product rule therefore bounds the first four derivatives
of χ by 24, 960, 62500, and 6·10^6. Leibniz gives ||f^(4)||_1<10^9.
Four integrations by parts then give |Ψ(x)|≤10^9|x|^-4 for x≠0, and
the defining integral gives |Ψ|≤1/2. With L≤11 and both anchors ≤72,
summing these bounds gives base ℓ¹ mass ≤6·10^13 and first absolute
clock moment ≤5·10^15. Restricting the clock set cannot increase either
bound. Hence the same finite literal transfer works for positive and
negative integer powers. With the certified five
diagonals the raw all-integer signs are likewise opposite, while
the exact values are different. A lower time boundary must be
tested separately and cannot be waived.

## Forward-only aperture without an upper cutoff

In the same finite setup, keep all base clocks m≥41, with no upper clip,
then apply the two common q contrast factors. The exact bare long
full-q term is strictly negative. Indeed the full-line difference
weights at residue zero are −b and −2b. After the lower cutoff the
changes are, respectively, sums of
Ψ((a+5j)/L)−Ψ((a+1+5j)/L) for a=11,32 and j≥0.

To bound these sums without sampled numerical tails, decompose
(1−χ(u))u^-3 as the mixture of sharp steps at v∈[1,2] against the
symmetric probability μ=d(1−χ). For one step, with ω=2π/L, contour
rotation of the Fourier integral to the vertical ray at v yields
Ψ_v(s/L)=Re[e^(iωsv)∫_0^∞(v+iy)^-3 e^(-ωsy)dy], s>0.
Thus for any a>0, 1≤d≤4 the absolute difference along the mod-five
progression is at most
  L M_d/(2π a) ∫_[1,2] v^-3 / min_{0≤r≤1}|1−r e^(i5ωv)| dμ(v),
where M_d=max(1,sup_v|1−e^(iωdv)|). This follows by the geometric
sum and the convex bound on |1−z exp(−ωdy)|. The integral is below .6:
on [1,5/4], [5/4,7/4], [7/4,2] its integrand is at most
1,.512,1.25, and each outer μ mass is 1/(1+exp(8/3))<.07.
For the middle interval the only cos-positive portion has v≥123/80;
its denominator exceeds sin(12π/41)>.78. At the final interval the
denominator exceeds sin(2π/41)>.15. For d=1 M_d<1.16, and always
M_d≤2. These estimates give residue-zero corrections <.104 and
<.036; hence the respective signed factors are below −.013 and
−.198 since .117<b<.119. All other contrasted residues are bounded
in absolute value by .418 and .300 respectively, using the same
bound with d≤4 and the full-line max 2b.

For the full q-product, even this asymmetric base cutoff leaves both
contrasted residue sums zero, so the exact additive offdiagonal
table subtraction still applies. The adjusted zero diagonal is
<−64000 and the other four have absolute values <7. Therefore the
zero-diagonal term is below −64000·.013·.198 <−164,
whereas the remaining four sum in absolute value to at most
4·7·.418·.300<3.6. In particular the whole long cut is <−160 raw.
The one-sided absolute clock mass and moment are bounded by those
of the full-line profile. Using those moments and the fixed-τ
telescoping bounds (far below one) preserves the strict negative
sign at literal coupling. This removes arbitrary upper clipping
in one finite forward diagnostic only. It is not a sign theorem
for the full BGS remainder or for asymptotically many sizes.


## Independent directed finite tightening (28 December 2026)

The [complete directed replay](../../record/audits/editorial_review_cycle34_20261228/trace992/README.md)
constructs all 25 uniform-origin 81-by-81 bare blocks from exact
translation-character projection and modular chirps, independently
of the older fixed-point matrix arithmetic. At directed precisions
256 and 512 bits, the 40 chronological inverse coefficients, their
true inverse recurrence, 40 cross-block positions and 5300
ungrouped trace chains are checked, using the opposite short-arm
association before contraction. This gives the same table with
overlapping directed entries. The literal transfer uses the generic
unreduced clock mass and moment bound above.

For the clipped cubic profile, integrate on [1,2] using outward
interval cells and exact monotonicity of 1−χ. The tail on [2,∞) is
evaluated by two integrations by parts and the directed entire Si
series. For the actual forward-only aperture, use the same sharp
step mixture but sum the geometric mod-five series *under* the
vertical-ray integral; its denominator is uniformly greater than
0.15 in modulus and the decaying exponential gives an integrable
dominating function. With ω=2π/L and w=exp(iωv−ωy), the corrections
are the real parts of the integrals of
w^a(1−w^d)/[(v+iy)^3(1−w^5)] against dy dμ(v).
Positive exact Stieltjes cell masses and directed interval integrands
control the entire rectangle [1,2]×[0,6]; the tail y≥6 is
bounded by 2 exp(−6ωa)/(0.15ωa).
The full-line residue weights and the cutoff correction produce
the two actual forward contrast vectors, each of zero sum.
Direct full-table contraction and the adjusted-diagonal contraction
agree within the directed enclosures. With original unreduced
all-integer and forward absolute mass and first moment retained,
the literal forward transfer correction is <3.652·10^-40.

The resulting literal real intervals, raw before N^-4, are:

| Terminal | Certified interval |
|---|---:|
| Rational clipped transverse | [8.987799601633851570, 8.987799601633851571] |
| Cubic clipped transverse | [1120.118138935955, 1120.204841753309] |
| Cubic clipped full q-product | [−2240.755537583131, −2240.650924943723] |
| Cubic forward-only full q-product, no upper cutoff | [−1939.295681919343, −1848.364338006263] |

The older broad intervals and strict forward sign remain valid. No
claim is made about an infinite-dimensional sequence, the full
unmarked statistic, or the native BGS limit.
