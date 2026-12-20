# Spectral crowding required for a persistent native kick tangent

Registered scope: **BGS-TRACE-971**.

For the original kicked map write \(U_s=e^{isA_N/N}U_0\) with
\(U_0=U_N(\tau)\), \(\tau=10^{-80}\), and set
\[
z_m(s)=\operatorname{tr}_N U_s^m,\qquad
r_m(s)=\operatorname{tr}_N(A_N U_s^m),\qquad
\mathcal V_N(s)=\sum_m w(m/N)|z_m(s)|^2 .
\]
Here \(w(u)=16(1-4|u-3/2|)_+^2\) and only the positive clocks
\(5N/4\le m\le 7N/4\) are used. The exact derivative is
\(J_N(s)=-2\sum_m w(m/N)(m/N)\Im(\overline z_m(s)r_m(s))\).
The assertions below bound that derivative, not the value of
\(\mathcal V_N(0)\).

## Deterministic marked Fourier estimate

At a fixed \(s\), let \(\theta_j\) be the eigenphases and
\(a_j=\langle \psi_j,A_N\psi_j\rangle\) in any orthonormal eigenbasis.
The normalized trace fixes the sums independently of the choice of basis.
Partition the circle into \(N\) half-open equal arcs. Let \(v_i\) count
the phases in arc \(i\), and set \(p_i=\sum_{j\,\mathrm{in}\,i}|a_j|\),
\[
S=\frac1N\sum_i v_i^2,\qquad
T(D)=\frac1N\sum_{v_i>D}v_i^2 .
\]
The Fejér kernel of degree \(4N\) is nonnegative, has Fourier multipliers
at least \(1/2\) on this clock band, and satisfies
\[
F_{4N}(\theta-\phi)\le C N(1+\operatorname{dist}(i-j,N\mathbb Z)^2)^{-1}
\]
for phases in arcs \(i,j\). At arc distance zero or one the trivial
\(4N+1\) bound suffices; otherwise use the sine denominator of the
Fejér kernel. The indicated sequence has uniformly bounded circular
\(\ell^1\) norm. Expanding Fourier moments, replacing products of
marks by their absolute values under the nonnegative kernel, and
applying Young's inequality therefore gives
\[
E_z:=\sum_{\rm band}|z_m|^2\le C S,\qquad
E_r:=\sum_{\rm band}|r_m|^2\le \frac C N\sum_i p_i^2.
\tag{1}
\]

The native pressure estimate of TRACE-416 applies to the actual
centered generator on a compact real neighborhood of the pin. Its
short time average
\(B=J^{-1}\sum_{k<J}U_s^{-k}A_NU_s^k\), \(J\asymp\log N\),
has \(\operatorname{tr}_N e^{cJ B^2}\le C\). This follows by the
Chernoff estimate for the spectral measure of \(B\); the original
linear pressure is needed only for a fixed sufficiently small tilt
because \(\|B\|\le\|A_N\|\). The diagonal of \(B\) in the eigenbasis of
\(U_s\) is exactly \((a_j)\), and Jensen in each vector spectral
measure gives \(N^{-1}\sum_j e^{cJ a_j^2}\le C\).

Since \(p_i^2\le v_i\sum_{j\,\mathrm{in}\,i}a_j^2\), use the norm bound
for \(v_i>D\). When \(v_i\le D\), split the marks at
\(u=2\log(2+D)/(cJ)\) in the variable \(a_j^2\).
The bounded part costs at most \(uS\). The empirical tail expectation
of \(a_j^2\) above \(u\) is at most
\(C e^{-cJu}(u+(cJ)^{-1})\); this follows by integrating the exponential
tail and including the boundary term at \(u\). Its contribution in
the low-occupancy bins is multiplied by at most \(D\) and is
\(O(J^{-1})\). Thus
\[
E_r\le C\left[\frac{S\log(2+D)+1}{J}+T(D)\right],\qquad
|J_N(s)|^2\le C S\left[\frac{S\log(2+D)+1}{J}+T(D)\right].
\tag{2}
\]
The second inequality uses Cauchy over clocks and the bounded weight.

In particular, square-uniform integrability of the occupancies
implies \(J_N(0)\to0\). More quantitatively, if \(S\le M\) and
\(|J_N(0)|\ge\varepsilon>0\) along a subsequence, then, for some
fixed \(\delta>0\) small enough in terms of \(M,\varepsilon\),
\[
T(N^\delta)\ge c_0\varepsilon^2/M
\]
there for all sufficiently large \(N\). Choose \(\delta\) so that
the first term on the right of (2) is less than
\(\varepsilon^2/(2CM)\), using \(J\asymp\log N\).
This is a necessary positive square mass in polynomially crowded
bins, not a termwise localization of the signed tangent. Neither
hypothesis is established for the literal spectrum.

## Sharpness of the distinction: an explicitly nonnative family

Let \(N=q^2\), \(q=41^k\). From the exact \(N\)-clock remove its two
disjoint \(q\)-clocks at angles \(2\pi a/q\) and
\(2\pi a/q+2\pi/N\), \(0\le a<q\). Insert \(q\) phases at
\(0\) with mark \(+1\), and \(q\) at \(1/N\) radians with mark
\(-1\); other marks are zero. This defines a diagonal unitary path,
with a centered bounded generator, bounded \(S\), and
\(\operatorname{tr}_N e^{c(\log N)A_N^2}\) bounded for \(c\le1/2\).
For \(1\le m<q\), \(|z_m|\le2/\sqrt N\). For the canonical
band, except at the \(O(N/q)\) multiples of \(q\), the unaffected
clock background has zero Fourier coefficient. Its normalized
coefficient is at most \(2q/N\) at the exceptional clocks, so its
contribution to the derivative is \(O(q/N)\).
The inserted part satisfies
\[
z_m^{\rm ins}=\frac qN(1+e^{im/N}),\qquad
r_m=\frac qN(1-e^{im/N}),\qquad
\Im(\overline{z_m^{\rm ins}}r_m)=-\frac{2q^2}{N^2}\sin(m/N).
\]
As \(q^2=N\), the derivative converges to the strictly positive
\(4\int w(u) u\sin u\,du\). Distinct perturbations of the inserted
phases by \(O(N^{-3})\) make the spectrum simple with \(o(1)\)
change in this result. The example does not model the native
dynamics; it shows why a bounded second moment and pressure alone
cannot be used to infer original-map tangent flatness.
