# The true signed orbit strata have binomial entropy, of both signs in every bulk four-layer window, on density-one Heisenberg clocks

Use the actual fixed, original odd-dimensional \(\tau=10^{-80}\) operator \(U_N\) and its full W6 root amplitudes on \(N<m<2N\). Adopt the exact signed hierarchy \(C_{r,j}\) in groth-recovery/native_signed_laguerre_matched_multiplicity_hierarchy.md, SHA256 a746841688884418b4d19dbbbf89010345d35707b0197e6a0ee7fc53309e64cf (LH). There are \(r\) ordered positive and \(r\) negative factors of the same original clock. The integer \(j=\sum_\gamma\min(n^+_\gamma,n^-_\gamma)\) counts the true shared geometric multiplicity, once, not the number of labels witnessing a match. Let \(q=r-j\) count unmatched copies on each shore, \(S=\operatorname{Tr}U_N^m\) up to an irrelevant common phase, \(A=\sum_\gamma d_\gamma^2|\beta_\gamma|^2=m(1+O(e^{-c m}))\), \(x=|S|^2/A\), and
\[
 c_q=\frac{C_{r,r-q}}{r!A^r},\qquad h(t)=-t\log t-(1-t)\log(1-t),\quad 0\le t\le1
\]
with \(0\log0=0\). Each \(c_q\) is *real*: interchanging the two shores conjugates the product while preserving exactly \(q\). These are complete signed strata of the unchanged true physical operator, not individual positive atom masses.

**Theorem.** First, on every sequence of actual clocks and orders \(r\to\infty\), \(r=o(m)\) for which \(x/r\to0\), uniformly for \(q/r\) in each fixed compact subinterval of \((0,1)\),
\[
 \frac1r\log\max_{j\in\{q-1,q,q+1,q+2\}} (c_j)_+
      = h(q/r)+o(1),\qquad
 \frac1r\log\max_{j\in\{q-1,q,q+1,q+2\}} (-c_j)_+
      = h(q/r)+o(1).                                                  \tag{1}
\]
In particular each four-layer block in this range contains genuine positive and negative strata of the stated size. We do not make a pointwise lower claim on one designated Laguerre polynomial, which could be zero. Both positive and negative finite measures on the unmatched fraction,
\[
              \nu_r^\pm=\sum_{q=0}^{r}(\pm c_q)_+\,\delta_{q/r},
\]
have total mass \(\exp[(\log2+o(1))r]\), and **each**, when divided by its own total, obeys the full large-deviation bounds at speed \(r\) with rate \(I(t)=\log2-h(t)\) on \([0,1]\). Thus exponentially large signed cancellation from actual strata is concentrated around half-shared multiplicity, with both signs locally present at every fixed interior fraction. In contrast
\[
 \sum_q c_q=\frac{x^r}{r!}=o(1)^r,
\]
with zero allowed. The positive and negative masses agree to relative \(1+o(1)\). Their scale in original unnormalized units is \(r!m^r\exp[(\log2+o(1))r]\); the exact hard matched contribution alone is of order \(r!m^r\).

