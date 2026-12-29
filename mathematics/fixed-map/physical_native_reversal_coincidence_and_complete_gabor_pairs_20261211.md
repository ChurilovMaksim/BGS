# The literal kick destroys the complete phase-space near-time-reversal micropath sector

**BGS-TRACE-573 (scoped).**

## Physical statement and comparison

Let \(U_N=e^{iN10^{-80}A_N}M_N\), \(t=10^{-80}/(2\pi)\),
\(F=\Phi_g^{-t}\circ L\), \(L=\left(\begin{smallmatrix}3&-4\\-2&3\end{smallmatrix}\right)\),
and use the [ordinary midpoint physical symbol](fixed_model_symmetry_theorem.md),
NOT its raw modular substitute. The reflection in this statement is
the *fixed physical momentum reflection*
\(R(q,p)=(q,-p)\). Use the normalized positive grid Gaussian frame
and its one-kick links from the [native Gabor construction](physical_native_gabor_shadow_variation_20261211.md):
\[
 H(z)=N^{-m}\prod_{j\bmod m}\langle g_{z_{j+1}},U_N g_{z_j}\rangle,
 \qquad z_j\in (N^{-1}\mathbb Z/\mathbb Z)^2.
\]
Two cyclic rooted microhistories z,w are paired if **some** cyclic
offset s has
\[
  d_\infty(w_{s-j},R z_j)\le \sigma=10^{-12}t
        \quad\hbox{on at least }99m/100\hbox{ integer dates}.          \tag{1}
\]
At every sufficiently large odd N and every fixed Heisenberg band
\(aN\le m\le bN\),
\[
             \sum_{(z,w)\text{ paired}} |H(z)H(w)|\le e^{-0.16m}.       \tag{2}
\]
This is absolute variation **before any microscopic phase summation**,
for *all* original Gabor paths, even paths with graph-bad links. It
allows arbitrary bounded reweightings on the individual paired paths.
In contrast, for the bare M, at exactly the same nonzero tolerance
the absolute mass of these pairs is at least \(m-o(1)\). Onsets need
not be remotely accessible numerically at this literal tolerance.

The previous [coordinate reverse-copy contraction](physical_reverse_coordinate_copy_gap.md)
uses position-indexed copies and their directed flux. The [near affine
canonical winding theorem](physical_near_affine_shadow_partner_suppression_20261202.md)
acts in conjugacy labels and takes absolute values of completed orbit
coefficients. Neither is the comparison (1) on the *physical* positive
phase-space microframe. In particular we do not equate exact position
reversal with (1), exclude a nonlinear topological reversor, or
evaluate the unrelated distinct-primitive-orbit interference.

## 1. The finite physical reversibility coincidence set

