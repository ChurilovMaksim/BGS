# Full Gaussian centered cotangent law in the actual native short quantum Fejér algebra

**Native companion** to e3fa1560 (direct matched stable-chirp short return bridge), 97977cbe (full Gaussian centered square moment), b7a5a781 (full bounded cotangent law), and the actual annular-occupancy geometric moment results d437e6cf and native_full_centered_Gaussian_geometric_all_spectral_moments_by_shell_occupancy.md. Keep the actual normalized-HS quantum Weyl space of \(U_N\), matched coordinate \(k\) corresponding to \(W_k^*\) when the trace mark is \(\operatorname{Tr}(W_k U^m)\). Let \(Q_N=\operatorname{Ad} U_N\) or its inverse consistently, \(C_g=\operatorname{diag}(e^{-\pi|k|^2/(2N)})\) in centered principal Weyl labels, \(P=I-e_0e_0^*\). Define the genuine positive centered **quantum** Fejér observable
\[
 V_{N,L}=P C_g J_L(Q_N)C_g P,\qquad
 J_L(Q)=\sum_{|d|\le L}\left(1-\frac{|d|}{L+1}\right)Q^d
       =\frac1{L+1}\left(\sum_{d=0}^{L}Q^d\right)^*
                     \left(\sum_{d=0}^{L}Q^d\right).
\]
There exists one deterministic \(L_N\to\infty\), \(L_N=o(\log N)\), independent of the proportional clock \(m\), such that for the actual full Gaussian centered geometric comparator \(D_c(m)\)
\[
 \boxed{
 N^{-1/2}\|D_c(m)-V_{N,L_N}\|_{HS}\to0,\qquad
 N^{-1}\|D_c(m)-V_{N,L_N}\|_1\to0,
 }\tag{1}
\]
uniformly at those clocks. Moreover for every fixed positive integer \(p\),
\[
 \boxed{\quad N^{-1}\operatorname{Tr}(V_{N,L_N})^p
        \longrightarrow M_p=\int w(\xi)S_w(x,\xi)^{p-1}dx\,d\xi.\quad}\tag{2}
\]
Here \(w=e^{-\pi|\xi|^2}\) and \(S_w\) is the explicit finite-a.e. cotangent orbit sum of b7a5a781. In particular all these moment limits of a genuine short quantum Fejér observable arise from the actual full Gaussian cotangent law, not formal replacement of a quantum spectrum by a classical spectrum. The identity mark is excluded on both sides. This is a **short-clock** result; \(L_N=o(\log N)\), not \(L_N\asymp N\). It provides no positive upper bound for the actual long Fejér operator or the scalar exceptional trace direction.

## 1. Fixed-lag full Gaussian direct comparison in normalized HS

Let \(S_c\) be the actual leading chirped Gaussian area synthesis with centered label exclusion, as in 97977cbe; \(\phi_k(x)=e^{2\pi ikx}e^{-i\pi(hk)^TQ(x)(hk)}\), where here \(Q(x)=\operatorname{sym}(P_s(x)J)\) is the stable tensor (not the operator \(Q_N\)). Define the fixed-lag area matrix \(K_L=S_c^* \sum_{|d|\le L}(1-|d|/(L+1))T_d S_c\), \(T_d f=f\circ F^d\) with the matched sign if needed. The full Gaussian centered periodic shift decomposition of 97977cbe, its uniform normalized HS shell estimates (5), and the strong centered bulk mean \(\mu=o(N^{-1/2})\) of 31839797 yield
\[
 \limsup_N N^{-1/2}\|D_c-K_L\|_{HS}
 \le C\big(\lambda_*^{-L/2}+(L+1)^{-1}\big).
\tag{3}
\]
For clarity, the normalized HS omitted early tails with \(|d|>L\) cost \(C\sum_{|d|>L}\lambda_*^{-|d|/2}+o(1)\); the remaining \(N^{1/4}\log N\) term vanishes after normalization. The Fejér taper costs \(C\sum_{|d|\le L}|d|/(L+1)\lambda_*^{-|d|/2}+o(1)=O((L+1)^{-1})\) at fixed L. Middle cyclic shifts total HS \(o(1)\) after \(e_0\) removal. The exact actual corrected marks, imprimitive repeats and positive weight comparison are handled with the same HS bounds as 97977cbe. This is all on the actual geometric comparator, not merely an area limiting Gram.

