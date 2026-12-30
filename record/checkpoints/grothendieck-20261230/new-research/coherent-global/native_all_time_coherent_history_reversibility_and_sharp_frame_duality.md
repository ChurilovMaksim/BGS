# Actual lossless history records: exponential classical recovery obstruction and exact coherent all-shore frame duality

Use the literal fixed native unitary U_N and fixed small Gevrey square partition of unity from TRACE-2333/2334: A_a are its actual positive coherent effects, A_0=(I-Σ_a A_a²)^{1/2} is the positive completion, ||A_0||²≤C/N, and Σ_{a including 0} A_a²=I. Set b_a=A_a U_N and Φ(X)=Σ_a b_a X b_a*. The complete physical word operators B_w=b_{a_r}…b_{a_1} include every completion history, with exact trace preservation and unitality. The Stinespring environment is the Hilbert space with the orthonormal word basis |w>; it is NOT an extra physical twist or a changed native map.

Two operationally different experiments with the very same native word instrument have sharply opposite outcomes. First, if the full classical history is measured in its original word basis, arbitrary final decoding cannot transmit substantial quantum information; even heralded recovery with any fixed nonzero conditional entanglement fidelity has exponentially small probability on Heisenberg times. Second, if the environment remains coherent, an explicit collective measurement on the existing word register and final feedback recover arbitrary quantum inputs exactly with success 1−N^{-A} after sufficiently long logarithmic time. In fact every unitary, including all of the literal unmeasured powers, may be synthesized as a single collective measurement outcome at the same sharp N^{-2} probability. A full multi-shore minimal-norm theorem classifies every linear coherent word compression. These statements provide a quantitative limitation on inferences from measured collision gaps, not spectral universality by themselves.

## 1. Full lossless, all-time rank-one stack, including the completion

Write h=1/N. TRACE-2333, its actual aggregate Kraus approximation (14), gives at b=ceil(C_* log N) rank-at-most-one local-word matrices R_w with Σ_{w local} ||B_w−R_w||_HS²≤C b²/N. Here and below HS norms and vectorizations are unnormalized. We first upgrade this estimate from strictly local words to the **full complete** square partition, without approximating its completion symbol by a classical aperture.

For one block of b dates call a word good if it has no completion 0, and bad otherwise. Put Φ_loc(X)=Σ_{a≠0} b_a X b_a*, and Ψ_bad=Φ^b−Φ_loc^b, a CP map because it is exactly the sum over bad words. Both Φ_loc and its adjoint are subunital. Telescoping the difference of the two powers gives
$$
 0\le \Psi_{\rm bad}(I)\le C b h I,\qquad
 0\le \Psi_{\rm bad}^*(I)\le C b h I .                         \tag{1}
$$
Indeed each difference term consists of the one-symbol positive CP map X↦b_0Xb_0*, whose output and input identity bounds are Ch I, preceded and followed by subunital CP maps; apply the same argument to the adjoints. No independence of completion events is assumed.

Set L=2b. In a complete L-word choose the first of its two consecutive b-blocks that is good, and replace that good block by its rank-one R_w, leaving all other operators in their true order; if both blocks are bad put the approximant equal to zero. This defines rank-at-most-one matrices R_v for **every** L-word v. For each of the two choices of first good block, sum the squared errors over arbitrary prefixes P and suffixes Q allowed by that choice. Full products satisfy Σ_P PP*≤I and Σ_Q Q*Q≤I for any subset of prefixes or suffixes of a given length, by exact unitality and trace preservation. Consequently for a fixed inner error E_w,
$$
 \sum_{P,Q}\|Q E_w P\|_{\rm HS}^2\le\|E_w\|_{\rm HS}^2.
$$
The both-bad contribution is precisely Tr Ψ_bad²(I), at most N(Cbh)² by positivity and (1). Thus
$$
 B_v=R_v+E_v,\quad \operatorname{rank}R_v\le1,\qquad
 d_N^2:=\sum_{|v|=L}\|E_v\|_{\rm HS}^2\le C \frac{(\log N)^2}{N}.      \tag{2}
