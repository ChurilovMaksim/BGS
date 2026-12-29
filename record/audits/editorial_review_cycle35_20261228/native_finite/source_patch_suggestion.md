# Finite literal refinement of TRACE997, TRACE998 and TRACE1013 (recovered cycle 35)

The previous sealed package was lost in the cloud reset. This is a newly
reconstructed independent rational verification and proof, not a byte
recovery of that package. Its results have the same guarded endpoints.
All comparisons concern the original centered zero-character propagator
\(U=e^{iN\tau A}M\), \(\tau=10^{-80}\), \(N=41^n\), \(T=5N/41\),
\(n=30,31,32\). No asymptotic conclusion or numerical diagonalization of
these enormous matrices is asserted. The original source analytic proofs
are dependencies; no Lean formalization is claimed.

| n | \(TW_1\) upper (turns) | punctured positional mass/N lower | ordered tiny gap count/N lower | upper | complete raw \(V_N\) lower | selected nonlinear near lower |
|---|---:|---:|---:|---:|---:|---:|
|30|1.342828675e-9|16.3987|6.82926|7.400000001|21.74011|1.2235|
|31|3.52572374e-7|16.3987|6.82926|7.400001|21.73752|1.2209|
|32|9.62706720e-5|16.3552|6.6105|7.416|21.45230|0.9356|

The punctured tube is TRACE998's original positional projector \(D\),
chord cutoff \(1/(2T)\) with phase one removed. Its own-level integer
Cesaro limit lies strictly between 2.610141066707 and 2.610141066708.
Tiny counts use actual ordered distinct nonzero gaps at circular radian
radius \(0.1/N\). The complete raw lower is for the original unweighted
squared tent \(w(t)=(4-16|t-3/2|)_+^2\); the last column is instead the
TRACE1013 selected all-at-least-two-return subtotal containing at least
one true nonzero contact of circular radian magnitude \(<10^6/N\).
The separate A=2000 estimate remains unchanged. No signed claim at the
tiny count-only radius, full signed residual or extrapolation to n>=33.

## 1. One-seam comparison and improved finite trace bounds

Retain the complete dynamical low correction of TRACE997 and its exact
two conjugations from TRACE813/980. Use square cutoffs \(L=10^{19},
10^{22},10^{24}\) and recursive cut ratios 19,17,16 respectively, with
\(C=\lceil S/r\rceil\) for \(S>1\), and \(C=0\) for \(S=1\).
All three satisfy \(4\cdot41^{\lfloor n/2\rfloor}L<T<10^{51}\), so
the source uniform mode cap of 180 applies. No level-33 nearest census
enters. Use one fixed seam as in the actual static comparison.

