# Exact signed difference-level coproduct, invariant Bell erasure and relative interaction obstruction

**Native scope.** Let N>M be any positive odd original source levels, with the literal fixed coupling and ordinary corrected physical symbol g. We extend the exact weighted comb coproduct of `native_exact_additive_level_center_relative_coproduct.md` (source SHA `3122b2ab14028a321057f96cb474f981b6a34f1674418e3483b4c20d6c38ccff`) to the opposite-sign pair U_N tensor conjugate U_M. The auxiliary levels now have **indefinite** signatures: positive difference K=N−M and negative relative level of magnitude NMK/gcd(N,M)^2. All deck sectors relevant to the source product are retained, giving an exact cross-level trace identity at every integer clock. For coprime N,M (in particular adjacent odd N,N−2), the invariant sector has a stronger exact description: after relative decoding the center is in a maximally entangled vector with an auxiliary relative factor, and carries no logical information by itself. A product factorization preserving this sector must cancel the center dynamics in the relative factor, even quantitatively in normalized HS. On the invariant source sector the relative difference of each fixed nonzero Fourier mode remains of order N when K=2; there is no density-one low-relative-action cancellation. These are exact global structural results, not a spectral trace evaluation, cross-dimension smoothness assumption, or proof of BGS.

## 1. Signed levels, ordinary Weyls, exact weighted isogeny

For a nonzero signed integer n, use the ordinary geometric position grid X_n=(1/n)Z/Z (of size |n|, independent of the sign). On H_n=C^{|n|} indexed by this grid put

\[
 (W_n(k,l)f)(x)=e\big(k(x+l/(2n))\big) f(x+l/n),\qquad e(t)=e^{2\pi it}.
\tag{1}
\]

The half is ordinary real, also for the even auxiliary levels. This is the same positive-level Weyl convention as the exact previous coproduct. Since complex conjugation is taken at the *same geometric coordinate* x,

\[
 \overline{W_M(k,l)}=W_{-M}(-k,-l),\qquad W_n(d)^*=W_n(-d).\tag{2}
\]

In particular for the real fixed symbol g=sum_d g_d e(d·coordinate) in the established ordinary label convention, g_{-d}=bar g_d, and

\[
 \overline{A_M}=\sum_d g_d W_{-M}(d).
\tag{3}
\]

Write h=gcd(N,M), b=N/h, a=M/h, \kappa=b−a>0, K=N−M=h\kappa and R=h ab\kappa. Both a,b are odd and coprime, so \kappa is positive even and gcd(a,\kappa)=gcd(b,\kappa)=1. Put

\[
 F=\begin{pmatrix}N&0\\0&-M\end{pmatrix},\qquad
 A=\begin{pmatrix}1&a\\1&b\end{pmatrix},\qquad
 A^TFA=D=\begin{pmatrix}K&0\\0&-R\end{pmatrix}.
\tag{4}
\]

This follows from Na=Mb; the second squared signed length is Na²−Mb²=−hab\kappa. The determinant of A is \kappa, and KR=NM\kappa². Let X=X_N×X_{-M}, Y=X_K×X_{-R}. Every torus preimage of a source grid point under A belongs to Y because A^{-1}=D^{-1}A^TF. Each has exactly \kappa such preimages on the torus. Thus define the exact counting-norm isometry

\[
 (Jf)(y)=\kappa^{-1/2}f(Ay)\quad\text{if }Ay\in X,\qquad (Jf)(y)=0\quad\text{otherwise},\quad P=JJ^*.
\tag{5}
\]

The matrix P equals 1/\kappa on pairs of valid coordinates having the same source preimage and zero otherwise. The target dimension KR is \kappa² times the source dimension NM, so rank P=NM. Covariance for both source labels (positive and negative) is exact:

\[
 \begin{split}
 J(W_N(d)\otimes I)&=V_1(d)J,\quad V_1(d)=W_K(d)\otimes W_{-R}(a d),\\
 J(I\otimes W_{-M}(d))&=V_2(d)J,\quad V_2(d)=W_K(d)\otimes W_{-R}(b d).
 \end{split}\tag{6}
\]

