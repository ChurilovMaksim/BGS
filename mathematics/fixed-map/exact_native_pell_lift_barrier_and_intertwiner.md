# Exact native Pell-fold data do not determine microscopic angular energy

**Claim:** `BGS-TRACE-1089`.

A proof-level limitation of using exact long Pell arithmetic to bound the unmasked bulk. The construction below starts from the **actual pinned** \(U_N\) and retains its whole folded propagator, its eigenvectors/commutant, its full projective arithmetic independence, and its exact determinant. The resulting root reassignment is expressly **not** the literal generator evolution; it fails the exact Hamiltonian intertwiner, even though its defect can be made \(O(L/N)\). This is not a counterexample to the native BGS limit, not a second finite n31/32 refinement, and not an upper bound on the actual unmasked bulk.

## 1. Determinant-preserving root compression on the same actual eigenbasis

Write \(N=41^n\), \(T=5N/41\), \(U\psi_j=\lambda_j\psi_j\), and choose \(\theta_j\in[0,2\pi)\), \(\lambda_j=e^{i\theta_j}\). Uniquely express
\[
 T\theta_j=2\pi h_j+\phi_j,\qquad h_j\in\{0,\dots,T-1\},\quad \phi_j\in[0,2\pi).
\]
Choose \(L=41^d\to\infty\), \(L\mid T\), with \(L\log N=o(\sqrt N)\), e.g. \(d=\lfloor\delta n\rfloor\) for fixed \(0<\delta<1/2\). Initially set \(r_j=h_j\bmod L\in[0,L-1]\). Let \(\zeta=e^{2\pi i/T}\), and define \(D\psi_j=\zeta^{-r_j}\psi_j\), \(V=UD\). Then \(V^T=U^T\) as a full matrix; all \(V^{kT}\) are identical to the actual \(U^{kT}\), including negative \(k\). Every angle of \(V\) lies in one chosen tooth per block of \(L\) adjacent teeth, preserving its actual folded phase \(\phi_j\) exactly.

The determinant can be preserved with at most one angular outlier to this confinement. At one distinguished index add a shift between \(0\) and \(L-1\) so the total shift becomes divisible by \(L\). Choose a centered representative of minus this quotient modulo \(T/L\), with magnitude at most \(T/(2L)\). Modify that many distinct other indices by plus or minus \(L\) according to its sign; these modifications do not change whether their reassigned tooth is a multiple of \(L\). There are enough indices for all large \(N\), since \(T/(2L)<N-1\). The modified sum is zero modulo \(T\), so \(\det D=1\), and every shift has absolute value at most \(2L\). In particular
\[
 \|V-U\|_{\rm op}\le C L/N,\qquad
 \max_{|m|\le H}\|V^m-U^m\|_{\rm op}\le C H L/N.
\]
For \(H=O(\log N)\) this preserves the original short position-entry envelope (the discrepancy is \(o(N^{-1/2})\)). The complete normalized one-kick Weyl correlations change by \(O(L/N)\) uniformly over all labels by trace Cauchy, so their original fixed-exponent power bound, e.g. \(1/21\), survives. This does not claim that all sharp kick asymptotic expansion coefficients or its position Jacobi generator are preserved.

Because each \(\lambda_j\) was multiplied only by an algebraic root of unity, the exact **full** projective independence of TRACE-1005 survives: \(\prod_j \lambda_j^{u_j}\) is algebraic iff the corresponding product with the reassigned eigenvalues is algebraic. In particular \(V\) and \(V^T\) remain simple. By construction the common spectral projectors, all eigenvector observables of fixed \(A_N\) and \(M_N\), and \(\operatorname{Comm}(V)=\operatorname{Comm}(U)\) remain identical. Every matrix functional using only the actual rare powers \(U^{kT}\) and fixed marks (including heavy Hamiltonian rectangles) stays exact after substituting \(V\) in the rare powers. If a probe also uses an offset \(kT+s\) with bounded integer \(s\), the actual and reassigned powers differ by \(O(|s|L/N)\) in op norm because the whole rare power cancels. No such assertion is made for \((Q VQ)^{kT}\), which opens at intermediate dates rather than only testing the full rare power.