Second, the condition \(x/r\to0\) holds **unconditionally on a density-one set of the actual Heisenberg clocks**, uniformly locally, for every integer \(r=r_N\) such that
\[
                 \frac{N}{\log N}=o(r),\qquad r=o(N).                 \tag{2}
\]
One and the same good set works throughout the full band at this order. More precisely write \(P=P_F(-\phi/2)>0\) for the actual half pressure, \(\ell=\lfloor\log N/(2P)\rfloor\), and let \(1\le H_*(N)\le N-1\) be any minimum interval length with
\[
 d_N=\frac{N}{r}\left(\frac1\ell+\frac1{H_*}\right)\longrightarrow0 .
\]
Then \(\mathcal E_N=\{N<m<2N:x_m/r>\sqrt{d_N}\}\) has
\[
 \sup_{\substack{J\subset (N,2N)\cap\mathbb Z\ \mathrm{consecutive}\\ |J|\ge H_*}}
         \frac{\#(\mathcal E_N\cap J)}{|J|} \le C\sqrt{d_N}.           \tag{3}
\]
In particular one can take \(H_*=\ell\), so every logarithmic-size window already contains an asymptotically full proportion of good original clocks. For any choice of good \(m\), (1) and the large-deviation and sign conclusions apply, without an origin average, random matrices, phase reassignment, a clock average of the signed strata, or assuming a form-factor limit. The result is a sublinear-order negative/positive hierarchy, not the value of the original order-one \(-4/3\) target.

## 1. Access to genuine good clocks from a verified physical Gram estimate

TRACE632, physical_native_raw_clock_pressure_prefix.md (C1), specifically bounds the all-start average of the **original** \(|\operatorname{Tr}U_N^m|^2/N^2\) by \(1/q_0+O(q_0^{-3}+q_0/H)\) on a block of length \(H\), \(q_0=\lfloor\log N/P\rfloor\). For completeness its actual short-clock bound (C4) permits the sharper elementary local error needed for (3): \(|\operatorname{Tr}U_N^h|\le Ce^{Ph}\) for \(1\le h<\ell\), so this is at most \(C\sqrt N\). In normalized Hilbert--Schmidt space the powers \(U_N^t\) for any \(\ell\) consecutive integers are unit vectors with off-diagonal Gram entries of modulus at most \(C/\sqrt N\). Gershgorin or Schur therefore gives Gram operator norm \(1+O(\ell/\sqrt N)\), independent of the starting clock. Apply the analysis operator to the unit identity matrix to obtain \(\sum_{t\in J_0}|\operatorname{Tr}U_N^t/N|^2\le1+o(1)\) on every full or shorter such interval. This local Bessel mechanism already appears in physical_native_raw_chord_free_gap.md, around (F9); neither C4 nor the original macroscopic \(N^3/\log N\) order is claimed as new. Cover any \(J\) in (3) by \(\lceil |J|/\ell\rceil\) intervals. Since \(A_m\ge c N\) uniformly there,
\[
 \frac1{|J|}\sum_{m\in J} x_m/r\le C (N/r)(\ell^{-1}+|J|^{-1})\le C d_N .
\]
Markov's inequality proves (3). The use of TRACE632 is a bound on a positive auxiliary average of the true traces, not a weighted average over signs masquerading as a single good clock. Neither its comparison spectra nor a full Heisenberg upper bound of order \(N^2\) is used.

## 2. A two-consecutive-polynomial lower bound which survives moving zeros

The ordinary Laguerre polynomials here are the exact finite polynomials \(L_n(x)=\sum_{j=0}^n\binom nj(-x)^j/j!\). Their classical three-term identity, see [NIST DLMF §18.9(i), Table 18.9.1](https://dlmf.nist.gov/18.9#i), or verify the coefficient of each \(x^j\) directly by Pascal, is
\[
 (n+1)L_{n+1}=(2n+1-x)L_n-nL_{n-1},\qquad L_0=1,\quad L_1=1-x.       \tag{4}
\]
The following simple norm estimates are included so that no uniform Plancherel--Rotach expansion, separation from a zero, or oscillatory-phase selection is assumed. First for all \(n\le r\),
\[
 |L_n(x)|\le \sum_{j\ge0}\frac{(nx)^j}{(j!)^2}
       \le \sum_{j\ge0}\frac{(2\sqrt{nx})^{2j}}{(2j)!}
       \le e^{2\sqrt{nx}}=e^{o(r)}
\]
uniformly when \(0\le x=o(r)\). The second inequality uses \(\binom{2j}{j}\le 4^j\).

We claim \(\max(|L_q|,|L_{q+1}|)\ge e^{-o(r)}\) uniformly for \(q/r\) in a fixed compact subset of \((0,1)\). Put \(n_0=\lceil\sqrt{r(1+x)}\rceil\), \(\eta=\sqrt{(1+x)/n_0}\). Then \(n_0=o(r)\), \(0<\eta=o(1)\), \(1/n_0\le\eta\), and eventually \(q>n_0\). Let \(D_n=L_n-L_{n-1}\), \(M_n=\max(|L_n|,|D_{n+1}|/\eta)\). Rewriting (4) backwards gives
\[
 D_n=(1+1/n)D_{n+1}+(x/n)L_n,\qquad L_{n-1}=L_n-D_n .
\]
For \(n\ge n_0\), \(x/n\le\eta^2\). Thus \(|D_n|/\eta\le(1+1/n+\eta)M_n\) and \(|L_{n-1}|\le[1+(1+1/n)\eta+\eta^2]M_n\). Both are \(\le(1+4\eta)M_n\) when \(N\) is large. It follows that \(M_{n_0}\le e^{4r\eta} M_q\). The unweighted pair at \(n_0\) is bounded by \((1+\eta)M_{n_0}\). For \(1\le n\le n_0\), the inverse companion equation directly gives
\[
 \max(|L_{n-1}|,|L_n|)\le[3+(x+2)/n]\max(|L_n|,|L_{n+1}|).
\]
Since \(x+2\le 2n_0\) eventually, the product of these factors is at most \(3^{n_0}\prod_{n=1}^{n_0}(1+n_0/n)=3^{n_0}\binom{2n_0}{n_0}\le12^{n_0}\). Finally \(M_q\le(1+2/\eta)\max(|L_q|,|L_{q+1}|)\). Starting with \(|L_0|=1\), this proves the claimed lower because \(n_0=o(r)\), \(r\eta=o(r)\), and \(\log(1+2/\eta)=O(\log(r+2))\). These estimates are uniform as soon as the upper bound on \(x/r\) tends to zero.

To force **both signs nearby** rather than just a nonzero magnitude, let \(V_n=(-1)^n L_n(x)\) and choose \(n\in\{q,q+1\}\) attaining the preceding lower bound. Then
\[
 (n+1)V_{n+1}+nV_{n-1}=-(2n+1-x)V_n.
\]
At a bulk \(q\) and \(x=o(r)\), the coefficient \(2n+1-x\ge n\) eventually. If \(V_n>0\), one of its two neighbors is at most \(-n V_n/(2n+1)\le-|V_n|/3\); if \(V_n<0\), one of them is at least \(|V_n|/3\). All required indices lie in \(\{q-1,q,q+1,q+2\}\). This alternating-sign conclusion concerns the signed normalization \(V_n\), not the raw \(L_n\).

## 3. Exact W6 layers and entropy of both signs

LH, valid simultaneously for every layer at these original clocks and \(r=o(m)\), gives \(c_j=\binom rj V_j+O(e^{-c_0m})\) in the unmatched-count indexing used here. On the fixed four-index window Stirling gives \(\log\binom rj=r h(q/r)+O(\log(r+1))\), uniformly in each fixed interior range. The lower on one polynomial and its opposite-sign neighbor survives the exponentially small additive error, yielding both sides of (1). The global upper, uniform at endpoints as well, follows from \(\binom rq\le \exp[r h(q/r)]\) and the upper in §2. For each of \(\nu^+_r,\nu^-_r\), summing the latter over at most \(r+1\) indices gives total mass at most \(\exp[r\log2+o(r)]\). Using (1) near \(q/r=1/2\) gives the matching lower. Their difference in total mass equals exactly \(x^r/r!\le(e x/r)^r\), so both cumulative signs agree to relative \(1+o(1)\); no cancellation approximation needs to resolve this very small signed difference.

For a closed set \(F\subset[0,1]\), summing the same upper on \(q/r\in F\) yields the usual \(\limsup r^{-1}\log\) normalized mass \(\le-\inf_F I\) (\(\log0=-\infty\)). For a nonempty relatively open set take interior \(t\in(0,1)\) in it, put \(q=\lfloor tr\rfloor\), use (1) separately for each sign, and optimize \(h(t)\). Continuity gives the same supremum if an endpoint belongs to the open set. This proves the matching \(\liminf\) and the full two LDPs. The proof does not identify a central-limit variance or claim separate signs at every individual \(q\). It establishes extensive cancellation among actual signed multiplicity strata at growing sublinear order; it neither extrapolates down to order one nor verifies the Sine₂ conjecture.
