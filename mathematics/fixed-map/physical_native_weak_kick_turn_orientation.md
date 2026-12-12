# A strict all-turn hierarchy, and the finite orientation reversal at Heisenberg returns

12 December 2026. Independent extension of **raw_clock_zero_free_turns** (Z), **raw_clock_antipodal_quartic** (Q), and **raw_clock_folded_cumulant_pressure** (P; alternatively **raw_clock_extensive_pressure** for the pressure existence). No new theorem is needed for the existence of the pressure here. The advantage of the finite proof below is that it controls differences between arbitrarily close turns without subtracting two thermodynamic error estimates. The operator and the pinned boundary are unchanged, but **the Heisenberg application varies the coupling**.

## 1. Results

Use the notation of Z and Q: \(R\to\infty\) odd, \(N=h_R,\ \lambda=3+2\sqrt2,\ 2N=\lambda^{R/2}-\lambda^{-R/2}\), \(U(t)=e^{itA}M\), \(M^R=\rho I\), \(B=\sum_{j=0}^{R-1} M^j A M^{-j}\). With normalized trace put
\[
 F_{q,R}(x)=\bar\rho^q\operatorname{tr}U(x/q)^{qR},
 \quad F_{\infty,R}(x)=\operatorname{tr}e^{ixB},
 \quad L_{q,R}=R^{-1}\log F_{q,R}.
\]
The log branch is zero at the origin. Write \(\Lambda_q=\lim_R L_{q,R}\) where defined by P. Take \(q<q'\le\infty,\ v=1/q,\ w=1/q'\) with \(1/\infty=0\), and define
\[
 \begin{split}
 D_R^{(4)}&=\Re H_{1,R}-H_{\infty,R}
       =\mathcal D+O(N^{-1}),\qquad \mathcal D=.76282651181261497131\ldots,\\
 \gamma_N&=\frac{97}{800000}\sin(24\pi/N)
          =\frac{\alpha}{N}+O(N^{-3}),\qquad \alpha=\frac{291\pi}{100000}.
 \end{split}
\]
Here H is exactly the fourth normalized logarithmic derivative of Q. The following estimates are uniform even for adjacent turns and include \(q'=\infty\).

**Finite, sign-balanced hierarchy.** For every sufficiently large odd R and every \(0<|x|\le2\cdot10^{-17}\),
\[
 \frac{\log\bigl(|F_{q,R}(x)F_{q,R}(-x)|/
                    |F_{q',R}(x)F_{q',R}(-x)|\bigr)}
      {2R(v^2-w^2)x^4}
       =D_R^{(4)}/24+O(x^2)>0.
 \tag{H1}
\]
The displayed error has absolute value less than \(4\cdot10^{-7}\) on this interval. In the thermodynamic pressure no sign balancing is necessary:
\[
 \frac{\Re(\Lambda_q(x)-\Lambda_{q'}(x))}{(v^2-w^2)x^4}
                  =\mathcal D/24+O(x^2)>0
 \tag{H2}
\]
with the same explicit error. Thus at fixed small nonzero total kick the entire ordering is strict, not merely the first-versus-infinite comparison. For example, when (P1) of **raw_clock_extensive_pressure** is used, \(q/\sqrt R\to c\in(0,\infty)\) gives
\[
 \log|F_{q,R}(x)/F_{\infty,R}(x)|
       \longrightarrow c^{-2}J(x),\quad
 J(x)=x^4(\mathcal D/24+O(x^2))>0.
 \tag{H3}
\]
Here \(J(x)=\lim_{q\to\infty}q^2\Re(\Lambda_q(x)-\Lambda_\infty(x))\). Existence follows coefficientwise from the polynomial below and by the summable divided-difference majorant in §2. Any uniform normalized pressure error \(o(1/R)\), including P, suffices.

**Finite, oriented refinement.** For \(0<|x|=o(R^{-1/2})\), uniformly in q and \(q'\),
\[
 \frac{\log|F_{q,R}(x)/F_{q',R}(x)|}{R(v-w)x^3}
   =-\gamma_N+(v+w)x\{D_R^{(4)}/24+O(x^2)\}
          +O(Rx^2/N).
 \tag{H4}
\]
The signs **do not** agree with an extrapolation of (H2) to arbitrary shrinking x. In particular set \(t=\beta/N\) with real bounded \(\beta\), \(x=q\beta/N\), \(r=qR/N\le C\) for a fixed constant C. Then, uniformly for these q,
\[
 \boxed{\displaystyle
 \log\frac{|\operatorname{tr}U(\beta/N)^{qR}|}
               {|\operatorname{tr}e^{i(q\beta/N)B}|}
   =\frac{r^2\beta^3}{R N^2}\left\{\frac{\mathcal D\beta}{24}
                   -\alpha+O_C(R^{-1})\right\}.}
 \tag{H5}
\]
The constant in the error also depends on a bound on \(|\beta|\). Thus for fixed \(0<\beta<\beta_*=24\alpha/\mathcal D\) the correction is negative, and it is positive for fixed \(\beta>\beta_*\). At \(\beta=\beta_*\) the first coefficient vanishes; (H5) alone asserts no sign there. For fixed negative \(\beta\) the correction is positive. For **opposite kick signs of the same pinned family**, subtracting the result for \(-\beta\) eliminates the surrogate because its modulus is even. It gives a direct reversal asymmetry
\[
 \log\frac{|\operatorname{tr}U(\beta/N)^{qR}|}
               {|\operatorname{tr}U(-\beta/N)^{qR}|}
       =\frac{r^2\beta^3}{RN^2}(-2\alpha+O_C(R^{-1})).
 \tag{H6}
\]
In particular the terms being distinguished are genuine pinned normalized traces at \(qR\asymp N\), not a change of boundary phase. The classical coupling is \(\tau_N=\beta/N^2\), not the fixed literal value.

For a bounded Riemann-integrable weight \(\varphi\) on \([0,2]\) the **resonant subtotal** satisfies
\[
 \begin{split}
 RN^2\frac RN\sum_{1\le qR\le2N}\varphi(r)
   \left(|\operatorname{tr}U(\beta/N)^{qR}|^2-
         |\operatorname{tr}e^{i(q\beta/N)B}|^2\right)
  \longrightarrow
 2\beta^3\left(\frac{\mathcal D\beta}{24}-\alpha\right)
                    \int_0^2\varphi(r)r^2\,dr .
 \end{split}
 \tag{H7}
\]
Indeed the surrogate squared trace is \(1+O_C(R^{-1})\) on this range by Z, so (H5) and a Riemann sum apply. This resolves a tiny **difference** at much finer precision than an individual Gaussian estimate. It does not estimate the nonmultiples to that precision, nor assert this as the second term of a complete band or a fixed-coupling spectral law.

## 2. Polynomial structure and no division by a tiny gap

At any fixed R write \(W(y)=\bar\rho U(y)^R,\ \log W(y)=\sum_{j\ge1}y^j L_j\) as a formal matrix Taylor series. All \(L_j\) are skew-Hermitian and traceless (Q §2). Thus
\[
 C_{n,R}(v)=[x^n]R^{-1}\log\operatorname{tr}
                  \exp\Big(\sum_{j\ge1}x^jv^{j-1}L_j\Big)
\]
is a polynomial in v of degree at most \(n-2\) for \(n\ge2\), because the one-factor terms vanish. It equals \([x^n]L_{q,R}\) at every stated node, including zero. For real v,
\(C_{n,R}(-v)=(-1)^n\overline{C_{n,R}(v)}\)
by taking the adjoint and also negating x. Hence the real coefficients at even n are polynomials in \(v^2\), and those at odd n are odd polynomials in v. No uniform matrix-log disk has been assumed.

For a larger scalar disk in Z8 note that a polymer of n atoms containing a fixed site i has **every** atom in the fixed centered interval of at most \(44n\) sites about i (or the whole circle if shorter). Each atom string on this interval determines its full zero-extended cyclic carry uniquely, hence determines the polymer support as well. Therefore one need not sum over run lengths and starts. With \(a=10^{-5}\) the same argument gives
\[
 A_*\le\sum_{n\ge2} n e^n(44n\cdot1.2a)^n/n!
       \le\sum_{n\ge2} n(400a)^n<3.3\cdot10^{-5}.
\]
In particular \(3066 A_*<1/2\), and even \(6066 A_*<1/2\). The Z deletion induction applies, yielding at all turn nodes
\[
 |C_{n,R}(v)|\le K a^{-n},\qquad K=6.6\cdot10^{-5}.
 \tag{H8}
\]
At \(q=\infty\) take the fixed-R scalar limit. Only the original Z induction is needed.

Here is an elementary node inequality. If a polynomial P of degree at most n is bounded by M at all nodes \(0,q^{-s}\), \(q\ge1,\ s=1\) or \(2\), its divided differences at these nodes are bounded by \(8192 n^6 M\). Indeed on an interval of length L the derivative is bounded by \(4n^2\|P\|_\infty/L\): at an endpoint use interpolation on the scaled points \(\cos(j\pi/n)\). At 1 on the standard interval the Lagrange basis derivatives have signs \((-1)^j\) by their products, so their absolute sum is \(T_n'(1)=n^2\); the other endpoint follows by reflection. At an interior point use the longer of the two subintervals ending there. On \([0,Q^{-s}]\), \(Q=16n^2\), the largest node spacing is at most \(sQ^{-s-1}\), so the derivative bound gives \(\|P\|_\infty\le2M\). Its derivative is then bounded by \(8n^2Q^s M\). On the remaining consecutive nodes the gaps are at least \(Q^{-s-1}\); use \(2M Q^{s+1}\). Combine consecutive differences, or take limits to zero. For degree at most two and \(s=2\), the Lagrange formula on \(0,1/4,1\) gives the sharper bound \(12M\) throughout \([0,1]\): the sum of absolute derivatives is convex with endpoint values \(32/3\).

The second coefficient is independent of q and the fourth real difference is exactly \((v^2-w^2)D_R^{(4)}/24\) by Q4. Applying the node inequality to (H8), using the sharper bound at n=6, proves (H1). Explicitly, after division by \((v^2-w^2)x^4\) the even remainder is at most
\[
 K a^{-4}\left[12y^2+
          8192\cdot 8^6 y^4/(1-3y)\right]<4\cdot10^{-7},
      \qquad y=|x|/a\le 2\cdot10^{-12}.
\]
Here \(((n+1)/n)^6<3\) for \(n\ge8\). We show below that the odd real coefficients tend to zero individually, proving (H2) by the uniform series bound, and (H3) as noted above. In particular no finite error is divided by a small gap between two inverse turns.

## 3. Exact cubic orientation

At degree three the polynomial structure gives
\(\Re C_{3,R}(v)=v\,\Re C_{3,R}(1)\).
The anchored chronological triple formula in Z §4 is exact before replacing the Weyl phases by their classical values. All closed triples lie in one run, hence in bounded lags for large R, and close over the integers after a common shift. In increasing order at those signed lags, let the three lifted vectors be \(U,V,W\), with \(U+V+W=0\). The chronological order on the circle differs at most by cyclic rotation of whole ties, with the same determinant. The plane phase is
\[
 e^{\pi i \det(U,V)/N};
\]
the removed half-sign is included in \(g_u=(-1)^{u_1u_2}a_u\). The third coefficient is \(-i/6\) times the sum of these phases times the three g weights. Integer triples have each consecutive gap at most 3: the split of Q §3 gives zero right part across a larger gap, impossible for a closed nontrivial triple. Indeed the nonzero integer norm would be at most \(2\cdot196\lambda^{-4}<1\). Thus the first label can be anchored at zero and the two other signed lags enumerated in \([-6,6]\).

With the g weights multiplied by 4000, let \(T(d)\) be the sum of the corresponding products at determinant d. Negating all labels shows it is real. The exact companion replay gives
\[
 T(d)-T(-d)=\begin{cases}-46560000&d=24,\\0&d>0,\ d\ne24.\end{cases}
\]
For a short direct check, tied dates cancel in the odd determinant sum by swapping two tied labels. At distinct dates with gaps \(1\le i,j\le3\), enumerate the 32 choices each of outer labels \(u,w\) and check whether \(v=-S^{-i}u-S^jw\) is in the support. The only possibilities, up to overall negation, are at gaps \((1,1)\):
\[
\begin{array}{c|c|c|r|r}
u&v&w&d&\Re(4000^3g_u g_v g_w)\\ \hline
(0,1)&(0,-6)&(0,1)&24&-3880000\\
(1,1)&(0,-2)&(-1,1)&2&0
\end{array}
\]
Each has six labelled anchored copies, and its negative contributes the conjugate. Hence
\[
 \Re C_{3,R}(v)=-\frac{46560000}{6\cdot4000^3}\sin(24\pi/N)v=-\gamma_N v .
 \tag{H9}
\]
Unlike the real fourth term, this small orientation effect is absent from the limiting pressure.

## 4. Reversing all turns except a winding cycle costs \(1/N\)

We prove, with an absolute constant C (not the numerical disk constant),
\[
 |\Im\{i^{-n} C_{n,R}(v)\}|
       \le C^n R^{\lfloor n/2\rfloor-1}/N,\qquad n\ge2.
 \tag{H10}
\]
For odd n this bounds the real part. The inverse dimension, rather than some unspecified \(e^{-cR}\), is essential in (H5)–(H6). A one-sided operator norm error in the Trotter product would be much larger.

**Moment representation.** First bound \(m_n=i^{-n}[x^n]F_{q,R}\) for finite q. Use the cyclic carry runs in Z. At each occupied date choose an ordered list of atom labels with coefficient \(\prod a_u/n_j!\), where \(n_j\) is its number of atoms. Give every atom an independent uniform turn mark b in \(\mathbb Z/q\), sort by the actual time \(bR+j\), and keep list order within a tie. Summing over lists and marks recovers the original ordered slot factors by multinomial interleavings. The carry runs and their supports depend on the site lists only. A proper run closes separately modulo N by zero extension and so does its transported product. Grouping the atoms by run gives its own chronological scalar for each run and one interaction \(\xi_{ij}\) per unordered pair of runs: for every inversion from the grouped order to global time order multiply by the corresponding Weyl commutator. Since each run closes, changing the cut in the time circle of length qR changes neither its scalar nor any pair factor: moving an atom across the entire other run contributes 1. All these factors have modulus one.

For a fixed list of k disjoint, nonadjacent proper runs write \(a_i\in[0,R-1]\) for their starting sites (locally a site, not a Fourier weight), \(l_i\le22 n_i\) for their lengths, \(n_i\ge2\) for their atom counts, and \(\sum n_i=n\). In each run transport the first site back to 0. By the endpoint carry identity, its transported sum vanishes over the integers, not just modulo N. Thus its internal scalar is its product of plane conversion signs up to error \(C n_i^2\lambda^{l_i}/N\), uniformly in the marks. Indeed every internal pair determinant is bounded by \(140\lambda^{l_i}\) after this recentering, and the product of the parity signs follows by expanding the product of the two zero coordinate sums. The congruence \(S\equiv I\bmod2\) preserves each sign. Replacing all internal scalars this way costs at most \(C^n/N\) per configuration, since the other factors all have modulus 1. If the whole circle is one run, then \(22n\ge R\), and the same \(C^n/N\) for the entire phase follows trivially after increasing C; no reversal argument is needed in this case.

**Which pair factors can be reversed together?** For each atom at local offset u in run i write its actual time modulo qR as
\[
                   a_i+u+R b_i,\qquad 0\le u<l_i .
\]
This just translates its uniform turn mark by \(-\lfloor(a_i+u)/R\rfloor\). The mark \(b_i\) belongs to the particular atom. A run-wide reversal acts on all those independent marks by \(b_i\mapsto-b_i+c_i\pmod q\). For a pair with \(a_i<a_j\), cut immediately before \(a_i\). Because the two supports are disjoint, their chronological blocks alternate as
\[
                   i_0,j_0,i_1,j_1,\ldots,i_{q-1},j_{q-1}.
\]
This is valid even if j wraps across the ordinary date zero. Empty blocks are allowed. Whenever \(c_j-c_i=-1\) **over the integers**, the transformed block positions are the original ones reflected modulo \(2q\): the block index h goes to \(2c_i-h\). Thus reversal conjugates \(\xi_{ij}\). The cut may move, but, as noted above, that does not affect the factor. Internal order in a single block cannot affect cross-run inversions. Equivalently one may reverse the sequence of blocks at a fixed cut, which replaces inversions by the complementary pairs; the product of all cross commutators is 1 by closure. The same conjugation holds for \(f_{ij}=\xi_{ij}-1\). A sufficient system for a graph of simultaneously reversed pairs is therefore
\[
                c_j-c_i=-\operatorname{sgn}(a_j-a_i)
                  \quad \text{on its oriented edges}.
 \tag{H11}
\]
We do not need necessity for a given q.

Call a simple oriented cycle inconsistent if the sum of the right sides is nonzero. Let \(d(a_i,a_j)\) be the shortest distance on the R-circle and \(L_{ij}=R-2d(a_i,a_j)\). On such a cycle,
\[
 \sum_{\rm cycle} L_{ij}
  =\sum_{\rm cycle}|2(a_j-a_i)-R\operatorname{sgn}(a_j-a_i)|
  \ \ge R .
 \tag{H12}
\]
This follows by telescoping the first differences. For any two runs, Z's crossing estimate and the triangle inequality give
\[
 |f_{ij}|\le
       \min\{2,\ 3000 n_i n_j\lambda^{l_i+l_j-L_{ij}/2}\}.
\]
Consequently on an inconsistent simple cycle the product of its f factors is at most \(C^n/N\): each length is charged twice at most, \(\prod_i n_i^2\le e^{2n}\), and \(\lambda^{-R/2}\le1/(2N)\). This is the orientation penalty; large individual antipodal commutators have **not** been declared negligible.

**An expansion with only forest growth.** A blind expansion over all subsets of pairs would lose \(2^{k(k-1)/2}\). Instead process the pairs in any deterministic order, keeping a forest of active merge edges and the relative integer c values within each component.

* If the endpoints lie in different components, split \(\xi=1+f\). The first branch skips the edge; the second keeps f, merges the components and imposes (H11), which is then solvable.
* If the endpoints are already connected and consistent with (H11), retain \(\xi\) unexpanded.
* If already connected but inconsistent, split \(\xi=1+f\). Skip in the first branch; in the second keep f and **stop** this branch, leaving every later \(\xi\) intact.

In a stopped branch, the stopping edge and its forest path form an inconsistent simple cycle, so the entire product is bounded by \(2^k C^n/N\) using (H12). In a completed branch choose one c assignment per component. Every retained factor is conjugated under the common mark reversal. Its average is therefore real. The remaining plane weights have a real combined sum, because negating all raw labels preserves the runs and their carries up to sign, leaves all determinants unchanged, and conjugates the Fourier weights. The branches and the c assignment do not depend on marks or on signs of labels.

A branch is determined by its merge forest and its stopping edge, if any: all its decisions are recovered in the fixed edge order. The number of forests is at most \((k+1)^k\), by rooting each component at its smallest vertex and recording one parent or the root symbol per vertex. The number of branches is thus at most \((1+k^2)(k+1)^k\), which is bounded by \(C^k k!\). This elementary estimate suffices because unordered runs carry a factor \(1/k!\).

**Summation and logarithm.** For fixed n atoms and k runs, prescribe their ordered positive counts, each at least two. There are at most \(2^n\) such compositions. For each prescribed starting site the absolute sum of lists of count \(n_i\) is at most
\[
       (22n_i\cdot6/5)^{n_i}/n_i!\le C^{n_i}.
\]
Indeed all its dates lie in the one fixed forward window of that size and the zero-extended carry is unique; no length factor is required. The same bound with the entire circle applies to a full-circle run. There are at most \(R^k\) choices of starts. Dividing by \(k!\), and using the preceding branch count and estimates with \(k\le\lfloor n/2\rfloor\), proves
\[
 |m_n|\le C^nR^{\lfloor n/2\rfloor},\qquad
 |\Im m_n|\le C^n R^{\lfloor n/2\rfloor}/N .
\]
For the first estimate one may simply use the unexpanded unit factors. For the second, the error from removing internal phases was taken before any branching. In the formal scalar logarithm every product has total order n, the sum of its floors is at most \(\lfloor n/2\rfloor\), and its imaginary part is bounded by telescoping against the complex conjugate, using the small imaginary estimate for one factor. There are at most \(2^n\) compositions and at most n terms in each telescope. Absorbing these into C and dividing by R proves (H10), also for the infinite-turn endpoint by the fixed-R limit.

## 5. The orientation threshold

For odd \(n\ge5\), (H10) and the node inequality in v show that the divided difference of the real coefficient is bounded by \(C^n R^{(n-3)/2}/N\), increasing C. Summing this geometric majorant when \(\sqrt R|x|\to0\) gives, after division by \((v-w)x^3\), at most \(O(Rx^2/N)\). This proves (H4) with (H9) and §2. At every fixed odd order the coefficient tends to zero at all turn nodes. Thus the limiting real pressure is even; convergence at fixed order also follows from P. This finishes (H2)–(H3).

Finally substitute \(w=0,\ x=q\beta/N,\ r=qR/N\) in (H4). Then \(v x=\beta/N\), \(R x^2=O_C(R^{-1})\), and \(R v x^3/N=r^2\beta^3/(RN^2)\). This proves (H5) and hence (H6)–(H7), with the threshold
\[
                       .287626121443204360 < \beta_* < .287626121443204361 .
\]
The companion integer/rational replay checks the finite coefficient enumeration, the disk and divided-difference budgets, the threshold interval and finite instances of the reversal/forest argument. It checks 6,982 modular closed triples at eleven odd periods 7 through 27 for q=1 through 5, retaining additional aliases at 7 and 9. Three explicit configurations of three to five proper runs test all 11,681 mark assignments, including runs wrapping date zero. The branch decomposition is compared exactly in the integer group ring of the Weyl residues and every completed reversal is checked. It does not use numerical subtraction of gaps of order \(N^{-2}/R\) as a proof.
