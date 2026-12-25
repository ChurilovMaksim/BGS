# Exact microscopic elimination in the actual broad Green and unmarked transfers: passive boundary scattering and dwell budgets

**Registry:** BGS-TRACE-1285.

**Theorem.** In the literal native four-copy unitary Q, let P be any reviewed microscopic total-label projection containing the two exact permutation invariants \(W\), supported within the sufficiently small polynomial bandwidth. Let \(P_{\rm big}\ge P\) be either the actual broad Green aperture or the full finite identity. Work throughout on \(W^\perp\), where all projections and Q reduce the complement. In the exact orthogonal split
\[
 \mathcal H_{\rm mic}=\operatorname{ran}(P-P_\pi),\qquad
 \mathcal H_{\rm far}=\operatorname{ran}(P_{\rm big}-P),
\]
write the actual compression
\[
          D=\left.P_{\rm big}Q P_{\rm big}\right|_{W^\perp}
                 =\begin{pmatrix}C&B\\ A&F\end{pmatrix}.
\]
The now independently reviewed complete microscopic norm mixing theorem implies \(C\) is strictly stable with \(\|C^n\|\le C_0 e^{-c n/\log^6N}\) uniformly on the indicated bandwidth (at fixed bandwidth an N-uniform exponential rate is also available). Let \(d=\dim\mathcal H_{\rm mic}\), and define for \(|z|\ge1\) (also in a small inner boundary annulus)
\[
             X(z)=(z-C)^{-1}B,\quad
             V_z=\binom{X(z)}{I},\quad
             S(z)=F+A(z-C)^{-1}B .
\]
Then:

1. The exact Schur identity is
\[
      \det(z-D)=\det(z-C)\det(z-S(z)),\qquad D V_z=\binom{zX(z)}{S(z)}.
                                                               \tag{1}
\]
The actual microscopic return kernels \(A C^nB\) decay in ordinary operator norm at the preceding rate and satisfy the exact dimension-controlled energy budgets below. Thus the elimination, including its boundary values at the unit circle, is justified without a nonnormal conditioning assumption.

2. Define the true positive exterior loss on the retained block \(E=I-D^*D\), which is \(L^*L\) for the actual leakage \(L=(I-P_{\rm big})Q P_{\rm big}|_{W^\perp}\). Then for all z,w in the domain,
\[
       I-S(z)^*S(w)
           =(\bar z w-1) X(z)^*X(w)+V_z^*E V_w .             \tag{2}
\]
In particular on \(|z|=1\) the boundary scattering S(z) is a contraction, with exact defect \((L V_z)^*(L V_z)\). If \(P_{\rm big}=I\) (the actual **unmarked unitary**, not a modified comparison), S(e^{it}) is exactly unitary for every t. It has the exact positive time-delay identity and integrated dwell budget
\[
    i S(e^{it})^*\,\frac d{dt}S(e^{it})=X(e^{it})^*X(e^{it}),\qquad
    \frac1{2\pi}\int_0^{2\pi}\operatorname{Tr}X(e^{it})^*X(e^{it})dt=d .
                                                               \tag{3}
\]
For the broad Green compression the same integrated dwell expression is at most d (without asserting the unitary derivative identity). Thus microscopic elimination from the unmarked unitary is exactly conservative at the boundary, not an absorbing perturbation.

3. The actual energy-normalized return/escape series, with genuine full signed chronological kernels, obey
\[
   \sum_{n\ge0}\|C^nB\|_{\rm HS}^2\le d,\qquad
   \sum_{n\ge0}\|A C^n\|_{\rm HS}^2\le d,\qquad
   \sum_{n\ge0}\|A C^nB\|_{\rm HS}^2\le d .                    \tag{4}
\]
The first two are equalities for the full unmarked unitary. This is stronger than a crude product of the microscopic rank and a polylogarithmic resolvent bound. In addition the inverse first-return problem to the microscopic part obeys the actual finite quantum return identity in §3 below.

