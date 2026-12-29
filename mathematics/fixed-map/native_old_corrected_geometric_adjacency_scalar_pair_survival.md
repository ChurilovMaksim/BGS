# Actual geometric-adjacency pair monitor: scalar survival and unchanged corrected distinct-orbit deletion

Work with the original literal physical map \(F\), \(U_N\), \(\tau=10^{-80}\), zero characteristic, \(N=41^n\), and the unchanged original TRACE-765 explicit corrected nuclear transfer \(E_N\) and its rooted scalar weights
\[
  \beta_{m,y}(N)=\frac{a_{m,y}(N)e^{B_{m,y}/N}}{\sqrt{|\det(I-DF^m(y))|}},
  \qquad F^m y=y .
\]
This theorem controls a **geometric-compatible adjacency relation**, rather than equality of independent smooth aperture labels. Its auxiliary mark does not modify the TRACE-765 feedback or reset any fibre variable.

Choose a fixed finite nonnegative Gevrey partition of unity \(\{\chi_i\}\) on the physical torus, with sufficiently small supports. As in the complete partition theorem, construct it by convolving fine interval partitions with fixed nonnegative normalized compact Gevrey kernels and taking products. Take the support sup diameters much smaller than the fixed ordinary Weyl chord radius \(\rho=1/1000\) in TRACE-1703, and define a symmetric adjacency relation \(i\sim j\) if their closed supports have physical torus sup distance at most a fixed small margin \(d_0>0\). Require that the margin plus twice the support diameter is less than \(\rho/2\), and also sufficiently small for the Bowen estimates in Section 5. All these geometric constants are fixed. In particular all overlapping supports are adjacent. Define the actual soft pair selector
\[
 K_r(y,z)=\prod_{\ell=0}^{r-1}
 \left(\sum_{i\sim j}\chi_i(F^\ell y)\chi_j(F^\ell z)\right),
 \qquad 0\le K_r\le1,\quad K_r(y,y)=1 .
 \tag{1}
\]
It vanishes unless the two physical trajectories remain within a fixed small neighborhood of one another at the specified aligned dates. The exact equality on \(y=z\) holds despite overlap of the partition, unlike a same-label probability.

**Theorem.** For any fixed \(0<A<B<\infty\), take
\[
                  r=\left\lceil C(\log N)^5\right\rceil
\]
with a sufficiently large fixed \(C\). Uniformly over integer \(AN\le m,n\le BN\), write \(p_k=\operatorname{Tr}U_N^k\) for integral \(k\) including \(p_0=N\). Then the unchanged corrected paired graph sum obeys
\[
 \boxed{\quad
 \sum_{F^m y=y,\ F^n z=z}\beta_{m,y}(N)\overline{\beta_{n,z}(N)}\,K_r(y,z)
 = \frac{p_{m-n}}N+O_{A,B}\!\left(\frac{(\log N)^5}{N}\right).
 \quad}                                                        \tag{2}
\]
At equal clocks the complete signed subtotal with the same selector over **distinct geometric primitive orbits** (including arbitrary repeats of each actual geometric orbit as usual) is \(O_{A,B}((\log N)^5/N)\). Thus its normalized canonical clock sum is negligible also after the arithmetic sum over all relative rooted shifts. No assertion about a **union** of relative shifts is made, nor about the complete unmarked \(J_2\), radial bound, or BGS limit.

The mechanism is a physical soft Weyl-chord contraction, followed by a summable inner-excursion Schur complement for the original uncorrected tensor lift. Instead of paying the full \(N^2\) dimension for an order-\(h\) vacuum comparison, that comparison is used at the level of a rank-one spectral contour. This permits \(r\) polylogarithmic beyond the short coefficient expansion.

## 1. Physical adjacency monitor: chord localization and scalar persistence

