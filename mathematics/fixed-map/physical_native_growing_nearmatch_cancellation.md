# Signed cancellation for a growing near-match neighborhood of port rotations

Use the original zero-character fixed-strength \(U=U_N\) on \(N=41^n\)
**BGS-TRACE-853.**
and its uncut three-strip return \(\Phi\) as in
[the pointwise rotation theorem](physical_native_pointwise_rotation_diagonal.md).
Write \(\mathcal P\) for the port alphabet and use the exact derivative
coefficients \(b_{C,m}(A)\) of the
[marked return expansion](physical_native_marked_rotation_resonant_difference.md).
In particular the unmarked trace is obtained by \(A=I\).
Both hidden histories are summed coherently before comparing the port words.

Put \(L=\log(2N)\), \(\eta=L^{20}/N\), and \(b_N=\lfloor\eta^{-1}\rfloor\).
Two rooted port words \(C,D\in\mathcal P^k\) are near-matched if
\(1\le\min_t\operatorname{Ham}(C,\operatorname{rot}_tD)\le b_N\);
the minimum is over cyclic shifts. Thus exact rotations are excluded.
For any two possibly \(N\)-dependent marks \(A,B\), each of norm at most
one, the exact signed subtotal
\[
 \frac1{N^2}\sum_m w(m/N)\sum_{k\le m}\frac1{k^2}
       \sum_{C,D\ \mathrm{near\text{-}matched}}
           b_{C,m}(A)\overline{b_{D,m}(B)}
\]
tends to zero. Here \(w(t)=16(1-4|t-3/2|)_+^2\); a fixed clock
congruence indicator may be included in the weight.
No restriction to equal site-occupations is assumed in the main
statement. The equal-occupation and unequal-occupation parts separately
obey the same bound, as noted below. This does not control broadly
mismatched paths or paths of different port lengths.

## 1. Two-step loss after a mismatch penalty

Let \(P_\Delta\) be the coincident-coordinate subspace in the doubled
port space and \(Q_\Delta=I-P_\Delta\); these are not the physical
port and hidden projections. Write \(e=\operatorname{vec}(I)/\sqrt d\).
For real \(\theta,\sigma\), let
\[
 {\cal T}_\sigma=\Phi(e^{i(\theta+\sigma)})
               \otimes\overline{\Phi(e^{i\theta})},\qquad
 X_u=(P_\Delta+uQ_\Delta){\cal T}_\sigma .
\]
The transfer is unitary before multiplying by \(P_\Delta+uQ_\Delta\).
We use \(|u|=r=1-\eta\) and also \(u=0\).
The paired diagonal block \(B_\sigma=P_\Delta{\cal T}_\sigma P_\Delta\)
satisfies
\[
 \|B_\sigma f\|\le\rho_0\|f\|\quad(f\in P_\Delta,\ f\perp e)
\]
for some \(\rho_0<1\) uniformly in \(\theta,\sigma\).
Indeed the direct part is \(e^{i\sigma} M_1\) with
\(M_1=|A_1|^2=p_NJ_d+\) a small operator, the direct--long cross
terms are \(o(1)\), and the norm of the long--long term is at most
\(1-p_N+\) a small error by row and column Cauchy. These are the
uncut estimates preceding and used in the pointwise theorem.

For a unit vector \(v\), put \(y={\cal T}_\sigma v\).
The exact lost squared norm in two steps is
\[
 1-\|X_u^2v\|^2=(1-|u|^2)
  \big(\|Q_\Delta y\|^2+
       \|Q_\Delta{\cal T}_\sigma(P_\Delta+uQ_\Delta)y\|^2\big).
\]
On the codimension-one subspace \(P_\Delta y\perp e\),
the bracket is bounded below by an absolute positive constant:
if \(a=\|Q_\Delta y\|\) is small, the last norm is at least
\((\sqrt{1-\rho_0^2}\sqrt{1-a^2}-|u|a)_+\); otherwise the first
term suffices. Thus the second singular value of \(X_u^2\)
is at most \(1-c\eta\). At \(u=0\) the same bound uses a constant
loss. If \(B_\sigma\) has a full strict norm gap, the same
argument has no codimension-one exception.

