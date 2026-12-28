# Actual unshadowed odd-winding operator survives with macroscopic norm at canonical clocks

**Registry:** BGS-TRACE-1775. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Scope and main obstruction.** This is an operator-valued refinement of the actual literal pinned winding expansion. The trace of its odd sector is exactly the original signed odd-winding scalar subtotal, not a surrogate; nevertheless the full corresponding operator has a definite lower norm even after the rational-shadow deletion of TRACE1702, on at least one of every two consecutive canonical clocks. Thus one cannot prove that scalar subtotal small by showing that its *whole natural operator-valued winding sector* has small operator norm or Schatten norm. No scalar asymptotic or lower magnitude for the scalar trace follows. The construction uses the same fixed native score and its genuine half-twist, not a nonnative spectrum.

## 1. Exact operator-valued winding resolution

Use the physical source conventions of TRACE522, the December 4 winding proof, and the all-character Weyl cross Gram: \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), \(L=S^{-1}\), \(A=S^t\) (the same label cat as T in TRACE1703), \(J(q,p)=(p,-q)\), \(AJ=JL\). Put \(D_m=\operatorname{Fix}L^m\), \(\widehat D_m\) the physical characteristic group. For \(\chi\in\widehat D_m\) choose a real common-cover lift z of the actual physical characteristic \(\theta=Nz\in\operatorname{Fix}S^m\). The actual unitary return in the ordinary centered finite Weyl trivialization is the true word
\(V(z)=B_m(z)W_{\rm cl}(h(z))\), where \(h=N(S^m-I)z\bmod N\) and \(W_{\rm cl}\) is the specified actual closing Weyl in the TRACE522/1613 convention (its adjoint phase on \(e_d\) is \(e(h\cdot d/N)\)). An overall scalar never enters its adjoint. Let \(Q_z=\mathrm{Ad}(V(z))\), \(Q=\mathrm{Ad}(B(0))\) be the one-step fixed pin, so \(Q_0=Q^m\).