Put \(A_i=\mathcal A_N(\chi_i)\), the actual coherent effects, so \(A_i\ge0\), \(\sum_i A_i=I\) exactly by the normalized tight frame. On the doubled Hilbert space, identified with ordinary Hilbert--Schmidt matrices by vectorization, set
\[
 M=\sum_{i\sim j} A_i\otimes\bar A_j,\qquad
 Q=U_N\otimes\overline U_N,\qquad
 I_0=I_N/\sqrt N,\qquad \Pi_{\rm sc}=|I_0\rangle\langle I_0|.
\]
Here \(Q\) is the original one-copy adjoint. Since all summands are positive and their full sum is the identity, \(0\le M\le I\).

Let \(P\) be the actual orthogonal projection onto ordinary Weyl labels \(d\) with \(\operatorname{dist}_\infty(Jd/N,0)\le\rho\). The identity mode belongs to \(P\). The fixed-distance Gaussian coherent overlap on the finite torus (the ordinary AW localization used in TRACE-1431 and the direct damped one-body FUP theorem, adjacent/far support paragraph) gives, for fixed separated supports, an arbitrary inverse power bound on coherent overlaps and on the products of the associated effects. More concretely, in the normalized tight-frame integral/sum the two factors have the rank-one products \(|x\rangle\langle x|y\rangle\langle y|\). At any fixed positive distance between their centers \(|\langle x,y\rangle|=O_L(N^{-L})\) for every fixed \(L\), from the periodized Gaussian tail; the polynomial number or total weights of frame entries is harmless by increasing \(L\). The exact ordinary Weyl covariance translates a coherent center by \(Jd/N\). Thus in the ordinary HS unit vector \(W_d/\sqrt N\),
\[
 \left\langle W_d/\sqrt N,M W_d/\sqrt N\right\rangle
   =N^{-1}\sum_{i\sim j}\operatorname{Tr}(W_d^* A_i W_d A_j)
                          =O_L(N^{-L})\qquad (d\notin P).
\]
Indeed, for each adjacent pair every chord of the two supports has sup radius \(<\rho/2\), whereas the translated chord is outside \(\rho\); the separated-support overlap has a uniform positive margin. Summing the at most \(N^2\) positive diagonal terms and using \(M^2\le M\) gives \(\|(I-P)M\|_{\rm HS}^2\le\operatorname{Tr}((I-P)M)\), hence
\[
                         \|M-PMP\|=O_L(N^{-L}) .
 \tag{3}
\]
All bounds here and below in operator norm are independent of using unnormalized or normalized HS on the one-copy operator space.

The scalar is almost invariant for a separate, exact partition reason. In vectorized form
\[
 M I_0= N^{-1/2}\sum_{i\sim j} A_i A_j
       = I_0-N^{-1/2}\sum_{i\not\sim j} A_i A_j .
\]
Nonadjacent supports have a fixed positive distance \(>d_0\), and the same ordinary coherent product bound gives
\[
                         \|M I_0-I_0\|=O_L(N^{-L}) .
 \tag{4}
\]
Define \(P_\perp=(I-\Pi_{\rm sc})P\), \(M_\perp=P_\perp M P_\perp\). From (3)--(4) and selfadjointness of \(M\),
\[
 \widetilde M=\Pi_{\rm sc}+M_\perp,\qquad
 0\le M_\perp\le P_\perp,\qquad
             \|M-\widetilde M\|=O_L(N^{-L}).
 \tag{5}
\]
No projection monotonicity of chronological products is being assumed.

## 2. Soft traceless power decay from the exact hard Weyl tube theorem

Let \(Q_\perp\) denote the literal adjoint restricted to the traceless space, and put \(V=M_\perp Q_\perp\). TRACE-1703, on the fixed zero-centered Weyl tube and its actual traceless orthogonal mask \(P_\perp\), gives a hard block length \(L_N=\lceil C_1(\log N)^2\rceil\) with
\[
                 \|(P_\perp Q_\perp)^{L_N}P_\perp\|\le1/4 .
\]
Here and in this paragraph all operators act on actual traceless matrices; the starting vector may be taken in \(P_\perp\).