These exact identities isolate the genuine remaining broad/unmarked issue: the scattering defect in (2) depends on the far component and its microscopic feedback, and vanishes identically for the full unmarked unitary. The microscopic norm gap and all indicated energy budgets alone therefore do **not** imply a wide Green spectral gap or native Heisenberg statistic. No bound on the missing signed scattering spectral correlations is asserted.

## 1. True microscopic boundary inverse and exact scattering identity

The independently reviewed microscopic norm mixing result gives \(\|C^n\|\le C_0 e^{-c n/\log^6N}\). Thus \((z-C)^{-1}=\sum_{n\ge0}z^{-n-1}C^n\) converges in ordinary op norm at every \(|z|=1\), with norm \(O(\log^6 N)\), and outside. The elementary inverse identity extends it with the same order norm bound to an inner boundary annulus of width \(c'\log^{-6}N\): compare z to its nearest unit-modulus point \(z_0\), use the Neumann series for \(I+(z-z_0)(z_0-C)^{-1}\) when the product norm is <1/2. These are actual uniform nonnormal-safe bounds, not diagonalization. For fixed microscopic bandwidth the independently reviewed stronger uniform gap makes these constants uniform in N.

For the stated orthogonal block decomposition, multiply \(z-D\) on either side by the standard block triangular matrix eliminating its lower left block. Since \(z-C\) is invertible on this domain, determinants give (1), and \(C X(z)+B=z X(z)\), \(A X(z)+F=S(z)\) give the displayed operator equality. This is valid on the actual finite retained blocks and includes all microscopic returns coherently.

For any inputs y,y' in the far Hilbert space, inner products of \(V_z y,V_w y'\) and of their images under D satisfy the exact deficit identity
\[
        V_z^*V_w -(D V_z)^*D V_w=V_z^*(I-D^*D)V_w .
\]
Substitute (1):
\[
       X(z)^*X(w)+I-\bar z w X(z)^*X(w)-S(z)^*S(w)
                   =V_z^* E V_w .
\]
This is precisely (2). In the broad Green case \(D=P_{\rm big} Q P_{\rm big}\) on the reducing permutation complement, so actual unitarity gives \(E=L^*L\). At z=w on the boundary the first term on the right of (2) vanishes, and S's defect is the exact positive leakage through the real physical complement, with its full microscopic-feedback state \(V_z y\). If \(P_{\rm big}=I\), E=0 and the square matrix S(e^{it}) is an isometry in finite dimension and hence unitary.