$$
The error budget becomes smaller if a different rank-one approximation is available, but this explicit construction suffices. For every integer r≥L, append the true unrestricted remainder to the L-word approximants. Exact trace preservation propagates squared HS errors without increase. Thus (2), with rank at most one and the same budget, holds at **every** such r, even beyond Heisenberg time. The exact full word squared HS sum is always N. Triangle in the direct sum of HS spaces and ||E||_1≤sqrt(N)||E||_HS imply
$$
 N\le \sum_{|w|=r}\|B_w\|_1^2
       \le (\sqrt N+(1+\sqrt N)d_N)^2
       =N\big[1+O((\log N)/\sqrt N)\big].                       \tag{3}
$$
The rank-one term's nuclear norm equals its HS norm, and the lower bound is the exact sum of HS squares. This is the sharp **lossless** full-language nuclear scale, not a disappearing survival mass. It applies to the actual physical words and includes all completion labels. No upper duration restriction and no per-word count enter.

## 2. Arbitrarily long ordered products: rank growing only linearly, exponentially small total residual

For each integer k≥1 and r≥kL, split the first kL dates into k actual complete L-blocks. Write each B_i=R_i+E_i as in (2), with independent word indices only in the sense of the Cartesian product of the complete sets of labels. The following noncommutative identity uses the true chronology:
$$
 B_k\cdots B_1=\sum_{j=1}^k B_k\cdots B_{j+1}R_jE_{j-1}\cdots E_1
                         +E_k\cdots E_1 .                       \tag{4}
$$
It is the telescope replacing factors from the right, with empty products interpreted as identity. Every summand before the residual has rank at most one, so their sum has rank at most k, not 2^k. For each complete word append the actual remaining suffix Q of length r−kL to both sides, defining a rank-at-most-k matrix S_w and residual T_w=B_w−S_w. Trace preservation on the suffix and the elementary product bound ||E_k…E_1||_HS≤∏_{j=2}^k||E_j||_op ||E_1||_HS give the crucial whole-language estimate
$$
 \boxed{\quad \sum_{|w|=r}\|T_w\|_{\rm HS}^2\le d_N^{2k},\qquad
                   \operatorname{rank}S_w\le k.\quad}           \tag{5}
$$
The sum of products factors exactly over the full Cartesian label choices, bounded by the kth power of (2). In particular no restriction on k, no high-order WKB approximation, no uniform individual singular-vector comparison between different words and no semiclassical estimate at time r are used. The rank inequality may be vacuous for k≥N but the algebra still holds. The rank-one approximation (2) alone did not imply (5) without this ordered telescope; a product of rank-one approximants could miss the k mixed terms.

## 3. Classical complete record: exact deterministic fidelity and a sharp heralded bound on every moving code

Let 1≤d≤N and let J:C^d→C^N be any isometric input encoder, allowed to depend arbitrarily on N (including a true eigen-subspace). After the original word-basis projective measurement giving the full record w, allow an arbitrary record-dependent final CP trace-nonincreasing recovery to C^d, with Kraus matrices C_{w,l}:C^N→C^d satisfying Σ_l C_{w,l}* C_{w,l}≤I for every w. These include arbitrary further randomized classical postselection and local ancillas used in final decoding; no additional coherent access to the environment or feedback changing the earlier fixed physical evolution is allowed. A desired fixed target d-dimensional unitary can be undone at the output, so identity is enough. On a maximally entangled d-dimensional input with an untouched reference, let p be total probability of accepting and F the unnormalized overlap with its original maximally entangled state after accepting. Exactly,
$$
 p=d^{-1}\sum_{w,l}\|C_{w,l}B_w J\|_{\rm HS}^2,\qquad
 F=d^{-2}\sum_{w,l}|\operatorname{Tr}(C_{w,l}B_w J)|^2 .          \tag{6}