Indeed the target shifts are A_{ij}l/D_jj and change the source by l/n_i in coordinate i by A D^{-1} A^T=F^{-1}. The product phase in (1) is e(k sum_j A_{ij}y_j+(kl/2)sum_j A_{ij}²/D_jj), exactly the source ordinary phase, including its negative half for the negative level. Invalid rows are preserved by the same shift relation. No modular half convention for an even level has been substituted.

## 2. Negative comb metaplectic covariance and exact original cross-level traces

For clarity the geometric comb at signed n is \(\mathcal C_n u=|n|^{-1/2}\sum_{j\in\mathbb Z}u(j/n)\delta(q-j/n)\), with u periodic of period one in x. The integer-deck plane multipliers have the level sign \((-1)^{n m_qm_p}\) and the phase of the ordinary plane translation at \(h_n=(2\pi n)^{-1}\). For negative n this representation is the complex conjugate of the corresponding positive level in the same q coordinate. Its comb functions/convolution periodization are precisely the conjugates of the positive combs; the lattice is unchanged since sign only reverses the integer indexing. As in the previous coproduct, the plane bare metaplectic \(\mu_{L,h_n}\) for L=[[3,−4],[−2,3]] conjugates those multipliers by L and preserves their deck sign because L is identity modulo two. Hence the finite quotient B_n is unitary for every signed integer n≠0 and satisfies B_{-n}=bar B_n at the same coordinate basis for n>0. Its exact kernel on the plane is C_n exp(iF_0(Q,q)/h_n), F_0=−(3Q²−2Qq+3q²)/8, C_n=e^{i\pi/4}sqrt(n)/2 for n>0 and C_{-n}=bar C_n. These claims are the elementary conjugation of the positive-level exact comb and auxiliary even-level construction, not a physical model assigned to negative dimension.

For this signed pair the pullback on real two-copy wavefunctions is C_A f(y)=sqrt(\kappa) f(Ay). By (4) and homogeneity of the quadratic F_0, the weighted phase through the change of variables is exactly the sum of the two target signed quadratic phases. Products of the two metaplectic prefactors have the same phase (one positive, one negative in both source and target), and their magnitudes differ by \(\sqrt{KR/(NM)}=\kappa\), canceled by the coordinate Jacobian. Thus the exact plane intertwining is

\[
 C_A(\mu_{L,h_N}\otimes\mu_{L,h_{-M}})
 =(\mu_{L,h_K}\otimes\mu_{L,h_{-R}})C_A.
\]

Schwartz intertwining extends to the invariant comb distributions. The source delta pulls back with absolute Jacobian \kappa^{-1}, and the unitary pullback supplies sqrt(\kappa), so pulled-back comb coefficients are (NM)^(-1/2)\kappa^(-1/2) times the source f. Target comb J f coefficients are (KR)^(-1/2)\kappa^(-1/2) times f, whose ratio is \kappa. All target points are exactly the valid grid and its integer lifts by A^{-1}=D^{-1}A^TF. Cancel this common comb scalar to obtain

\[
 J(B_N\otimes B_{-M})=(B_K\otimes B_{-R})J.
\tag{7}
\]

The line multipliers also transform exactly: the weighted symplectic forms match by (4), and sum_i n_i (Am_q)_i(Am_p)_i=sum_j D_jj m_{q,j}m_{p,j}, so their integer signs match on every target deck displacement, including the negative and even levels. This is consistent with the finite ordinary covariance and does not add a different characteristic.

For the physical positive odd U_n, the exact frozen comb gauge is U_n=\zeta_n exp(i\tau n A_n)B_n, \zeta_n=e_8(3n−1), the same input as in the previous coproduct. Thus define the full auxiliary Hermitian signed generator and unitary by

\[
 \begin{split}
 \mathcal H_{N,M}&=\sum_d g_d\big[N V_1(d)-M V_2(d)\big]
       =\sum_d g_d W_K(d)\otimes\big[N W_{-R}(a d)-M W_{-R}(b d)\big],\\
 \widetilde Q_{N,M}&=\zeta_N\overline{\zeta_M}
     \exp(i\tau\mathcal H_{N,M})(B_K\otimes B_{-R}).
 \end{split}\tag{8}
\]

