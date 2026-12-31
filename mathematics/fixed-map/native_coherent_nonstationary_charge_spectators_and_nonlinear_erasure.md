# Constant geometric loss for coherent nonstationary charge packets, including every free spectator

Use the original \(N=41^n\), \(\tau=10^{-80}\), zero-twist physical \(U=U_N\), \(\mathcal Q X=(U\otimes U)X(U\otimes U)^*\), with ordinary \(\|X\|_{\rm HS}=1\). In its actual orthonormal Floquet basis let \(a(i_1,i_2;j_1,j_2)=e_{i_1}+e_{i_2}-e_{j_1}-e_{j_2}\). These are **signed multiplicity vectors**, not near-angle bins. TRACE1005, first displayed theorem, says an algebraic eigenvalue product requires all its integer exponents equal; differences between two such signatures have coordinate sum zero. Thus their eigenphases coincide **if and only if** signatures agree. No quantitative separation follows. The zero signature is the entire stationary sector, much larger than the Haar lines.

Let \(G_x=|W_xg_N\rangle\langle W_xg_N|/N\) be the genuine physical rank-one Gabor POVM on the \(N^2\) ordinary torus grid points (write \(x\) in unit torus coordinates). Apply it to both outgoing endpoints and its complex conjugate to the two incoming endpoints of \(\operatorname{vec}(X)\). Take any fixed torus homeomorphism \(h\) whose inverse is Hölder, with fixed modulus \(C t^\nu\), \(0<\nu\le1\); this includes the native dynamical conjugacy and the identity. Define the actual unmeasured geometric outcome
\[
 V_h=h(x_1)+h(x_2)-h(y_1)-h(y_2)\pmod{\mathbb Z^2}.
\]
It is a joint law, not a law of four independent points. There exist fixed \(\beta,\delta,a,c>0\) (depending on the indicated fixed inputs) such that, for all sufficiently large \(N\), if
* \(\rho=\max(N^{-1/2},r)\le a\) in unit torus distance; a library \(S\) is the union of \(M\ge1\) arbitrary radius-\(r\) balls;
* the actual vector \(X\) is supported on at most \(k\ge1\) **nonzero** signatures lying in one true \(\mathcal Q\)-phase arc of chord radius \(c/\log N\), with arbitrary coefficients on each entire eigenspace; and \(\max(k,M)\le\rho^{-\beta}\),

then
\[
                         \mathbb P_X(V_h\notin S)\ge\delta.             \tag{1}
\]
The bound holds at **every** true time \(\mathcal Q^tX\), for arbitrarily moving allowed libraries. At \(h=\mathrm{id}\) it also holds (changing constants) for the actual unmeasured **total Weyl label** \((d_1+d_2)/N\) in place of \(V_h\), in the corresponding fixed rotated label convention. At polynomial spatial resolution this controls a polynomial number of exact nonstationary signatures, including those with arbitrary coherent free-spectator superpositions of dimension of order \(N\). No bound on the number of phase signatures that actually fall into an entire microscopic arc is supposed.

If \(B_S\) denotes the positive probability effect of \(V_h\in S\) (or the hard ordinary total Weyl projector in that variant), on the whole exact nonstationary space one also has
\[
 P_{\rm ns}\left[\lim_{T\to\infty}T^{-1}\sum_{t=0}^{T-1}
       \mathcal Q^{-t}(I-B_S)\mathcal Q^t\right]P_{\rm ns}
       \succeq \delta P_{\rm ns}.                                      \tag{2}
\]
This is a full *operator* inequality, not just a trace bound for basis vectors. Here the classical Cesàro limit is taken in each finite quantum dimension (no time-to-limit estimate), and \(S\) is fixed across that average. For a state in a sufficiently narrow arc, if almost all its mass were captured by a sparse nonstationary signature dictionary, its projection into that dictionary would still be in the arc: the normalized vector differs by at most \(\sqrt{2\varepsilon}\) for discarded squared norm \(\varepsilon\). Thus (1) also rules out fixed-small-error capture in this sense when the full state has geometric exterior \(o(1)\). A fully occupied broad/near-Heisenberg mode need not be such a sparse state.