$$
For positive p the conditional entanglement fidelity is F/p. Substituting B_w=S_w+T_w from (5), the accepted residual HS stack has squared norm at most d_N^{2k}, since J is an isometry and the decoders are trace-nonincreasing. The accepted S-stack norm is at most sqrt(dp)+d_N^k by triangle. Each C_{w,l}S_w J has rank at most k, so its trace modulus is at most sqrt(k) times HS norm; the analogous residual bound uses sqrt(d). Triangle for the array of actual complex traces therefore yields
$$
 \boxed{\quad \sqrt F\le\sqrt{kp/d}+(1+\sqrt{k/d})d_N^k/\sqrt d\quad} .       \tag{7}
$$
No variance bound, positivity of signed amplitudes or assumed uniformity of success over input states is needed. The probability p is on maximally mixed encoded input (equivalently the stated entangled test), so worst-case input-uniform success is certainly subject to the same necessary bound.

For any fixed fidelity target 0<f≤1, if F≥f p and k/d<f, then
$$
 p\le\frac{(1+\sqrt{k/d})^2}{d(\sqrt f-\sqrt{k/d})^2}
                     d_N^{2k}.                                \tag{8}
$$
In particular for 1≤k≤fd/4 this is at most C_f d^{-1}(C(log N)^2/N)^k. At dimension d=N and r in any proportional Heisenberg window aN≤r≤b'N with fixed a>0, take k=floor(r/L) (eventually k≤fN/4). Since L=O(log N) and log(1/d_N²)≥(1−o(1))log N, the success probability is **O_f(exp(−c_f r))**, uniformly over every complete-record final heralded decoder, at every center and with every desired target unitary. For longer durations or moving codes choose k=min(floor(r/L),floor(fd/4)); whenever this is positive (8) gives the corresponding exponential in min(r,d log N) scale up to fixed constants and the floors. For longer fixed logarithmic times one gets arbitrary inverse polynomial success on every sufficiently large code. This is not a trace norm statement inferred from an entanglement-breaking asymptote: it explicitly handles extremely rare accepted records and state-dependent success. The decisive extra estimate is the all-block rank compression (5).

For d=N and deterministic record-dependent recovery (p=1), a separate **exact** finite fidelity formula is
$$
 \sup F= N^{-2}\sum_{|w|=r}\|B_w\|_1^2
       =N^{-1}\big[1+O((\log N)/\sqrt N)\big]                   \tag{9}