Each g_d term pairs with g_{-d} by (2). Equations (3),(6),(7) give exactly

\[
 \boxed{\widetilde Q_{N,M}J=J(U_N\otimes\overline{U_M}),\qquad
 \operatorname{Tr}(P\widetilde Q_{N,M}^m)=p_m(N)\overline{p_m(M)}.}\tag{9}
\]

All integer m are allowed, rank P=NM, and P is reducing because the auxiliary unitary maps the finite range onto itself. None of the auxiliary even or negative-level matrices is called an original physical U. The same-level pair N=M is not covered by this diagonal isogeny: the center vector (1,1) is isotropic for diag(N,−N), and the corresponding center/relative coordinates have an off-diagonal weighted form, as in the usual adjoint center–chord transform. No continuity through K=0 or comparison of spectra at distinct N is inferred from (9).

## 3. Exact deck sector and center erasure; coprime Bell decoding

Use target coordinates y_0=t_0/K, y_1=t_1/R with t_0 mod K and t_1 mod R. The second grid may use the positive indexing of the same negative-level geometric set. Directly from (4),(5), validity is

\[
 t_1\equiv -a t_0\pmod\kappa.\tag{10}
\]

Indeed N x_1=(b t_0+t_1)/\kappa and M x_2=(a t_0+t_1)/\kappa; their difference is t_0. The torus kernel of A is generated by (−a/\kappa,1/\kappa), whose image is (0,1). In target index variables its action is

\[
 (t_0,t_1)\longmapsto(t_0-ah,t_1+hab),\tag{11}
\]

of order \kappa. Thus the range is exactly the valid-position sector with trivial deck character for (11), including all its NM dimensions. For a fixed t_0 there are hab valid t_1; for any t_1 there are h valid t_0 (the congruence fixes t_0 mod \kappa, since a is a unit mod \kappa). Two distinct center coordinates with identical relative coordinate cannot have the same A y mod Z², since their source difference is a common nonintegral shift. Two distinct relative coordinates with identical center coordinate likewise cannot have equal preimages: a and b coprime, so a Δy_1 and b Δy_1 both integer imply Δy_1 integer. Taking partial traces of the exact matrix P in (5) therefore gives the maximally mixed normalized marginals

\[
 \boxed{\operatorname{Tr}_{rel}P=(hab/\kappa)I_K=(NM/K)I_K,\qquad
 \operatorname{Tr}_{center}P=(h/\kappa)I_R=(NM/R)I_R.}\tag{12}
\]

For an ordinary center Weyl W_K(u,v) acting alone, its shift changes t_0 by v; if \kappa does not divide v, validity changes to a disjoint residue class and the compression is zero. If \kappa divides v, the phase on shifting the deck (11) is multiplied by e(−a u/\kappa). Unless \kappa divides u this is a nontrivial deck character, orthogonal to the invariant range. Hence

\[
 P(W_K(u,v)\otimes I)P=0\quad\text{unless }\kappa\mid u,\ \kappa\mid v.
\tag{13}
\]

When both divisibilities hold, validity and trivial deck character are preserved; no assertion of scalar compression in that surviving subalgebra for general h>1 is made.

For coprime N,M, h=1, K=\kappa, R=K NM. The ordinary Weyls with labels mod K span every center matrix algebra and all nonidentity residue Weyls are traceless. By (13), every B on H_K satisfies the exact erasure identity

\[
 \boxed{J^*(B\otimes I)J=\operatorname{tr}_K(B) I_{NM}.}\tag{14}
\]

In particular this holds on the adjacent odd levels M=N−2 with fixed center K=2. The erasure is not merely a marginal average; it holds on *every* logical source vector.

There is an explicit Bell decoding of this fact. Write t_1=t+r NM where t mod NM and r mod K. For each such relative coordinate validity determines the unique center coordinate c(t_1)≡−a^{-1}t_1 mod K. Since b≡a mod K, increasing r by one changes c by −a. Because gcd(a,K)=1 all K centers occur once in each orbit. Source indices j_N,j_M in their positive geometric position residues satisfy

\[
 K j_N=b t_0+t_1,\qquad K j_M=a t_0+t_1\quad\text{for chosen real lifts},
\quad K j_N\equiv t\pmod N,\quad K j_M\equiv t\pmod M.
\]

