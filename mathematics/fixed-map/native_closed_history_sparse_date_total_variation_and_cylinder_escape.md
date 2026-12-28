# Sharp microscopic joint equidistribution of sparse dates in genuine closed exact-character histories

**Candidate for independent review.** Fixed balanced degree \(r\ge1\), actual zero-characteristic \(U_N=e^{iN10^{-80}A_N}M_N\), large odd \(N\). This is a law of genuine *closed history amplitudes squared* in the physical permutation complement, not of independent artificial path amplitudes and not the unmarked eigenphases. It treats positive and signed selected-history libraries of unrestricted cardinality. Inputs: TRACE-2049 at the fixed doubled degree \(2r\); the exact chronological trace identity, native Weyl conventions and permutation invariant tensors in TRACE-2057 §§1–2. No external character formula for mixed tensors is required.

## 1. Objects and results

Let \(G_N=(\mathbb Z/N)^2\), \(H_r=(\mathbb C^N)^{\otimes r}\otimes(\overline{\mathbb C^N})^{\otimes r}\); \(R(V)=V^{\otimes r}\otimes\bar V^{\otimes r}\), \(Q=R(U_N)\). Let \(I_r\) be the span of Haar-invariant matching tensors and \(K=I_r^\perp\), \(D=\dim K\le N^{2r}\). Restrict all original-shore operators to \(K\). The exact full Weyl-character projections \(P_w\) for \(R(W_v)\) have the sign convention of TRACE-2048, with the harmless invertible symplectic relabel of the dual group. Write
\[
 f(\gamma)=\operatorname{Tr}_K(P_{w_0}Q\cdots P_{w_{m-1}}Q),\qquad
 Z_m=\sum_{\gamma\in G_N^m}|f(\gamma)|^2.
\]
Thus original full amplitudes are \(f(\gamma)+r!\mathbf1_{\gamma=0}\). Put \(b_r=(2r)!-(r!)^2>0\) and \(\theta=\theta_{2r}<1\) from the exact native gap. Then \(|Z_m-b_r|\le D^2\theta^{m-1}\) (a stronger exponent/rank is not needed). Normalize the genuine positive law by \(Z_m\) whenever it is positive.

**Sparse-date law.** Choose any \(q\ge1\) distinct cyclic dates; let the smallest cyclic separation, counting steps between observed dates including the next observed step, be \(L\ge2\) (for one date take \(L=m\)). Their exact joint label law has total-variation distance from \(q\) independent uniform \(G_N\) labels at most
\[
 C_r\left(q/N^2+D^3 q\,\theta^{L-2}+D^2\theta^{m-1}\right)                 \tag{1}
\]
when \(Z_m\ge b_r/2\). In particular \(q=o(N^2)\) and \(L\ge C_{r,A}\log(Nq)\) suffice, with arbitrary desired inverse-power propagation error \((Nq)^{-A}\). At \(m\asymp N\) this permits order \(N/\log N\) readouts simultaneously. The horizon \(o(N^2)\) for a universal product-uniform law cannot be replaced by \(q\sim cN^2\): already at \(r=1\) the complementary adjoint has no zero character, so the actual sampled sequence never hits zero, whereas independent uniform labels do so with probability tending to \(1-e^{-c}\). These horizons refer to cyclic spacings as stipulated; arbitrarily long \(m\) are allowed in the obstruction.

**Perforated complete calendars.** Put \(h_j=|(G_N\setminus A_j)\setminus\{0\}|\) for arbitrary moving (including disconnected) masks. For any offset calendar \(d\) put
\[
 C_{m,A}(d)=\sum_{\gamma:\,w_j\in A_j\ \forall j} f(\gamma)\overline{f(\gamma+d)} .
\]
For constants \(c_r>0\) and sufficiently large N,
\[
 |C_{m,A}(d)|\le D^2\exp[-c_r\sum_j h_j/N^2].                          \tag{2}
\]
In fact links with \(d_j\ne0\) or \(d_{j+1}\ne0\) contract by \(\theta\); on remaining links the factor is at most \([1-(1-\theta^2)(1-O_r(N^{-2}))h_j/N^2]^{1/2}\), with the chronology chosen from source \(j\) to target \(j+1\) (indices can be reversed for the written trace). Equivalently use \(h_j\) at the input of each link in the product; the cyclic sum in (2) is independent of orientation. For positive-density holes at positive-density dates this is exponentially small at Heisenberg clocks. In particular at \(d=0\) this controls the full positive mass of genuine closed histories satisfying those restrictions. The corresponding exact nonselectively measured, postselected native survival probability on \(K\), with any initial density and observed exact labels constrained to these masks, has bound \(D^{1/2}\exp[-c_r\sum h_j/N^2]\) if the first input is already pinched and masked and leakage links are counted from each such input; for a final observed mask without a subsequent free step drop its single factor. No per-calendar cardinality is paid. Omitting only zero gives no universal loss, by the same literal adjoint example.

