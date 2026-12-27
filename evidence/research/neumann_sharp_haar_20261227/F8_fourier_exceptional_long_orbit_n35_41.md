# Finite literal Haar-2 n35–41 via fourth Fourier exceptional sets (no incomplete stationary phase)

**Independent alternative finite proof, 27 December 2026.** This result removes any need for sharper incomplete stationary phase at \(n=35,\ldots,41\). It uses the actual dominant singleton and the explicit full-cover small-residual F7 bound, plus elementary finite-group additive energy, Fourier fourth-moment Markov, a short exact scalar recurrence detector and the two four-leg pairing charts. The earlier finite long-orbit proof with pointwise character bounds is still needed for \(n=34\), not replaced here. No claim is made to reconstruct the predecessor's unavailable proof, or to prove the fixed-strength asymptotic or the pinned spectral law.

## 1. Statement

Use the identical true \(N=41^n\) quantum map and specified compatible common-cover gauge of F6/F7, with \(\beta=N10^{-80}\). For each \(n=35,36,37,38,39,40,41\), every integer \(m\ge5N/4\) and every deck \(h\) we prove
\[
           \|\mathfrak M^{(2)}_{h,m}-\Pi_{\rm H}\|_1<10^{-500}.
\]
This is the superoperator trace norm of the **actual same-return two-copy** balanced compatible average, not two independently chosen matrices, a measure total-variation statement, or a pinned boundary law. No native large matrix is diagonalized. The proof is quantitative and the finite parameter gates are exactly rational; inherited analytic F7 and the complete partial-trace identity are separate main inputs.

Set \(p=41\), \(N=p^n\), \(H_s=5p^{s-1}\), \(w=(7,0)\), and let
\[
   c=\frac{1800}{\beta^2 N},\quad
   \varepsilon=10^{-6}c\beta^2,\quad
   \mathcal C_v X=[W_v\otimes I+I\otimes W_v,X],\quad
   \mathcal E_L(X)=\frac1L\sum_{j=0}^{L-1}\|\mathcal C_{T^jw}X\|_2^2.
\]
We will exhibit \(L\) with \(1\ll L<H_n\) for which no unit approximate constant mode permitted by F7 can exist. The fixed-weight transfer and its common-chart partial trace are untouched.

## 2. Short-block detector gives a modest but uniform strict phase ceiling

Take \(L_0\) the least integer with \((29/5)^{L_0}\ge N\), \(M_0=2L_0+1\), \(\gamma=3/25\). Define the real orbit average
\[
 h(a)=\frac1L\sum_{j=0}^{L-1}\Re e_N([T^j w,a])
        \qquad(a\in(\mathbb Z/N)^2),
 \qquad g=\frac{269}{1000M_0}.
\]
When \(L\ge270M_0\),
\[
                         h(0)=1,\qquad h(a)\le1-g\quad(a\ne0).                  \tag{1}
\]
Indeed each block of \(M_0\) successive dates contains at least one with centered phase \(\|[T^j w,a]/N\|_{\mathbb R/\mathbb Z}\ge\gamma\). If none does, on the \(M_0\)-date block centered at \(j_0\), write \(b_k\) for the centered representative of \([T^{j_0+k}w,a]/N\). The trace-six recurrence
\(b_{k+1}-6b_k+b_{k-1}=0\pmod1\) lifts as an exact real identity because its residual absolute value is at most \(8\gamma=.96<1\). Its two-endpoint solution has characteristic roots \(\lambda^{\pm1}\), \(\lambda=3+2\sqrt2>29/5\). The elementary hyperbolic interpolation gives
\[
 |b_0|\le\frac{2\gamma}{\lambda^{L_0}+\lambda^{-L_0}},
 \qquad |b_1|\le\frac{6\gamma}{\lambda^{L_0}+\lambda^{-L_0}} .
\]
For the second, the two nonnegative endpoint coefficient magnitudes sum to
\(\big(\sinh((L_0-1)\log\lambda)+\sinh((L_0+1)\log\lambda)\big)/\sinh(2L_0\log\lambda)=6/(\lambda^{L_0}+\lambda^{-L_0})\); \(L_0\ge1\). Both bounds are strictly below \(1/N\), hence since the values are integer multiples of \(1/N\) both are zero. But the vectors \(T^{j_0}w,T^{j_0+1}w\) have determinant \(4\cdot7^2=196\), invertible modulo \(41^n\). Alternating pairing nondegeneracy then forces \(a=0\), a contradiction. This is a detector on **each short moving block**, not just around time zero.
The detected phase costs at least \(1-\cos(6\pi/25)>.27\): use the upper alternating Taylor bound \(\cos x\le1-x^2/2+x^4/24\) at \(x=6\pi/25\), and \(3.14<\pi<22/7\) to obtain the rational lower bound \( (6\cdot3.14/25)^2/2-(6(22/7)/25)^4/24>.27\). Cosine decreases on the centered half-period. Partition the long interval into full blocks; the deficit is at least \(.27\lfloor L/M_0\rfloor/L\ge .269/M_0\) when \(L\ge270M_0\). This proves (1).

