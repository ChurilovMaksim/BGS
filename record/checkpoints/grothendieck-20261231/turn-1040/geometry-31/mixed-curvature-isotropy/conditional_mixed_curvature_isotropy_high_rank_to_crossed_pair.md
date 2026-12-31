# Conditional high-rank mixed-survivor reduction from isotropic paired Hermitian curvature

This is an elementary finite-dimensional coercive criterion for the missing high-rank step, with a precise link to the native all-traceless zero-center half-clock quasimode. It is not a claim that the actual curvature family meets the additional isotropy hypothesis. The local-charge argument is related in spirit to covariant-code erasure obstructions (Faist et al., *Continuous Symmetries and Approximate Quantum Error Correction*, arXiv:1902.07714), but the proof below is self-contained and does not invoke a quantum coding theorem.

Let $X\in H^{\otimes4}$ be unit, with physical leg order $(1,2,3,4)=(\mathrm{out}_1,\mathrm{in}_1,\mathrm{out}_2,\mathrm{in}_2)$, incoming conjugates in the usual ordinary vectorization. Suppose X lies in the actual all-traceless two-adjoint sector, i.e. is annihilated by both normalized Bell projections $P_{12}^{\Omega},P_{34}^{\Omega}$ on same-tape pairs. Write $\rho_{ij}$ for physical pair marginals and $\rho_i$ for single-leg marginals. Suppose
\[
 \max_i\|\rho_i-I/N\|_1\le\mu_N,\qquad
 \|\rho_{13}\|_F+\|\rho_{24}\|_F=o(1).
\]
The second condition follows from the actual low-physical-operator-rank exclusion fdd32a26… for the half-clock candidate: the same-sign marginals are $VV^*$ and conjugate $V^*V$ for unnormalized Frobenius-unit V, and their HS norm is at most $\|V\|_{op}$. The first follows by the actual one-copy design and full paired library near-invariance, using partial trace and the pure-state trace-distance bound. This does not assume flat **adjoint-tape** marginals.

Let a paired Lie-generator ensemble consist of traceless Hermitians $A_j,B_j$ on H with probability weights p_j, and define the local generator on X
\[
 L_j=A_j^{(1)}-(A_j^\mathsf T)^{(2)}+B_j^{(3)}-(B_j^\mathsf T)^{(4)}.
\]
This is the actual sum-of-adjoint-generators form furnished by the native growing-Bott commutator source SHA70830682…; conjugating members by any common paired full-library words preserves this form, with both generators separately conjugated. Suppose its averaged defect is $\mathbb E\|L_j X\|^2=o(1)$ and $\mu_N \sup_j(\|A_j\|^2+\|B_j\|^2)=o(1)$. These conditions are compatible with the native generator bounds and quasimode defect scale, for a suitably chosen library and controlled word lengths. They do not imply the following additional key hypothesis.

Write $C_A=\mathbb E|A_j\rangle\langle A_j|$, $C_B=\mathbb E|B_j\rangle\langle B_j|$ on the ordinary unnormalized Frobenius matrix Hilbert space, and $P_0$ for its trace-free projection. Put $v_A=\mathbb E\operatorname{tr}_N(A_j^2)$ and $v_B=\mathbb E\operatorname{tr}_N(B_j^2)$, assume $\min(v_A,v_B)\ge c_*>0$, and require
\[
 \boxed{\ \n \|C_A-(v_A/N)P_0\|_F+\|C_B-(v_B/N)P_0\|_F=o(1).
 \ }                                                               \tag{1}
\]
Here the outer Frobenius norm is on a superoperator matrix of dimension $N^2$ (not normalized). This is a true second-moment covariance condition on the **Hermitian curvature generators**; it is not supplied by a one-copy expander on their conjugating unitaries.

**Consequence.** Under these conditions $X$ approaches in vector norm a product of the opposite-base crossed pair vectors on (1,4) and (2,3). Since the exact native mixed fundamental graph gap is constant for $H_l\otimes\overline{H_{-l}}$ (arbitrary projective phases, the conjugate case of the scaled Bott/fundamental source SHAfa1f6cbed…, §3), combining this purity conclusion with full paired mixed near-invariance gives a contradiction. Thus (1) would suffice to eliminate the high-physical-rank half-clock candidate, without a separate adjoint-tape marginal whitening or low-rank cross-projector classification. The constant fundamental inner gap is important: no extra power rate in (1) beyond o(1) is required. This would establish a norm-obstruction step, not automatically the stronger signed trace-prefactor estimate for the original W6 residual.

## Proof of the covariance criterion

For each j let $a=A_j$, $b=B_j$ in ordinary matrix coordinates. The covariance matrix $C_A$ has entries $\mathbb E a_{ij}\overline{a_{kl}}=\mathbb E a_{ij} a_{lk}$. Rearranging these four indices to $(i,k),(j,l)$ gives the operator $S_A=\mathbb E A_j\otimes A_j^\mathsf T$. The rearrangement is a Frobenius isometry. It sends the identity supermatrix to $N P^\Omega$ and $|I/\sqrt N\rangle\langle I/\sqrt N|$ to $I_{N^2}/N$. Consequently (1) implies
\[
 \|S_A-v_A P^\Omega+(v_A/N^2)I\|_F\le\eta_A=o(1),                                  \tag{2}
\]
and analogously for B with η_B. Since the same-tape Bell projections annihilate the actual X, $\langle X,S_A^{12}X\rangle=-v_A/N^2+O(\eta_A)$; the same for B on (3,4). The minus signs in the local generator make these within-tape cross contributions nonnegative up to $2(\eta_A+\eta_B)$.

