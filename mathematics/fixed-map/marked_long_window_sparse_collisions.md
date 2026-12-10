# A dephasing criterion stable under sparse spectral collisions

This bound does not require simple spectrum or a uniform minimum gap.
It can replace the gap-dependent step in the [marked covariance
proof](marked_long_window_plateau.md) whenever the near-pair count is
controlled. No such input is assumed at scale \(T\asymp N\) for the
original kicked cat.

For any \(N\) circular phases \(\theta_r\) counted with multiplicities,
let
\[
 P_N(\delta)=\#\{(r,s):r\ne s,\
                 \|\theta_r-\theta_s\|_{\mathbb R/\mathbb Z}\le\delta\}.
\]
If two sets of amplitudes satisfy \(|a_r|,|b_r|\le1\), put
\(S_m(a)=\sum_r a_r e(m\theta_r)\).
For every integer \(T\ge2\), start \(M\), integer lag \(d\),
and \(1/T\le\delta\le1/2\), one has
\[
 \begin{split}
 \left|\frac1{NT}\sum_{m=M+1}^{M+T}
  S_{m+d}(a)\overline{S_m(b)}
  -\frac1N\sum_r a_r\overline{b_r}e(d\theta_r)\right|
 \le C\left[\frac1{T\delta}
       +\left(\frac{P_N(\delta)}N\right)^{1/2}
       +\frac{P_N(\delta)}N\right].                         \tag{1}
 \end{split}
\]
The near-pair count includes coincident phases with distinct labels.
In particular, for a sequence with \(T_N\delta_N\to\infty\) and
\(P_N(\delta_N)=o(N)\), this dephases the full covariance despite
arbitrarily tiny or zero minimum gap. For the actual edge
replacement, the existing independent \(O_\tau(N/T)\) error still has
to be paid. There is no claim that the near-pair hypothesis is
known along all physical dimensions.

## Proof

First, for *any* subset \(B\) of labels, partition the circle into
\(T\) half-open bins of length \(1/T\) and let \(n_i\) count labels
of \(B\). For bounded amplitudes supported on \(B\),
\[
 \frac1T\sum_{m=M+1}^{M+T}|S_m(a)|^2\le C\sum_{i=0}^{T-1}n_i^2 .
                                                                    \tag{2}
\]
Indeed, majorize the window indicator by
\(e^{1/4}\exp(-(m-M-(T+1)/2)^2/T^2)\) on all integer times.
The absolute Fourier sum of this discrete Gaussian window is bounded
by \(CTe^{-cT^2\|x\|^2}\) by Poisson summation: each translated
Gaussian frequency contributes only a unimodular factor and a positive
Gaussian envelope. For circular bin distance \(k\), phase distances
are at least \((k-1)_+/T\); the resulting row and column sums of
\(e^{-c(k-1)_+^2}\) are bounded uniformly in \(T\).
Apply this bound to the expanded square with the bin populations.

Erase the labels \(B\) incident to at least one pair in
\(P_N(\delta)\). Then \(|B|\le P_N(\delta)\) by counting the number
of labels with a positive outgoing count, and
\(\sum n_i^2\le |B|+P_N(\delta)\) in (2), because distinct labels in
one bin already have distance at most \(1/T\le\delta\).
The complementary labels are separated by at least \(\delta\).
For those labels the [log-free dephasing bound](marked_long_window_logfree.md)
controls the covariance error by \(C/(T\delta)\) and also their mean
square divided by \(N\) by a constant when \(T\delta\ge1\).
The good--bad cross terms are bounded by Cauchy--Schwarz using
(2), by \(C(P_N(\delta)/N)^{1/2}\). The bad--bad term and
the omitted exact diagonal cost at most \(C P_N(\delta)/N\).
The lag can be included as a phase in the first coefficient
vector throughout, so all bounds are uniform in \(d\) and \(M\).
This proves (1).

## Why this criterion alone stops short of an order-N window

Partition the circle into \(K=\lceil1/\delta\rceil\) equal bins.
By counting all ordered pairs in each bin and Cauchy--Schwarz,
\(P_N(\delta)\ge N^2/K-N\).
Thus when \(T\asymp N\) and \(T\delta\to\infty\), the necessary
condition \(P_N(\delta)=o(N)\) for this *error estimate* is impossible.
Contact counting and spectral dephasing alone cannot replace the
signed Heisenberg-window calculation. This does not preclude actual
decorrelation by another mechanism.

## A band-limited sandwich removes the square-root loss

In fact (1) holds with its right side improved to
\[
 C\left[\frac1{T\delta}+\frac{P_N(\delta)}N\right]
 \quad(1/T\le\delta\le1/2).
                                                                    \tag{3}
\]
Here no separation, even for the retained labels, is needed.
The earlier bin proof is convenient when one wants a separate mean-square
bound on a designated exceptional subset. For (3), a band-limited time
sandwich treats the covariance as a whole.