Unlike a uniform square-root character bound, (1) is intentionally modest, about \(1-O(1/\log N)\). Its strength is enough for the late finite levels where \(c\) can be taken extremely small. The next step discards a *small exceptional set* of weakly canceling additive characters, rather than trying to bound them all by a small number.

## 3. Restricted orbit energy and Fourier-exceptional-set bound

The split orbit basis and arithmetic facts are as in the earlier weak-haar-literal-long-orbit.md §2: the unit eigenvalue \(\mu=3+2\sqrt2\) reduces to 37 modulo 41 of exact order 5, with \(\sqrt2=58\bmod41^2\), \(\mu^5\equiv1+2\cdot41\bmod41^2\); binomial expansion shows exact period \(H_s=5p^{s-1}\) modulo \(p^s\). Both split coordinates of \(w\) equal the unit \(7/2\), so an invertible linear change identifies its \(L<H_n\) distinct orbit points with
\[
  \Gamma=\{(u,u^{-1}):u=\mu^j,\ 0\le j<L\}\subset V=(\mathbb Z/N)^2 .
\]
In particular its ordered additive energy (equality of two ordered differences) is at most
\[
 E^+(\Gamma)\le 2L^2+\frac{p}{5N}(1+16n)L^3.                      \tag{2}
\]
For an explicit proof, fix two distinct parameters \(s,t\) in the arc, \(d=s-t\) and \(v=\operatorname{ord}_p(d)<n\). Any matching ordered parameters \(x,y\) obey \(x-y=d\) and \(d(xy-st)=0\bmod N\) by equality of the reciprocal differences. Hence \(d(x-s)(x+t)=0\bmod N\). All parameters reduce to the odd-order five-element subgroup mod 41, so \(x+t\) is a unit. Thus \(x=s\bmod p^{n-v}\). The exponent period modulo this conductor is \(H_{n-v}\); at most \(1+L/H_{n-v}=1+(p/5)Lp^v/N\) choices of x in the arc are possible, and y is determined. Zero differences contribute \(L^2\). For unequal exponents \(i,j\), expand \(p^{\operatorname{ord}(\mu^i-\mu^j)}=1+\sum_{a=1}^{v}(p-1)p^{a-1}\). At layer a there are at most \(2L^2/H_a\) pairs, by counting nonzero exponent gaps that are multiples of \(H_a\). The layer sum is bounded by \((1+16n)L^2\). Adding yields (2). This uses no stationary phase or incomplete twisted-sum estimate.

Let \(D_*=2N/L^2+(p/5)(1+16n)/L\), so \(N E^+(\Gamma)/L^4\le D_*\). Put
\[
    F(a)=\frac1L\sum_{j<L}e_N([T^jw,a]),\qquad h(a)=\Re F(a).
\]
For each real \(b>0\), define the exceptional set \(E=\{a:|h(a)|>b\}\). The exact full-group Fourier fourth-norm identity with the alternating pairing is
\[
       \sum_{a\in V}|F(a)|^4=\frac{N^2 E^+(\Gamma)}{L^4}.
\]
This follows simply by expanding the four factors and summing the character, which is \(N^2\) only for equality of the two differences and vanishes otherwise. Taking a real part can only decrease the absolute fourth power. Hence
\[
                         \frac{|E|}{N}\le D_*/b^4.                            \tag{3}
\]
This is the crucial sharper resource: large individual character deviations may exist, but the exceptional set is small relative to one coordinate dimension \(N\) when the observation arc is sufficiently long relative to \(\sqrt N\). No pointwise estimate away from that set is claimed.