For such unit initial \(f_0\), write the soft trajectory \(f_j=V^j f_0\), and the hard one \(g_j=(P_\perp Q_\perp)^j f_0\). Since \(0\le M_\perp\le P_\perp\), with \(M_\perp\) supported on that projection, functional calculus on its range gives
\[
 (P_\perp-M_\perp)^2\le P_\perp-M_\perp^2\le I-M_\perp^2 .
\]
Consequently telescoping the step differences and Cauchy--Schwarz give
\[
 \|f_{L_N}-g_{L_N}\|
 \le\sum_{j=0}^{L_N-1}\|(P_\perp-M_\perp)Q_\perp f_j\|
 \le\sqrt{L_N(1-\|f_{L_N}\|^2)}.
\]
If \(\|f_{L_N}\|\ge3/4\), the left side is at least \(1/2\), so the squared loss is at least \(1/(4L_N)\). Otherwise the same lower loss bound is immediate. One initial soft step projects into \(P_\perp\); multiplying complete blocks and residual contractions yields
\[
                      \|V^s\|\le C e^{-c s/(\log N)^4}.    \tag{6}
\]
This deliberately conservative estimate uses only the finished hard theorem, not an extrapolation of its proof to a softer monitor.

Since \(\widetilde M Q=\Pi_{\rm sc}\oplus V=:G\), the physical adjacency operator \(M Q\) differs from this block operator by \(O_L(N^{-L})\). Both are contractions. For all \(m,n\ge r\), telescoping \(r\) factors gives the exact physical marked trace law
\[
 \operatorname{Tr}\!\left[(MQ)^r
           (U_N^{m-r}\otimes\overline U_N^{\,n-r})\right]
       =p_{m-n}/N+O_D(N^{-D})                              \tag{7}
\]
when \(r=C_D(\log N)^5+O(1)\), by (6) and sufficiently high powers in (5). Indeed the doubled trace dimension is \(N^2\), the unmarked returns are unitary, and
\(\langle I_0,(U^{m-r}\otimes\bar U^{n-r})I_0\rangle=p_{m-n}/N\).

## 3. Original uncorrected lifted tensor: summable inner excursion reduction

Use the original, **unscaled and uncorrected-mark** construction of the direct smooth logarithmic-run theorem on TRACE-765: intermediate \(\chi_{i,N}\) are the Gevrey Fourier truncations at \(|d|_\infty\le N^2\), the mark is exact base multiplication \(M_{\chi_{i,N}}\) acting as identity on the fibre, and \(T_i=M_{\chi_{i,N}}E_N\). Here \(\mathcal Q\) below denotes the complementary projector on the doubled *lift*, not the physical adjoint \(Q\) of Section 1. Set the actual nuclear tensor operator
\[
 \mathcal S_N=\sum_{i\sim j}T_i\otimes\overline{T_j}.
\]
The following finite-order properties are exactly those of the original uncorrected smooth-run proof, applied to this fixed local Gevrey family before any long power, and to its finite tensor sum. We spell out how they yield a long-polylogarithmic spectral conclusion without evaluating an arbitrary-degree growing word.

