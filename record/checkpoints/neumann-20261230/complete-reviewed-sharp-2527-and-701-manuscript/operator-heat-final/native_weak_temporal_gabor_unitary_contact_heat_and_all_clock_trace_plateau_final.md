# Exact native unitary Gabor heat, logarithmic signed interpolation, and the full later trace plateau even for vanishing noise

Let \(Q=\operatorname{Ad}U_N\) for the original fixed physical map, and \(B\) be the actual equal-level Gaussian Gram contact of b74c239b:
\[
 B X=\sum_{x,y}|\langle g_x,g_y\rangle|^2 E_x X E_y,\qquad
 B(W_d)=b_N(d)W_d,\quad a_N=b_N(0)=1/2+O(e^{-cN}).
\]
Here \(E_x=|g_x\rangle\langle g_x|/N\). Set \(G_N=a_NI-B\), \(D_s=e^{-s G_N}\), \(T_s=D_sQ\). There is an **exactly unitary** random kick \(K(s)\) with \(\mathbb E\,\operatorname{Ad}K(s)=D_s\); it can be chosen either as compound-Poisson true Weyl translations or as common Hermitian Gabor Brownian motion. With independent copies \(K_j\) across dates, common on the two conjugate copies at a given date, define
\[
 V_m=K_m U_N\cdots K_1 U_N,\qquad
 \mathcal F_N(m,s)=\mathbb E|\operatorname{Tr}V_m|^2=\operatorname{Tr}T_s^m .
\]
This is one unnormalized signed form factor of a chronological product of actual unitary kicks. It is not the static power of a once-perturbed unitary and it is not the unperturbed form factor.

**Short-time signed law.** With \(G_m^{\rm per}=\sum_{g^mx=x}|\det(I-Dg^m(x))|^{-1}\) for the true ordinary physical pullback, uniformly for \(0\le s\le1,\ 1\le m\le c\log N\),
\[
 \mathcal F_N(m,s)=e^{-s a_Nm}|\operatorname{Tr}U_N^m|^2+
 (1-e^{-s a_Nm})G_m^{\rm per}+O(e^{Cm}N^{-1/2}).                    \tag{1}
\]
In fact the exact lower bound \(\mathcal F_N(m,s)\ge e^{-s a_Nm}|\operatorname{Tr}U_N^m|^2\) holds at **every** clock from the event of no compound-Poisson jumps. In (1) the new part is its full signed leading weight on the unaveraged original periodic-root set, not just this lower estimate.

**All-clock relaxation.** Write \(L_N=\lceil C_0\log N\rceil\). For all \(m\ge0,\ 0<s\le1\),
\[
 \|T_s^m\|_{\perp}\le C\exp[-c s m/L_N],\qquad
 |\mathcal F_N(m,s)-1|\le (N^2-1)\|T_s^m\|_\perp.                   \tag{2}
\]
For \(0<s\le c_0/L_N\) there is a stronger estimate
\[
 \|T_s^m\|_{\perp}\le C e^{-c s m}.                                  \tag{3}
\]
Here the subscript means the full traceless HS space; the scalar is exactly fixed. In particular at **all** Heisenberg clocks \(aN\le m\le bN\), fixed \(0<a<b\), the actual temporally kicked law has \(\mathcal F_N(m,s_N)=1+o(1)\) if \(0<s_N\le1\) and \(Ns_N/\log N\to\infty\), allowing \(s_N\to0\). For the nonweak case \(s_N>c_0/L_N\), (2) already gives the same conclusion uniformly even at \(m\gg(\log N)^3\). For the weak case (3) gives an absolute plateau whenever \(m s_N/\log N\to\infty\), with no upper clock bound. The threshold is sufficient; no necessity or equality to the CUE trace of a *fixed* unitary at power \(m\) is asserted.

## Exact true unitary realizations and signed interpolation