## 2. Canonical Heisenberg energy necessarily grows for this reassignment

Let \(\mu_N=N^{-1}\sum_j\delta_{\phi_j}\), a probability measure on the actual folded angles in \([0,2\pi]\), and \(F_N(x)=\int e^{ix\phi}\,d\mu_N(\phi)\). For every integer \(k\) the physical clock \(m=kT/L\) is integer. Since every non-distinguished reassigned tooth is a multiple of \(L\),
\[
 \operatorname{tr}_N V^{kT/L}=F_N(k/L)+O(1/N),
\]
uniformly in all \(k\). The exceptional index changes a normalized trace by at most \(2/N\). Put \(b=T/N=5/41\) and let \(w\) be the canonical squared tent. The tracked subset of the full physical energy is
\[
 \sum_k w(bk/L)\left|\operatorname{tr}_N V^{kT/L}\right|^2
 \ \ge\ L\int_\mathbb R w(bx)|F_N(x)|^2\,dx-O(1+L/N).
\]
It is a uniform Riemann sum: every \(F_N\) has \(\|F_N\|_\infty\le1,\ \|F'_N\|_\infty\le2\pi\) on the real axis. The sum has \(O(L)\) terms and \(w(bx)\) is compactly supported Lipschitz.

The integral has a strictly positive lower bound independent of the actual folded phases and of \(N\). The probability measures on \([0,2\pi]\) are compact for weak convergence, and the integral is continuous under that convergence by pointwise convergence of their characteristic functions and dominated convergence on the fixed compact support. An integral of zero would make \(F(x)=0\) throughout the nonempty interval on which \(w(bx)>0\); the entire function \(F\) (compact spectral support) would vanish identically, contrary to \(F(0)=1\). Hence for some \(c_w>0\),
\[
  V_N(V):=\sum_m w(m/N)|\operatorname{tr}_N V^m|^2 \ge c_w L.
\]
Likewise the microscopic positive Poisson-square energy grows at least \(c_{a,w}L\) by Parseval, since on the physical band the multiplier relating \(e^{-am/N}\) to \(w(m/N)\) is bounded above and below by fixed constants where needed (use \(w\le\|w\|_\infty\)). The same divergence transfers to the bulk of every fixed-rank aperture by its bounded closed/open Ward correction. This is a comparator *built from the actual full folded spectrum and eigenvectors*, and is different from preserving only exact short scalar moments or only finitely many Pell values.

## 3. What the literal Hamiltonian relation adds: exact locking versus quantitative stability

The actual pinned relation is \(U^* A_N U=M_N^* A_N M_N\) exactly. The reassigned \(V\) above gives
\[
 \|V^* A_N V-U^* A_N U\|_{2,N}
   =\|[A_N,D]\|_{2,N}\le C L/N ,
\]
and the same upper bound holds in operator norm. Thus this argument does **not** preserve the exact relation. It shows that replacing it by a coarse small error which is consistent with the displayed defect, while keeping all Pell propagators/eigenvector data exact, is insufficient for microscopic UI.

Conversely, an exactly Pell-matched unitary \(\widehat V^T=U^T\) with the exact native intertwiner \(\widehat V^* A_N\widehat V=U^* A_N U\) is projectively \(U\). Because \(U^T\) is simple by TRACE-1005, \(\widehat V\) is diagonal in the same basis as \(U\), so \(\widehat D=U^*\widehat V\) commutes \(U\) and \(\widehat D^T=I\). The intertwiner equality makes \(\widehat D\) commute \(A_N\), hence \(e^{iN\tau A_N}\) and \(M_N=e^{-iN\tau A_N}U\). The actual \(A_N,M_N\) common commutant is scalar for these \(41\)-power dimensions by FM-008. Thus \(\widehat D\) is scalar. A stability proof cannot silently replace this exact irreducibility by a uniform quantitative spectral gap.

A concrete diagnostic on possible stability is the actual graph with edge weights \(w_{ab}=|\langle\psi_a,A_N\psi_b\rangle|^2\). Its exact connectedness is the preceding scalar commutant statement. Let
\[
 \gamma_N=\min_{\substack{X\in\operatorname{Comm}(U),\ \operatorname{tr}_NX=0\\
                         \|X\|_{2,N}=1}}\|[A_N,X]\|_{2,N}^2>0 .
\]
This is the graph Dirichlet gap in the original normalized measure: for diagonal \(X\) the energy is \(N^{-1}\sum_{a,b}w_{ab}|X_{aa}-X_{bb}|^2\). For any exactly Pell-matched \(\widehat V\) as above, even with imperfect intertwiner,
\[
 \min_{|\alpha|=1}\|\widehat V-\alpha U\|_{2,N}
 \le \sqrt{2/\gamma_N}\,
          \|\widehat V^* A_N\widehat V-U^*A_NU\|_{2,N}.
\]
Indeed subtract \(\operatorname{tr}_N\widehat D\) and use
\(2(1-|\operatorname{tr}_N\widehat D|)\le2(1-|\operatorname{tr}_N\widehat D|^2)\).
Since distinct \(T\)-th roots are separated by \(2\sin(\pi/T)\), any non-scalar \(\widehat D\) has
\[
 \|\widehat V^* A_N\widehat V-U^* A_N U\|_{2,N}
 \ \ge\ \sqrt{\gamma_N}\,2\sin(\pi/T)\frac{\sqrt{N-1}}{N}.
\]
The lower bound follows from the variance formula
\(1-|\operatorname{tr}_N\widehat D|^2
=(2N^2)^{-1}\sum_{a,b}|\widehat D_{aa}-\widehat D_{bb}|^2\)
and at least \(2(N-1)\) unequal ordered pairs. An alternative operator-norm locking threshold is \(2\sin(\pi/T)\) times the minimum nonzero edge amplitude along any connected spanning tree of the actual nonzero-\(A_{ab}\) graph. Neither \(\gamma_N\) nor such a threshold is estimated here, and a normalized Hilbert--Schmidt stability result alone should not be confused with uniform microscopic angular control. In particular qualitative graph connectedness and noncolliding eigenphase velocities do not by themselves constrain actual angular counts.

The proved obstruction isolates the missing *lift* information from non-Pell clocks or the exact pinned Hamiltonian condition. It does not show that the literal actual spectrum has large peaks, and it is not an upper estimate on actual unmasked bulk. No repo edits.

## 4. Exact short first trace locks roots, but almost \(N^{-2}\) accuracy does not

The algebraic torus-transfer used in TRACE-826 §5.2 also shows that the actual eigenvalues \(\{\lambda_j\}\) are linearly independent over \(\overline{\mathbb Q}\). Namely pick a rational basis of the span of the algebraic kick eigenvalues (including a common rational denominator for the exponent vectors). At the literal algebraic nonzero parameter the corresponding exponential variables are algebraically independent by Lindemann–Weierstrass. Evaluation thus induces a base field isomorphism extending to algebraic closures. For a proposed nonzero algebraic coefficient vector \(c\), form the symmetric polynomial \(\prod_{\pi\in S_N}\sum_j c_j\lambda_{\pi(j)}\). Through elementary symmetric polynomials it is a Laurent polynomial in the toric exponential variables. Its vanishing at literal evaluation implies it vanishes identically by Lindemann–Weierstrass. Evaluate on a generic positive toric ray where exponent weights of the distinct kick eigenvalues are pairwise distinct. Nonzero principal minors from FM-008 give different power-law leading exponents of all secular branches along the ray: the unique dominant term of the \(k\)-th elementary coefficient is its unique top-\(k\) subset; the consecutive root scales are the ratios of these leading orders. In each permuted nonzero relation its largest growth order has nonzero coefficient and cannot cancel. The product is therefore nonzero for sufficiently large ray parameter, a contradiction. Therefore the exact simultaneous \(V^T=U^T\) and \(q_1(V)=q_1(U)\) already force \(V=U\): in the shared basis \(\sum_j(\zeta^{-r_j}-1)\lambda_j=0\) has algebraic coefficients. The comparator preserves short trace bounds, not exact short values.

Nevertheless the divergent reassignment can be made to agree with the entire actual short prefix to \(O(H^2L^2/N^2)\). For each \(h_j\) let \(b_j=h_j\bmod L\). Choose its target as either the preceding or the following multiple of \(L\), represented by a signed shift \(u_j=b_j-Lx_j\) with \(x_j\in\{0,1\}\). The fractional point \(x_j=b_j/L\) satisfies \(\sum u_j=0\) and all linear constraints \(\sum_j\lambda_j^m u_j=0\), \(1\le m\le H\). Take an extreme point of this feasible cube slice, with \(2H+1\) real equations. At most \(2H+1\) of its coordinates are fractional: otherwise the active fractional columns have a nontrivial null vector that permits motion in both directions. Round those coordinates. Their total absolute shift error is at most \((2H+1)L\) both in the determinant sum and every weighted linear sum. Fix the new total shift modulo \(L\) at one distinguished index (one possible off-grid angle), then fix the remaining determinant error by \(O(H)\) additional shifts of magnitude \(L\) on distinct other indices. This stays within absolute shift \(2L\), and all but the distinguished angle stay on the selected teeth. For \(H=o(N)\) there are enough indices; weighted linear error remains \(O(HL)\). Taylor's exact remainder for unit phases gives
\[
 |q_m(V)-q_m(U)|\le C\frac{mHL}{N T}+C\frac{m^2 L^2}{T^2},
 \qquad 1\le m\le H .
\]
This construction has the same exact \(U^T\), determinant, actual eigenvectors, and divergent canonical energy of Sections 1–2. In particular for the native logarithmic prefix, subleading spectral information can be much more accurate than the available short trace caps, without resolving the missing root lifts. No claim is made for exact short equalities or the exact literal one-step relation.

A coarse effective lower bound on the graph locking gap can be obtained, far below useful microscopic scales. On the full traceless matrix space the algebraic commutator form \(\|[A,X]\|_2^2+\|[M,X]\|_2^2\) has smallest eigenvalue \(\Lambda_N>0\) by FM-008. On \(U\)-commuters, Duhamel gives \(\|[M,X]\|_2=\|[e^{-iN\tau A},X]\|_2\le N|\tau|\|[A,X]\|_2\), so \(\gamma_N\ge\Lambda_N/(1+N^2\tau^2)\). Multiplying \(A\) by 4000 and \(M\) by \(\sqrt N\) after removing its phase makes their algebraic entries integral in a cyclotomic extension of degree \(O(N)\) (the explicit raw Fourier/Jacobi and quadratic Fourier formulas). The sum of the two scaled algebraic commutator Gram matrices has rank \(N^2-1\); its product of nonzero eigenvalues is a nonzero algebraic integer, being up to sign the linear characteristic coefficient. All conjugates of the entries are bounded by a fixed power of \(N\), so every conjugate of this coefficient is bounded by \(\exp(C N^2\log N)\). Its nonzero algebraic integer norm then bounds the physical coefficient below by \(\exp(-C N^3\log N)\). Dividing by the other eigenvalue upper bounds and the polynomial operator scalings proves only \(\gamma_N\ge\exp(-C' N^3\log N)\), not a gain at the physical spacing scale. This crude effective gap does not bound actual angular UI.