## 2. Exact character-resolved Gram on the doubled invariant space

On \(\operatorname{End}(H_r)\simeq H_r\otimes\bar H_r\), use the ordinary Hilbert–Schmidt structure and reorder the factors into \(s=2r\) outgoing and \(s\) incoming. Denote the two distinguished shores by A (original \(H_r\)) and B (its conjugate), each having \(r\) outgoing and \(r\) incoming endpoints. The simultaneous \(U(N)\) invariants are the normalized matching tensors \(u_\pi\), \(\pi\in S_s\); they are independent for \(N\ge s\) as in TRACE-2057 and have Gram \(g_{\pi\sigma}=N^{\#\operatorname{cycles}(\sigma^{-1}\pi)-s}\). A pairing is *internal* if it matches each shore entirely internally. The \((r!)^2\) internal tensors are a basis of \(I_r\otimes\bar I_r\). There is no invariant tensor in \(I_r\otimes\bar K\) or \(K\otimes\bar I_r\), since \(K\) has no fixed vectors. Consequently the orthogonal complement of the internal span **within the invariant space** is exactly the invariant space \(\mathscr C\) in \(K\otimes\bar K\), equivalently the commutant of the restricted collective \(U(N)\) action on K. It has dimension \(b_r\).

Let \(P_w^A=P_w\otimes1\) on the full doubled space; \(w\) is the A total character only. For each cycle \(C\) of \(\sigma^{-1}\pi\) on outgoing indices, set \(e_C=|C\cap A_+|-|\pi(C)\cap A_-|\), with \(A_+,A_-\) the distinguished shore's outgoing/incoming positions. Let \(d=\gcd_C|e_C|\) (zero if all vanish), \(G_N[d]=\{v:dv=0\}\), with \(G_N[0]=G_N\). Then exactly
\[
 \langle u_\pi,P_w^A u_\sigma\rangle=g_{\pi\sigma}\frac{|G_N[d]|}{N^2}
          \mathbf1_{w\in G_N[d]^\perp}.                                  \tag{3}
\]
To see this, diagonalize \(W_v\) in the same outgoing basis and use its conjugate on all incoming endpoints. All normalized matchings are unchanged. Identifying indices around a cycle in the inner product of the pairings gives the factor \(N^{-1}\operatorname{Tr}W_v^{e_C}\) in addition to the Gram factor. Native Weyls have trace zero on nonzero labels by the cyclic shift/modulation trace, and \(W_v^j\) is scalar exactly when \(jv=0\). If every \(e_C\) is a multiple of the order of v, their possible scalar phases cancel in the product as \(\sum_C e_C=0\). Otherwise the product vanishes. Fourier projection gives (3) by exact subgroup character orthogonality. This works also at nonprimitive labels and composite N.

Let \(G_{++}\) be the Gram on noninternal matchings; denote the internal block by 00. For every \(w\ne0\) the internal rows and columns in (3) vanish (internal tensors have zero A character). On the ++ block:
* On the diagonal of a noninternal pairing an outgoing crossing in each direction gives an exponent \(+1\) and \(-1\); hence \(d=1\).
* If \(\sigma^{-1}\pi\) is a transposition and both pairings are noninternal then \(d=1\) as well. A singleton with imbalance is already \(\pm1\). Without such a singleton every crossing of \(\pi\) must be at the two members of the nontrivial cycle. Noninternality and equal shore cardinalities force one crossing of each sign; swapping the two mates then makes \(\sigma\) internal, contradiction. Thus (3) equals \(g_{\pi\sigma}/N^2\) on the diagonal and distance-one entries of ++.
* Otherwise \(g_{\pi\sigma}\le N^{-2}\); at \(d=0\) (3) is zero for our nonzero w and at \(d>0\), \(|G_N[d]|=\gcd(N,d)^2\le r^2\). Therefore in matrix operator norm (there are only \((2r)!\) rows), \(\|N^2 (\langle u_\pi,P_w^A u_\sigma\rangle)_{++}-G_{++}\|=O_r(N^{-2})\), simultaneously for every nonzero w.

An invariant \(X\in\mathscr C\) with noninternal coefficient vector x has internal coefficients \(-G_{00}^{-1}G_{0+}x\) by orthogonality. Since \(G_{00}=1+O_r(N^{-1})\), \(G_{0+}=O_r(N^{-1})\), its squared norm is the Schur-complement form \(x^*(G_{++}-G_{+0}G_{00}^{-1}G_{0+})x\), comparable to \(\|x\|^2\); its difference from \(x^*G_{++}x\) is \(O_r(N^{-2})\|x\|^2\). We have proved the uniform **relative** marginal estimate
\[
 \left|N^2\langle X,P_w^A X\rangle-\|X\|^2\right|\le C_r N^{-2}\|X\|^2
             \quad(w\ne0,\ X\in\mathscr C).                              \tag{4}
\]
Summing over nonzero w gives \(0\le\langle X,P_0^A X\rangle\le C'_r N^{-2}\|X\|^2\), not relative control at zero. In operator language the left marginal is \(\operatorname{Tr}(X^*P_w X)\). A mixed stationary state has equally accurate weight bounds by taking its commutant square root; normalization is by its trace.

## 3. Restricted closed autocorrelations and broad dephased escape

Use the natural conjugate second shore: \(Q\otimes\bar Q\) acts by conjugation on matrices on K; it is unitarily identified with the native doubled balanced representation on that reducing space. Set
\[
 S_{d,A}=\sum_{w\in A}P_w\otimes\bar P_{w+d},
\]
where the bar is conjugation on the second Hilbert space, so \(S_{d,A}\) is a subprojection of the exact **doubled total character** \(-d\). Expanding the ordinary trace of the product \(S_{d_j,A_j}(Q\otimes\bar Q)\) gives precisely \(C_{m,A}(d)\). All \(X\in\mathscr C\) lie in doubled total character zero and commute with every first-shore \(P_w\); therefore \(S_{0,A}X=P_A X\), with \(P_A=\sum_{w\in A}P_w\). By (4), for the invariant projection \(\Pi\) onto \(\mathscr C\) and \(h=|A^c\setminus\{0\}|\),
\[
 \|S_{0,A}\Pi\|^2\le 1-(1-C_r N^{-2})h/N^2.                           \tag{5}
\]
For a unit vector in the source partial projection, its invariant part has squared norm at most this bound by taking adjoints, and is zero if its total character is nonzero. The full **target exact-character** projection (prior to the restrictive target subprojection) preserves the splitting into invariants and their complement. Its action after a free step on the complement of an input exact character has norm at most \(\theta\) by TRACE-2049, on any source/target characters. The two compressed parts remain orthogonal for the full character projection; no such commutation with the partial masks is needed. This proves the claimed link estimates, also if either character on the link is nonzero (the invariant component disappears). Insert the first projector at the end of the cyclic trace, multiply the m link norms, bound the absolute trace by \(D^2\) times the norm, and use \(1-x\le e^{-x}\), reducing \(c_r\) to cover the nonzero links. This proves (2). For measured positive survival vectorize the pinched density, whose Hilbert–Schmidt norm starts at most one; (5) and the very same link norm estimates apply through all complete measured links. At the endpoint its trace is at most \(\sqrt D\) times its Hilbert–Schmidt norm. This is a different physical readout from a product of *coherent* broad projectors \(P_{A_j}\) without resolving which label survived.

## 4. Dimension-priced, not alphabet-priced, simultaneous comparison in total variation

Let \(\Phi(X)=\sum_w P_w QXQ^*P_w\) be the nonselective exact-total-label channel on K and \(\mathcal E\) the Hilbert–Schmidt orthogonal Haar twirl onto \(\mathscr C\). The pinching is exactly the doubled zero-character projection; \(\Phi\) preserves \(\mathscr C\) pointwise and its orthogonal complement. TRACE-2049 therefore gives
\[
        \|\Phi^s-\mathcal E\|_{2\to2}\le\theta^{s-1},\quad s\ge1,          \tag{6}
\]
since the first application just puts any input into total character zero. The same holds tensored with the identity on an ancillary D-dimensional space, by the Hilbert–Schmidt tensor product. Using \(\|X\|_1\le D\|X\|_2\) on matrices on \(K\otimes\bar K\) and \(\|X\|_2\le\|X\|_1\) gives the trace-norm induced bound \(D\theta^{s-1}\) with this ancilla. Taking the superoperator trace in (6) gives the normalization estimate in §1 (or use TRACE-2057 on this reducing space).

Each observed outcome is the CP branch \(\Psi_w(X)=P_w QXQ^*P_w\). Start at the normalized Bell state between K and the ancillary \(\bar K\), act on K, and at the end test against that same Bell projection. For a full labeled history its outcome is \(D^{-2}|\operatorname{Tr}K_\gamma|^2\) by the exact Bell trace identity, with \(K_\gamma\) the chronological Kraus product. Choose chronology and rotate its cut using cyclic trace to put all q unobserved segments of lengths \(s_i\ge L-1\) between the observed branches, without splitting any segment at the cut. Unobserved dates are summed by \(\Phi\); the written trace convention may reverse the sequence of processing dates, which leaves this argument and all prescribed labels/spacings unchanged after reversal.

In this whole experiment replace each \(\Phi^{s_i}\) in turn by \(\mathcal E\). On each preexisting classical record the pre-difference state is positive, of trace equal to that record's probability; the sum of these traces is one before the final test. Thus (6) costs at most \(D\theta^{s_i-1}\) **summed trace norm across all existing records**. Subsequent instruments, retaining all new classical outcomes, are CP trace preserving into the direct sum of recorded blocks and cannot increase the sum of trace norms of a Hermitian difference (apply the positive/negative-parts inequality). The final Bell test then bounds the sum of the absolute scalar errors by this sum of trace norms. Undoing its normalization, the two entire arrays of unnormalized joint weights differ in \(\ell^1\) by at most \(D^3 q\theta^{L-2}\), independent of the number \(N^{2q}\) of possible records.

For clarity the replacement model is explicit, not an assumption of independent physical histories. Its unnormalized record weight is the superoperator trace of \(\Psi_{w_q}\mathcal E\cdots\Psi_{w_1}\mathcal E\), hence the trace on \(\mathscr C\) of the product of \(\mathcal E\Psi_{w_i}\mathcal E\). For \(X\in\mathscr C\), \(\Psi_w X=P_w X\), and the elementary Haar bimodule identity gives \(\mathcal E(P_w X)=\mathcal E(P_w)X\). The latter multiplier is central positive in \(\mathscr C\): it lies in that commutant and each of the conjugates being averaged commutes with the commutant since \(P_w\) does. In the finite simultaneous orthogonal eigenspaces of these commuting central left multipliers on \(\mathscr C\), write \(q_{a,w}\) for their nonnegative scalar eigenvalues and \(b_a\) for the corresponding multiplicities. Then \(\sum_w q_{a,w}=1\), \(\sum_a b_a=b_r\), and the normalized replacement law is exactly the mixture \(\sum_a (b_a/b_r) q_a^{\otimes q}\). No identification or asymptotic multiplicity of each irreducible sector is needed. For a unit vector X in any such eigenspace, \(q_{a,w}=\langle X,\mathcal E(P_w X)\rangle=\langle X,P_w X\rangle\). Formula (4) and its zero-label bound give \(\|q_a-\mathrm{Unif}(G_N)\|_{TV}\le C_r/N^2\). Coupling or product telescoping costs at most q times this single-coordinate total variation. Combining with the previous full-array comparison and the normalization proves (1).

**Boundary.** Theorems (1)–(2) resolve weighted complete-history observables and necessary cancellation constraints. They do not upper bound a coherent chronological product of unthinned broad projections, identify the phase of a single history, or sum unrestricted offsets in the deterministic return. Neither \(V_N\to8/3\) nor the Sine₂ limit follows.