The same additive energy also supplies the small same-side Weyl average
\[
                        b_{\rm mix}:=D_*^{1/4}.                              \tag{4}
\]
Indeed for a Weyl average \(L^{-1}\sum_{j<L}\eta_j W_{S T^j w}\) with unit scalar phases \(\eta_j\) and any invertible additive label change \(S\), the operator norm to the fourth power is bounded by \(\operatorname{Tr}((V^*V)^2)\). Expanding, only equal ordered differences have nonzero trace, and that trace modulus is \(N\). Thus (2) gives (4). It applies to \(L^{-1}\sum W_{T^jw}^*\otimes W_{T^jw}\) on the two-slot space without replacing \(N\) by \(N^2\): on each invariant position-sum fibre \(x+y\) the relative coordinate \((y-x)/2\) is a cyclic position with Weyl action corresponding to an invertible label change \((a,b)\mapsto(a,2b)\), up to unit scalar phases. This can be read directly from the usual Weyl position formula, with the two factors translating in opposite directions and opposite phases. The right-multiplication average obeys the same estimate.

## 4. Two strongly incompatible chart concentrations

Let \(\|X\|_2=1\), \(X\perp I,\mathrm{Swap}\). Expand the squared collective commutator on four legs as in weak-haar-literal-long-orbit.md §4. Denote by \(U_1,U_2\) ordinary left multiplication by the two slot Weyls and \(U_3,U_4\) their right multiplication analogues; the commutator is \(U_1+U_2-U_3-U_4\). Diagonal contribution is 4, the two same-side real cross terms have together a lower bound \(-4b_{\rm mix}\) by (4). The opposite-side pair averages have potential \(h(a)+h(d-a)\) in the basis \(W_a\otimes W_{d-a}\) of total Weyl label \(d\), and the same potential in the crossed basis \( (W_a\otimes W_{d-a})\,\mathrm{Swap}\). The latter follows since multiplying through Swap exchanges the two right Weyls. Conjugation of each individual slot supplies its exact Weyl phase. Different totals are orthogonal; both bases of each total sector are orthonormal in normalized HS norm, and their overlap entries all have modulus \(1/N\) by \(\operatorname{Tr}[(A\otimes B)\mathrm{Swap}]=\operatorname{Tr}(AB)\) and the unit Weyl phase product.

In each chart, the potential is at most \(2b\) off \(E_d=E\cup(d-E)\). On \(E_d\), when \(d\ne0\) at most one label is zero, so (1) bounds it by \(B=2-g\). At \(d=0\), the two chart vectors at \(a=0\) are the excluded \(I,\mathrm{Swap}\); their respective coefficient squares vanish. Hence the same bound on the potential expectation is valid also in this chart, and on the remaining labels the two summands are both at most \(1-g\). Let \(P,Q\) project to \(E_d\) in the two charts. Their overlap matrix has entries of modulus \(1/N\), whence
\[
            \|PQ\|\le |E_d|/N\le 2D_*/b^4=:\kappa,\qquad
            \|P+Q\|\le1+\|PQ\|.
\]
The latter inequality follows by taking the norm squared of the two-projection row-stacking map and using the norm of its off-diagonal block \(PQ\). These inequalities apply to the \(d\)-component of X even though it need not have unit norm; all components are summed orthogonally. With \(B>2b\) (checked by our finite choices), the sum of the two opposite potential expectations is at most
\[
            4b+(B-2b)(1+\kappa)=B+2b+(B-2b)\kappa .
\]
Restoring their negative cross factor two and the same-side bound gives the unconditional observation inequality
\[
 \boxed{\quad \mathcal E_L(X)\ \ge\ 2g-4b-8D_*/b^4-4D_*^{1/4},
                    \quad \|X\|_2=1,\ X\perp I,\mathrm{Swap}. \quad}             \tag{5}
\]
Here we used \(2(B-2b)\kappa\le4\kappa=8D_*/b^4\). The two charts and removal of the exact Haar lines are indispensable: those lines are true counterexamples to a positive inequality on the entire space. The role of the fourth Fourier count is to replace the earlier low-conductor exceptional set by a small arbitrary set whose concentration in both charts is incompatible. The proof retains the genuine single physical orbit: its additive energy, not independent samples, drives the overlap.

## 5. Exact finite parameter choices and F7 contradiction