The cross covariance $C_{AB}=\mathbb E|A_j\rangle\langle B_j|$ satisfies
\[
 \|C_{AB}\|_F^2=\mathbb E_{j,k}\langle A_j,A_k\rangle_F\langle B_k,B_j\rangle_F
 \le \|C_A\|_F\|C_B\|_F
 \le (v_A+\eta_A)(v_B+\eta_B).                                  \tag{3}
\]
The middle bound is ordinary Cauchy over the two independent index draws. No correlation independence between A_j and B_j is assumed. The Frobenius norm of every cross operator $\mathbb E A_j^{\sharp}\otimes B_j^{\flat}$, with either transpose or no transpose on each factor, is exactly $\|C_{AB}\|_F$: take its squared norm and use the same pairwise Frobenius inner products (real because generators are Hermitian). Hence each cross expectation against the physical pair marginal has absolute value at most $M\|\rho_{ab}\|_F$, where $M=\sqrt{(v_A+\eta_A)(v_B+\eta_B)}$.

The sum of the four diagonal terms in $\mathbb E\|L_j X\|^2$ is at least $2(v_A+v_B)-4\mu_N\sup_j(\|A_j\|^2+\|B_j\|^2)$ by the single-leg trace-norm assumption. Expand the six cross terms, use (2) on the two same-tape pairs and (3) on the four between-tape pairs (signs do not hurt the lower bound). With total error o(1),
\[
 o(1)\ge 2(v_A+v_B)-2M(\|\rho_{13}\|_F+\|\rho_{24}\|_F+\|\rho_{14}\|_F+\|\rho_{23}\|_F)-o(1).
\]
Divide by $2M$ (bounded below); $(v_A+v_B)/M\ge2-o(1)$ by AM–GM and the relative errors $\eta_A/v_A,\eta_B/v_B=o(1)$, even if v_A,v_B grow. The first two cross purities tend to zero by the physical rank theorem. Since X is pure, its complementary pair marginals $\rho_{14},\rho_{23}$ have equal nonzero spectra by Schmidt decomposition. Their Frobenius norms are at most one. Thus
\[
             \|\rho_{14}\|_F=\|\rho_{23}\|_F\longrightarrow1 .
\]
Their largest eigenvalue tends to one since $\sum \lambda_k^2\le\lambda_{\max}$ for any density. The corresponding Schmidt vectors give a normalized product Y on crossed pairs with $\|X-Y\|\to0$. For any actual paired holonomy, if its full defect on X is δ_l then its full defect on Y is at most $\delta_l+2\|X-Y\|$. On the product the magnitude of the total overlap is the product of the two crossed pair overlap magnitudes, each ≤1. Therefore each factor's projective defect is at most the full defect on Y (squared: $2(1-|a|)\le2(1-|a b|)\le\|E_l Y-Y\|^2$). Averaging over the native polynomial-library probabilities yields o(1) projective defect on either crossed fundamental factor. This contradicts the actual **constant** negative-winding inner pair gap. QED.

**Weaker general criterion.** Even without (1), if the generator ensembles have one-adjoint Dirichlet gaps $g_A,g_B$ on trace-free matrices, then $\mathbb E\|[A_j,\cdot]\otimes I X\|^2\ge g_A$ and similarly B. By (3), dropping the exact-isotropy targets,
\[
 \mathbb E\|L_jX\|^2\ge g_A+g_B-2\sqrt{\|C_A\|_F\|C_B\|_F}
 (\|\rho_{13}\|_F+\|\rho_{24}\|_F+\|\rho_{14}\|_F+\|\rho_{23}\|_F).
\]
Thus a bounded covariance Frobenius norm and strictly positive generator gaps require nonvanishing purity of some crossed marginal if the two same-sign purities vanish. Near-optimal ratio $(g_A+g_B)/(2\sqrt{\|C_A\|_F\|C_B\|_F})\to2$ suffices for the pure crossed-pair conclusion exactly as above. This formulation avoids demanding full operator-space isotropy if another actual method supplies the relative gap/norm estimate.

**Missing actual phase statistic.** A one-copy design of the conjugating H_l matrices alone does not imply (1) for the conjugated curvature generators $H_l A H_l^*$: it controls only linear adjoint averages, not their covariance on the traceless matrix space. For example a monomial Weyl one-design conjugating a traceless diagonal A produces a purely diagonal orbit, whose covariance is supported in an N-dimensional rather than N²−1-dimensional space. This can leave genuine high-rank correlated vectors. The native noncentral generator theorem supplies positive normalized HS variance but does not yet supply isotropic generator covariance, nor the near-optimal weaker ratio above. The theorem here pinpoints a precise high-rank-to-graph bridge; no premise is silently claimed for the literal fixed map.