Write \(h=N^{-1}\), \(\epsilon=\sqrt h\), and \(\mathcal S(\zeta)\) for the degree-one coefficient polynomial of the tensor mark (bar on coefficients only), with \(\|\mathcal S_N-\mathcal S(\epsilon)\|=O(h)\). Let \(\Pi(\zeta)\) be the product of the original unmarked analytic annular projectors and their coefficient conjugates; the actual one is \(\Pi\), and \(\|\Pi-\Pi(\epsilon)\|=O(h)\). Write \(\mathcal Q(\zeta)=I-\Pi(\zeta)\), \(\mathcal Q=I-\Pi\). Use the bare-adapted equivalent norm of the original lift theorem. Its double vacuum complement has bare contraction at most .3. At degree zero the physical guiding matrix is
\[
 M^{W}_N Q=\left(\sum_{i\sim j} B_{i,N}\otimes\overline{B_{j,N}}\right)Q,\qquad
 B_{i,N}=\sum_{|d|_\infty\le N^2}\widehat\chi_i(d)W_d,
\]
tensored with the bare double contraction, up to the same fixed extremely small literal kick perturbation. In fact the degree-zero sum factors exactly as the common guiding matrix \(M_N^W\) (tensored with the fibre identity) times the common zero-degree double unmarked step; its tiny bare-comparison error is thus controlled by \(\|M_N^W\|\), not by the number or individual symbol norms of the pairs. The exact finite original AW/Weyl fixed-symbol comparison gives \(B_{i,N}=A_i+O(h)\); hence \(M^{W}_N=M+O(h)\), and its guiding norm is at most \(1+O(h)\). All polynomial coefficients have uniformly bounded norms by the original real Fourier displacement Taylor estimate and the fixed Gevrey moment bounds, for the finitely many labels of this partition. Thus on a sufficiently small fixed complex coefficient disk \(|\zeta|\le\zeta_0\), and for the actual operators,
\[
 \|\mathcal S(\zeta)\|,\|\mathcal S_N\|\le1+\gamma,\quad \gamma=.001,\qquad
 \|\mathcal Q(\zeta)\mathcal S(\zeta)\mathcal Q(\zeta)\|,
 \|\mathcal Q\mathcal S_N\mathcal Q\|\le q_0<1/2 .
 \tag{8}
\]
The latter is the original bare-complement norm perturbation argument: \(\Pi(\zeta)\) is uniformly close to the bare double vacuum, each \(M^{W}_N\) has guiding norm \(1+O(h)\), and the bare complement has norm .3. No gap for the full marked operator is used.

Use the uniformly conditioned outer identification \(\Phi(\zeta)=C|_{\operatorname{ran}\Pi(\zeta)}\) to the physical doubled space and its inverse \(J(\zeta)=\Pi(\zeta)J[C\Pi(\zeta)J]^{-1}\) with original bare vacuum maps. These maps are analytic in \(\zeta\); the actual ones \(\Phi,J_\Pi\) differ from their values at \(\epsilon\) by \(O(h)\). For every fixed \(k\ge0\) the normalized outer moment
\[
 M_k(\zeta)=\Phi(\zeta)\Pi(\zeta)\mathcal S(\zeta)^k
                     \Pi(\zeta)J(\zeta)
            =(M^{W}_NQ)^k+O(\zeta^2)
 \tag{9}
\]
holds coefficientwise through degree one. Indeed expand the finite sums of adjacent pairs and the ordinary Fourier labels. The coefficient-zero central guiding vacuum identity is the original TRACE-766 identity on each copy with its outer contours, with the bare transverse factors; the first coefficient is odd under simultaneous transverse parity on the two copies and vanishes. The identification normalization \(C\Pi(\zeta)J=I+O(\zeta^2)\) follows from the same degree-zero and parity identities. This is a fixed-degree identity, not a long-time bound.

Define the primitive inner excursion as a matrix on the fixed physical doubled space:
\[
 X_k(\zeta)=
 \Phi(\zeta)\Pi(\zeta)\mathcal S(\zeta)\mathcal Q(\zeta)
      (\mathcal Q(\zeta)\mathcal S(\zeta)\mathcal Q(\zeta))^k
      \mathcal Q(\zeta)\mathcal S(\zeta)\Pi(\zeta)J(\zeta),
       \quad k\ge0.
\]
These functions are analytic and have norm \(\le C q_0^k\) on the fixed disk, by (8). Crucially their constant **and first-order** coefficients vanish. To see it, use the exact finite formal first-return identity in an auxiliary power series variable \(u\),
\[
 \sum_{j\ge0}u^j M_j(\zeta)=
       \left[I-uM_1(\zeta)-u^2\sum_{k\ge0}u^k X_k(\zeta)\right]^{-1}.
\]
This is the outer block of \((I-u\mathcal S)^{-1}\) expanded by the ordinary \(2\times2\) Schur complement; alternatively obtain it by grouping finite products at their first return to \(\Pi\). Reduce coefficientwise modulo \(\zeta^2\). Equation (9) makes the left side the geometric series of \(M_N^W Q\), so every coefficient of the excursion series vanishes modulo \(\zeta^2\). This proves the claimed cancellation for every fixed \(k\) without growing-word estimates. Cauchy's bound on the same fixed disk now gives an all-\(k\) summable estimate \(\|X_k(\epsilon)\|\le C h q_0^k\).

