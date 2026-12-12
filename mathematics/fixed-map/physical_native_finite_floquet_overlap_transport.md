# Overlapping return clusters: an actual transport bound through the period 207 case

**BGS-TRACE-634**. Independently reviewed analytic source.

12 December 2026. **Finite extension**, for independent audit. Keep the literal zero-twist model, all notation and the orbit-moment calculation of **raw_clock_floquet_transition** (L), and the canonical weight of **raw_clock_literal_canonical_pair**. The smaller-kick requirement \(Rt<.015\) of L §2 is **not imposed**. Here \(R=201,202,\ldots,208\), N the odd part of \(\gcd(a_R-1,b_R)\), and \(\tau=10^{-80}\) as before. The bare algebra and conditional **bare** moment estimates (L4),(L7)–(L9) are checked at these eight additional sizes in the accompanying exact replay. No limit at fixed coupling is claimed.

## 1. Results

With \(E_R=R N^{-3}\sum_{N<m\le2N}|\mathrm{Tr}\,U^m|^2\) and \(\Delta=\Delta_{2,N}(b_*)\),
\[
 \begin{array}{c|c|c}
 R & \max\{E_R,\ (R/N)\Delta/J_0\} & \Delta\\\hline
 201,\ldots,206,\ 208 & <.58 & >.55\\
 207 & <.72 & >.022
 \end{array}
 \tag{O1}
\]
The older **pell_microscopic_window.md** gave \(>.001\) at \(h_{207}\) by keeping the first return. Here the actual Heisenberg band is also bounded from above. The largest dimension is \(N=h_{207}=8580979595478143954656616202175343242743343779428011232600606964941898988567007\). Both the upper and lower apply despite \(Rt>17\) at 207: treating every bare eigenspace as an isolated perturbed disc by an operator norm estimate would not work there. No monotonicity in R and no extrapolation beyond the specified table is asserted.

## 2. Transport with a sharpened commutator bound