For the full unmarked unitary, put z=e^{it}, w=e^{i(t+h)} and differentiate (2) at real h=0. The derivative of \(\bar z w-1\) is i, its value is zero, and the derivative of its product with X's derivative therefore drops out. We get
\(-S(e^{it})^*\frac d{dt}S(e^{it})=i X(e^{it})^*X(e^{it})\),
equivalent to the first equation (3). This sign follows directly from the chosen exterior spectral parameter z (not an inward z inverse). In particular the winding of \(\det S(e^{it})\) is \(-d\), once the integrated identity is proved below, since \(\frac d{dt}\log\det S=\operatorname{Tr} S^* S'=-i\operatorname{Tr}X^*X\). The trace is ordinary physical matrix trace, not normalized by dimension.

## 2. Exact summable energy and boundary time-delay trace

Because D is a contraction, its microscopic row and column block inequalities are
\[
        C C^*+B B^*\le I_{\rm mic},\qquad
        C^* C+A^* A\le I_{\rm mic}.
\]
These become equalities if D is the full unmarked unitary on \(W^\perp\). For every n the positive row inequality implies
\[
     C^n B B^*(C^*)^n
              \le C^n(C^*)^n-C^{n+1}(C^*)^{n+1}.
\]
Sum from n=0 to M, take the trace, and let M→∞ using the actual microscopic stability, obtaining the first bound (4), with equality in the unitary case. The same argument with \(C^*\) and the column inequality gives the second. The third follows even from either of the first two by contractivity of A,B and the Hilbert–Schmidt ideal inequality. Their ordinary kernels also inherit the reviewed decay \(\|A C^n B\|\le C_0 e^{-c n/\log^6 N}\). In particular the operator series \(\sum_{n\ge0} z^{-n-1}A C^n B\) defining the exact return part of S(z) converges in norm at every boundary z.

For fixed N the expansion \(X(e^{it})=\sum_{n\ge0}e^{-i(n+1)t}C^n B\) has ordinary norm convergence, thus Hilbert–Schmidt convergence in finite dimensions as well. Fourier Parseval on these exact matrix coefficients yields
\[
 \frac1{2\pi}\int \operatorname{Tr}X(e^{it})^*X(e^{it})dt
                     =\sum_{n\ge0}\|C^n B\|_{\rm HS}^2\le d .
\]
The unmarked equality just proved gives the second identity (3) and the stated negative winding. This is a dimension-scale integrated phase-delay budget even if the boundary operator norm bound is a large power of log N. No individual t phase statistic follows from this integral.

## 3. True first-return energy and Kac-type dwell law in the other direction

The previous Schur complement eliminated stable microscopic residence on the way from far to far. We can also write the exact **detected first return** to the microscopic part through the far block, which does not rely on far stability. Its operators on \(\mathcal H_{\rm mic}\) are
\[
                     R_1=C,\qquad R_{n+2}=B F^n A\quad(n\ge0).
\]
They are the actual chronological products that miss the microscopic block at every intervening date, using \(P_{\rm big}-P\) there and, for the broad compression, also retaining the true broad mask. For a unit microscopic input the squared norms of these separately detected outputs sum to at most one: the difference of surviving squared norm in the far block at each actual step includes its microscopic-return squared norm and also the outside-broad loss. In trace form, define \(s_0=d\) and \(s_n=\|F^{n-1}A\|_{\rm HS}²\) for \(n\ge1\). Then
\[
                   \|R_n\|_{\rm HS}^2\le s_{n-1}-s_n
                                     \quad(n\ge1).
\]
For n=1 this is the microscopic column contraction, and for n≥2 it is the true far column contraction \(B^*B+F^*F\le I_{\rm far}\) along the actual initial far output. These become equalities for the full unmarked unitary. By summing ordinary traces the return budget is \(\sum_{n\ge1}\|R_n\|_{\rm HS}^2\le d\).

For the full unmarked finite unitary an exact first moment is available. The far row identity \(A A^*+F F^*=I_{\rm far}\) gives
\[
      \sum_{n=0}^{M} F^n A A^*(F^*)^n
                    =I_{\rm far}-F^{M+1}(F^*)^{M+1}.
\]
Since F is a finite contraction, its eigenvectors of modulus one span a reducing unitary subspace \(H_{\rm dark}\) for F (equality of the contraction norm on each such eigenvector gives the matching adjoint eigenvector). On its orthogonal complement the spectral radius is strictly below one in finite dimension. Thus the right limit is the orthogonal projection onto \(H_{\rm dark}^\perp\), even with Jordan blocks on that stable complement. This unitary reducing subspace of F is exactly the largest Q-invariant subspace lying wholly in the far range: far vectors on which F is unitary have microscopic leakage zero by the unitary block identity, and Q agrees there with F; conversely any Q-invariant subspace entirely in the far range has this property. Hence, if \(\mathcal H_{\rm cyc}\) denotes the span of all signed free Q iterates of the microscopic subspace, \(\dim\mathcal H_{\rm cyc}=d+\dim\mathcal H_{\rm far}-\dim H_{\rm dark}\).

Taking traces in the telescoping sum gives
\[
     \sum_{n\ge1}s_n=\dim\mathcal H_{\rm far}-\dim H_{\rm dark}.
\]
In particular \(s_n\to0\) and \(\sum_n s_n<\infty\); by monotonicity \(n s_n\to0\). The equality of detected return masses with differences above gives both
\[
          \sum_{n\ge1}\|R_n\|_{\rm HS}^2=d,\qquad
          \sum_{n\ge1} n\,\|R_n\|_{\rm HS}^2
                              =\sum_{n\ge0}s_n=\dim\mathcal H_{\rm cyc}.
                                                               \tag{5}
\]
This is the exact finite averaged dwell/first-return identity (quantum Kac law) for the actual unitary. For the broad contraction the row inequality gives \(\sum s_n\le\dim\mathcal H_{\rm far}\), and the corresponding first moment is only bounded above by \(d+\dim\mathcal H_{\rm far}\); the missing mass can be leakage. These are positive budgets of separately detected first returns, not assertions about the signs of their coherent sum in \(Q^m\).

The actual free microscopic return generating function satisfies the exact matrix renewal identity in its natural convergence disk:
\[
     \sum_{m\ge0}\zeta^m\, P Q^m P|_{W^\perp}
                  =\left(I-\sum_{n\ge1}\zeta^n R_n\right)^{-1},
                               \qquad |\zeta|<1
\]
for the full unitary (or use the broader compressed D and its far block at the same formula). This follows directly by block elimination of \(I-\zeta D\) using \(I-\zeta F\), giving the denominator \(I-\zeta C-\zeta^2 B(I-\zeta F)^{-1}A\); equivalently its coefficients are the exact first-return partitions of the chronological products. Both inverses exist for \(|\zeta|<1\) by contraction. It does not evaluate the actual phase-coherent first-return series at Heisenberg clock.

**Scientific boundary.** To turn these exact conservative/passive identities into a broad Green or unmarked Heisenberg spectral estimate requires true far-return information (e.g. a quantitative bound on the actual return operator \(B F^n A\) at those clocks, or a quantitative broad leakage lower bound on the feedback vector V_z, or a signed spectral correlation of S(z)). None follows just from the microscopic mixing rate, its rank, or the positive averaged return-time law (5). In particular a large mean first return allows most mass to return early with a long small tail. We record these identities as a rigorous wide interface, not a new claim of full BGS closure.

## Part II: exact native two-transitive monodromy, complete quartet visibility and quadratic far-memory obstruction

**Theorem.** On every literal \(N=41^n\), \(n\ge1\), the algebraic Floquet secular family underlying TRACE-826/1005 has two-transitive global monodromy on its N eigenvalue branches. In particular, for every algebraic physical matrix T, either T commutes with the native \(U_N\), or every offdiagonal block \(E_i T E_j\), \(i\ne j\), is nonzero, where E_i are the actual simple Floquet spectral projectors. This is an exact finite-dimension statement, not a lower magnitude estimate.

Let \(Q=(\operatorname{Ad}U_N)^{\otimes2}\) in the actual two-copy adjoint convention and \(P=P_0\) the full exact zero-total Weyl projection (dimension \(d=N^2\)). Its Q-cyclic space \(\mathcal H_c=\operatorname{span}\{Q^j \operatorname{ran}P:j\in\mathbb Z\}\) has dimension
\[
 D\ge \binom N2\binom{N-2}2=\frac{N(N-1)(N-2)(N-3)}4.                       \tag{1}
\]
Thus the mean fully detected first-return time to P for initial maximally mixed state P/d is at least \((N-1)(N-2)(N-3)/(4N)\sim N^2/4\). More strongly, no d-by-d matrix polynomial of degree \(K<D/d\) uniformly approximates the true unmarked first-return transfer on the unit circle with operator error strictly smaller than one. In particular the exact far excursion transfer cannot be approximated this way by any Heisenberg-length truncation \(K=O(N)\), in contrast with the already established polylogarithmic truncation of long microscopic excursions. The results also hold on the two-permutation-invariant complement with d replaced by d−2 and D by the cyclic dimension there, or for any larger actual microscopic aperture containing P with its corresponding rank d.

These are exact native structural results, using the existing TRACE-1005 distinct character and exact signed-charge inputs, not any generic simple-spectrum claim or external model. They do not prove a radial approximation obstruction at radii tending to one from inside, a high-clock signed trace estimate, or the canonical BGS limit.

### 1. Two-transitivity from the actual wall characters

Use exactly the algebraic phase torus and identification of the literal pin in TRACE-826 §5 and TRACE-1005 §§2–3 (main proof `mathematics/fixed-map/native_projective_phase_independence.md`, also native_joint_floquet_kick_phase_independence). The true A-eigenvalues admit the integer characters \(\nu_i\) in the secular family \(U(X)=\mathrm{diag}(X^{\nu_i})\widetilde M\), with algebraic \(\widetilde M\). The actual \(X^\ast\) are algebraically independent over the algebraic constants by Lindemann–Weierstrass. The generic-wall local monodromy acts on disjoint tied pairs e by nontrivial pairwise distinct ±1-valued characters \(\chi_e\). It is essential that these characters need not be linearly independent: a local isolated transposition need not exist. We do not assume one.

Fix a base generic rank chamber and label its N eigenvalue branches. As in TRACE-1005 §3, follow a generic path of toric weight vectors from its generic starting vector to its negative. Each encountered wall has disjoint adjacent tied pairs (no rationally collinear triple), and each adjacent rank cut participates in at least one crossing, because the set of kick exponents above that cut changes to the reversed top set. Transport each wall's branch labels into the base labeling along the chosen analytic continuation path; equivalently use the corresponding conjugates of the actual local branch loops in the global monodromy group G. Form a graph on the N base labels joining the two vertices of each transported tied pair at every such crossing.

This graph is connected. Indeed, assign each label its graph component. In each generic chamber along the path, order these component names by the toric rank order of the eigenvalue branches there. At a wall crossing, all changes of rank ordering are among the displayed adjacent tied pairs. Their endpoints belong to the same graph component by construction, so the entire rank-ordered sequence of component names is unchanged across the crossing, regardless of which allowed branch continuation has been chosen. Since every adjacent rank cut participates in some crossing, the unchanged names at that cut must agree. All adjacent component names in the initial chamber are therefore equal. This is the same rank-reversal connectivity used in TRACE-1005, without assuming independence of local characters.

For any graph edge e={a,b}, the associated global conjugate of the actual wall group has the following property: **on any ordered tuple of two distinct labels**, the effect of the abstract transposition (a b) can be realized by some element of that wall group (the element may depend on the tuple). If the tuple contains neither a nor b the identity suffices. If it contains both, any element with \(\chi_e=-1\) works. If it contains one and another label c, and c is not a member of a different tied pair, again any element with \(\chi_e=-1\) works. Otherwise c belongs to some other pair f. Since \(\chi_f,\chi_e\) are distinct nontrivial homomorphisms into ±1, there exists an element g with \(\chi_e(g)=-1,\chi_f(g)=+1\): if no such element existed then \(\ker\chi_f\subset\ker\chi_e\), both index two, forcing equality of the two characters. This g toggles e while fixing c, exactly as required.

Hence the abstract edge transposition preserves each G-orbit on ordered distinct pairs, though it may not belong to G as a permutation on all labels simultaneously. The abstract transpositions of edges of a connected graph generate the full symmetric group: transpositions between arbitrary vertices are products of edge transpositions along a connecting path (move one vertex along the path then retrace all but the last edge). Thus the G-action has a single orbit on ordered pairs of distinct labels. This proves two-transitivity.

### 2. Algebraic physical matrix entries and full distinct-quartet visibility

The actual literal Floquet spectrum is simple by TRACE-1005: an equality \(\lambda_i=\lambda_j\), \(i\ne j\), is a forbidden nonconstant-exponent algebraic product. In the algebraic secular field the branch eigenprojectors are given by
\[
  E_i(X)=\prod_{k\ne i}\frac{U(X)-L_k(X)I}{L_i(X)-L_k(X)}.
\]
Here the L_i are the algebraic secular eigenvalue branches; denominators are nonzero in the splitting field, and evaluation to the actual algebraic closure over \(X^\ast\) preserves every nonzero denominator. Choose an algebraic basis diagonalizing A (normalizing an algebraic Hermitian eigenbasis still gives algebraic entries); thus any algebraic physical T remains an algebraic-constant matrix in these coordinates. The actual \(E_i\) are the orthogonal spectral projectors of the unitary U. If \(E_i T E_j=0\) at the actual pin, the zero matrix identity transfers via the field isomorphism to the secular splitting field, since the pin variables are algebraically independent. Continue the identity under G: T is fixed, and the L_i and E_i permute together. By two-transitivity every \(E_aTE_b=0\) for \(a\ne b\). This is precisely commutation of T with the simple-spectrum U. Conversely commutation gives these zeros directly. If T does not commute with U there can be no offdiagonal zero at all.

The normalized physical Weyl matrices \(W_u\) have algebraic entries, form a full basis of the physical matrix algebra, are unitary, and \(W_{-u}\) equals \(W_u^*\) (possibly an immaterial scalar phase depending on raw Weyl convention). Since U is not scalar, some Weyl \(W_u\) does not commute with it. By the preceding argument all its offdiagonal entries in the actual U eigenbasis are nonzero, and the same is true of \(W_{-u}\). The exact zero-total Weyl projection is onto the span of \(W_v\otimes W_{-v}\). In particular it contains \(w=W_u\otimes W_{-u}\).

For any four distinct indices i,j,k,l, the normalized adjoint eigenvector \(e_{ij}\otimes e_{kl}\) has eigenphase \(\lambda_i\lambda_k/(\lambda_j\lambda_l)\), and its inner product with w is nonzero: it is a fixed nonzero normalization factor times the product of the ij entry of \(W_u\) and kl entry of \(W_{-u}\) in the actual Floquet eigenbasis. Consequently the orthogonal Q-spectral projection onto this phase is nonzero on w, hence belongs nontrivially to the Q-cyclic space of P. Indeed each spectral projector of a finite normal Q is a polynomial in Q on the full space (interpolate over the distinct eigenvalues).

By TRACE-1005, two signed charges of sum zero have equal phase only if their integer vectors agree. For all-distinct configurations this charge is specified by a two-element positive-index set and a disjoint two-element negative-index set; their order inside each set is immaterial. There are exactly \(\binom N2\binom{N-2}2\) such distinct phases. Their nonzero projections of w are orthogonal by normality. This proves (1). Removing the exact two-dimensional permutation-invariant space, whose eigenphase is the stationary charge 1, does not remove any of these nonzero distinct charges. Enlarging P to any larger exact total aperture retains w, and hence the same lower bound on its cyclic dimension, with its own rank in the mean formula below.

### 3. Exact fully detected return transfer, winding and degree obstruction

For clarity restrict to the actual finite cyclic space \(\mathcal H_c\) of P and write the actual Q there relative to P and its orthogonal complement as
\[
     Q=\begin{pmatrix} C&B\\A&F\end{pmatrix}.
\]
This restriction is unitary (finite unitary spectral resolution and the definition of the cyclic span). The compression F has spectral radius strictly below one: otherwise as a contraction it has an eigenvector v with unit-modulus eigenvalue. Its equality in norm contraction and Q unitarity force \(Bv=0\), so v is a Q-eigenvector orthogonal to ran P. Such a vector is orthogonal to the entire Q-cyclic span, contradicting the restricted space. This step removes exactly the genuinely dark exterior unitary part, and does not assume fast exterior contraction.

The exact first-return operator coefficients are \(R_1=C\) and \(R_j=B F^{j-2}A\) for j≥2, with all intermediate dates required outside P. Their analytic transfer is
\[
        R(z)=zC+z^2 B(I-zF)^{-1}A=\sum_{j\ge1}z^j R_j .
\]
It is holomorphic on a neighborhood of the closed unit disk at each fixed N. For |z|=1 and any input p in ran P, put x=z(I-zF)^{-1}Ap. Directly \(Q(p,x)=(z^{-1}R(z)p,z^{-1}x)\). Equality of squared norms gives \(\|R(z)p\|=\|p\|\), hence R(z) is unitary on the circle. This also gives \(\sum_{j\ge1}R_j^*R_j=I\) by coefficient Parseval; the measured first-return probabilities for maximally mixed p are \(d^{-1}\|R_j\|_{HS}^2\), summing to one.

Let f=D−d be dim exterior within the cyclic space. For nonzero z apply a Schur determinant identity to \(Q-z^{-1}P_{\rm out}\), where \(P_{\rm out}\) here means only the orthogonal exterior block inside this cyclic space:
\[
\begin{aligned}
 \det(Q-z^{-1}P_{\rm out})
 &=\det Q\,\det(I-z^{-1}F^*)\\
 &=\det(F-z^{-1}I)\,\det(R(z)/z).
\end{aligned}
\]
Thus as an analytic identity on the disk, extending through removable z=0,
\[
       \det R(z)=(-1)^f \det Q\;
               z^d\frac{\det(zI-F^*)}{\det(I-zF)} .                   \tag{2}
\]
All f zeros of the numerator factor lie strictly inside the disk; no denominator zero does. Counting multiplicities, the winding of det R on the circle is exactly D. The argument principle here can equivalently be seen by individually factoring the characteristic polynomials into roots and tracking the elementary scalar factors; no gap-size estimate is used.

Since R is unitary on the circle and analytic beyond it for this fixed N, absolutely convergent Fourier integration gives
\[
 \frac1{2\pi i}\int_0^{2\pi}
      \operatorname{Tr}\big(R(e^{i\theta})^{-1}\tfrac{d}{d\theta}R(e^{i\theta})\big)\,d\theta
 =\sum_{j\ge1} j\|R_j\|_{HS}^2=D.                                      \tag{3}
\]
Equivalently this is the exact quantum detected-return Kac identity from native_micro_elimination_exact_wide_scattering_dwell_budget §3. Dividing by d gives the mean lower bound (1)/d. It is NOT a claim that typical return time has that scale, because long low-probability tails can carry the mean.

Now let \(S_K(z)\) be any matrix polynomial of degree at most K on ran P, not necessarily the literal truncation of R. If
\[
          \sup_{|z|=1}\|R(z)-S_K(z)\|_{\rm op}<1 ,
\]
then for each t∈[0,1] the circle matrix \(R(z)[I+t R(z)^*(S_K(z)-R(z))]\) is invertible by the Neumann bound. The determinants of R and \(S_K\) have the same winding D by this homotopy through nonvanishing continuous scalar loops. The determinant of \(S_K\) is a nonzero scalar polynomial of degree at most dK, with no circle zeros; its winding is its number of interior zeros, at most dK. Hence \(D\le dK\). For \(K<D/d\) the asserted uniform approximation is impossible. In particular for exact zero total P, all Heisenberg-degree K=O(N) polynomials fail for sufficiently large N. In larger total apertures of rank \(N^2\cdot O(R^2)\), the same proof forces \(K\gtrsim N^2/R^2\).

This is a boundary-uniform obstruction to truncating full far excursions that must be distinguished from the proved success of truncating genuinely monitored microscopic runs with a uniform/POLYLOG norm gap. It applies to the actual unmarked Q, not any claimed normal approximation of the broad complement. The winding may concentrate in arbitrarily narrow near-unit radial layers in the absence of a quantitative F spectral gap; it gives neither an interior-radius obstruction at \(z=e^{-c/N}\) nor a signed high-clock trace or canonical BGS conclusion.