Set \(J=LR=\left(\begin{smallmatrix}3&4\\-2&-3\end{smallmatrix}\right)\).
It is an anti-symplectic involution. Hence
\[
 D_t:=F R F R=\Phi_g^{-t}\Phi_{g\circ J}^{t},\qquad H=g\circ J-g .
\]
For \(Q=3q+4p\), pass to local angular coordinates \(x=2\pi q\),
\(y=2\pi Q\). This is a four-sheet covering of the angle torus.
On sheet u, write \(P=(q-3Q-3u)/4\), \(p=(Q-3q+u)/4\) in turns.
With \(r_0(x)=(1-\cos7x)(1+\cos x)\),
\[
 V(x)=\cos7x-.1+r_0(x)(.1+.01\sin x),\quad
 B(x)=r_0(x+\pi)/100,
\]
\[
 H=V(y)-V(x)+B(y)\cos(2\pi P-\alpha)-B(x)\cos(2\pi p-\alpha),
 \qquad (\cos\alpha,\sin\alpha)=(-3/5,4/5).
\]
In particular \(H_0=\cos7y-\cos7x\). In these angular coordinates
each component of \(\nabla(H-H_0)\) has magnitude at most 2,
each diagonal Hessian remainder at most 14.305, each off-diagonal at
most .095, and the full Hessian row bound is less than 65. For
explicit arithmetic use
\(\|r_0\|\le4,\ |r'_0|\le16,\ |r''_0|\le114\).
For V the gradient and Hessian remainders are ≤1.80 and 12.90;
the two mixed cosines together contribute at most .20 to a gradient
component, 1.405 to a diagonal second derivative, and .095 off diagonal.
These constants follow by the ordinary product rule, with angular
phase slopes \((1/4,-3/4)\) and \((-3/4,1/4)\).

The near-identity lift of \(D_t\) is unique here. If its transformed
angular displacement is \((\Delta x,\Delta y)\), put
\[
         G_t=(-\Delta y,\Delta x)/(4(2\pi)^2t).
\]
The symplectic area in these angular coordinates is
\(dx\wedge dy/[4(2\pi)^2]\). Thus
\(\|G_t-\nabla H\|_{C^1}<10^{-55}\) at the literal t, not merely
as \(t\to0\). Here is a conservative constants check: the source
bounds for \(X_g,DX_g,D^2X_g\) are respectively 400, 3000, 200000.
For the two signed fields of the displayed commutator take the larger
bounds 4000, \(2\cdot10^5,10^8\) after conjugating by J (both J
and its inverse have norm below 7). The integral flow and derivative
equations give errors in \(\Phi_X^t-I-tX\) and its first derivative
bounded by \(2t^2(M_0M_1+M_1^2+M_0M_2)e^{3M_1t}\).
Composing the two expansions adds at most the same order of these
bounds; \(10^{14}t^2\) suffices in physical coordinates. Fixed linear
coordinate factors and division by t cost less than \(10^{16}t\)
overall. This proves the claimed margin; no division by a quantum
clock appears.

The zeros of \(G_t\) lie in the 14 by 14 boxes
\(|\sin(7x)|,|\sin(7y)|\le1/3\), one box per pair of nearby integer
multiples of \(\pi/7\). Outside a box the corresponding leading
gradient has magnitude \(>7/3>2+10^{-55}\). On the two opposite faces
for each coordinate the corresponding component has opposite strict
signs, with a fixed row-sign choice if needed. The rectangular
intermediate value theorem (Poincaré–Miranda) gives at least one zero.
On that local sheet the diagonal Hessian entries of the leading term
are at least \(49\sqrt8/3\) in absolute value with individually
constant signs. After the above remainders every row is strictly
diagonally dominant with margin greater than 30 and constant
diagonal sign. This remains true for the average of \(DG_t\) on
any line segment in a box, also though \(G_t\) need not itself be a
gradient. Indeed each diagonal keeps its sign and lower bound,
while off-diagonals stay small in magnitude. The supremum norm of the
average times a vector is at least 30 times its supremum norm, by
choosing the largest coordinate. This proves uniqueness, transversality
and a uniform residual-to-distance bound on each box. All boxes lie
in valid charts of the fourfold cover. Consequently
\(D_t\) has **exactly 784 fixed points**.

## 2. A certified 768-edge exclusion and the surviving 16 points

For each of those 784 boxes the [standard-library interval replay](../../computations/verification/physical_native_reversal_coincidence_exact.py)
constructs a rational proposal \(c_*=(q,p)\), with q,Q within .001
turns of their box centers and all angular gradient residuals <\(2\cdot10^{-9}\).
Floating Newton steps merely propose rationals, never certify them.
Integer outward intervals, Machin's formula and bounded Taylor series
verify *every* proposal and its box. At all 768 boxes whose q or Q
center is not 0 or 1/2, they separately certify
\[
                \|\nabla H(L^{-1}c_*)\|_\infty>1/200                \tag{3}
\]
in the same angular-gradient convention, with the correct local
momentum sheet at the image. No inference from rounded nearest-neighbor
distances is used. At the other 16 boxes the exact zero is in
\[
       Y=\{(q,p):q\in\{0,1/2\},\ p\in(1/8)\mathbb Z/\mathbb Z\}.
\]
At q=0 or 1/2 both contributing r-terms and their first derivatives
vanish in the physical Hamiltonian, as does the derivative of
\(\cos14\pi q\). The gradient of g therefore vanishes for all p
on these two vertical lines. L,J and R carry Y into Y, so these points
are exact zeros of both fields in the commutator and F equals L on Y.
There are four fixed points and six 2-cycles: direct computation gives
\(L^2=I\) on Y. These are not asserted to exhaust all period-two points
of F on the torus.

For later use the exclusion is robust. Suppose \(\|G_t(c)\|_\infty\le10^{-8}\),
\(\|G_t(c')\|_\infty\le10^{-8}\), and
\(d_\infty(c',R F R c)\le 10^{-12}t\). Both points then lie in
boxes as above. In angular coordinates c is within
\((10^{-8}+2\cdot10^{-9}+10^{-55})/30<5\cdot10^{-10}\) of its
rational seed. In these variables \(L^{-1}\) has linear part
\((x,y)\mapsto(y,-x+6y)\), row bound seven. Also
\(R F R\) is uniformly \(O(10^4t)\)-close to \(L^{-1}\) in these
coordinates. By the Hessian bound 65, replacing the proposed image
in (3) by c' changes the gradient by less than \(3\cdot10^{-7}\).
Thus c cannot be in any of those 768 boxes. In a remaining box its
exact zero is in Y itself; the margin 30 proves
\(d_\infty(c,Y)<10^{-8}\) in physical coordinates. In particular the
exact one-transition coincidence locus
\(\{c:D_t c=c,\ D_t(R F R c)=R F R c\}\) is precisely Y.

**Fresh directed verification.** The [independent directed certificate](../../record/audits/editorial_review_cycle33_20261228/trace573/README.md) recomputes all 784
rational seeds in turns, on each of the four physical sheets, and
verified Krawczyk inclusion at radius \(10^{-70}\) using Arb at 320
and 384 bits. All 768 excluded inverse-image gradient norms have
directed lower bound greater than \(0.00526289\). The true literal
two-flow map \(D_t=\Phi_g^{-t}J\Phi_g^{-t}J\) was also enclosed at
every seed at 900 and 1024 bits. For each flow the second-order
Taylor polynomial has a rigorous real remainder at most
\[
\frac{(M_2M_0^2+M_1^2M_0)|t|^3}{6},
\]
using global bounds \(M_0,M_1,M_2\) on the field and its first
two derivatives. The second flow is enclosed over the full interval
output of the first, with exact involution between them. The
normalized angular displacement residual at every seed is strictly
less than \(3\cdot10^{-76}\); the row-margin estimate in §1 then gives
distance to the actual perturbed root less than \(2\cdot10^{-78}\)
turns. These finite geometry checks retain the global existence and
uniqueness proof, and the original physical matching tolerance and
exact surviving set \(Y\) are unchanged.


Even before any quantum estimate this implies that exact F-orbits
uniformly \(2\sigma\)-matched under physical R-reversal at every time
must lie in Y (§4). In particular no primitive orbit of period greater
than two has this property, despite the existence of a continuous
reversor in conjugacy coordinates.

## 3. Global positive envelope and the cyclic defect covering

On the entire torus use the near/far Gaussian bounds proved in the
[Gabor packet note](physical_native_gabor_shadow_variation_20261211.md),
§§2,4, at stride one. They give a positive periodic majorant \(D_N(v)\)
for the *unnormalized* overlap of any grid link, evaluated at
\(v=y'-F(y)\) for **any** y,y' in the side-1/N squares around the
original grid endpoints, such that
\[
 N\!\int D_N(v)\,dv\le3.60,\qquad
 N\!\int_{|v|_\infty>\sigma}D_N(v)\,dv\le C_\tau e^{-c_\tau N}.    \tag{4}
\]
We spell out the uniformity needed for an unconditional absolute bound.
On \(|v|\le 2\delta_N\), \(\delta_N=\log N/\sqrt N\), use the squeezed
Gaussian formula plus \(O(\sqrt h)\); its covariance can be bounded
by the *single* bare one \(I+LL^T\), with at most a factor 1.001
on its prefactor and 0.999 on its quadratic form because
\(\|DF-L\|<10^{-70}\) everywhere (the least eigenvalue of \(I+LL^T\)
is at least one). Grid-cell movement adds \(o(1)\) multiplicatively
to these constants as in the one-step squared-completion proof there.
Use the Gaussian envelope periodized over all lifts. Its total
normalized mass tends to at most \((1.001/.999)2/c_L\);
\(\det(I+LL^T)=40\), so \((2/c_L)^4=160\) and the upper bound is
less than 3.58. The additive remainder supported on this disk costs
\(O(\sqrt h\log^2N)=o(1)\). Outside \(\delta_N/2\) also add the
global envelope \(C\exp(-cN d(v,0)^2)\) from the analytic plane
kernel and comb images, allowing for the cell movement O(1/N). Its
integrated tail is o(1). Since \(2\delta_N<\sigma\) eventually for the
fixed nonzero pin and tolerance, the far integral in (4) has genuine
exponential-in-N decay (its constant may be extremely small). Enlarging
cubes does not require the two paths still satisfy the original sharp
tolerance: (1) becomes the relaxed \(2\sigma\) condition.

On the WHOLE product torus consider
\[
  \mathcal D(y)_j=y_{j+1}-F(y_j)\quad(j\bmod m).
\]
Its absolute Jacobian is \(|\det(I-DF(y_{m-1})\cdots DF(y_0))|\)
by elimination of the intermediate variables in the cyclic block
linear system. This holds at arbitrary configurations, not only
actual orbits. Each fixed-eigenbasis matrix is \(10^{-68}\)-close
to \(\operatorname{diag}(\lambda,\lambda^{-1})\); the cone
\(|s|\le|u|/100\) is invariant with positive u-expansion at least
5.80. Every cyclic product has an eigenvector in that cone by the
fixed-slope interval argument, hence an eigenvalue at least \(5.80^m\).
Its determinant is one, so the cyclic Jacobian is at least
\(c\,5.80^m\), \(c=(1-1/5.80)^2>0\). Consequently this smooth map
between compact connected tori is a finite covering. Its degree in
absolute value is that of its homological linearization with each
DF replaced by L, namely
\(D_m=|\det(I-L^m)|=\lambda^m+\lambda^{-m}-2\);
all local orientation signs agree. Every defect array has exactly
\(D_m\) preimages, and each individual inverse Jacobian costs at most
\(c^{-1}5.80^{-m}\).

The same system is uniformly expansive at FIXED additive defects:
if two preimage sequences stay within \(1/16\) in torus sup norm
at all dates, their small difference lifts satisfy an exactly
homogeneous cyclic linear recurrence. There is no integer correction,
because \((1+\operatorname{Lip}_\infty F)/16<1\). Its matrices are
segment averages of DF, still uniformly close to L, with determinants
in [0.99,1.01]. The same expanding cone and the product determinant
put the two eigenvalues on opposite sides of modulus one. Hence there
is no nonzero periodic difference. This applies also to the bare
zero-defect orbit and Y.

## 4. Count conditional preimages for a pair of arbitrary defect arrays

Put \(u=1/10^4\), and first fix two defect arrays each with fewer than
um entries exceeding \(\sigma\) in sup norm. Their preimages y,w
obey \(y_{j+1}=F(y_j)+v_j\) and the analogous equation for w.
Suppose the relaxed \(2\sigma\) version of (1). When j,j+1 match and
both intervening forward/reversed defects are small, the triangle
inequality gives
\[
 d_\infty(F R F y_j,R y_j)
       \le (1+\operatorname{Lip}_\infty F)(2\sigma+\sigma)
       \le 27\sigma .
\]
This is exactly \(d_\infty(D_t c,c)\) for \(c=R y_j\). Such a
displacement implies \(\|G_t(c)\|_\infty<10^{-8}\) since conversion
to angular coordinates and normalization costs at most \(7/(8\pi t)\).
A run of three matching dates with the four participating defects
small gives the same bound at \(c'=R y_{j+1}\), and
\(d_\infty(c',R F R c)\le\sigma\). Part 2 forces \(y_j\) within
\(10^{-8}\) of Y, and the matched point \(w_{s-j}\) is within .001
of Y since R permutes Y.

A union bound on TIME INDICES (not a probabilistic argument) leaves
at most \((.03+4u)m\) dates far from Y on either path. For counting
one preimage also declare bad the at most um dates of its own large
outgoing defect. Thus at most \(.031m\) dates are bad. At the other
dates label by the element of Y within .001. Two consecutive good
labels must be successive points of the exact permutation of Y by F:
their error is at most \((1+\operatorname{Lip}_\infty F).001+\sigma\),
less than the minimum separation 1/8. At a bad date instead label by
one of the 256 squares of side 1/16 in a fixed partition. Two
sequences sharing a code are the same fixed-defect preimage by §3.
With l bad dates the good runs therefore require at most l+1 choices
from Y, not an unrestricted new Y label at each good date. Counting
masks, bad cells and runs bounds each participating path's possible
preimages, for the fixed defects, by
\[
   16\sum_{l\le .031m}\binom ml(16\cdot256)^l
   \le16\exp\{m[H(.031)+.031\log4096]\}<16 e^{.396053m},
\]
where H is the binary entropy in natural logs. This superset works
for any cyclic offset because nearness to Y is offset-independent.
Equivalently one could pay a harmless factor m. If all dates match
and both paths are true orbits, all dates have the deterministic Y
labels. Expansivity relative to that exact Y orbit forces equality,
as asserted after §2.

## 5. Integrate the positive majorant, including large and rare defects

Replace each grid configuration by its phase-space cube; one path's
factor \(N^{-m}\) and cube volume \(N^{-2m}\) yield the continuum
factor \(N^m\), and likewise for the second path. On each product
cube the relaxed relation at the same good matching dates is valid.
Apply the coarea/change-of-variables formula to the two coverings
of §3. For each array pair in §4 the number of related preimage pairs
is at most \(16^2e^{.792106m}\). With the Jacobians and (4) their
total contribution is
\[
                C e^{.792106m}(3.60/5.80)^{2m}.
\]
The independent directed replay verifies
\(H(.031)+.031\log4096<.396053\); an exact rational exponential
comparison gives \(\log(5.80/3.60)=\log(29/18)>.4769\).
Consequently \(2(.4769-.396053)>.16169\).
Constant prefactors and a polynomial in m can be absorbed in the
remaining strict margin over .16 for sufficiently large m. This
strengthens the previous bound \(e^{-m/12}\) for the identical
matching sector.

For the other array pairs use the full covering multiplicity \(D_m^2\).
At least um specified entries of one path pay the far tail in (4);
sum the choices for them using at most \(2^m\) terms, with total
mass \(3.60\) per remaining entry of either path. The result is
\(\le C_0^m e^{-c_\tau N u m}\) (enlarging the constant to absorb
the two possible paths), negligible even after the Jacobians and degree.
This proves (2) for the *unrestricted* microscopic matching sector.
There is no invalid use of a signed bad-profile estimate after an
arbitrary readout inside its profile.

## 6. Bare contrast at the same positive tolerance

The Gabor tube/Fourier comparison also holds at zero kick, with the
exact bare Gaussian kernel. The canonical bare flat trace has
\(|\beta_p^0|=D_m^{-1/2}\) for all \(p\in\mathrm{Fix}L^m\), by the
[translated metaplectic Gaussian flat trace](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md),
§§7–8. The near-graph stride-one packet vector \(b^0\) satisfies
\(\||b^0|-|\beta^0|\|_2=O_A(N^{-A})\). For each primitive bare
root p the m roots \(q=R L^s p\) are distinct. All graph-good
Gabor path pairs in their respective tubes meet (1) at EVERY date,
at the same fixed nonzero \(\sigma\), for N sufficiently large:
\(RL=L^{-1}R\) and their native tube radii are
\(O(\log N/\sqrt N)\). The offset in (1) may be chosen equivalently
as s since \(L^{s-j}R L^s p=R L^j p\). These tube pairs are disjoint
when their ordered root labels differ. Their absolute mass dominates
\(\sum_{p\text{ prim},s}|b_p^0 b_{RL^s p}^0|\), which by
Cauchy–Schwarz for the m permutations differs by \(O_A(N^{-A})\)
from \(m\#\{p\text{ prim}\}/D_m=m-o(1)\).
This is a nonvacuous absolute comparison; a positive lower bound for
the signed sum over every additional bare matching path is NOT claimed.

**Boundary.** The conclusion concerns one fixed analytic, physically
defined reversal in a specified exact frame, and the strong near-match
condition (1). Arbitrary reflection-like maps varying with N, nonlinear
conjugacy-label reversors, generic distinct primitive partners and the
unrestricted fixed-map form factor remain outside it.