For marked derivatives, replace \({\cal T}_\sigma\) by its analytic
version using \(\Phi_a(e^{i(\theta+\sigma)})\) and
\(\overline{\Phi_{\bar b}(e^{i\theta})}\). The mark disks
\[
 |a|,|b|\le c_0/(kL^2)
\]
are uniform when \(k\asymp N\). In fact
\(\|(I-wK_Q)^{-1}\|=O(L)\) on \(|w|=1\) from
\(\|K_Q^j\|\le\min(1,C\sqrt N\rho^j)\) and a split at \(C\log N\).
Neumann expansion for each mark and the Schur formula give
\(\|\Phi_a-\Phi\|=O(|a|L^2)\). The doubled marked matrix changes
by \(O(1/k)\), and \(\|X_u\|\le1+C/k\). The second-singular-value
gap for its square therefore persists. Applying the exterior-square
bound to \(X_u^2\), at most one eigenvalue of \(X_u\) can have
modulus exceeding \(1-c'\eta\). The others contribute
\(O(d^2e^{-c'k\eta})\) to its \(k\)-th trace. This reasoning does not
assume normality at complex marks.

## 2. Compare the exceptional roots before extracting mismatches

At \(\sigma=0\) and zero marks, \(X_u\) reduces \(e\), with eigenvalue
\(1\) there. On \(e^\perp\) its square contracts by \(1-c\eta\),
so its resolvent has norm \(O(1/\eta)\) near the point \(1\), on
a disk \(|\lambda-1|\le c_1\eta\). This follows by the geometric series
for the square followed by the factor \(\lambda+X_u\).
Full angular operator differentiation on the unit circle costs at
most \(O(L^2)\) directly from the Schur resolvent. Thus on
\(|\sigma|\le c_2\eta/L^2\) and the above complex mark disks,
a resolvent perturbation isolates exactly one eigenvalue
\(\Lambda_u\) in the disk about \(1\) (choose the constants small
and use \(1/k=o(\eta)\)). The same holds for \(u=0\).
In the decomposition \(\mathbb Ce\oplus e^\perp\), the scalar entry
of \(X_u\) is independent of \(u\). Both off-diagonal blocks are
\(O(L^2|\sigma|+1/k)\), since they vanish at the base point.
Scalar Schur elimination therefore gives
\[
 |\Lambda_u-\Lambda_0|
     \le C(L^2|\sigma|+1/k)^2/\eta .
\]
Together with the power bound for the other eigenvalues, this yields
\[
 |\operatorname{Tr}X_u^k-\operatorname{Tr}X_0^k|
 \le C\min\{1,k(L^2|\sigma|+1/k)^2/\eta\}
              +C d^2 e^{-c k\eta}
\]
in the small window. Outside it the uniform \(O(1)\) trace bound
suffices. All bounds hold uniformly on the complex mark disks.

For fixed lag, the coefficient of \(u^\nu\) in the marked trace
is exactly the word-pair sum with \(\nu\) mismatches at that lag.
The sum over positive defects up to \(b_N\) is the coefficient
\[
 [u^{b_N}]\,
 \frac{\operatorname{Tr}X_u^k-\operatorname{Tr}X_0^k}{1-u}.
\]
On \(|u|=r\), the radius cost \(r^{-b_N}\) is \(O(1)\) and the
angular mean of \(|1-u|^{-1}\) is \(O(L)\); there is no \(b_N\)
multiplicity cost. Mixed mark Cauchy costs \(O(k^2L^4)\).
The exact angular coefficient in \(\theta,\sigma\), after integrating
\(\theta\), supplies the common physical time \(m\).

For the canonical discrete kernel \({\cal W}_N(\sigma)=
\sum_m w(m/N)e^{-im\sigma}\), two finite differences give
\[
 |{\cal W}_N(\sigma)|
    \le CN(1+N|\sigma|_{\mathbb T})^{-2}.
\]
Indeed the total absolute second difference of the sampled
piecewise quadratic compact weight is \(O(N^{-1})\).
Integrating the preceding bound for the trace difference on the
near window gives \(O(L^2/\sqrt{N\eta})\) using \(x=N|\sigma|\)
and splitting at \(x\asymp \sqrt{N\eta}/L^2\). The outside tail
costs \(O(L^2/(N\eta))\). There are \(k\) cyclic lags, each
equivalent by rotation of the second word, and \(O(N)\) choices
of \(k\) in the range \(k\asymp N\). The exact normalization
\(N^{-2}k^{-2}\) thus gives a total
\(O(L^7/\sqrt{N\eta}+L^7/(N\eta))+o(1)=o(1)\).
A fixed congruence mask adds only finitely many Fourier aliases.
The alias at zero has the same proof; each other alias has a
neighborhood with a full \(B_\sigma\) norm gap by the pointwise
theorem, so the trace there decays exponentially in \(k\eta\)
even with the complex marks. Its away-neighborhood kernel tail
costs \(O(1/N)\) before the polylogarithmic factors.

## 3. True union and the short-port exception

Counting the \(k\) lags has overcount only when two distinct lags
are admissible. A pair having a zero-mismatch lag is likewise
excluded, and is counted in this overlap bound if it has another,
positive admissible lag. For any two distinct lags the two complete
matchings between the two \(k\)-cycles have at most \(k/2\)
components: their cycles are indexed by the gcd of the lag
difference and \(k\). Deleting at most \(2b_N\) mismatching
edges leaves at most \(k/2+2b_N\) free coordinate choices.
Choices of removed edges cost at most
\(\exp(O(k+b_N\log N))\). Each paired product before angular
integration has size at most \(C^{2k}N^{-k}\) up to polynomial
factors for the two possible marked entries. This uses the
literal flatness of each return entry on the circle; a single
marked entry is bounded by the Schur derivative op estimate.
Thus for \(k\asymp N\) all overlap errors are exponentially
small (indeed superexponentially with the indicated powers),
even after summing lag pairs, times and marks.

For \(k\le c_1N\), apply radial Parseval at fixed \(|w|=r_0>1\).
Let \(M=|\Phi(w)|^2\) and \(D=|\dot\Phi_A(w)|^2\) entrywise.
Cauchy over the possible marked date and cyclic summation give
\[
  \sum_C |b_{C,m}(A)|^2
  \le r_0^{-2m} k^2 \int_0^{2\pi}\operatorname{Tr}(D M^{k-1})
                          \,\frac{d\theta}{2\pi}
  \le C r_0^{-2m}d k^2 N^{4\epsilon} C_1^{k-1}.
\]
Here \(w=r_0e^{i\theta}\); \(M\) has bounded row and column sums by the
uncut analytic entry bounds, and \(D\) has row and column sums
\(O(N^{4\epsilon})\) by the marked resolvent estimate on this circle
from the marked rotation proof. Choose \(c_1\) small to make the
bound exponential in \(-N\) on the canonical physical window.
Each word has at most
\(k\sum_{\nu\le b_N}\binom{k}{\nu}d^\nu=\exp(o(N))\) neighbors
over the union of lags. The inequality
\(2|b_{C,m}(A)\overline{b_{D,m}(B)}|
 \le |b_{C,m}(A)|^2+|b_{D,m}(B)|^2\) reduces the absolute
small-\(k\) total to this degree times the radial bound.
Hence these values of \(k\) do not affect the limit.

An equal-occupation restriction can be extracted exactly by left
multiplying both returns by the same diagonal unitary \(D_\xi\)
and integrating its independent phases, which applies the equality
test to the two port-visit vectors. On the doubled space this replaces
\({\cal T}_\sigma\) by \((D_\xi\otimes\overline{D_\xi}){\cal T}_\sigma\).
It leaves \(P_\Delta{\cal T}_\sigma P_\Delta\) unchanged, still fixes
the scalar at zero angle, and preserves every uniform norm or
off-block estimate just used. This is indicator extraction for a
specific signed subset, not a phase-averaged replacement of the
physical trace. Subtract from the unrestricted near-match result
to obtain its unequal-occupation version.

## Boundary of the result

This estimate allows a number of defects nearly proportional to
\(N\), but leaves a growing logarithmic separation from the full
alphabet of pairs. Larger defect distances and unequal port lengths
are not controlled by this argument. In particular it does not
evaluate either signed remainder in the physical Schur/spectral
calibration, the unmarked form factor, or the weak Sine₂ law.
