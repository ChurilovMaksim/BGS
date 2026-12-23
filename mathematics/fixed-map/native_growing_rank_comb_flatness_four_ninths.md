# Native growing-rank comb flatness at the four-ninths threshold

**Claim:** `BGS-TRACE-1120`.

Keep the literal \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), \(N=41^n\). Let \(L=41^d\), \(1\le d\le\lfloor n/2\rfloor\), and \(P=N/L^2\) (now allowed to grow). For the exact isotropic joint blocks \(P_\chi\) of the \(L\)-torsion Weyl group, each rank P, there is a uniform one-step bound
\[
  \sup_{\chi,\psi}\|P_\chi U_NP_\psi\|_{\rm op}
 \ll \frac{N^{2/3}}{L^{3/2}}+L^{-3/2}
 \qquad(N^{4/9}\le L\le\sqrt N).
 \tag{1}
\]
Thus whenever \(L\ge N^{4/9+\eta}\) for fixed \(\eta>0\), individual eigenstates have color weight at most \(1/2+O_\eta(N^{-3\eta/2})\), Shannon entropy at least \((3\eta/2)\log N-O(1)\) at this depth, and at most \(1/2+o(1)\) mass on every family of at most \(N^\sigma\) such colors for fixed \(\sigma<3\eta/2\). The internal dimension can grow up to \(N^{1/9-2\eta}\). This is an actual one-step extension below maximal depth, not a result at fixed order-41 depth, and not a uniform t>1-clock bound.

## 1. Exact internal Fourier saving