## 1. One supported physical endpoint suffices

There are constants \(\alpha_0,\delta_0,c,a_0>0\) such that an arbitrary four-endpoint pure state in the above arc whose **one** endpoint reduced density has rank \(D\) satisfies \(\Pr(V_h\notin S)\ge\delta_0\) if \(D(M+1)\le\rho^{-\alpha_0}\). This holds for any chosen endpoint, not for an independent product law. Here and below a fixed-factor enlargement of all radii changes only the constants. To verify the extension of 2af4bb07 / 5e7f6f0c, let \(Y\) denote all three other actual Gabor outcomes; conditional on \(Y\), the state of the chosen endpoint is supported in its reduced range \(E\). Every conditional soft \(q\)-word distribution is dominated by \(D\) times the word law obtained from \(P_E/D\), because the POVM and classical stochastic word draw preserve positive order. The finite scalar relative-entropy chain rule in 5e7f6f0c hence gives \(I(W:Y)\le\log D\). The unconditional physical endpoint marginal obeys \(\|U\sigma U^*-\sigma\|_1\le 2c/\log N\) by pure-state trace contraction under partial trace of the common-phase arc residual; conjugate the incoming endpoint back to the physical convention. Thus the discrete soft forward word has entropy at least \(bq\) for every fixed translated grid in the stated library of 2af4bb07, with the same boundary averaging there. Conditioning on the other three points and one covered-ball index locates the chosen endpoint within \(C r^\nu\) of the physical inverse image of the corresponding translated (or reflected) center; no smoothness of \(h\) is required here. Take \(q=\lfloor\kappa\log(1/\rho)\rfloor\) with \(\kappa\) small compared with \(\nu\) so even a fixed multiple of \(C\rho^\nu\) stays within the prediction margin after \(q\) iterates of the fixed Lipschitz map. The same enlarged-boundary average and one-letter Fano bound as in 2af4bb07 and 5e7f6f0c give, if failure probability is at most \(p_*\),
\[
 bq\le\log D+\log(M+1)+q[h_2(3p_*)+3p_*\log(K_0-1)]
\]
where \(K_0\) is the fixed word alphabet. Choose \(p_*\) small and \(\alpha_0,a_0\) small as there. This proves the claimed fixed loss with \(\delta_0=p_*\). Conditional centers are determined by \(Y\); the unconditional marginal alone pays the boundary error. No conditioning on a single freely chosen Floquet index has been substituted for the actual Gabor measurement.

## 2. Bounded Fourier cost without disjointness of the user's balls