Write \(\mathrm{tr}=\mathrm{Tr}/N,\ \|\cdot\|_2^2=\mathrm{tr}|\cdot|^2\). Use \(M,A,\ A_j=M^jAM^{-j},\ Q=R^{-1}\sum A_j,\ v=\mathrm{tr}Q^2=.41269925/R,\ t=N\tau,\ H=Rt\sqrt v,\ c=Nt\sqrt v\). Define
\[
 g_j=(R-2j)/(2R),\qquad G=\sum_{j=0}^{R-1}g_j A_j,\quad
 U'=e^{-itG}U e^{itG},\quad V=e^{itQ}M .
\]
Then \(G-MGM^{-1}=A-Q\). As in pell_microscopic_window §3, the unitary Duhamel product inequality applied twice gives
\[
 \|U'-V\|_2\le \frac{t^2}{2}
              (\|[G,A]\|_2+\|[G,Q]\|_2)\le Ct^2/R.
 \tag{O2}
\]
In fact \(U'M^{-1}=e^{-itG}e^{itA}e^{itMGM^{-1}}\). First combine the first two factors, then note that \([A-G,MGM^{-1}]=[Q,MGM^{-1}]\) has norm **exactly** \(\|[G,Q]\|_2\), since \(M\) commutes with Q. The product inequality \(\|e^{itX}e^{itY}-e^{it(X+Y)}\|_2\le t^2\|[X,Y]\|_2/2\) for self-adjoint X,Y follows by differentiating with an interpolating intermediate time and integrating the inner commutator. The altered centering of \(g_j\) is intentional.

Here are the integer controls for C. Use raw Fourier coefficients \(a_u\) of A **before** grouping. For each \(u,w\) from its 32 labels and \(1\le j<R\), write
\[
 y=u+S^j w\bmod N,\quad d=\operatorname{dist}(\det(u,S^jw),N\mathbb Z),\quad
 b_{u,w,j}=|a_u|\,|a_w|\min(2,44d/(7N)).
\]
The raw Weyl commutator coefficient is bounded by this since its modulus contains \(2|\sin(\pi d/N)|\). Aggregate to
\[
 L_y=\sum_{u,w,j:\,y}|R-2j|b_{u,w,j}/2,\qquad
 B_D=\sum_{u,w,j:\,D(y)=D} b_{u,w,j},
 \quad D(y)=(y_1^2-2y_2^2\bmod N,\gcd(N,y_1,y_2)).
\]
Then \(R^2\|[G,A]\|_2^2\le\sum L_y^2\) by Weyl orthogonality. For the second commutator pair opposite **ordered times before the norm**:
\[
 R[G,Q]=\tfrac12\sum_{j=1}^{R-1}\sum_{i=0}^{R-1}
       (g_i-g_{i+j\bmod R})\,M^i[A,A_j]M^{-i}.
\]
If y has orbit length \(d_0\mid R\), folding \(g_i\) on each residue \(a\bmod d_0\) gives \((d_0-2a)/(2d_0)\). Thus the folded difference sequence, putting \(l=j\bmod d_0\), has squared norm \(l(d_0-l)/d_0\le R/4\); the factor \(1/2\) outside gives the bound \(\sqrt R/4\) on the normalized Hilbert-Schmidt norm of each rotated Weyl sum, before its commutator coefficient. Different output orbits are orthogonal. For odd R, opposite nonzero orbits are distinct, have the same total bound by the antipodal symmetry, and lie in the same D. The zero output has zero commutator. Thus as in L §3, with \(\sigma=2\) for odd R and \(1\) for even R, one may use
\[
 C=\tfrac12\left[(\sum L_y^2)^{1/2}
               +(R\sum B_D^2/(16\sigma))^{1/2}\right].
 \tag{O3}
\]
The replay rounds all coefficient moduli upwards and uses upper rational square roots.

Use orthonormal eigenbases of V and \(U'\), choosing the former jointly for M and Q. The squared moduli of basis overlaps divided by N give a coupling of their two uniform labelled spectra; both marginals are uniform even with multiplicities. Write \(\omega_\ell e^{it\sqrt v X}\) for the V side, where X has the **bare** conditional law of L §3 at anchor \(\omega_\ell\) and \(\Pr(\ell)=a_\ell\). Denote the true eigenvalue by \(e^{i\theta}\) and set \(\delta_\theta\) equal to its principal angular displacement from that V value. Then
\[
 \mathbb E |e^{i\delta_\theta}-1|^2=\|U'-V\|_2^2,\qquad
 \varepsilon=\frac{Ct}{R\sqrt v},\qquad
 \widetilde X=X+\frac{\delta_\theta}{t\sqrt v}.
\]
Thus \(\theta=\arg\omega_\ell+t\sqrt v\,\widetilde X\bmod2\pi\), and
\[
    (\mathbb E\widetilde X^2)^{1/2}\le1+(\pi/2)\varepsilon
 \tag{O4}
\]
by \(\mathbb E X^2=1\) and the chord bound. This is an exact coupling, **not** a nearest-disc labeling. In particular the conditional distribution of \(\widetilde X\) can be fractional. The exact guards give \(c>10^{60},\ t\sqrt v<1/200\) and
\[
 (\varepsilon,H)<(.01,.136)\ \ (R\ne207),\qquad
 (\varepsilon,H)<(.045,.794)\ \ (R=207)
 \tag{O5}
\]
coordinatewise.

## 3. Upper via physical-angle collisions

Let \(d\in[0,\pi]\) be the distance of two independent true eigenangles. The two raw energies \(E_R\) and \(R\Delta/(NJ_0)\) are bounded above by
\[
 R\,\mathbb E\min(1,10/(Nd)).
 \tag{O6}
\]
For the ordinary band sum the geometric-series constant is \(\pi\). For the weighted energy first discard the negative CUE term, then use monotonicity for the bound \(\sum_{m\ge1}w(m/N)\le NJ_0\); partial summation gives the other constant \(\pi w(0)/J_0<10\). The quotient at \(d=0\) means infinity.

Take \(\delta=.001\) and partition the phase circle into \(\lceil 2\pi/(\delta t\sqrt v)\rceil\) equal bins of width \(l\in[\delta t\sqrt v/2,\delta t\sqrt v]\), with uniformly shifted origin. As in L §4, the probability of sharing a bin is \((1-d/l)_+\), and the right side of (O6) is at most R times the expected bin collision probability plus \(20R/(c\delta)\). We bound the collision for every shift.

Call a transport point bad if \( |\delta_\theta|> h t\sqrt v\), with
\[
 (h,p)=(.17,.6904)\quad (R\ne207),\qquad
 (h,p)=(.4,.754)\quad (R=207).
\]
Its total probability is at most \(A_0=\varepsilon^2/(.999 h)^2\) by (O2) and \(2\sin(h t\sqrt v/2)\ge.999 h t\sqrt v\). Put
\[
 D_*=2\pi/H,\quad T_0=3.071/(D_*/2-h-\delta)^4.
\]
A good point is **core** if \(|X|<D_*/2-h-\delta\). All other good points have total mass at most \(T_0\), by the conditional fourth bound in L. Core points from distinct anchors cannot occupy a common bin: each core true angle lies strictly inside its own angular Voronoi cell at distance \(>\delta t\sqrt v\) from the ends. Within any given bin the conditional core mass from one anchor is at most \(p\): the corresponding real X values lie in one interval of radius \(h+\delta/2\) in scaled coordinates by the anchor restriction, so use (L9). There is no multiple-wrap ambiguity for the core. Hence the sum of squares of the **core** bin masses times R is at most
\[
               (1+10^{-17})(p^2+(1-p)^2)
\]
by (L4) and the largest-bin argument of L §4 applied within each anchor, which also bounds subprobabilities.

For the **whole good** mass of any bin take its midpoint and choose a nearest anchor. The core from that anchor costs at most \(p a_{\max}\). Its own noncore costs at most \(T_0 a_{\max}\), and the anchors j steps away, at most two per j, each cost at most \(a_{\max}T_0/(2j-1)^4\): their distance to the midpoint in scaled units is at least \((j-1/2)D_*\), so membership requires \(|X|\ge(j-1/2)D_*-h-\delta/2\). For a bound of \((p+3T_0)a_{\max}\), one must account carefully for the nearest anchor's tail. In fact its **entire** good contribution is at most \((p+T_0/10)a_{\max}\). Indeed represent its signed midpoint offset in \([-D_*/2,D_*/2]\). The direct unwrapped X interval of radius \(h+\delta/2\) about this offset has mass at most p by (L9). Any other lift has \(|X|\ge R D_*-D_*/2-h-\delta/2\), so costs in total \(<T_0/10\) by the fourth moment. The other anchors sum to \(< (8/3)T_0 a_{\max}\) since \(\sum_{j\ge1} j^{-4}\le4/3\). This proves the advertised \((p+3T_0)a_{\max}\) bound including possible full wraps.

Let \(g_i,b_i,o_i\) denote whole good, bad and core masses of a bin. Then
\[
 \sum_i(g_i+b_i)^2
 \le\sum_i o_i^2+2\max_i g_i\,(T_0+A_0)+A_0^2 ,
\]
by \(o_i\le g_i\), \(\sum(g_i-o_i)\le T_0\), \(\sum b_i\le A_0\). Thus (O6) is bounded by
\[
 (1+10^{-17})[p^2+(1-p)^2+2(p+3T_0)(T_0+A_0)]
      +R A_0^2+20R/(c\delta).
\]
The guards evaluate this with the upper bounds from (O5) and \(\pi>3.14\); the results are below .58 in the seven cases and .72 at 207.

## 4. Lower via alignment without spectral isolation

As in L §5, the Poisson identity and nonnegative Fourier transform of w allow us to drop pairs of anchors with different labels in two independent copies of the coupling. Use within each common label the actual unwrapped shifts \(\widetilde X\); unwrapping is harmless because the Poisson identity holds at every real representative and every omitted Fourier alias is nonnegative. Write \(F_\ell(s)=\mathbb E[e^{is\widetilde X}\mid\ell]\). Then
\[
 \Delta\ge \frac{N}{R}\int_0^2 w(x)
           R\sum_\ell a_\ell^2 |F_\ell(cx)|^2\,dx
            - w(0)/2-\mathrm{CUE}_{N}.
\]
By Cauchy-Schwarz, the integrand factor following w is at least \(|\mathbb E e^{icx\widetilde X}|^2\). On the unit sphere of real \(L^2\) of the coupling with complex coordinates, the path \(s\mapsto e^{is\widetilde X}\) has speed at most \(B=1+(\pi/2)\varepsilon\) by (O4). Its real mean is thus at least \(\cos(Bs)\) for \(0\le s\le\pi/(2B)\). Restrict the integration to \(0\le x\le\pi/(2Bc)\). The weight exceeds .1139 there: the companion directed Fourier-weight calculation, with its \(F(0)\) value enclosed at 1024 nodes, gives \(.11394<w(0)<.114\); the derivative norm is below 10 by \(\|\phi'\|_1=2/e,\ \|\phi\|_\infty=1/e,\ I>.44\). Also \(\mathrm{CUE}_N\le\int_0^2(x+1/N)w(x)\,dx\le\sqrt{J_0J_2}+J_0/N<.026\) by monotonicity. Hence
\[
              \Delta>\frac{.1139\pi}{4BH}-.083 .
\]
Use (O5) with \(3.14<\pi<22/7\) to obtain the stated lower bounds. The proof uses exact positive couplings throughout; no exponentially sensitive phase approximation at time N is involved.