The mode bound for the Stark correction is \(\gamma=\sqrt{\sigma_*\kappa}
+180\kappa/\sqrt L\), \(\kappa=(N\tau)^2T\). The source exact static
commutator identity has normalized nuclear remainder at most
\(\|K\|_2(2\|F\|_2+\|G\|_2)\). The original orthogonal mode bounds for
\(F,G\) are \(\gamma\sqrt{2C+1},\gamma\sqrt{2(S-C)}\).
For \(C\ge1\) sharpen the summed skew generator norm by
\[
\|K\|_2^2\le\frac{\gamma^2}{2\pi^2}
\sum_{j=C+1}^S j^{-2}\le\frac{\gamma^2}{2\pi^2}(1/C-1/S).
\]
For \(C=0,S=1\) the upper bound is \(\gamma^2/(2\pi^2)\).
The exact identity removes the entire high part and retains only the
original opened low part. Iterating and applying unitary Duhamel gives
a conjugate of U within normalized one-step nuclear distance \(E/T\)
of \(V'=\mu\exp(i(D_0+F_0)/T)\), where the fixed integer bare lift is
\(D_0=2\pi R\), \([D_0,F_0]=0\), \(\|F_0\|_2\le\gamma\) and
\(\mu^T I=M^T\). Here \(E\) is the original dynamic plus bridge
numerator and the new sum of static costs. The one-step angular
trace-norm comparison gives \(\delta=TW_1\le E/4+\gamma/(2\pi)\).
The scalar phase \(\mu\) is retained for every clock.

At \(m=kT\), exact bareness \(e^{ikD_0}=I\), unitary telescope and
\(1-\cos t\le t^2/2\) give the phase-unwound actual modulus bound
\[
|{\rm tr}_N U^{kT}|\ge(1-\min(2\pi k\delta,kE+k^2\gamma^2/2))_+.
\]
At every positive integer m the commuting F0, normalized trace-norm
Duhamel and telescope instead give
\[
|{\rm tr}_N U^m|\ge
(|{\rm tr}_N M^m|-(m/T)(E+\gamma))_+.
\]
No quadratic Pell estimate is used at non-Pell times.

## 2. Hard arc and exact stationary removal

TRACE998's positional trace identity is
\({\rm Tr}(DW^rD)=2S_r^2-\sum_x|U^r_{xx}|^4
\ge2N^2|{\rm tr}_NU^r|^4-N\), with nonnegative left side,
\(S_r=\sum_x|U^r_{xx}|^2\), \(W={\rm Ad}_{U\otimes U}\).
For half-width \(\alpha=\arcsin(1/(4T))/\pi\) in turns, the periodic
triangle minorant has nonnegative Fourier coefficients
\(\alpha\,{\rm sinc}^2(\pi r\alpha)\). Keeping r=0 and the positive
guarded contributions on both r=±kT, 1<=k<=16384, proves the lower
\[
N^{-1}{\rm Tr}(D1_I(W)D)\ge
\alpha N[2-1/N+2\sum_k{\rm sinc}^2(\pi kT\alpha)(2q_k^4-1/N)_+].
\]
The q's are actual Pell modulus lower bounds. The rational verifier
uses exact Machin identity, alternating arctan enclosures, directed
reduction by lower pi, degree-41 sine Taylor and flooring each term.
The actual sinc argument differs from k/4 by at most k/(16T^2):
integrate \((1-x^2)^{-1/2}-1\le2x^2\) on [0,1/(4T)].
Thus the 16,384 terms at every level are controlled without rounding
a bare sine into a native spectral observation.

For IPR \(I=\sum_{x,a}|\psi_a(x)|^4\), take
\(d=1/(c\sqrt N)\), \(r=1-d\), \(c=3365885,12821,48\).
The TRACE998 positive squared-Poisson comparison yields
\[
I/\sqrt N\le
\frac{(2-d)/c+2(1+8n)/\sqrt N}{(1+r^2)(1-r\epsilon/d)^4},
\quad \epsilon\le1.58N\tau .
\]
The receipt reproduces the raw 32 mark support and 1,024 ordered
pairs, Hensel split order at all levels through n32, and exact
multiplicity census. The source valuation-layer estimate is retained.
The exact signed charge zero D-weight \(S_0/N\) is bounded by
\(2I^2/N+2I/N\) from TRACE998's two exact label pairings. Now use
TRACE1005: every nonzero charge has non-root-of-unity multiplier,
because its coefficients sum to zero but are not all equal.
Consequently all phase-one atoms, not just most of them, are in that
zero charge sector. Subtraction gives the stated punctured lower.
At fixed N every other charge has equidistributed powers; the exact
punctured Cesaro is \(2\alpha(2N^2-N-S_0)/N\). The stationary bound
and directed arcsin bracket give the displayed strict late interval.
No statement about rate or asymptotic recurrence follows.

## 3. Hybrid displacement tiny gaps

Compose a permutation matching of the actual unitary conjugate to the
static model V' with the exact static eigenvalue matching inside the
bare D0 eigenspaces. In T grid widths, let q_a be actual displacement
from assigned bare node and u_a,v_a the nonnegative first and static
distances. One has
\[
q_a\le u_a+v_a,\quad
N^{-1}\sum_a u_a\le E/4=:u,\qquad
N^{-1}\sum_a v_a^2\le(\gamma/(2\pi))^2=:v_2 .
\]
The permutation exists for finite uniform measures including
multiplicities; circular contraction only decreases distances. No
eigenvector transfer is used. Actual simplicity follows TRACE1005.
The radius 0.1/N radians corresponds to
\(\varepsilon=5/(820\pi)\) in T grid widths.
Designate eight labels per bare node. Their initial ordered same-center
count is \(56T=280N/41\). A failed pair satisfies
\(u_a+u_b>\varepsilon_1\) or \(v_a+v_b>\varepsilon_2\),
where \(\varepsilon_1+\varepsilon_2=\varepsilon\).
Each displacement has at most fourteen ordered endpoint incidences;
Markov and \((v_a+v_b)^2\le2(v_a^2+v_b^2)\) give
\[
E_{0.1}/N\ge280/41-14u/\varepsilon_1-28v_2/\varepsilon_2^2.
\]
Choose fractions 248/1000,259/1000,280/1000 for epsilon1/epsilon.
For cross-center pairs assign each unordered pair to larger q
endpoint. This forces \(q_a\ge b=(1-\varepsilon)/2\);
eligible signed different centers are at most
\(2\lfloor2q_a+\varepsilon\rfloor\le4q_a/(1-\varepsilon)\).
At such an endpoint \(q_a-2u_a\le2v_a-q_a\le v_a^2/q_a\le v_a^2/b\).
Multiplying by max labels \(8n+1\), both orientations and summing,
the cross-center upper normalized count is
\(8(8n+1)(2u+v_2/b)/(1-\varepsilon)\).
The exact same-center count is \(37(N-1)/5\). This proves the
separate upper bounds. The old all-radius envelope remains valid
because new delta is smaller than the original.

## 4. Complete raw lower and selected nonlinear transfer

For j=0,1,2,3 (j<=2 at n32), select \(m=kT/41^j\), with \(41\nmid k\)
when j>0. These are disjoint integer sets by 41-adic valuations
\(n-1-j\) for j>0 and at least n-1 for j=0.
The exact bare multiplicity
\(d_l=8\sum_{r=0}^{n-1}1_{41^r\mid l}+1_{l=0}\)
gives bare modulus \(41^{-j}\) by geometric summation over r>=j.
Use the larger of the angular and direct actual trace lower bounds,
including the quadratic improvement only when j=0.
For \(P_j=41^{j+1}\) the true support \(5/4<m/N<7/4\) is
\(P_j/4<k<7P_j/20\); the exact weight is
\((4P_j-8|10k-3P_j|)^2/P_j^2\).
Disjoint layer sizes are 4,164,6724,275684, with negative lower
modulus replaced by zero before squaring. Directed integer sums prove
the displayed complete raw lower via nonnegativity of omitted terms,
not equality or actual spectrum diagonalization.

The last table column is the unchanged TRACE1013 analytic renewal
transfer at A0=1e6. Its actual all-angle count and far trace-ideal
resolvent estimates remain valid since delta is smaller.
The original tent Fourier norm <=16, stationary cap 8/3+32/N,
effective coefficient cap 312/175+28/N and far term give the exact
selected lower \(V_N-16-8/3-312/175-Aerr\) with
\[
Aerr=(20(7+175\cdot13)+1280)(35/A_0^2+1.4/A_0)+1368/A_0+60/N<.0671.
\]
This is an actual selected nonlinear band, not the full physical
matrix renewal nor full signed residual. All proof dependencies:
FM-001, TRACE807,813,980,982,997,998,1005,1013, with TRACE826
inherited for the phase-independence theorem. No new asymptotic
conclusions or proof of the BGS limit.

## Integration

For a compact manuscript table use the seven columns displayed above
and explicitly attach the first-return/selected scope, pin, angular
units, puncture and absence of extrapolation. Keep all existing
historical receipts and wording. Register only these new finite bounds,
with the regenerated rational evidence and exact source manifest.