The torus comb formulas (3)–(5) of [the maximal-isotropic proof](native_maximal_comb_flatness_individual_entropy.md) hold verbatim for \(P=N/L^2\), with no upper bound on P: its basis vectors \(\phi_{r,s,\ell}\), \(0\le \ell<P\), have L position samples, PL momentum samples, and the cross product of their mesh increments divided by N is the integer \(jh\). Write \(q_{\ell'}'=x'_0/N,\ v_h=s/N+h/(PL)\) and
\[
 B_{\ell',h}=L^{-1}\sum_{j=0}^{L-1}e_L((s-s')j)b_N(q_{\ell'}'+j/L,v_h).
\]
Removing the separable input/output phase in (5), the block entries are
\[
 K_{\ell'\ell}=(PL)^{-1}\sum_{h=0}^{PL-1}e_{PL}((r'-r)h)
                         e_P((\ell'-\ell)h) B_{\ell',h}.
\]
Group h modulo P and take exact P-point Parseval in \(\ell\). By Cauchy--Schwarz on the L entries in each residue,
\[
 \sum_\ell|K_{\ell'\ell}|^2
  =(PL^2)^{-1}\sum_{a\bmod P}
      \left|\sum_{h\equiv a}e_{PL}((r'-r)h)e_P(\ell'h)B_{\ell',h}\right|^2
  \le (PL)^{-1}\sum_h |B_{\ell',h}|^2.
 \tag{2}
\]
Consequently the op norm costs only \(\sqrt P\) times a uniform bound on the inner normalized oscillatory sum (via Frobenius), rather than P times a supremum of full matrix entries. \(M_N\) still permutes these isotropic color spaces, so this suffices for U.

## 2. Literal derivative transversality with only O(1) intervals per dyadic amplitude

Use the audited exact mixed one-kick formula \(b_N=e^{iN\Phi}a+E_N\), with uniform smooth amplitude, \(\|E_N(\cdot,v)\|_{\ell^2_N(q)}\ll N^{-1}\) and \(\|\Phi/\tau-g\|_{.17}<10^{-59}\). On any L-point q row the E term has absolute normalized average \(\ll(NL)^{-1/2}\) by restriction and Cauchy--Schwarz.

In radians \(u=2\pi q\), put \(x=\cos7u\), \(b=(1+\cos u)(.1+.01\sin u)\), \(a_0=(1-\cos u)/100\), \(h=-.6\cos(2\pi v)+.8\sin(2\pi v)\). Then \(g=x C+D\), \(C=1-b+a_0h\ge .76\), \(D=b-.1+a_0h\). From \(b=.1+.1\cos u+.01\sin u+.005\sin(2u)\) one obtains, for both C and D, derivative bounds \((.13,.14,.16,.20)\) in orders 1 through 4. Thus
\[
 |\partial_u^3g-343 C\sin 7u|
 \le 3\cdot49\cdot.13+3\cdot7\cdot.14+2\cdot.16=22.37.
\]
For \(|\sin7u|\le.1\), \(|\cos7u|\ge\sqrt{.99}\) and the main fourth derivative \(2401 C\cos 7u\) has magnitude above 1810. The remaining terms have total at most \(4\cdot343\cdot.13+6\cdot49\cdot.14+4\cdot7\cdot.16+2\cdot.20<225\), using a coarse bound on sine; using the actual restriction \(|\sin7u|\le.1\), the bound is \(<64\). In particular the fourth derivative has the cosine sign and magnitude \(>1700\) there. On the complement \(|\partial_u^3g|\ge343\cdot.76\cdot.1-22.37>3.6\) and has the sine sign. The tiny fixed analytic difference of \(\Phi/\tau\) from g transfers both strict statements (Cauchy at a fixed smaller radius, including the radians conversion). Therefore every p row has sublevel \(|\partial_u^3(\Phi/\tau)|\le t\), \(0<t\le1\), of length \(O(t)\) on a bounded number of monotone pieces, and \(O(tL+1)\) grid points. Moreover each signed dyadic amplitude band \(t\le|\partial_u^3(\Phi/\tau)|\le2t\) has only O(1) intervals, uniformly in v and t. The region above fixed amplitude is handled by O(1) intervals, using the fixed sine-sign complement and the monotone near-zero intervals. A shifted row crosses the periodic cut at most once.

Set \(\mu=N/L^3\), so \(N^{-1/2}\le\mu\le N^{-1/3}\) in (1). On a dyadic good interval the discrete phase including any linear detuning has third derivative with one sign between fixed multiples of \(\mu t\) (fixed factors from \(\tau\) and radians are allowed). Weyl differencing with \(H\asymp(\mu t)^{-1/3}\), followed by the usual second derivative bound for the h-differences, gives the normalized estimate
\[
 C\big((\mu t)^{1/6}+L^{-1/2}(\mu t)^{-1/6}\big)
\]
for each interval and every partial sum. Indeed the squared bound divided by \(L^2\) is \(O(H^{-1}+(\mu t)^{1/2}H^{1/2}+L^{-1}(\mu t)^{-1/2}H^{-1/2})\). The trivial bound covers intervals shorter than H by \(H/L\le(H/L)^{1/2}\) when \(H\le L\). Amplitude partial summation costs a uniform \(C^1\) bound. Choose the smallest dyad \(t_{\min}\asymp\mu^{1/6}\); all these H are \(\ll N^{7/36}<L\). The bad fraction is \(O(\mu^{1/6}+L^{-1})\). Summing good dyads geometrically gives
\[
 O\left(\mu^{1/6}+L^{-1/2}\mu^{-1/6}t_{\min}^{-1/6}\right)
   =O\left(\mu^{1/6}+N^{-1/6}\mu^{-1/36}\right)
   =O(\mu^{1/6}).
\]
Here \(\mu\ge N^{-1/2}\) and \(L\ge N^{4/9}\) absorb both the second term and \(L^{-1}\). Thus \(|B_{\ell',h}|\ll\mu^{1/6}+(NL)^{-1/2}\) uniformly in all rank indices, colors, and momentum rows. By (2), multiplication by \(\sqrt P=\sqrt N/L\) gives (1).

The eigenstate conclusions now follow by the same direct compression inequality, then block-norm interpolation and the \(|\mathcal S|\) block row/column estimate from the independently audited maximal-comb proof. This proof deliberately uses only one-kick transversality, so does not assert fixed powers at the same \(4/9\) threshold. A single fixed coarse color contains far more of these fine colors than their polynomial-family escape theorem permits; no coarse purity bound or microscopic angular square tail follows simply from the resulting Shannon entropy.

## 3. Every fixed clock for subpolynomial growing rank; spectral projection bound

For any allowed sequence \(P=N^{o(1)}\) (which can tend to infinity much faster than any power of \(\log N\)), the fixed-clock exact plane-comb analysis of [the maximal-depth proof, §4](native_maximal_comb_flatness_individual_entropy.md), extends to every fixed \(r\ne0\). The precise normalization of the position-comb double sum is \(O((\sqrt P L^2)^{-1})\), before its \(L^2\) terms, with \(N=PL^2\). The fixed-power analytic action has a nonzero third directional derivative in a primitive diagonal or coordinate direction, so the two-dimensional compact small-ball estimate with exponent \(\beta_r>0\) holds as in that proof. Grid-cell thickening costs \(O(1/L)\). On each good line interval the third derivative scale is \(P/L\) rather than \(1/L\); repeat the differencing estimate above with \(H\asymp (P/L)^{-1/3}\), the lower derivative factor \(\delta\), and at most \(O(\delta^{-1})\) good intervals per row. Before the scalar \(1/\sqrt P\) the resulting entry bound is
\[
 O_r\left(N^{-1/5}+\delta^{\beta_r}
         +\delta^{-5/4}[(P/L)^{1/6}+N^{-1/6}]\right).
\]
Here \(L=N^{1/2-o(1)}\), so \(\delta=N^{-1/200}\) makes all terms powers of N; multiplication by P for op norm leaves only the factor \(\sqrt P=N^{o(1)}\), preserving a power bound \(\sup_{\chi,\psi}\|P_\chi U_N^rP_\psi\|\ll_r N^{-\gamma_r}\). The proof also gives this at each predetermined finite clock set for some sufficiently small fixed power bound \(P\le N^{\epsilon}\), with \(\epsilon\) depending on the clock set; there is no common \(\epsilon\) for all clocks asserted.

For each normalized v in one such color, the scalar spectral measure \(\mu_v\) then has nonzero fixed Fourier coefficients \(o(1)\), uniformly over v and the color. It follows uniformly over all arcs I that
\[
 \|P_\chi E_I P_\chi\|
       =\sup_{\substack{\|v\|=1\\v\in{\rm ran}\,P_\chi}}\mu_v(I)
       \le |I|/(2\pi)+o(1).
\]
For explicit uniformity, first take a fixed finite grid of arc endpoints; outer-approximate each grid arc by a fixed positive continuous majorant with integral arbitrarily close to its length, and approximate these finitely many functions by trigonometric polynomials. An arbitrary moving arc lies in a grid arc of at most two mesh steps greater length. Send N to infinity first and then take the approximation and mesh errors to zero. This also handles a point mass by enclosing it in a small arc; taking \(v=P_\chi u/\|P_\chi u\|\) for an eigenstate \(u\) gives \(\sup_{u,\chi}\|P_\chi u\|^2=o(1)\) even at subpolynomially growing internal rank.

For microscopic I the displayed operator-norm bound is color-resolved and \(o(1)\), not \(O(1/N)\); summing over the \(N/P\) colors or their P internal dimensions does not give a dimension-free trace bound. This is the exact limitation when trying to infer unweighted microscopic occupancy.
