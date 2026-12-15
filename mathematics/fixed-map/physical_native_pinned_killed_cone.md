# A superlinear-rank root sector of the physical no-meeting trace is negligible

**BGS-TRACE-762.** Use the unchanged physical unitary
\(U_N=\exp(i\tau N A_N)M_N\), \(\tau=10^{-80}\), zero character and odd \(N\).
On the matrix Hilbert space with inner product \(\operatorname{tr}(A^*B)\),
let \(V=\operatorname{Ad}_{U_N}\), let \(D\) retain only site-diagonal matrix
entries, and put \(Z=I-D\), \(H=ZVZ\). Traces of superoperators below
are unnormalized. For positive \(m\), \(\operatorname{Tr}_{\mathrm{HS}}H^m\)
is the exact cyclic sum of pairs of site paths never meeting at a site
at an integer clock. It is the no-meeting term, not the full form factor.

Let \(E\) project onto the raw Weyls with centered labels
\[
  0<\max(|q|,|p|)\le R,\qquad p\ne0,\qquad
  9p^2\le8q^2\quad\text{or}\quad9q^2\le2p^2 .
\]
For \(R\to\infty\), \(R=o(N)\), its rank is \(d=2\sqrt2 R^2+O(R)\). Set
\[
 J=\left\lfloor\log_6\frac{N}{50(R+\lceil\log N\rceil)}\right\rfloor,
 \quad w_m=16(1-4|m/N-3/2|)_+^2,\quad k=\lfloor m/2\rfloor,\quad l=m-k.
\]
There are absolute-in-\(N,R\) bounds
\[
 \left|N^{-2}\sum_m w_m\operatorname{Tr}_{\mathrm{HS}}(E H^m E)\right|
    \ll \frac d{NJ},\qquad
 N^{-2}\sum_m w_m\sum_{a,b\in E}
             |(H^k)_{ab}(H^l)_{ba}|
    \ll \frac d{NJ}.                                                   \tag{1}
\]
Here \(a,b\in E\) means Weyl labels in its defining set. The first
statement is a *signed* bound across clocks with unrestricted opposite
half-label: its summand is \(\sum_{a\in E,b}(H^k)_{ab}(H^l)_{ba}\).
The second also bounds the effect of arbitrary complex masks of modulus
at most one on the indicated two-ended, coherently summed half amplitudes.
At \(R=\lfloor\sqrt N(\log N)^{1/4}\rfloor\) both bounds are
\(O((\log N)^{-1/2})\); this removes \(\asymp N\sqrt{\log N}\)
root labels and covers \(\asymp N^2\log N\) ordered two-ended channels.
Root removal does not suppress paths rooted outside \(E\) when they
visit \(E\) at some other clock.

## The exact whole-step selector

The raw Weyl at \((q,p)\) has nonzero site entries only in row \(x\),
column \(x+p\), so \(Z\) is the multiplier \(1_{p\not\equiv0\pmod N}\).
Use the integer-cover transfer \(V_\infty\), bare permutation \(T\),
diagonal weight \(h\) and its weighted middle and end caps from
[TRACE-752](physical_native_open_weyl_cone_frame.md). Write
\(S=h V_\infty h^{-1}\), \(S_0=h T h^{-1}\).
The selector \(Z_0=1_{p\ne0}\) commutes with \(h\) and the finite
cutoffs, and \(Z_0E=E\). On the cover insert it only at the two
ends of each **complete** step. The new middle is \(Z_0 S Z_0\);
the two new caps are \(Z_0 S h E\) and \(E h^{-1} S Z_0\).
The old middle and end-cap bounds pass to these operators by
multiplication by projections. In particular the middle contraction
constant on the nonzero sector remains \(\rho=.9\), and the three
differences from their bare counterparts have norm at most
\(\epsilon=10^{-42}\). The bare capped product cannot return to
the cone: it is the old single bare path with possible deletion.
The lag-one norm is at most \(\epsilon\); at lag \(n+2\) the
telescoping bound is
\((2+\epsilon)\epsilon\rho^n+\epsilon n\rho^{n-1}\), where the
second term is zero at \(n=0\). Weight cancellation for nonzero
moments is via the same finite cutoffs and strong limits as TRACE-752.

Apply the degree cutoff of [TRACE-690 (B9)](physical_native_cyclic_insertion_frame.md)
at the incoming centered label of each complete step. Adding either
selector preserves its \(O(N^{-18})\) one-step operator error, and
the true killed transfers are contractions, so at lag \(j\le J\)
the power error is \(O(jN^{-18})\). From \(E\), the retained
paths and their partial kick labels stay in the centered cell
by the no-wrap bound of TRACE-752. In particular the finite and
integer selectors agree at every *complete-step* endpoint.
No selector is imposed at a partial kick word. Thus
\[
  \sum_{1\le j<J}\|EH^j E\|\le 122\epsilon+O(J^2N^{-18}).             \tag{2}
\]
The two-sided finite compression in (2) is of the actual killed
powers, not the killed compression of the unrestricted powers.

## Long windows for the contraction

For any contraction \(G\) and unit vector \(x\), the moments
\(\langle x,G^s x\rangle\) for \(s\ge0\), extended by conjugation
at negative indices, are the moments of a positive probability
measure. For example, the real part of its generating Cayley
transform is positive since \(I-|z|^2G^*G\ge0\) in the disk.
If the sum of the moduli of the first \(J-1\) nonconstant moments
is bounded, a translated \(J\)-term Fejér peak gives measure
\(O(1/J)\) on every arc of length \(1/J\).

Take \(G=H\) and \(x\in\operatorname{ran}E\) in (2). The a.e.
derivative of \(w(t)=16(1-4|t-3/2|)_+^2\) has total variation
512. The hat-function formula for a discrete second difference,
with the sampled hats forming a partition of unity, gives
\(\sum_m|\Delta^2 w(m/N)|\le512/N\).
Consequently the canonical multiplier
\(\Psi_N(\theta)=N^{-1}\sum_m w_m e(m\theta)\)
is bounded by \(C\min(1,(N\|\theta\|)^{-2})\).
The integral of its absolute value against the preceding
measure is \(O(1/J)\), by splitting into arcs of size \(1/J\).
The numerical radius, hence the norm by polarization, of
\(N^{-1}\sum_m w_m E H^m E\) is \(O(1/J)\).
Taking its trace and dividing by \(N\) proves the first bound of (1).

For the second, apply the same moment argument to the contraction
\(X\mapsto HXH^*\) on the superoperator Hilbert--Schmidt space
with unit vector \(E/\sqrt d\). Its moments are
\(q_s=\|E H^s E\|_{\mathrm{HS}}^2/d\ge0\) for \(s\ge0\);
(2) bounds the sum through \(J-1\). On any interval of \(L\ge J\)
clocks a shifted Fejér time profile of length \(2L\) majorizes
the average of these nonnegative moments up to a constant.
Discarding its central phase in the spectral integral and using
the same arc-mass bound gives \(L^{-1}\sum q_s=O(1/J)\)
on that interval. More explicitly the normalized kernel is
bounded by \(C\min(1,(L\|\theta\|)^{-2})\). Cauchy over
the two labels bounds the inner sum of (1) by
\(d\sqrt{q_kq_l}\le d(q_k+q_l)/2\). Both half clocks occur
with multiplicity at most two and range over intervals of length
comparable to \(N\). This proves the second bound.

This result does not estimate the remaining roots, the full
no-meeting trace or the Schur log-determinant remainder; it makes
no inference about \(V_N\to8/3\).