Replacing the polynomial operators and projections by the actual ones costs \(O(h)\) per outside factor. On the inner power, telescope the \(O(h)\) difference between the two inner compressions, each with norm at most a fixed \(q_1<1/2\) (increase \(q_0\) harmlessly); it costs \(C h k q_1^{k-1}\) for \(k\ge1\). Thus the actual identified excursions obey
\[
 \|X_k^{\rm act}\|\le C h (k+1)q_1^{\max(k-1,0)},\qquad k\ge0.
 \tag{10}
\]
This summability, not an \(N^2h\) error times a long trace, is the operative gain.

For the complex spectral parameter \(|\zeta_s|\ge .8\) let \(L(\zeta_s)\) be the actual outer Schur complement of \(\zeta_s-\mathcal S_N\) in the original outer decomposition, identified by \(\Phi\). (The subscript distinguishes spectral variable from the earlier expansion variable.) Since \(\|\mathcal Q\mathcal S_N\mathcal Q\|\le q_1\), the inner inverse is bounded, and
\[
 L(\zeta_s)=\zeta_s I-M_1^{\rm act}
             -\sum_{k\ge0}\zeta_s^{-k-1} X_k^{\rm act}.
\]
Equation (9) at one step, parity Cauchy, and fixed-symbol Weyl/AW comparison give \(M_1^{\rm act}=MQ+O(h)\). Equations (5),(10) consequently yield
\[
           L(\zeta_s)=\zeta_s I-G+O(h),\qquad |\zeta_s|\ge.8 .
 \tag{11}
\]
The error is analytic in that domain and uniform in operator norm; the rank of the physical block is \(N^2\). This is an effective *spectral-parameter* transfer for the old uncorrected marks, not the degree-three branch alteration.

## 4. Scalar rank-one selection on the lifted operator and old graph trace

From (6), \(G=\Pi_{\rm sc}\oplus V\) has resolvent on the complementary scalar-free block bounded by \(C(\log N)^4\) for \(|\zeta_s|\ge1-c_2/(\log N)^4\), with sufficiently small fixed \(c_2>0\): sum the exponential power series of \(V\). Put \(\rho_N=1-c_2/(\log N)^4\). On \(|\zeta_s|=\rho_N\) the same bound holds for the full \(G\). On the circle \(|\zeta_s-1|=K h\), the scalar resolvent is at most \(1/(K h)\), the complementary bound is \(C(\log N)^4\), and \(K\) can be taken sufficiently large compared with the norm constant in (11). The \(O(h)\) perturbation in (11) thus admits Neumann inversion on both circles for large \(N\), and also on \(|\zeta_s|=2\).

The trace-class determinant factorization by the inner Schur complement makes the finite determinant of \(L(\zeta_s)\), with inner inverse analytic on \(|\zeta_s|>.8\), count exactly the exterior eigenvalues of \(\mathcal S_N\) with algebraic multiplicity. Indeed \(\det(I-\mathcal S_N/\zeta_s)\) is the product of the nonvanishing inner determinant and \(\det(L(\zeta_s)/\zeta_s)\) there. Homotope the finite effective determinant in (11) to that for \(G\), keeping the two annular boundaries \(|\zeta_s|=\rho_N,2\) and the circle around 1 nonzero by the preceding resolvent estimates. The determinant winding counts then show exactly one eigenvalue \(\lambda_*\) outside \(|\zeta_s|=\rho_N\), and it lies in \(|\lambda_*-1|\le K h\) with algebraic multiplicity one. No exterior spectrum lies beyond 2 since \(\|\mathcal S_N\|\le1+\gamma\).