For each fixed \(L\), first restrict the Gaussian index labels to a fixed compact \(|hk|\le R\) by a smooth cutoff, still excluding \(e_0\). The e3fa exact stable-tensor invariance and fixed-lag chirp/quantum Egorov bridge proof apply **directly** to the area sum \(K_L\): they compare each finite-lag area matrix with the matched quantum \(C_g Q_N^d C_g\) at HS error \(O_{L,R}(1)\), regardless of whether one also excludes a small neighborhood of zero (one can, but is not necessary for the commutation estimates). For the omitted labels, we need only restore tails at fixed L, not uniformly growing L. On the area side the Gaussian synthesis tail has norm \(O_R(e^{-cR^2})\) in op and HS \(O(\sqrt N e^{-cR^2})\) by weighted columns and the half-Gaussian op bound, as in 97977cbe. On the genuine quantum side the diagonal Gaussian factor tail has the same HS and bounded-op estimates, and \(Q_N^d\) is unitary. Insert/cut the two factors by an HS/op telescope. At each fixed \(L\) the resulting normalized HS discrepancy is at most \(C_L e^{-c R^2}\), uniformly in \(N\). Let \(R\to\infty\) after \(N\to\infty\). We obtain
\[
 N^{-1/2}\|K_L-V_{N,L}\|_{HS}\longrightarrow0
 \qquad (L\text{ fixed}).
\tag{4}
\]
Any tail beyond principal labels in the classical Gaussian comparison is superpolynomial because the principal cell has size \(O(N)\gg\sqrt N\). The same actual small-superposition aliases used in e3fa are included inside the fixed cutoff. Thus (3)–(4) are a direct comparison of matched index matrices, with no arbitrary polar conjugation.

## 2. Positive trace deficits give the full Gaussian trace-norm bridge

For any fixed \(L\),
\[
 N^{-1}\operatorname{Tr}V_{N,L}\longrightarrow1.
\tag{5}
\]
Indeed the \(d=0\) term is the exact sum of the Gaussian weights excluding identity, with frequency Riemann sum \(N^{-1}\sum_{k\ne0} e^{-\pi|k|^2/N}\to1\). For each fixed \(d\ne0\), on a fixed compact weighted index frame e3fa compares the quantum trace to the classical trace (HS \(O(1)\), dimension \(O(N)\), hence normalized trace error \(O(N^{-1/2})\)); the stable chirp-free fixed-d classical trace vanishes after division by \(N\) by the fixed nonzero iterate kernel trace estimate in 2f799d37 §2. Restore high Gaussian tails in this trace using \(|\langle e_k,Q_N^d e_k\rangle|\le1\) and their diagonal weight sum \(O(N e^{-cR^2})\); no global trace-norm cutoff assumption is needed to establish (5). The same argument for any fixed smooth compact diagonal cutoff \(C_\chi\) gives
\[
 N^{-1}\operatorname{Tr}(C_\chi V_{N,L}C_\chi)\to \int w(\xi)\chi(\xi)^2d\xi,\qquad w=e^{-\pi|\xi|^2}.
\tag{6}
\]
Choose one countable exhausting sequence of such cutoffs avoiding zero, as in b7a5a781. Choose \(L_N\to\infty\) sufficiently slowly by a deterministic diagonal argument on (3)–(6), with \(L_N=o(\log N)\), so (1)'s HS statement and (5)–(6) remain true (for every cutoff in that countable sequence). Uniformity in \(m\) follows from the uniform proportional-clock bounds in (3); all other matrices here are independent of \(m\).

Both \(D_c\) and \(V_{N,L_N}\) are positive. Their full normalized traces tend to one, and their cutoff traces tend to \(\int w\chi^2\) by the known positive geometric trace and (6). The positive trace-deficit cutoff inequality (3) of b7a5a781 gives for either matrix \(A_N\)
\[
 \limsup_N N^{-1}\|A_N-C_\chi A_N C_\chi\|_1
             \le2\sqrt{1-\int w\chi^2}.
\]
Within the fixed compact cutoff the compared matrices have rank \(O_\chi(N)\), so (1)'s HS statement implies normalized trace-norm difference tends to zero there. Exhaust the cutoffs after this limit; their positive trace deficits tend to zero. This proves the full trace-norm assertion in (1). In particular all bounded Lipschitz spectral tests vanishing at zero have the actual limiting law (1) of b7a5a781 on the positive side for \(V_{N,L_N}\). The second moment also follows from the full HS assertion and 97977cbe's \(O(\sqrt N)\) norm and second-moment limit.

## 3. Uniform full Gaussian quantum moment bounds at the slow short clock