Choose one centered ordinary integer label d of each residue; let \(e_d=W_d\) be its normalized HS basis element and \(P_d=|e_d\rangle\langle e_d|\). For arbitrary endpoints \(d,d'\), choose the **unwrapped** difference \(k=d-d'\) (allowed up to \(N-1\) in sup norm), with second mark zero. The terminal left multiplication by \(W_k\) maps \(e_{d'}\) exactly to \(\mu_{d',d}e_d\), where \(|\mu|=1\) is the true finite ordinary Weyl product phase. In the actual characteristic-trivialized mark it also carries the scalar \(e(k\cdot z)\). Define the endpoint-closed scalar amplitude
\[
 f_{d',d}(\chi)=\mu_{d',d}^{-1}\operatorname{Tr}_{HS}
       [\,\mathscr M_{k,0}(z)\,Q_z\,P_d\,]
    =e((d-d')\cdot z)\langle e_{d'},Q_z e_d\rangle,\qquad
 e(t)=e^{2\pi i t}.
\]
The trace is ordinary operator trace even though basis vectors have normalized HS norm. This is well-defined on the physical characteristic, not on independent cover lifts: under \(z\mapsto z+b/N\), the actual return adjoint is conjugated by the diagonal Weyl translation; its entry changes by \(e((d'-d)\cdot b/N)\) in the stated convention, which cancels the mark scalar. Equivalently exact ordinary Fourier closure (2) below checks lift-independence termwise. \(P_d\) is a coordinate projection and commutes with the deck conjugation. No scalar difference phase of a recentered mark is silently dropped.

Define a matrix \(\mathscr L_a\) on the actual one-copy HS space by the finite Fourier transforms
\[
    \langle e_{d'},\mathscr L_a e_d\rangle
       =|\widehat D_m|^{-1}\sum_{\chi\in\widehat D_m}
                               \overline{\chi(a)} f_{d',d}(\chi).
                                                               \tag{1}
\]
Finite inversion at the pin gives \(\sum_{a\in D_m}\mathscr L_a=Q^m\) exactly. Diagonal endpoints have k=0 and the \(\mu\) phase one, so ordinary trace of \(\mathscr L_a\) is **exactly** \(A_\beta(0,a)\), the native unmarked winding coefficient in TRACE1702; the sum of \(P_d\) is the identity. Scalar and traceless subspaces reduce each \(\mathscr L_a\) since all true adjoint entries touching scalar and traceless off-diagonally vanish identically, and the scalar entry is constant one. Thus \(\mathscr L_0\) acts identically on scalar, and all other a vanish there.

In fact all entries in (1) come from one unitary-valued function, not an arbitrary independent endpoint convention. Put \(\mathfrak D_z e_d=e(d\cdot z)e_d\) in the centered label basis; then \(K(\chi)=\mathfrak D_z^*Q_z\mathfrak D_z\) has exactly the entries \(f_{d',d}\) and is unitary. Its deck-lift invariance was just proved. Consequently the entire operator Fourier resolution satisfies the exact **unitary convolution Ward identities** on the finite winding group:
\[
 \sum_{a\in D_m}\mathscr L_a^*\mathscr L_{a+b}
    ={\bf1}_{b=0}I,\qquad
 \sum_{a\in D_m}\mathscr L_{a+b}\mathscr L_a^*
    ={\bf1}_{b=0}I
\]
in a consistent sign convention for b. They follow by coefficient comparison in \(K(\chi)^*K(\chi)=K(\chi)K(\chi)^*=I\), not by pairwise decorrelation. Thus \(\sum_a\mathscr L_a^*\mathscr L_a=I\) exactly on the scalar and traceless lanes. The uniform signed shadow deletion in §2 below implies also
\[
  \sum_{a\in{\cal S}_{Q_*,H}}\mathscr L_a^*\mathscr L_a
     = |\widehat D_m|^{-1}\sum_\chi
       \Big(\sum_{a\in{\cal S}}\chi(a)\mathscr L_a\Big)^*
       \Big(\sum_{a\in{\cal S}}\chi(a)\mathscr L_a\Big)
      \ \le O_D(N^{-2D})I
\]
by finite Parseval. In particular the unshadowed complement retains essentially the **entire positive operator Fourier-square mass**, in addition to its coherent norm obstruction. The scalar projection of these operator-valued identities is not the scalar winding coefficient \(\operatorname{Tr}\mathscr L_a\); they are exact norm-type Ward identities, not an arbitrary scalar phase-cancellation principle.

## 2. Uniform actual rational-shadow deletion on this operator resolution

Let \({\cal S}_{Q_*,H}\) be precisely the rational-conductor shadow selector of TRACE1702, with additive-order cap \(Q_*\), \(H=o(m)\) and \(\log(2N(Q_*+1))\le\sigma_D H/\log^2(2N)\). Increasing the original precision parameter from D to D+2 merely decreases its admissible \(\sigma\) (or increases the chosen \(H\)). For every prescribed \(D>0\), uniformly every canonical clock and every \(\chi_0\),
\[
 \boxed{\quad
     \left\|\sum_{a\in{\cal S}_{Q_*,H}}\chi_0(a)\mathscr L_a\right\|
                              =O_D(N^{-D}).\quad}              \tag{2a}
\]
This is a new **operator**, not the earlier matrix of cross-marked trace outer products. The insertion \(P_d\) in each endpoint scalar is not left/right separable, but it never increases the norm and affects only the physical seam. We describe exactly why the proof of TRACE1702 transfers.

In an actual cut branch starting in label d, total raw innovation is \(\nu=\sum_{j=0}^{m-1}A^{m-1-j}v_j\), \(v_j\) raw integer kick jumps. The closing right Weyl adjoint contributes the scalar \(e((S^m-I)z\cdot d)\), and the terminal mark \(e(k\cdot z)\). Hence its total Fourier phase is
\[
 e(Nb\cdot z),\qquad b=\frac{\nu+k+(A^m-I)d}{N}\in\mathbb Z^2.   \tag{2}
\]
Integrality holds precisely because this branch ends in \(d'\bmod N\) and \(k=d-d'\). For a prescribed a the Fourier projection selects \(b=\kappa\bmod(A^m-I)\mathbb Z^2\), with \(\kappa=J(L^m-I)a_0\) and a centered real lift \(a_0\). Relift the initial d by \(Ny\), unique integer y solving \((A^m-I)y=\kappa-b\). The unreduced integer path obeys \(w_{j+1}=A w_j+v_j,\ w_m+k=w_0+N\kappa\). All original finite coefficients remain the same: we use relift only to infer support, never to change the finite ordinary product phases. This is exactly the cross-mark seam calculation; adding \(P_d\) selects one of its possible incoming labels and imposes no new condition on interior phases.

Use the centered real orbit \(a_j=L^j a\bmod1\), rounded label \(b_j=\operatorname{round}(NJa_j)\), error \(E_j=NJa_j-b_j\), and integer affine correction \(c_j=NJ(a_j-L^j a_0)-b_j\). With \(\ell_j=w_j+c_j\), the periodic bulk recurrence becomes \(\ell_{j+1}=A\ell_j+g_j,\ |g_j|_*<J_q+4,\ \ell_m+k=\ell_0\), where \(|\cdot|_*\) is the adapted eigenframe sum norm and \(J_q\) is the simultaneous cut radius of TRACE1702 for a q-entrance intersection. The periodic Green bound gives the bulk offset at most \(2(J_q+4)\), plus the seam forcing at most
\[
  |k|_*\,\frac{\lambda^{-j}+\lambda^{-(m-j)}}{1-\lambda^{-m}}.
\]
Our unwrapped centered difference satisfies \(|k|_*\le N-1\), so a fixed r_\tau with \(4\lambda^{-r_\tau}\le\tau\) makes that additional displacement \(\le\tau N\) on every \(r_\tau\le j\le m-r_\tau\). This fixed guard is exactly sufficient for endpoint marks of macroscopic size; one must not ignore their seam impulse. The coordinate rounding error is bounded independently of N.

For each nonempty q-entrance intersection in TRACE1702 use its common growing-jump cutoff \(J_q\le241\tau N\) eventually and its incidence spacing \(H-u_{Q_*}\). After the original \(O(\log Q_*)\) overlap trim, fixed shadow trim plus the fixed extra seam guard just described, one can retain from each entrance a disjoint contiguous ordinary block of length at least H/3 (the one crossing the physical seam may be split into two intervals; choose the longer). Every originally contributing winding branch in that intersection, **for the specified input/output**, lies throughout these blocks inside the same physical aperture \(r_t+G\) used by TRACE1702: \(r_t=NJ L^t b\bmod N\), for its rational reference b, and \(|p_1\pm p_2/\sqrt2|\le2048\tau N\) for the real aperture offset p. The bulk Green displacement \(2(J_q+4)\), fixed shadow error \(\tau N\), fixed seam error \(\tau N\), and rounding fit strictly inside that cap for large N. Thus insert those ordinary finite projections **before** coefficient extraction. They remove no selected monomial and add none; the rank-one endpoint projection causes no change to this implication. The fractional aperture-gauge/entry argument of TRACE1702 still telescopes exactly inside each block; scalar and traceless lanes reduce it. The entire trace lies in the traceless incoming lane if d≠0, except for the terminal mark which is harmless for norm estimates and closes it only at the given endpoint. If d=0 or d'=0, all selected nonzero winding coefficients are identically zero by scalar reduction. Therefore the bound (3) of TRACE1702 supplies genuine cut block norm \(\le2 e^{-K\log(2N(Q_*+1))}\) as in its (4), uniformly in endpoints and all twists. The projected trace costs at most \(N^2\) (in fact at most one with the rank-one \(P_d\)), and the unprojected truncation error never exceeds the same \(N^2m\delta_q(1+\delta_q)^m\). Each mask's Wiener norm, number of starts/references, growing cutoff, incidence spacing and exact no-entrance exception bound are unchanged. Fully shadowed exceptions again use one ordinary interval inside the seam guard. Crucially there is no new assumed cyclic symmetry of the anchored trace; every chosen interval avoids the original physical seam.

Applying the original absolutely bounded inclusion–exclusion directly to this anchored trace for each endpoint proves every entry of (2a) is \(O_D(N^{-D-2})\); a single final row/column operator norm bound costs at most \(N^2\). This proves (2a) with the adjusted admissible \(\sigma\). It is not inferred by summing individually small Fourier coefficients, nor by an unsigned subset estimate. The statement only uses the *primary signed rational-shadow union*; no arbitrary subfamily claim is made. It works on the optional dense sector after subtracting the separately proved old blank family only if one carries the analogous seam guard in those old zero-deck clean estimates; we do **not** make that additional claim here.

It follows already that \(\sum_{a\notin {\cal S}}\mathscr L_a\) is a norm-small perturbation of a unitary on the traceless space. This alone rules out operator-norm decay of the complete coherent unshadowed operator. The following strengthens this conclusion to its *nontrivial half-character signed sector*.

## 3. Exact half-character sum and a robust native one-step sign mismatch

Take \(y=(1/2,0)\), fixed by S modulo \(\mathbb Z^2\). For odd N, \(Ny=y\bmod1\), so \(\chi_y\) is its genuine order-two character of \(D_m\) at **every** m. Choose z=y. The closing \(h=N(S^m-I)y\) is zero modulo N because \((S^m-I)y\in\mathbb Z^2\); the terminal Weyl is scalar. All chronological base dates equal y modulo one, so \(Q_z=Q(y)^m\) for \(Q(y)=\mathrm{Ad}(B(y))\). In (1) the artificial closing phase \(e((d-d')\cdot y)\) factors exactly between endpoints because we used the **unwrapped difference** k. Put \(\mathfrak D_y e_d=e(d\cdot y)e_d\) (diagonal unitary in the fixed centered representatives). Inversion then gives
\[
       \sum_a \chi_y(a)\mathscr L_a
          =(\mathfrak D_y^*Q(y)\mathfrak D_y)^m=H_y^m,\qquad
         H_y:=\mathfrak D_y^*Q(y)\mathfrak D_y .                 \tag{3}
\]
Both \(H_y,Q\) are exact unitary operators on the traceless space. This \(\mathfrak D_y\) is an auxiliary diagonal operator on label space, not a manufactured fractional physical Weyl. Its matrix-conjugation structure need not be that of an adjoint of any N-dimensional physical unitary; nevertheless its unitary powers are precisely the anchored Fourier sum.

The key is an **order-one exact one-step discrepancy** of these two actual operators, without any small-\(\beta\) approximation. Use the genuine TRACE1703 Taylor cutoff of degree \(s_N=\lceil64\tau N\rceil\), uniform norm error \(\epsilon=2^{-s_N}\), net innovations \(\|v\|_\infty\le585\tau N\). For centered label d, every possible cut output \(d'\) is the centered representative of \(A d+v\), and for this pair
\[
 \frac{H_y^{\rm cut}(d',d)}{Q^{\rm cut}(d',d)}
       = e((d-d'+v)\cdot y)=(-1)^{q_1},
      \qquad d'=Ad+v-Nq ,
\]
where the ratio notation means entrywise multiplication, valid also for zero entries. Here \((I-A)d\cdot y=d\cdot(I-S)y\in\mathbb Z\), and N is odd. Choose the fixed positive-volume box of initial labels
\[
     \tfrac14\le d_1/N\le\tfrac3{10},\qquad
          0\le d_2/N\le\tfrac1{20}.
\]
Their first \(Ad\) coordinate lies in \([.75N,1.0N]\), second in \([1.0N,1.35N]\). All output wraps in the centered square have **the same** pair \(q=(1,1)\) for every possible v in the cut support, since \(585\tau<.01\). Therefore \(H_y^{\rm cut}e_d=-Q^{\rm cut}e_d\) on this whole family of input labels. True vs cut comparison yields
\[
 \|(H_y-Q)e_d\|\ge 2-2\epsilon
\]
for each such d, even though \(\beta=N\tau\) grows unboundedly. These d are nonzero and for large N there are at least \(N^2/1000\) of them. Write \(d_N^{\perp}=N^2-1\) and use normalized Schatten-2 norm \(\|X\|_{S_2,\mathrm{avg}}=(d_N^\perp)^{-1/2}\|X\|_{S_2}\) on this traceless space. This proves for an absolute \(c_0>0\)
\[
 \|H_y-Q\|_{\rm op}\ge2-2\epsilon,\qquad
                  \|H_y-Q\|_{S_2,\mathrm{avg}}\ge c_0 .         \tag{4}
\]
This is a bare-label seam sign amplified to actual unitary norm, not a finite algebraic nonidentity of unknown size. The possible long-time coherent cancellations can no longer make all consecutive powers close simultaneously.

Indeed, for either of these unitarily invariant norms, exact unitarity gives at every nonnegative m
\[
 \|H_y-Q\|\le\|H_y^{m+1}-Q^{m+1}\|+\|H_y^m-Q^m\|,
\]
by subtracting \(H_y^{m+1}(H_y^m)^* - Q^{m+1}(Q^m)^*\) and using the product of true unitary factors. Thus at least one member of **every** consecutive pair of clocks has \(\|H_y^j-Q^j\|_{S_2,\mathrm{avg}}\ge c_0/2\), and hence also operator norm ≥c_0/2. This does not require \(H_y\) and Q to commute, estimate either scalar spectral trace, or control isolated recurrence times.

## 3a. Single finite parity-tag transfer and its unavoidable unitary blocks

In fact the complete parity sums do have an exact single-transfer recurrence. On the fixed centered ordinary label representatives, for any feasible cut entry \(d\to d'\) the total raw innovation v is unique and the integer \(q=(Ad+v-d')/N\) is uniquely defined. Let \(Q_\eta^{\rm cut}\), \(\eta\in(\mathbb Z/2)^2\), be the matrix \(Q^{\rm cut}(0)\) restricted to entries with \(q\bmod2=\eta\); zero/infeasible entries are set to zero. On the enlarged space \(\mathcal K\otimes\ell^2((\mathbb Z/2)^2)\) put
\[
  \mathbb L^{\rm cut}=\sum_\eta Q_\eta^{\rm cut}\otimes R_\eta,
   \qquad R_\eta e_\alpha=e_{\alpha+\eta}.
\]
It propagates the true cut history amplitude and its accumulating winding parity, without measuring any alternative. Indeed unrolling the raw centered recurrence
\(d_{j+1}=A d_j+v_j-Nq_j\) gives
\[
   \frac{\nu+(d_0-d_m)+(A^m-I)d_0}{N}
                 =\sum_{j=0}^{m-1}A^{m-1-j}q_j.
\]
Since \(A\equiv I\bmod2\), this is exactly \(\sum_j q_j\bmod2\), the parity of the physical Fourier class selected in (2). Thus the block from input parity zero to output parity \(\alpha\) of \((\mathbb L^{\rm cut})^m\) is the corresponding complete anchored operator sum in (1), with the true Taylor-cut transfer and without any individual branch approximation.

The finite Walsh transform on the memory factor diagonalizes \(\mathbb L^{\rm cut}\) into its four character blocks, indexed by \(y\in\{0,1/2\}^2\):
\[
  \sum_\eta e(\eta\cdot y) Q_\eta^{\rm cut}
            =\mathfrak D_y^*Q^{\rm cut}(y)\mathfrak D_y
            =H_y^{\rm cut}.
\]
Here \(e(Nq\cdot y)=e(q\cdot y)\) since N is odd, and \(S y=y\bmod1\) for each half-character, so the exact one-step entry proof preceding (4) applies with no boundary correction. In particular every block is within \(\epsilon_N\) of its genuine true unitary \(H_y\). The lifted operator is unitarily equivalent up to \(\epsilon_N\) in norm to their direct sum; its **all** singular values lie in \([1-\epsilon_N,1+\epsilon_N]\), and at polynomial clocks its powers differ from the corresponding direct sum of unitary powers by at most \(m\epsilon_N(1+\epsilon_N)^m\). Tracking parity by a finite phase-tag transfer therefore cannot create a uniform contracting operator: its exact Fourier block structure consists of the translated native unitary dynamics. The robust one-step and consecutive-clock lower in §3 further excludes trying to extract only the signed odd output as a genuinely small coherent operator after the signed rational-shadow subtraction. This neither asserts nor uses that the half-character output scalar traces do not cancel.

## 4. Signed odd complement cannot decay as an operator

Define the actual odd half-character residual
\[
   \mathscr B_m=\sum_{\substack{a\notin{\cal S}_{Q_*,H}\\
                                  \chi_y(a)=-1}}\mathscr L_a .
\]
By (1),(3) and signed operator shadow deletion (2a),
\[
   \mathscr B_m=\tfrac12(Q^m-H_y^m)+O_D(N^{-D})_{\rm op}.
\]
The shadow term for this half-character odd selection is exactly half the difference of the two already bounded *complete* shadow sums at weights 1 and \(\chi_y\); no estimate on an arbitrary signed subset has been assumed. The residual scalar lane is identically zero, since a=0 is not an odd winding. In particular \(\|\mathscr B_m\|_{\rm op}\le1+o(1)\). On at least one of every two consecutive canonical-band clocks the preceding lower implies
\[
       \|\mathscr B_j\|_{S_2,\mathrm{avg}}\ge c_0/5>0,\quad
       \|\mathscr B_j\|_{\rm op}\ge c_0/5,\quad
       \|\mathscr B_j\|_{S_1}\ge c_1 N^2.                        \tag{5}
\]
For the last inequality use \(\|B\|_{S_2}^2\le\|B\|_{\rm op}\|B\|_{S_1}\); the Schatten-2 squared norm has size at least a constant times \(d_N^\perp\). Consequently the uniform canonical-clock average of squared normalized Schatten-2 norm of this actual signed odd complement is bounded below by an absolute positive constant. The conclusion also holds for any choice of permitted shadow parameters at each clock, since (2a) is uniform.

Most importantly
\[
                 \operatorname{Tr}\mathscr B_m
                     =\sum_{a\notin{\cal S},\ \chi_y(a)=-1}
                                              A_\beta(0,a)
\]
is the **actual pinned scalar odd winding complement**. The first, second, and ordinary trace norms in (5) need not bound this signed scalar from below: cancellations of eigenvalues/diagonal elements remain possible, and the trace may tend to zero on precisely those clocks. Thus a uniform small-operator-norm estimate for the complete signed unshadowed parity sector is **impossible in this natural operator lift of the winding expansion**, even though every relevant narrow history contracts and every shadow union is superpolynomially negligible in the same norm. An alternative genuinely trace-sensitive mechanism (or another lift whose small norm is justified independently) is mandatory. This is not a counterexample to BGS, not a claim that the actual scalar signed complement is large, and not a repetition of the exact but nonquantitative dyadic pinned trace nonidentity. It is an order-one operator obstruction on a positive fraction of the literal Heisenberg band, arising from an explicit robust seam sign and true unitary powers after the actual signed deletion.