For a radius-\(r\) library, set \(r'=\rho\), select maximal mutually \(r'\)-separated centers from it (at most \(M\)), and use fixed rescaled smooth nonnegative bumps equal one on radius \(2r'\) and vanishing outside \(4r'\). Their sum \(b\) is at least one on the library, has uniformly bounded local overlap by disk packing, and is supported in at most \(M\) balls of radius \(4r'\). Compose with a fixed smooth \(\psi\colon[0,\infty)\to[0,1]\), zero near zero and identically one on \([1,\infty)\). With \(f=\psi(b)\),
\[
 {\bf1}_S\le f\le{\bf1}_{S'},\quad
 \sum_{l\in\mathbb Z^2}|\widehat f(l)|\le C M .                       \tag{3}
\]
Indeed \(\|\partial^j f\|_1\le C_j M(r')^{2-j}\) for each fixed order since derivatives have bounded scaled size and support area \(O(M(r')^2)\). The order-zero estimate up to frequencies \(1/r'\) and four integrations by parts in a largest coordinate above \(1/r'\) give the asserted sum. Toroidal radii are taken small enough for this packing.

For \(A_l=\sum_x e(l\cdot h(x))G_x\), one has \(\|A_l\|_{\rm op}\le1\) by POVM Cauchy–Schwarz (or its finite analysis isometry). Write \(C_l X=(A_l\otimes A_l)X(A_l\otimes A_l)^*\). The four-endpoint effect \(B_f\) has exact form on matrices
\[
                  B_f=\sum_l\widehat f(l) C_l,\qquad 0\le B_f\le I.   \tag{4}
\]
Choose the Fourier convention \(f(u)=\sum_l\widehat f(l)e(l\cdot u)\); on an incoming conjugate endpoint the Fourier factor is \(\bar A_l\). There is **no semiclassical approximation or large-winding Egorov assumption** in (4). It uses the same contraction on both copies, which is essential.

## 3. Spectator channels and control of signed interference

For a nonzero signature in degree two, the total positive multiplicity is either two or one. In the first case the outgoing and incoming multisets are completely fixed and disjoint, giving at most four matrix units per signature, repetitions allowed. In the second the signature is \(e_i-e_j\), \(i\ne j\), and every compatible ordered pair of tuples consists of outgoing \(\{i,s\}\) and incoming \(\{j,s\}\), where the **same actual** spectator \(s\) is arbitrary. With \(T\) the two-leg swap, these matrix units have one of four shapes
\[
                 T^p(E_{ij}\otimes P_s)T^q,\quad p,q\in\{0,1\},        \tag{5}
\]
for \(P_s=E_{ss}\). Ties caused by \(s=i,j\) are assigned to a single shape in fixed lexicographic order. All raw coefficients in the ensuing decomposition are coordinates of orthonormal distinct matrix units (no permutation multiplicity is counted twice).

Take a large fixed integer \(J\), \(\gamma=\alpha_0/[4(J+2)]\), \(u=1/\rho\) and \(k_j=\lfloor u^{\gamma(j+1)}\rfloor\), \(0\le j\le J\). Order all raw spectator coefficients, over signatures and shapes together, by decreasing absolute value, padding with zeros. Some interval \(k_j<n\le k_{j+1}\) carries squared norm at most \(1/J\), since the intervals are disjoint. Denote \(H=k_j,\ L=k_{j+1}\), remove this middle vector \(E\), and combine the top \(H\) and **all** no-spectator units into \(Z\). This last vector has at most \(H+4k\) matrix units, hence traditional matrix rank \(\le H+4k\) and each single physical endpoint support dimension \(\le H+4k\). The four remaining diffuse vectors \(Y_{pq}\) have form
\[
       T^p\sum_{(i,j)}(E_{ij}\otimes D_{ij,pq})T^q,\qquad
       D_{ij,pq}\text{ Floquet diagonal},\
       \|D_{ij,pq}\|_{\rm op}\le L^{-1/2}.                             \tag{6}
\]
There are at most \(k\) ordered pairs. The bound follows from total squared norm one and the global ordering (not an assumption on participation). Each \(Y_{pq}\) has a physical outgoing endpoint in the span of at most \(k\) actual \(i\)'s; the other endpoint may have full rank. \(Z,Y_{pq},E\) are mutually HS orthogonal, all retain the same true phase arc, and \(\|E\|_{\rm HS}\le J^{-1/2}\).

For all nonzero components \(Z,Y_{pq}\), §1 and \(B_f\le B_{S'}\) give diagonal quadratic lower bound \(\delta_0\) times their squared norms for \(I-B_f\) (with radii/constants enlarged as in §1). It is incorrect to sum these bounds without controlling their off-diagonal terms. Since \(A_l\otimes A_l\) commutes \(T\),
\[
 |\langle Z,C_l Y_{pq}\rangle|
       \le \sqrt{H+4k}\, k/\sqrt L,\qquad
 |\langle Y_{pq},C_lY_{p'q'}\rangle|
       \le k^2/L\quad ((p,q)\ne(p',q')).                             \tag{7}
\]
The first uses \(\|Z\|_1\le\sqrt{H+4k}\|Z\|_{\rm HS}\) and (6) in operator norm. The reverse-order bound follows by adjointing \(C_l\) (or \(l\mapsto-l\)). For the second, fix the two summands in (6). In trace cyclic order one gets
\(\mathrm{Tr}[(E^*\otimes D^*)T^{p\oplus p'}(E'\otimes D')T^{q\oplus q'}]\), where the primed pair has been conjugated by \(A_l\), hence \(E'\) still rank at most one with trace norm at most one and \(\|D'\|_{\rm op}\le L^{-1/2}\). If both XORs are one this is \(\mathrm{Tr}(E^*D')\mathrm{Tr}(D^*E')\). If exactly one is one, swap trace collapses it to a single trace of the four factors in their respective order. Both are bounded by \(L^{-1}\) using the trace ideal inequality and the rank-one norm of the matrix units / contractions. This does not assume independent phases of any coefficients or spectators.

By (3),(4) and orthogonality the total off-diagonal contribution to the exterior of the retained five terms is at most
\[
 C M\{\sqrt{H+4k}\,k/\sqrt L+k^2/L\}.
\]
Choose \(J\) large in terms of \(\delta_0\), then \(0<\beta<\gamma/10\). For all \(u\) sufficiently large \(H\gtrsim u^\gamma\), \(L/H\gtrsim u^\gamma\), and \(H+4k\lesssim u^{\alpha_0/3}\). Thus the displayed error is smaller than \(\delta_0/8\), while \((H+4k)(M+1)\le u^{\alpha_0}\) as needed in §1 (constant-factor losses absorbed by reducing \(a\)). The squared exterior norm of the retained sum is at least \(\delta_0(1-1/J)-\delta_0/8\). The triangle inequality for \((I-B_f)^{1/2}\) and \(\|E\|\le J^{-1/2}\) proves (1) with a fixed positive \(\delta\). This argument is essential for the sign-coherent free spectator: neither a rank-one estimate on separate histories nor flat one-leg marginals imply (7).

## 4. Transfers, exact scope and exclusions

For the ordinary hard total Weyl marginal, TRACE1806 (11) gives the exact pair difference sampling: the four actual coherent outcomes satisfy \(x_1+x_2-y_1-y_2\) equal in law to the genuine sum of the two Weyl chords plus two independent centered Gaussian ambiguities. With the fixed physical coordinate rotation included, each ambiguity's cyclic second moment in unit torus coordinates is \(O(1/N)\). If chord mass outside the library were less than \(\delta/4\), the Husimi total would belong to its \(r+C_\delta/\sqrt N\) enlargement with probability at least \(1-\delta/2\), contradicting (1) at \(h=\mathrm{id}\). Reduce \(\beta,a,\delta\) once to absorb all fixed enlarge factors when the exponent is saturated. This is a true positive convolution, not a raw identification of the two laws. In (2) finite geometric-series averaging deletes matrix elements between distinct unit eigenphases, while retaining *all* coherent entries within each eigenspace. Apply (1) separately with one nonzero signature, exactly as identified by TRACE1005. No finite Cesàro rate is claimed.

TRACE1806 already makes individual physical endpoint marginals flat on average on a surviving long monitored trajectory; by an elementary union bound this alone yields a much stronger *count* in that different setting. Indeed if \(\mathscr C\) is any \(k\) nonzero signatures at fixed degree \(d\), their forced outgoing labels form a set of size \(\le dk\). Every supported tuple hits that set on at least one outgoing endpoint. Hence its squared mass on any vector of squared norm \(p\) is at most \(d^2kp/N+\sum_a\|\rho_a-pI/N\|_1\), even for a date-adaptive dictionary. This earlier consequence is not the novelty of (1). Here we have a constant geometric loss for **unmeasured** coherent vectors in a true narrow phase band, with no holonomy defect, observed trajectory or reduced-flatness assumption. Previous finite-dimensional stationary complement / paired rigidity statements TRACE1296,1298 use different hypotheses. Stationary zero-charge is explicitly excluded: for \(h=\mathrm{id}\) both physical permutation matrices have total Weyl label zero, and the large stationary complement has not been treated by this proof. TRACE2051 makes many genuinely nonstationary all-distinct signatures in true microscopic bands; (1) does not say they have small *total* signed weight, or imply a broad degree-two gap, the literal fixed-\(\tau\) unmarked canonical statistic, or the BGS law.