The full block inverse formula, (8) and the bounded outside factors imply
\[
       \sup_{|\zeta_s|=\rho_N}\|(\zeta_s-\mathcal S_N)^{-1}\|
                    \le C(\log N)^4 .
\]
Let \(P_*\) be the Riesz projection of \(\lambda_*\). For this projection use the larger circle \(|\zeta_s-1|=c_2/(4(\log N)^4)\), still outside the inner disk and enclosing only \(\lambda_*\). The full resolvent on it is \(O((\log N)^4)\) by the same reasoning, so \(\|P_*\|\le C\) from its contour length. The outer compression of the full resolvent is exactly \(L(\zeta_s)^{-1}\). The resolvent difference identity and (11) give a difference from \((\zeta_s-G)^{-1}\) of \(O(h(\log N)^8)\) on that larger circle. Integration thus proves
\[
   \left\|\Phi\Pi P_*\Pi J_\Pi-\Pi_{\rm sc}\right\|
             =O(h(\log N)^4).
 \tag{12}
\]
Both matrices have rank at most one, so the trace norm of their difference has the same order. The inner contour power integral gives
\[
 \|\mathcal S_N^r(I-P_*)\|\le C(\log N)^4\rho_N^{r+1},
   \qquad \mathcal S_N^r P_*=\lambda_*^rP_*,\qquad
 \lambda_*^r=1+O(h r)                                     \tag{13}
\]
at the stated \(r=C(\log N)^5+O(1)\).

Let \(\mathcal R=E_N^{m-r}\otimes\bar E_N^{n-r}\). At the proportional clocks of the theorem, \(\|\mathcal R\|\le C\), \(\|\mathcal R\|_1\le CN^2\), by the original outer norm approximation \(S_o=U_N+O(N^{-2})\) in its fixed-conditioned identification and inner fixed-contour decay. Here \(m-r,n-r\) are still proportional to \(N\). The unmarked return is exactly block-diagonal with respect to the four original band sectors, and its non-double-outer trace norm is exponentially small. In the outer sector the return differs from \(U_N^{m-r}\otimes\bar U_N^{n-r}\) by \(O(N^{-1})\) in operator norm, by the elementary power telescope. Therefore (12), the rank-one trace norm bound, and the same physical scalar pairing as in (7) yield
\[
                 \operatorname{Tr}(P_*\mathcal R)
                    =p_{m-n}/N+O(h(\log N)^4).
\]
Equations (13) and excessive choice of the fixed duration constant make the remaining trace \(O(N^{-D})\) for any prescribed fixed \(D\); hence
\[
 \operatorname{Tr}(\mathcal S_N^r\mathcal R)
                 =p_{m-n}/N+O(h(\log N)^5).
 \tag{14}
\]

Finally the original unchanged base multiplication mark gives the exact paired flat graph trace with independent Fourier branches and original rooted weights on each shore, with the unsimplified vertical determinant and the intermediate \(\chi_{i,N}\). This is the same fixed-\(N\) heat trace argument as the original signed smooth-run theorem, on each copy. Expanding the fixed-length adjacency sequences costs \(\exp(O(r))=\exp(O((\log N)^5))\) word pairs and Fourier-Wiener factors, subexponential in \(N\). To simplify the vertical determinant, take the signed sum on one shore first: its absolute discarded error is \(O(.54^m)\) times at most subexponential factors as in the original theorem. The other shore's signed word trace is at most \(CN C_3^r\) by its bounded one-step operators and nuclear unmarked return, and its own simplified value has the same bound after its own exponential error. Thus one never multiplies a one-shore simplification error by an unsigned exponential orbit count from the other shore. The complete simplification error remains exponentially small. Removing the intermediate cutoff from the pair selector costs uniformly \(C r e^{-cN^{9/5}}(1+C e^{-cN^{9/5}})^r\), because the untruncated one-date selector is between 0 and 1 and the family is fixed; multiplied even by the full absolute double-root sum \(C_4^{m+n}\) it remains superexponential. This proves (2) for the unchanged explicit corrected scalar weights and true smooth selector (1).