The real matrix \(C_{xy}=\operatorname{Tr}(|g_x\rangle\langle g_x||g_y\rangle\langle g_y|)\) is a positive semidefinite Gram. Factor \(C=LL^T\) over the reals and set \(H_\alpha=\sum_x L_{x\alpha}E_x\). These are genuine Hermitian matrices, with \(B X=\sum_\alpha H_\alpha XH_\alpha\), \(\sum_\alpha H_\alpha^2=B(I)=a_N I\). Thus \(\mathcal P=B/a_N\) is unital, completely positive and trace preserving. Its positive Choi matrix is diagonal in the orthogonal vectorized Weyls: \(\mathcal P\) commutes with every Weyl conjugation by its exact eigenlabel diagonalization, so its Choi commutes with every \(W_e\otimes\bar W_e\). The vectors of the individual Weyls have distinct simultaneous symplectic characters (nondegeneracy on any finite odd level), hence are simultaneous eigenvectors with nonnegative Choi eigenvalues. Expanding the Choi matrix in this orthonormal basis identifies
\(\mathcal P=\sum_e p_e\operatorname{Ad} W_e,\ p_e\ge0,\ \sum p_e=1\)
(the last normalization follows by applying to the identity). With a Poisson number of mean \(s a_N\) of independent such translations, the actual product \(K(s)\) has
\[
 \mathbb E\,\operatorname{Ad} K(s)=
 e^{-sa_N}\sum_{l\ge0}(sa_N)^l\mathcal P^l/l!
 =e^{-sa_N}e^{sB}=D_s .
\]
This gives the exact common-date unitary law without any stochastic differential equation. Alternatively take a genuine multiplicative Hermitian Brownian kick in directions \(H_\alpha\). Its generator on conjugations is \(-\tfrac12\sum_\alpha[H_\alpha,[H_\alpha,\cdot]]=B-a_N I\). For an elementary construction at the level used here, take successively finer products of \(\exp(i\sqrt{s/k}\sum_\alpha \xi_\alpha H_\alpha)\) with independent centered symmetric signs for each substep, expand the expected conjugation as \(I+s(B-a_N I)/k+O_{N,s}(k^{-3/2})\), then take \(k\to\infty\) before any dimension limit. Any weak subsequential unitary law on the compact group realizes exactly the same \(D_s\). No equality of the two *full group laws* is required.

Independence across dates multiplies these mean conjugations. The trace of \(\operatorname{Ad}V\) equals \(|\operatorname{Tr}V|^2\), proving the stated form factor identity. If the single draw were held fixed, the factorization would fail. For (1), split \(D_s=r_s I+V,\ r_s=e^{-s a_N},\ V=e^{-s a_N}(e^{s B}-I)\). The latter is a physical Weyl multiplier, exponentially close in trace norm to the fixed Schwartz symbol \(v(\zeta)=r_s(e^{s b_0(\zeta)}-1)\), \(b_0(\zeta)=\frac12 e^{-\pi|\zeta|^2/2}\), on the centered \(\sqrt N\) scale. The required finite Schwartz seminorms are uniform in \(0\le s\le1\); \(v(0)=1-r_s+O(e^{-cN})\). Apply the absolute unnormalized marked-word law cbf0103e (5) to every nonempty calendar; the empty calendar is the unmodified \(r_s^m\operatorname{Tr}Q^m\). The scalar binomial weights of the remaining words sum to \(1-r_s^m\) up to \(O(e^{Cm-cN})\). This proves (1).

## A two-sided passive comparison without accumulating one error per date

Take the genuine periodized Gaussian comparison \(P\) of TRACE1325/1328 at \(\epsilon=N^{-1/2}\), normalized to be one at the zero label, and \(S=PQ\). The original true Gaussian result TRACE1328 (“Optimal relaxation across the full simultaneous noise scale”) gives on traceless HS \(\|S^{L_N}\|\le1/2\) with \(L_N=C_0\log N\) after enlarging \(C_0\). This auxiliary has a tail going to zero at macroscopic labels; the actual heat \(D_s\) instead has a nonzero macroscopic floor \(e^{-s a_N}\).