Let \(I=[M+1/2,M+T+1/2]\) and set
\[
 s_\delta(x)=\operatorname{sinc}(\pi\delta x/2),\qquad
 K_\delta(x)=c_0\delta\,s_\delta(x)^4,
 \quad\int K_\delta=1 .
\]
Here \(c_0=3/4\) is the normalizing constant (Parseval against the triangular Fourier transform of \(s_1^2\)) and \(\operatorname{sinc}(0)=1\).
The Fourier support of \(K_\delta\) is in \([-\delta,\delta]\)
by convolution of the four interval indicators. Its tail beyond distance
\(y\ge0\) is at most \(8(1+\delta y)^{-3}\): use unit total mass for \(\delta y\le1\) and integrate the fourth-power tail for \(\delta y\ge1\). Put \(C_1=20\) and set
\[
 L_\delta(x)=C_1\bigl(s_\delta(x)^2+s_\delta(x-1/\delta)^2\bigr).
\]
It also has Fourier support in \([-\delta,\delta]\) and integral
\(O(\delta^{-1})\). The two sine numerators are in quadrature, since
their arguments differ by \(\pi/2\), and both squared denominators
are bounded above by an absolute multiple of \((1+\delta|x|)^2\).
By continuity at the zero denominators this gives
\(L_\delta(x)\ge (4C_1/\pi^2)(1+\delta|x|)^{-2}\), which is at least the tail bound at \(y=|x|\).
Consequently
\[
 F_\pm=1_I*K_\delta
     \ \pm\ L_\delta(\cdot-(M+1/2))
     \ \pm\ L_\delta(\cdot-(M+T+1/2))
]
sandwich \(1_I\) away from the endpoints (in particular on the integers):
the smoothing error is at most the tail of \(K_\delta\) at the distance
to the closer endpoint. Both transforms are supported on
\([-\delta,\delta]\), \(\widehat F_\pm(0)=T+O(\delta^{-1})\),
and \(\int|F_\pm|=O(T+\delta^{-1})\).
The last assertion follows directly from nonnegativity of the
convolution and the two boundary envelopes, including for \(F_-\).

For the positive quadratic form of an amplitude vector with
\(|a_r|\le1\), sandwich the rectangular sum by
\(\sum_m F_\pm(m)|S_m(a)|^2\). The Fourier series of \(F_\pm\)
sampled at the integers equals the periodization of its compactly
supported transform by Poisson summation. The series converges
absolutely (for each fixed window these functions decay as
\(O((1+|m|)^{-2})\)); equivalently, equality follows by computing
the Fourier coefficients of the transform's periodization.
Hence all angular differences with circular length \(>\delta\)
disappear. The diagonal is changed by at most
\(O(N/\delta)\), and each remaining ordered distinct-label pair
costs at most \(C(T+\delta^{-1})\) (at most two aliases meet the
compact support). After division by \(NT\) this proves (3) for
the quadratic form. Polarization gives complex covariances with lag
by including \(e(d\theta_r)\) in the first coefficient vector;
the bounded amplitude constants grow only by a fixed factor.
This derivation never assumes positivity of the original cross terms.

## Signed localization and a precise conditional Heisenberg transfer

The sandwich also retains the *signed* close-pair sum, rather than
replacing it with an unsigned bound. For a coefficient vector \(a\)
(not necessarily bounded by one) define its weighted contact sum,
including the diagonal, by
\[
 E_\delta(a)=\sum_{\|\theta_r-\theta_s\|\le\delta}|a_r|\,|a_s|.
\]
Let \(H=1_I*K_\delta\), let \(x_{rs}\) be the principal representative
of \(\theta_r-\theta_s\), and write
\[
 D_{I,\delta}(x)=
   e((M+(T+1)/2)x)\,\frac{\sin(\pi Tx)}{\pi Tx}\,\widehat K_\delta(x)
 \quad (|x|\le\delta),
 \qquad D_{I,\delta}(0)=1.
\]
The end frequencies at \(\delta=1/2\) have zero multiplier,
so the choice of representative there does not matter. Expanding
the sum with \(H\) and applying Poisson summation gives the signed
identity
\[
 \begin{split}
 \frac1{NT}\sum_{m=M+1}^{M+T}S_{m+d}(a)\overline{S_m(b)}
 ={}&\frac1N\sum_{|x_{rs}|\le\delta}
       a_r\overline{b_s}\,e(d\theta_r) D_{I,\delta}(x_{rs})\\
 &+O\!\left(\frac{\sqrt{E_\delta(a)E_\delta(b)}}{NT\delta}\right).
 \end{split}                                                     \tag{4}
\]
Indeed the error in replacing the indicator by \(H\) is bounded
pointwise by the sum of the two nonnegative endpoint envelopes.
Weighted Cauchy--Schwarz controls the cross error by the geometric
mean of the two weighted square sums. Each square sum is at most
\(C\delta^{-1}E_\delta\), because by Poisson summation its Fourier
multipliers vanish beyond \(\delta\), and are bounded in modulus
by the integral of the envelope. This proves (4), with no appeal
to individual eigenphase simple spectrum.