## 5. Same-geometric different-root shifts are negligible at these aligned durations

At equal clocks the exactly identical rooted pairs have \(K_r(y,y)=1\) and positive total \(\sum_{F^m y=y}|\beta_{m,y}|^2=1+O(e^{-c m})\) by the pressure-zero periodic equidistribution for area and the original stationary denominator. In fact the feedback is imaginary on the real slice, so the squared magnitude is exactly the classical inverse determinant. We must also control **different rooted points of the same geometric orbit**, including repeated primitives, before calling the remaining aligned subtotal distinct-geometric.

Write \(d\) for a shift \(1\le d<m\), and consider the weighted positive sum of rooted points satisfying
\[
       \operatorname{dist}_\infty(F^\ell y,F^{\ell+d}y)<\delta_*,
                    \quad 0\le\ell<r,                         \tag{15}
\]
where \(\delta_*\) is the fixed maximum adjacency support distance in (1). Its weight is \(|\beta_{m,y}|^2\). We choose all supports and margin small enough for the following fixed Gibbs radii. By exchanging the two roots and cyclically shifting the fixed-point set, reduce to \(d\le m/2\). The product selector is at most this event's indicator. We show a uniform bound \(Ce^{-c r}\) for each shifted weighted sum.

Use the genuine pressure-zero area equilibrium measure with potential \(-\phi\), \(\phi\ge\log5\) in the fixed adapted metric. Its fixed sufficiently small Bowen balls have two-sided Gibbs estimates \(C^{-1}e^{-S_k\phi(x)}\le \operatorname{area}(B_k(x,\epsilon_*))\le C e^{-S_k\phi(x)}\), where \(B_k\) denotes sup-distance closeness for \(k\) successive iterates. Choose a sufficiently small fixed radius \(\epsilon_*\) also below half the expansivity threshold. The \(m\)-Bowen balls around distinct \(m\)-periodic rooted points are disjoint: otherwise the two roots stay close for one entire period, and hence for all times by periodicity, contradicting expansivity. Their masses are comparable to the true positive weights \(1/|\det(I-DF^m)|\). Since \(d+r<m\) eventually here, the event (15) persists with radius \(\delta_*+2\epsilon_*\) on each attached \(m\)-Bowen ball. Thus its positive periodic sum is bounded by a fixed multiple of the corresponding enlarged classical area probability. This uses all roots directly, even repetitions, without identifying periodic coding multiplicities.

For \(d\ge\lfloor r/2\rfloor\), let \(k=\lfloor r/2\rfloor\); the two length-\(k\) comparison blocks at 0 and \(d\) are disjoint. Choose a fixed Markov partition with rectangle diameter \(\kappa\) small relative to the Gibbs radius margin, and its usual Hölder Gibbs coding of area. At a fixed length-\(d\) prefix, the first \(k\) positions determine a reference length-\(k\) orbit within \(\kappa\) of every possible realization at these dates. The matching future block must belong to a Bowen ball around that reference of radius \(\delta_*+2\epsilon_*+\kappa\). Enlarge to the union of length-\(k\) symbolic cylinders whose images intersect this ball; all their images stay in its radius-\(\kappa\) enlargement. For the stationary Gibbs measure on the coding, the uniform conditional bound
\(\nu([vu])\le C\nu([v])\nu([u])\) for an admissible concatenation follows by multiplying its two Gibbs cylinder weights and using bounded distortion of the potential. Hence conditional on any prefix \(v\), the probability of this union is at most \(C\) times its unconditional mass, itself bounded by the enlarged physical Gibbs Bowen ball. It is at most \(Ce^{-k\log5}\). Summing over the length-\(d\) prefixes gives the same uniform exponential bound in \(r\). No mixing estimate at a growing cylinder norm is used.