For all nonzero centered physical \(d\), put \(x_d=\min(1,u_N(d)^2/N)\). Then
\[
 1-P(d)\asymp x_d,\qquad G_N(d)=a_N-b_N(d)\asymp x_d,\qquad
 1-D_s(d)^2\asymp s x_d \quad(0<s\le1).
\]
Indeed the uniform true Gram formula \(b_N(d)=\frac12 e^{-\pi u_N(d)^2/(2N)}+O(e^{-cN})\) follows from b74c239b §1; periodic boundary replicas are of the stated exponential size. The normalized periodized Gaussian differs from \(e^{-u_N(d)^2/N}\) by the same uniform exponential error, including ties in the centered cell. Since nonzero integer labels have \(x_d\ge1/N\), these errors never overwhelm a nonzero deficit. Both profiles equal their exact scalar values at 0. Thus the diagonal factorization
\[
 D_s-P=(I-P^2)^{1/2} H_s (I-D_s^2)^{1/2},\qquad
 \|H_s\|\le C/\sqrt s                                             \tag{4}
\]
holds on all labels, with \(H_s(0)=0\), since \(|D_s-P|\le C x_d\). For any unit \(v,w\), telescope \(T_s^k-S^k\). In term \(j\) use the left defect \((I-P^2)^{1/2}(S^*)^{k-1-j}w\) and right defect \((I-D_s^2)^{1/2}Q T_s^j v\) from (4). The sums of their squared norms telescope exactly to \(1-\|(S^*)^k w\|^2\) and \(1-\|T_s^k v\|^2\), respectively. Cauchy over dates and duality now give at every clock
\[
 \|(T_s^k-S^k)v\|\le (C/\sqrt s)\sqrt{1-\|T_s^k v\|^2}.            \tag{5}
\]
There is no factor \(k\) or \(\sqrt k\). For traceless \(v\) at \(k=L_N\), either \(y=\|T_s^k v\|\le3/4\) or \(y-1/2\ge1/4\) and (5) gives \(1-y^2\ge c s\). Hence \(\|T_s^{L_N}\|\le1-c' s\); repeated blocks and remaining contraction prove (2). The scalar is fixed, its orthogonal complement invariant, and the absolute unnormalized trace of the complement is at most \((N^2-1)\) times its norm.

## Every genuine orbit supplies an entire positive density of weak damping

Apply the deterministic unmeasured operator inequality 1199cc10 (1) with \(R=N^{1/2}\). On \(|d|>R\) one has \(G_N(d)\ge c>0\). Every true unmeasured normalized traceless orbit over \(L_N\) steps therefore has mean high-label occupation at least \(c_*>0\) (increase \(C_0\) to retain both earlier bounds). For \(0<s\le c_0/L_N\), contractive telescoping and \(\|I-D_s\|\le C s\) give \(\|Q T_s^j-Q^{j+1}\|\le C s j\le C c_0\) throughout one window. The square root of the mean high-label occupation of the actual pre-damping \(Q T_s^j v\) differs from its unperturbed counterpart by at most \(C c_0\) by Hilbert direct-sum triangle. Choose \(c_0\) small so its squared mean remains \(\ge c_*/4\). Then
\[
 1-\|T_s^{L_N}v\|^2
  =\sum_{j=0}^{L_N-1}\|(I-D_s^2)^{1/2}Q T_s^j v\|^2
  \ge c s L_N .
\]
Iterating gives (3); incomplete blocks cost only the bounded factor \(e^{c s L_N}\). This argument uses a deterministic observation on the undamped input, not a heuristic typicality or a transition from a smoothed trace law.

**Direct inputs.** Exact same-level Gram b74c239b; direct signed calendar cbf0103e; literal Gaussian relaxation TRACE1325/1328; genuine unmeasured occupation 1199cc10. Temporal i.i.d. kicks and positive intensity are part of the conclusion's model. Removing them, identifying static spectra, or asserting a microscopic BGS limit requires additional information not provided by this calculation.