For a putative weighted near-kernel at \(|z|\ge1-c\beta^2\) of residual \(\le10^{-6}c\beta^2\) with \(0<c\le.046,0<|\beta|\le10^{-12}\), the actual full-cover Schur bound of F7 (D),(E) gives a unit constant-fibre vector \(X\perp I,\mathrm{Swap}\) satisfying \(I(X)\le2.00002c\) and phase transport defect \(\delta\le4.2\beta^2\sqrt c\). The native dominant singleton pair has coefficient modulus .45, and the two commutator norms agree by normality, so \(I(X)\ge.405\|\mathcal C_wX\|^2\). Unit norm covariance and telescoping under the bare unitary \(D=\mathscr R(M_N)\) give
\[
 \begin{split}
 \mathcal E_L(X)&\le\left(\sqrt{2.00002c/.405}+4L\delta\right)^2\\
   &\le c(9/4+(84/5)L\beta^2)^2.
 \end{split}                                                              \tag{6}
\]
This is a rational upper bound since \(\sqrt{2.00002/.405}<9/4\). It requires no fixed-characteristic or neutral-sector assumption. Its smallness on our finite levels is achieved by choosing the much smaller \(c=1800/(\beta^2N)\) rather than \(c=.046\), keeping the physically needed large exponential precision at these dimensions.

All gates in the following table are exact rational. The table's \(q\) is an outward rational upper bound to \(D_*^{1/4}\). Lower entries use \(2g-4b-8D_*/b^4-4q\), upper entries use (6), rounded strictly outwards in units \(10^{-6}\).
\[
\begin{array}{c|c|c|c|r|r|r}
 n&L&b&q&M_0& 10^6E_{\rm lower}>&10^6E_{\rm near\ upper}<\\ \hline
35&10^{45}&10^{-6}&10^{-8}&149&3606&5\\
36&10^{45}&10^{-6}&2\cdot10^{-8}&155&3466&1\\
37&3\cdot10^{44}&3\cdot10^{-6}&10^{-7}&159&3370&3\\
38&9\cdot10^{43}&10^{-5}&3\cdot10^{-7}&163&3255&8\\
39&3\cdot10^{43}&3\cdot10^{-5}&2\cdot10^{-6}&167&3076&37\\
40&8\cdot10^{42}&10^{-4}&6\cdot10^{-6}&171&2641&106\\
41&23\cdot10^{41}&1/3000&3\cdot10^{-5}&175&1294&358
\end{array}
\]
Every row satisfies \(0<\beta\le10^{-12}\), \(0<c\le.046\), \(270M_0\le L<H_n\), \(D_*<q^4\), \(B>2b\), and lower > upper; the companion exact Fraction replay checks them without floating point. At n41 the conservative gap alone is \(>936\cdot10^{-6}\). This contradicts the possible near-kernel on every row.

## 6. Complete conditional conclusion and proof boundary

F6/F7's actual full-cover Fourier partial-trace identity and Fredholm/Cauchy argument (independently audited at their stated snapshots) give at each h, for every \(m\),
\[
 \|\mathfrak M^{(2)}_{h,m}-\Pi_{\rm H}\|_1
    \le \frac{3.4\cdot10^9}{c\beta^2}N^4 e^{-c\beta^2(m-1)}
    =\frac{3.4\cdot10^9}{1800}N^5\, e^{-1800(m-1)/N}.
\]
The right hand side is \(<10^{-500}\) uniformly at \(m\ge5N/4\): \(N\le41^{41}<10^{67}\) gives the prefactor \(<10^{342}\). For \(m_0=\lceil5N/4\rceil\), using \(\log10<7/3\), exact rational checking yields \(342-1800(m_0-1)/(N(7/3))<-500\) on all seven rows. The log bound follows from the positive Taylor polynomial for \(e^{7/3}\) through degree 11 already exceeding 10. Thus no uncertain floating exponent is needed. This is a weaker target than some much more precise finite exponent reports, but proves the same explicit \(10^{-500}\) precision for the full channel. The old n34 proof requires separate pointwise arithmetic estimates and is expressly *not* licensed by these rows.

The method is a separate analytical simplification for the late finite levels, rather than deciphering what an unpublished predecessor used. The existing additive-energy input (2) was re-derived here because it is the only arithmetic counting input, besides the exact split-orbit period. No incomplete twisted character upper bound, stationary point/root classification, sharp conductor threshold or square-root cancellation is needed. The new use of Parseval fourth to define a small exceptional set in both mutually unbiased charts makes the modest uniform strict phase ceiling sufficient. The proof applies to the actual small-\(\beta\) finite corridor covered by the table; it is not an unlimited fixed-\(\tau\) asymptotic theorem. The companion rational guard does not independently certify the inherited analytic F6/F7 estimates or replace a new independent full mathematical audit/Lean proof before publication.