$$
uniformly for r≥L. The finite identity is the known optimal end-feedback theorem of Gregoratti–Werner, *On quantum error-correction by classical feedback in discrete time*, [arXiv:quant-ph/0403092v1](https://arxiv.org/abs/quant-ph/0403092), Proposition 4, formula (18) on PDF page 8 and complete-record formula (22) on page 9 (J. Math. Phys. 45, 2600–2612, 2004, DOI 10.1063/1.1758320). It has a brief direct proof here: for B=W|B| with W extended to a unitary, choose an eigenbasis of |B| with eigenvalues s_i. For any decoder Kraus family, triangle in the l-array gives (Σ_l |Tr(C_l B)|²)^{1/2}≤Σ_i s_i(Σ_l |(C_lW)_{ii}|²)^{1/2}≤Σ_i s_i by completeness. Equality is attained by the single unitary decoder W*. Sum over words, then apply (3). For any q independent physical copies of the complete instrument on q registers, even allowing **joint** output feedback conditional on all q records and aiming at any joint target unitary, the optimal deterministic entanglement fidelity is the product of the corresponding one-copy expressions (9): the joint Kraus matrices are tensor products, and the nuclear norm is multiplicative. Thus the logarithmic fidelity per copy is −log N+O((log N)/sqrt N), for any number of copies, without an assumed product decoder upper bound. This joint deterministic formula also bounds p≤f^{-1} times that product if one postselects with conditional fidelity at least f, because a trace-nonincreasing decoder can be completed to a deterministic one with a nonnegative additional fidelity contribution.

## 4. The physical complete Choi matrix is uniformly invertible: exact coherent synthesis

Now retain coherence of the same Stinespring word register. For each r define V_r:C^{number of words}→HS(C^N) by V_r e_w=vec B_w and J_r=V_r V_r*. The ordinary physical Choi matrix of Φ^r is J_r, in unnormalized vectorization (its trace is N). It is not the lifted infinite-dimensional frame. TRACE-2334 gives a uniform induced HS-norm bound δ_N=O((log N)/sqrt N) for Φ^{b_0}−D at b_0=ceil(C_0 log N), where D(X)=Tr(X)I/N. Exact bistochasticity implies the scalar and traceless spaces are invariant and all remaining powers have norm at most one. For every r≥a b_0,
$$
 \|\Phi^r-D\|_{\rm HS\to HS}\le\delta_N^{a}.
$$
Choi rearrangement is a four-index HS isometry; its op norm is at most HS norm, and the superoperator acts on dimension N². Therefore
$$
 \|J_r-I_{N^2}/N\|_{\rm op}\le N\delta_N^a .                    \tag{10}
$$
For any prescribed fixed A>0 choose a sufficiently large fixed integer a in advance. Uniformly for **all** r≥C_A log N, (10) gives in positive operator order
$$
 (1-\eta_N)I/N\le J_r\le(1+\eta_N)I/N,\qquad 0\le\eta_N=O(N^{-A})<1.        \tag{11}
$$
No diamond to Choi relative inequality without its dimension factor is used.

For arbitrary target N×N matrix Z, the exact minimum squared label coefficient norm to synthesize its vectorization is
$$
 \inf_{c:V_rc=\mathrm{vec}Z}\|c\|_2^2
         =\langle \mathrm{vec}Z,J_r^{-1}\mathrm{vec}Z\rangle,      \tag{12}
$$
attained by c=V_r*J_r^{-1}vec Z. This follows by orthogonality of that vector to ker V_r; all other solutions differ by a kernel vector. In particular (11) gives N||Z||_HS²/(1+η_N)≤(12)≤N||Z||_HS²/(1−η_N). The coefficient cost for an arbitrary unitary is exactly N²(1+O(η_N)); the native unmeasured U_N^r is included, with no choice of its phases. Thus no norm-saving coefficient method valid for this entire record space can approximate all unitary targets at much lower cost.

For precision about physical implementation, a coherent environment measurement effect E (with the transpose convention on the word indices) produces a selective CP map whose Choi matrix is V_r E V_r*, 0≤E≤I. In the actual Stinespring basis effect E^T gives this matrix, as seen by expanding the two history indices prior to tracing the environment. Conversely for every 0≤H≤J_r the explicit effect
$$
 E_H=V_r^*J_r^{-1} H J_r^{-1}V_r                               \tag{13}
$$
satisfies 0≤E_H≤V_r^*J_r^{-1}V_r≤I and V_r E_H V_r*=H. The middle upper bound is an orthogonal projection because J_r=V_rV_r*. A finite family of prescribed positive H_j with sum≤J_r gives the corresponding effects E_{H_j}, whose sum≤I; the complementary effect is the failure outcome. This is a finite-dimensional CP-order/POVM realization proved directly, not a replacement of B_w by arbitrary artificial Kraus matrices.

For any unitary W the exact optimal probability of synthesizing the CP subchannel p_W W(·)W* solely as a collective measurement outcome is
$$
 p_W=\frac{1}{\langle\mathrm{vec} W,J_r^{-1}\mathrm{vec}W\rangle}
                  =N^{-2}(1+O(\eta_N)).                          \tag{14}
$$
Indeed p_W|vec W><vec W|≤J_r iff p_W||J_r^{-1/2}vec W||²≤1. Both necessity and sufficiency follow from (13); the maximizing effect is rank one. The success probability is the same on every input, including entangled ones. Allowing an arbitrary subsequent system unitary makes the single-outcome optimum for a specified *final* target potentially different; (14) concerns synthesis before feedback.

Much more is possible when all outcomes are retained coherently until the chosen joint measurement. Let W_j be any Hilbert–Schmidt orthogonal unitary error basis, j=1,…,N², e.g. the ordinary Weyl shifts/phases before vectorizing (the operators themselves are unitary and have HS norm sqrt N). Then Σ_j |vec W_j><vec W_j|=N I. Choose H_j=(1−η_N)N^{-2}|vec W_j><vec W_j|, whose sum=(1−η_N) I/N≤J_r. The effect construction (13) realizes these outcomes exactly. Their probabilities are (1−η_N)/N² each on every input. Conditioned on each outcome, applying the known W_j* restores the full quantum input, or applying Z W_j* yields any prescribed unitary Z; on success the channel is exactly that unitary on arbitrary entangled inputs. The total success is 1−η_N→1 at arbitrary polynomial accuracy. This is the familiar environment-assisted reversibility principle (Gregoratti–Werner, *Quantum Lost and Found*, [arXiv:quant-ph/0209025v1](https://arxiv.org/abs/quant-ph/0209025), Proposition 2, PDF pp. 4–5, J. Mod. Opt. 50, 913–933 (2003), DOI 10.1080/09500340308234541). The new content here is its quantitative realization with the **actual** fixed native instrument, its simultaneous sharp single-outcome cost, and its exponential separation from the original fully classical record in (8). No unrestricted random-unitary conjecture about all bistochastic channels is used.

## 5. Exact all-shore frame duality, including the converse and the relevant norm costs

Use any finite family of physical clocks on two sides, each at least C_A log N; the clocks and the number of copies may depend on N. For q copies on the first side put V_L=⊗_{i=1}^q V_{r_i}, J_L=V_L V_L*, and analogously V_R, J_R for s copies on the second side. These maps send complete independent word index tensors to vectorized operators of the true physical tensor product. At each individual date (11) applies; hence
$$
 N^{-q}(1-\eta_N)^q I\le J_L\le N^{-q}(1+\eta_N)^q I
$$
and the same with s for J_R. The statements below are exact for any q,s and any positive definite J_L,J_R. For polynomially growing q+s, increase A so that (q+s)η_N=o(1); this gives uniform relative errors tending to zero. The product matrices and identities are not estimates on the infinite-dimensional lifted outer complement.

Let C be an arbitrary complex matrix between the right and left word-index spaces (any coherent relation, including nonproduct or nonlinear calendar-dependent coefficient prescriptions when written as that matrix). Its reshuffled operator is K=V_L C V_R*. For every Schatten norm ||·||_p, 1≤p≤∞, the exact optimal history coefficient cost for a prescribed rectangular operator K is
$$
 \inf_{C:V_L C V_R^*=K}\|C\|_p
          =\|J_L^{-1/2}KJ_R^{-1/2}\|_p .                         \tag{15}
$$
Indeed W_L=V_L*J_L^{-1/2} and W_R=V_R*J_R^{-1/2} are isometries, and the compressed matrix W_L* C W_R=J_L^{-1/2}KJ_R^{-1/2}. Compression cannot increase any Schatten norm. Conversely C=W_L(J_L^{-1/2}KJ_R^{-1/2})W_R* has exactly the same nonzero singular values as its middle matrix and realizes K. Thus (15) is bounded above and below by
$$
 \frac{N^{(q+s)/2}}{(1+\eta_N)^{(q+s)/2}}\|K\|_p
 \quad\hbox{and}\quad
 \frac{N^{(q+s)/2}}{(1-\eta_N)^{(q+s)/2}}\|K\|_p,                 \tag{16}
$$
respectively. This supplies a complete finite physical converse to a frame contraction, not just another upper bound with a word-count leakage. The inverse lower bound follows by factoring K through the two positive square roots and using the ideal norm inequalities.

For example take any unitary tensors X on the q-copy Hilbert space, Y on the s-copy Hilbert space (entangling unitaries are allowed). The unmarked doubled block reshuffles to K=|vec X><vec Y|. Its only nonzero singular value is N^{(q+s)/2}. Thus the optimal coefficient norm in EVERY Schatten class is N^{q+s}(1+o(1)) in the above polynomial-copy regime, including q=s=1 and X=Y=the native unmarked block U_N^r, where the scale is N². Even approximate reconstruction in reshuffled operator norm with relative error o(1) has this lower cost by (16) and triangle. This does not deny that exact unmarked operators are already determined by the complete original Kraus matrices and physical U_N; it says that a norm contraction on their measured history frame cannot yield a bounded-cost coherent synthesis of them.

For arbitrary final unitary returns X,Y on the q and s shore registers (not necessarily tensor products), consider the actual scalar marked contraction, after choosing the vectorization adjoint convention to test Tr(B_w X) and its conjugate on both sides. By Cauchy–Schwarz and (11),
$$
 |\langle \mathrm{vec}X^*,\,V_L C V_R^*\mathrm{vec}Y^*\rangle|
                  \le (1+\eta_N)^{(q+s)/2}\|C\|_{\rm op}.        \tag{17}
$$
This is uniform in every complex C, including dense independent-shore coefficient matrices, and sharp up to the relative errors: choose C as an outer product of the two normalized nonzero contracted history vectors to attain the product of their norms (which is at least (1−η_N)^{(q+s)/2}). For equal returns and equal word spaces the diagonal choice C=I has value 1+O(qη_N), also uniformly at polynomial order q. In particular with one copy per shore, a family of coefficient matrices C_m after a monitored log block at each proportional Heisenberg clock satisfies
$$
 \left|N^{-2}\sum_m w(m/N)
            \langle\mathrm{vec}X_m^*,V_L C_m V_R^*\mathrm{vec}Y_m^*\rangle\right|
 \le (1+\eta_N)N^{-2}\sum_m |w(m/N)|\,\|C_m\|_{\rm op} .        \tag{18}
$$
A bounded-norm complete history selector at each clock is therefore o(1) in this canonical scaling; even an order-one canonical scalar effect requires average coefficient norm of order at least N. This is the scale of the known arithmetic sum over logarithmic alignments, not a way to infer its unknown remaining sign. There are two distinct sharp costs: the full unmarked block synthesis requires N² on one pair of shores, while recovering a nonzero averaged scalar from arbitrary measured selectors requires at least N per clock on average. Neither is obtained by a mere absolute bound on the number of word pairs.

Finally for q copies the Choi POVM construction (13) applies exactly to J_L. In particular any entangling unitary on the joint N^q-dimensional register is a single outcome with optimal probability N^{-2q}(1+o(1)) in the polynomial-copy regime (use (12)/(14) for the tensor frame), and using a joint orthogonal unitary error basis the exact reversible success is at least (1−η_N)^q. Thus the original projective record and its coherent alternative differ by a quantitative quantum-information bottleneck at arbitrary joint order. Choice of collective record basis, not any change in the actual native finite map, realizes the different conditional spectra. The gauge-invariant complete measured-frame data by themselves cannot identify the designated unmeasured unitary among these exact equally costly coherent targets. This stronger information statement is consistent with the earlier bare-cat counterexample to the measured-gap implication (TRACE-2336); it does not assert that fixed-label word data can be permuted without altering marked orbit sums.

**Scope.** The new statements use the fixed native actual instrument, its physical Hilbert space, no random twist, no averaging of the physical U_N, and no hypothesized local Sine₂ law. The exact coefficient/POVM and finite feedback identities are elementary or classical operator/quantum-information facts (credited above); the new quantitative ingredients are the native full-completion, all-time nuclear and low-rank stack estimates, exponential conditional-information obstruction for arbitrary codes, and the uniformly sharp native all-shore converse. A coherent record is an auxiliary operational construction, not an asserted unmarked time evolution. Full W6 signed compensation J₂, the canonical 8/3, and BGS-TRACE-005/BGS-BGS-001 remain open.