For \(1\le d<\lfloor r/2\rfloor\), use the actual structural conjugacy \(H\) to the linear cat \(L\), both \(H\) and its inverse Hölder and the fixed sup perturbation \(\|H-\mathrm{id}\|\le100\tau\). For the enlarged event (15), the two successive linear orbit differences have small centered lifts, with no modular wrap since \(\|L\|_\infty=7\) and the fixed radius was chosen sufficiently small. Hence along the length-\(r\) segment the difference vectors obey the exact linear recursion. Their stable and unstable components, bounded respectively from the initial and final dates, give distance at index \(j\) bounded by
\[
 C(\delta_*+2\epsilon_*+200\tau)
          \big(\lambda^{-j}+\lambda^{-(r-1-j)}\big).
\]
In physical coordinates the inverse Hölder conjugacy therefore gives \(\operatorname{dist}(F^j y,F^{j+d}y)\le C_5(e^{-c_5 j}+e^{-c_5(r-1-j)})\). Choose a fixed integer \(L_*\) sufficiently large for the small Bowen-radius margins. Discard \(L_*\) dates at both ends. For every \(0\le j<r-2L_*\), write \(j=ud+v\), \(0\le v<d\), and telescope the successive \(d\)-spaced distances. Their sum over the middle segment is at most \(C_6 e^{-c_5 L_*}\), since even the sum over all middle date indices of the two exponentials has that bound. Thus the middle segment stays uniformly close to repetitions of its first \(d\) dates, and its initial \(d\)-return distance is also this small.

For definiteness the short-cycle closing here follows directly from the same linear conjugacy. If \(z=F^{L_*}y\), choose the centered error of \(LH(z)\) iterated \(d\) times minus \(H(z)\), and the nearest integer vector, to solve \((L^d-I)z_*=k\) for an exact \(d\)-periodic linear point close to \(H(z)\). More explicitly choose a lift \(w=H(z)\), the integer \(k\) nearest \((L^d-I)w\), and \(w_*=(L^d-I)^{-1}k\). The operator norms \(\|L^j(L^d-I)^{-1}\|\), \(0\le j<d\), are uniformly bounded in \(d,j\), by stable and unstable diagonalization. So its first \(d\) dates shadow those of \(w\) uniformly as closely as desired by increasing \(L_*\), using Hölder continuity of \(H\) and \(H^{-1}\). The resulting actual \(d\)-periodic point \(H^{-1}(w_*\bmod1)\) shadows the entire middle segment because that segment is close to repetitions of its first \(d\) dates and the periodic point repeats exactly.

By stationarity, this event is contained, after the fixed \(L_*\)-shift, in the union of small Bowen balls of length \(r-2L_*\) about actual \(d\)-periodic points. Their count is at most \(C\lambda_{\rm bare}^d\), and the Gibbs upper bound per ball is \(C e^{-(r-2L_*)\log5}\). Since \(d<r/2\) and \(\tfrac12\log\lambda_{\rm bare}<\log5\), the total probability is \(Ce^{-c r}\). This proves the claimed bound in both shift ranges, with constants uniform over \(d,m\). It also includes exact short periodic returns, which have exponentially small total weighted mass here.

For any same-geometric pair of distinct rooted points there exists at least one shift \(1\le d<m\) joining them. Their product magnitude equals \(|\beta_{m,y}|^2\) by cyclic invariance of the unmarked weights. Hence the absolute sum of such terms with selector \(K_r\) is at most \(C m e^{-c r}\) by the preceding argument. Repeated geometric orbits are overcounted by this bound, harmlessly; the identical roots were separated above. Subtracting these two same-geometric contributions from (2) at \(m=n\) gives the distinct-geometric aligned signed subtotal \(O((\log N)^5/N)\) at each proportional clock.

For each fixed relative shifted alignment \(K_r(y,F^j z)\), the same distinct-geometric subtotal is equal by cyclic reindexing at equal clocks. Thus the arithmetic sum of the \(m\) shifted selectors costs at most \(C(\log N)^5\) per clock and \(O((\log N)^5/N)=o(1)\) in the normalized canonical clock sum. This is not a union bound on signed root weights: pairs with several compatible relative shifts can be counted several times. No complete unmatched pair value or microscopic limit is inferred.