To transfer all fixed moments, we record a quantitative collective fixed-lag Egorov bound inside the existing literal sine-remainder calculus; this is stronger than summing its single-column errors. Identify the ordinary principal Fourier coefficient space isometrically with the quantum normalized-HS Weyl residue basis in the matched convention. For fixed \(d\) and Fourier support radius \(R\le C\sqrt{N\log N}\), the actual finite Hamiltonian sine remainder (the calculation used in e3fa and the native growing-frequency Planck Egorov result) gives the operator bound
\[
 \|(Q_N^d-\widetilde T_d)P_R\|_{op}
    \le C_{d,b}\big(N^{-2}R^3+(R/N)^b\big)
\tag{7}
\]
for every fixed integer \(b>2\). Here \(\widetilde T_d\) is the classical Koopman action followed by restriction to the principal Fourier classes, and \(P_R\) is the input Fourier projection. To justify its collective norm rather than columnwise summation: the true kick generator has finite Fourier support in its symbol. In the exact Weyl commutator, each seed shifts the Fourier index once, with sine-minus-linear multiplier bounded by \(C N^{-2}|k|^3\). On a general smooth symbol this bounds the normalized-HS discrepancy by \(C N^{-2}(\|a\|_{H^3}+N^{-b}\|a\|_{H^{3+b}})\) by the finite number of shifts and weighted Cauchy--Schwarz inside residue alias classes. Single bare metaplectic relabeling is exact. Fixed-time physical pullback by the actual smooth kick/map obeys \(\|a\circ F^d\|_{H^j}\le C_{d,j}R^j\|a\|_2\) for initially bandlimited \(a\), by the chain rule, area invariance and Bernstein bounds; the same along intermediate kick times. Unitary Duhamel gives the first term in (7). The principal-class alias discrepancy is bounded by \(C_bN^{-b}\|a\circ F^d\|_{H^b}\le C_{d,b}(R/N)^b\|a\|_2\) using the same weighted residue estimate for omitted aliases. This proves (7) for arbitrary superpositions and after projection on output. There is no operator-norm Egorov claim through Heisenberg times.

By increasing the diagonal thresholds defining \(L_N\) if necessary, (7) and the uniform fixed radius bound \(R\le C\sqrt{N\log N}\) make the sum of errors for all \(|d|\le L_N\) tend to zero in op norm. (For each fixed \(L\), \(N^{-2}R^3=O(N^{-1/2}\operatorname{polylog}N)\).) We may simultaneously preserve (1), (5) and (6). Thus each principal annular compression of \(J_{L_N}(Q_N)\) differs in op norm \(o(1)\) from the corresponding area compression of \(J_{L_N}(T)\), uniformly in this radius range.

Use the actual TRACE1105 short annular-occupancy bound as applied in d437e6cf and the full centered Gaussian all-moment geometric theorem: for every fixed \(0<\delta<1/2\), and every shell radius \(R\in[N^\delta,C\sqrt{N\log N}]\), the classical positive Fejér compression to that annulus has norm bounded uniformly for \(L_N=o(\log N)\). In brief, the uniform no-wrap cotangent visit bound for the annular symbol at logarithmic clocks bounds the positive conjugated sum of its quantizations; the exact positive row factorization gives the annular Fejér cap. Apply this bound in the matched quantum space using (7). Decompose \(V_{N,L_N}\)'s labels into the lowest block \(0<|k|<N^\delta\), dyadic annuli \(R_j=2^j\sqrt N\) above it until \(R_j\le C\sqrt{N\log N}\), and the Gaussian high tail. On each annulus the weighted compression is positive with op bound \(C b_j^2\), \(b_j=1\) on the negative-scale shells and \(b_j=e^{-c4^j}\) on positive-scale shells. This follows by bounded diagonal weights from the unweighted cap; the uniform op comparison error is harmless in the same bound. Its rank is \(O(R_j^2)\). The lowest block has rank \(O(N^{2\delta})\) and op cap \(L_N+1=O(\log N)\). The omitted extreme Gaussian tail may, for each fixed moment, be made arbitrarily inverse-polynomial after weighting: its rank is at most \(N^2\) and its op bound is \(O((L_N+1)e^{-cC^2\log N})\), so choose the fixed \(C\) sufficiently large for that moment.

For a positive \(A\) and orthogonal shell projections \(E_j\), write \(A^{1/2}=\sum E_j A^{1/2}\). Schatten triangle in exponent \(2p\) gives \(\|A\|_p^{1/2}\le\sum_j\|E_j A E_j\|_p^{1/2}\). Apply to \(A=V_{N,L_N}\) with \(p\ge1\). After multiplying by \(N^{-1/(2p)}\) the principal shell contributions are bounded by a constant times \(\sum_j (R_j^2/N)^{1/(2p)} b_j\), summable uniformly; the lowest contribution is \(O(N^{(2\delta-1)/(2p)}\sqrt{\log N})=o(1)\) and the extreme tail is negligible. Hence for every fixed positive integer \(p\),
\[
 \sup_N N^{-1}\operatorname{Tr}(V_{N,L_N})^p<\infty
\]
(up to finitely many small \(N\)). A single diagonal \(L_N\) suffices for (7) on every shell family because the op error can be made uniform for the full \(C\sqrt{N\log N}\) cutoff at each fixed \(C\); include countably many integer cutoff constants in the deterministic threshold choices. This step does not use a quantum long-lag bound. The \((p+1)\)-moment bound supplies the necessary UI to pass the \(p\)-th trace moment through the bounded-law convergence from (1). By b7a5a781 the limiting moment is the finite integral \(M_p\). This proves (2).

The full positive short quantum law follows directly from the actual geometric/cotangent theorem, with moment tails controlled by actual annular occupancy and collective fixed-lag quantum Egorov. None of the proof permits replacing \(L_N\) by proportional quantum clocks; the open scalar centered Weyl energy and canonical signed BGS correlations are outside these short-clock moments.