One direct consequence for the actual model is a conditional full-band
*transfer* statement, not an evaluation of the band. Set
\(c_r=\langle r,A_Nr\rangle-\mu\) in any eigenbasis, for the actual
coherent endpoint and its unchanged normalization. The
[quantitative variance proof](marked_sparse_heisenberg_quantum_rate.md)
gives \(\sum |c_r|^2=O_\tau(N/\log N)\).
For a window of \(T\asymp N\) consecutive times contained in
\([aN,bN]\) with fixed \(0<a<b\), take \(\delta=1/T\).
The positive majorant above gives
\[
 \frac1{N^2}\sum_{m=M+1}^{M+T}|S_m(c)|^2
       \le C\frac{T}{N}\frac{E_{1/T}(c)}N .
\]
If \(L_N\) is the maximum number of phases in a circular
interval of length \(2/T\), with multiplicity, then
\(E_{1/T}(c)\le L_N\sum_r|c_r|^2\) by the inequality
\(2|c_rc_s|\le |c_r|^2+|c_s|^2\). The known exponential endpoint
error is negligible throughout the window, and the common phase
does not change energy. Thus for any bounded nonnegative weights
in the window the difference of the marked and central root
energies (mark divided by \(\mu\)) is
\[
 O_\tau\!\left(\sqrt{L_N/\log N}\right)+o(1).
\]
In particular a weighted contact input \(E_{1/T}(c)=o(N)\),
or the sufficient unweighted bound \(L_N=o(\log N)\), extends
sparse-time transfer to a whole window of length comparable to
\(N\). Neither of these contact estimates nor the unmarked
signed energy limit is inferred here.

### Two other contact inputs

The maximum occupancy condition is not necessary. With
\(d_r=\#\{s:\|\theta_r-\theta_s\|\le1/T\}\), the inequality
\(E_{1/T}(c)\le\sum_r d_r|c_r|^2\) follows by symmetry.
Uniform integrability of the degrees under uniform sampling of the
label, namely
\(\lim_{A\to\infty}\limsup_N N^{-1}\sum_{d_r>A}d_r=0\),
is sufficient: below \(A\) use the quantum-variance estimate,
and above \(A\) use the uniform bound on \(c_r\). In particular,
if the normalized third-order contact count is bounded at a
fixed unfolded radius at least twice the contact scale, as well as the
second-order count, then
\(N^{-1}\sum_r d_r^2=O(1)\). Cauchy--Schwarz and
\(N^{-1}\sum_r|c_r|^4=O(1/\log N)\) give
\(N^{-1}E_{1/T}(c)=O((\log N)^{-1/2})\), so the root-energy
difference is \(O((\log N)^{-1/4})\).

There is also a quantified two-point route without a third-moment
assumption. Let \(P_{2,N}(r)\) count distinct ordered pairs at
unfolded separation at most \(r\); the unfolding multiplies
circular distance by \(N\). With \(T\asymp N\), assume
\(P_{2,N}(R)/N=O(1)\) at a constant radius \(R\ge N/T\).
Cut the coefficients at \(a>0\). The labels with \(|c_r|>a\)
are at most \(C N/(a^2\log N)\). For a pair of good labels use
the weight \(a^2\); for all pairs touching a bad label use the
[TRACE-366 sparse-label bound at order two](../trace-bridge/sparse_factorial_weight_transfer.md).
Its covering scale \(0<\varepsilon\le1\) gives
\[
 \frac{E_{1/T}(c)}N
 \le C_R\left[
 a^2+\frac1{\log N}
     +\frac1\varepsilon
        \left(\frac1{a^2\log N}+\frac{P_{2,N}(\varepsilon)}N\right)
 \right].
\]
The diagonal was handled directly by the variance estimate.
If a quantitative contact hole
\(P_{2,N}(\varepsilon)/N=O(\varepsilon^{1+\beta})\) holds
at \(\varepsilon=(\log N)^{-1/(2\beta+1)}\), with \(\beta>0\),
take \(a^2=(\varepsilon\log N)^{-1/2}\).
The resulting root-energy difference is
\(O((\log N)^{-\beta/(4\beta+2)})\). This is
\(O((\log N)^{-1/5})\) under the quantitative sine-type
cubic contact bound. Mere knowledge of a repulsive limiting
target need not supply this rate at the moving contact scale.
Neither quantitative contact hypothesis has been established
for the physical family here.

For exact discrete Dirichlet-window coefficients, an explicit constant and a narrower endpoint contact radius, see the [fully discrete alternative](marked_signed_contact_localization.md).