The latter congruences are compatible with every deck preimage. Since N,M coprime, K is a unit modulo each and the two congruences identify t mod NM with the source position pair by CRT exactly. (The negative source grid uses the same positive geometric index j_M/M.) Decode the relative basis by the permutation unitary

|t+r NM>_rel ↦ |c(t+r NM)>_anc tensor |t>_log.

Under this decoding and the source CRT permutation, J is exactly the Bell embedding

\[
                \psi\longmapsto |\Phi_K\rangle_{c,anc}\otimes\psi,
 \qquad \Phi_K=K^{-1/2}\sum_{j=0}^{K-1}|j\rangle_c|j\rangle_{anc}.
\tag{15}
\]

Thus the small center is an erased ancilla entangled with the relative factor, rather than a factor carrying a transported smaller-dimension physical spectrum. The logical dimension is NM, not K, and (15) is an exact static decoding in the original basis, not a change to an averaged ensemble.

## 4. Robust product-factorization obstruction

Still assume coprime levels and use the exact decoding (15). For arbitrary unitary B on the center H_K and arbitrary unitary V on the decoded relative H_K tensor H_NM (no assumption they are physical operators), let

\[
 T=J^*(B\otimes V)J=K^{-1}\operatorname{Tr}_{anc}[(B^T\otimes I)V].\tag{16}
\]

The second equality follows by expanding the Bell vector (matrix entries sum B_{ij}V_{ij}); T is a contraction. Let normalized HS norms on the logical and relative spaces use dimensions NM and K NM. The relative HS orthogonal projection of V to the linear subspace \(\bar B\otimes\operatorname{End}(H_{NM})\) equals \(\bar B\otimes T\), since the coefficient is the partial trace against \(\bar B^*=B^T\) in (16). Pythagoras and the fact the full product is unitary give the exact identity

\[
 \boxed{\ \|V-\bar B\otimes T\|_{2,rel}^2
 =1-\|T\|_{2,log}^2
 ={\|(I-P)(B\otimes V)P\|_{HS}^2\over\operatorname{rank}P}.}\tag{17}
\]

If the product preserves the physical code P exactly, T is unitary and (17) forces V=bar B tensor T: the center factor cancels against the relative ancilla on the Bell vector. This is stronger than just saying that an independent center-only operator leaks. If leakage in (17) is at most ε², extend the polar part of T to a unitary T_0 (choose any unitary polar extension on the kernels). Its singular values s_i are in [0,1], so \(\|T-T_0\|_{2,log}^2\le (NM)^{-1}\sum_i(1-s_i^2)\le\epsilon^2\). Hence \(\|V-\bar B\otimes T_0\|_{2,rel}\le2\epsilon\) (indeed sqrt2 epsilon by orthogonality). Even approximate product decoupling with small leakage forces the echoed center in the relative operator; it supplies no recursion to the eigenvalues of B.

For example, if the full actual auxiliary \(\widetilde Q_{N,M}\) were within δ in input-on-P normalized HS of such a product (that is, \(\|(\widetilde Q_{N,M}-B\otimes V)P\|_{HS}/\sqrt{NM}\le\delta\)), then ε<=δ because the true operator preserves P. Its logical operator W=U_N tensor conjugate U_M would have \(\|W-T\|_{2,log}\le\delta\), and thus \(\|W-T_0\|_{2,log}\le2\delta\). Unitary telescoping gives normalized trace difference at clock m at most 2|m|δ. At N,M comparable and m proportional N this already needs a rate considerably stronger than δ=o(1) even to get o(1) normalized trace error; to sum a canonical-style O(N)-clock band without losing absolute error requires δ=o(N^-2). No such approximate factorization is assumed or proved; (17) identifies exactly why center-only dynamics cannot deliver it.

## 5. The relative interaction genuinely survives on the invariant block at fixed difference level

For any fixed nonzero Fourier label d, the two full Weyls V_1,V_2 commute with P by (6) and their inverses. Their relative difference is particularly simple:

\[
 S_d:=V_1(d)^*V_2(d)=I_K\otimes W_{-R}(\kappa d),\qquad
 J^*S_dJ=W_N(d)^*\otimes W_{-M}(d).\tag{18}
\]

The Weyl cocycle in the relative product is one, since a d and b d are collinear. This is an actual logical unitary, not assumed independent or Haar at finite N. For each fixed nonzero integer power j, its normalized P-trace is zero for all sufficiently large min(N,M): at least one nonzero coordinate of the fixed j d is then nonzero modulo each level, so the corresponding ordinary Weyl power has zero trace (any scalar phase leaves that zero unchanged). By the elementary Fourier criterion on the circle its empirical eigenphase measure on P tends to Haar. Consequently the singular values of the genuine restricted single-mode difference

\[
 Z_d=(N V_1(d)-M V_2(d))P/N
\]

are exactly the square roots of \(1+(M/N)^2−2(M/N)\cos\theta\) for the actual eigenvalues e^{i theta} of S_d on P; values off P are excluded. Along N−M fixed positive (in particular 2), their empirical law tends to that of \(2|\sin(\Theta/2)|\) for a Haar angle Θ. This limiting law has no atom at zero. Thus for every sequence ε_N→0, any subspace E_N within P on which \(\|Z_d|_{E_N}\|\le\epsilon_N\) has relative rank o(1): the min-max principle bounds its dimension by the count of singular values <=ε_N. The unnormalized difference in (8) therefore cannot be canceled down to o(N) on a density-one physical subspace by claiming the relative factor W_{-R}(\kappa d) is nearly identity. Although this Weyl has a small geometric shift at large R, its logical phase distribution is fully noncollapsed. Equivalently (12) shows the normalized trace overlap of P with any relative projection of rank o(R) is o(1); restricting to a small smooth relative region discards most physical states.

For the full signed Hamiltonian there is also a simple exact centered HS obstruction *on the code*, rather than the auxiliary space. Let g_0 be the mean Fourier coefficient (the literal physical symbol in fact has mean zero), and center by K g_0. For sufficiently large min(N,M) the fixed ordinary nonzero labels have orthogonal normalized Weyl traces, so

\[
 \boxed{\ \| (\mathcal H_{N,M}-K g_0 I)P\|_{HS}^2/(NM)
       =(N^2+M^2)\sum_{d\ne0}|g_d|^2.}\tag{19}
\]

This follows immediately from (3),(6) and the exact code restriction H=N A_N tensor I−M I tensor bar A_M, using normalized traces of centered factors equal zero. For coprime levels, by (14) any center-only Hamiltonian compresses to a scalar; subtracting it and then centering on P leaves exactly the right side of (19). Thus a center-only generator approximation cannot acquire small centered normalized HS error simply because K is fixed. This is a generator statement; possible long-time correlation of the full exponentiated interaction with the bare evolution is not ruled out or evaluated.

In summary, (9) is an exact cross-level identity but does not state that p_m(N) and p_m(M) are close; distinct levels remain different source maps. Equations (14)–(17) show that the small difference-level center has no independent spectral transport content in the coprime case, and (18)–(19) exclude a density-one low-relative approximation or generator norm cancellation on the original invariant block. The trace of the full correlated relative dynamics is still the actual unexplained global quantity. In particular neither an adjacent-dimension recursion at Heisenberg m nor a same-level BGS/Sine₂ result has been derived. No independent phase ensemble or additional Hamiltonian perturbation is used.

**Dependencies.** Frozen positive additive coproduct `native_exact_additive_level_center_relative_coproduct.md` (exact finite comb, phases and ordinary Weyls; only conjugation/signed linear algebra added here), its original odd comb source `odd_trace_and_algebraic_rigidity.md` ec642c6527ba0de1a6cc916172962f7a16345872b36a7f7188cab0d61949d73f, corrected symbol `physical_native_corrected_prequantum_bridge.md` 04603021ce98b993302c9eefa7ae7907b41869e7eaf74c185ab8796190892bd1. Classical signed line-bundle conjugation, metaplectic covariance, CRT, Bell identities, HS projection and min-max are the elementary framework. The new exact signed pair/isogeny and its invariant-code erasure and interaction estimates are the claimed contributions; no priority for those elementary background identities is asserted.
