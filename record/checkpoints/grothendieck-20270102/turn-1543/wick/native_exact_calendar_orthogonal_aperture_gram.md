# The genuine calendar is the off-diagonal dilation block of one positive aperture Gram

Addendum to exact holonomy kernel identity 6ac5d6e0; uses actual terminal reindexing shell geometry of cd46/4d36/226ed. This is an exact operator reformulation of the genuine positive-calendar *primitive* (not direct equality of the tilted a_t without its previous controlled replacement). It gives an orthogonal input aperture decomposition without introducing independent clocks or random phases. It does not assert smallness of the full signed trace.

At terminal rooted period-d point Y, write r=R_d(Y)>1, actual bounded full unstable interval U_Y, and disjoint stable shell intervals J_t=I_{Y,t}/N in physical v coordinates from the terminal reindexing. All t≥1 shells tile the true terminal strip, aside from zero and endpoints. The same terminal root for t+d has the same initial periodic point X=F^{-t}Y, whose multiplier R_{t+d}=r R_t; the stable shell endpoints before scaling agree exactly. Consequently
J_{t+d}=J_t/r.
This includes proper repeats and does not divide the root count.

The actual common kernel K_Y(u,v) from 6ac5d6e0 is independent of t on these true rectangles. Its phase satisfies S_geom(u/r,v)=S_geom(u,v/r) by normalized area covariance, and C_f(u/r,v)=C_f(u,v/r) by the exact switch corner identity; the density also has the same property. Hence on the actual filled rectangles
K_Y(u/r,v)=K_Y(u,v/r).
No analytic continuation outside those rectangles is assumed.

For a finite t register, choose the v-domain as the union of its input and partner shells J_t,J_{t+d}, and restrict u to U=U_Y. Extend by zero to ambient L²(R), so K_U is a genuine Hilbert-Schmidt operator (bounded kernel on finite area); define B=K_U* K_U. B is positive trace class. Let P_t be multiplication by 1_{J_t} on L²(R). These are genuine pairwise orthogonal projections, no engineered profile weights. Let D_r be the exact unitary dilation (D_r f)(u)=r^{-1/2}f(u/r), then D_r P_{t+d}D_r*=P_t. The finite-shell projected Gram E_t=K_U P_t K_U* is positive trace class and Σ E_t=K_U (ΣP_t) K_U*. Neither K_U nor these E_t are assumed unitary/projections.

The exact terminal scalar (the physical positive-switch primitive P_t in 806, not its Δ profile) for the individual terminal root Y, INCLUDING its old inverse-action prefactor A_Y(N)/√r, is
\[
 P_t(Y)=\vartheta_Y\,r^{-1/2}
 \int_{J_t}\int_U K_Y(u,v)\overline{K_Y(u/r,v)}\,du\,dv
 =\vartheta_Y\operatorname{Tr}(P_{t+d} B P_t D_r P_{t+d}),\quad
 \vartheta_Y=A_Y(N)e^{-iP_d v_h(Y)} .
\]
Indeed the phase identity 6ac gives exactly the first expression. The kernel dilation identity above gives the integrand B(v/r,v), where B(v',v)=∫_U conjugate(K(u,v'))K(u,v)du. The kernel trace of D_r on the right is r^{1/2}∫_{J_t/r}B(x,rx)dx=r^{-1/2}∫_{J_t}B(v/r,v)dv. Equivalently,
P_t(Y)=θ_Y Tr(E_t D_r*).
In the latter expression E_t has u kernel on U×U, and U/r⊂U, so the actual evaluating graph stays in that domain. All trace identities may be justified by Hilbert-Schmidt factorization (cyclic trace of a product of two HS maps equals their kernel pairing), rather than invoking diagonal integrals of arbitrary trace-class kernels. No values of K outside the actually used chart domain enter.

## Two-root hinge as one orthogonal aperture off-diagonal block

For two terminal roots Y,Y', both period d with multipliers r,r', put B_12=B_Y⊗overline(B_{Y'}), a positive trace-class operator. Let Q_k=Σ_{t+s=k}P_{Y,t}⊗overline(P_{Y',s}) on the finite register, and let Q'_k=Σ_{t+s=k}P_{Y,t+d}⊗overline(P_{Y',s+d}). Both are orthogonal projections (each summand product orthogonal to the others). With the same index range transported, D=D_r⊗overline(D_{r'}), DQ'_kD*=Q_k. Expanding the preceding scalar trace gives EXACTLY
\[
 \sum_{t+s=k}P_t(Y)\overline{P_s(Y')}
 =\vartheta_Y\overline{\vartheta_{Y'}}
 \operatorname{Tr}(Q'_k B_{12} Q_k D Q'_k).
\]
Proof: products of traces become tensor trace; expand Q'_k,Q_k on the right. The diagonal block trace only retains matching transported index pairs, since D maps each pair (t+d,s+d) to (t,s) and distinct aperture pairs are orthogonal. This is the actual antidiagonal in the one-sided summation-by-parts identity of 806 Eq(8), before the two physical root sums and the already-explicit boundary terms. No absolute-value or independent sign projection was substituted.

In an unrestricted ideal case K is an exact unitary, then B=I and Q'_k B Q_k=0, since both support indices shift by d>0 (Q' lives on total k+2d). Thus only the actual finite unstable aperture and/or nonunitary normalization can generate this off-diagonal block. For the actual K_U we have not proved such vanishing: even if a full extension K were unitary, B=K*1_U K would be a nontrivial projection and its off-diagonal blocks can be nonzero at the Planck front.

Per-root ordinary HS/Cauchy gives
|P_t(Y)|≤(Tr(P_t B P_t) Tr(P_{t+d}B P_{t+d}))^{1/2}
≤C N |J_t|/√r.
Here Tr diagonal block is the exact HS norm square of K_U P_t, bounded by C N |J_t| using fixed chart area. At |J_t|≈1/N (front), this is only O(r^-1/2); summing ~λ^d roots is inadequate at d≈2L. To leverage the projection identity one needs genuine global gluing/orthogonality across terminal roots with their physical phases, or a signed trace estimate on the above specific off-diagonal block. Arbitrary calibrated weighted compensation or dropping the hard aperture is not such an estimate. No new bound on the unweighted critical trace is claimed.
