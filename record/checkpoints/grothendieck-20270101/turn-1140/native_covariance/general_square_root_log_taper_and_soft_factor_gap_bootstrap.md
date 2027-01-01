# Square-root log taper with averaged Hellinger control, and intrinsic mixed-gap bootstrap for an exact small matrix factor

**Conditional endpoint.** This addresses the gap left by the weighted matrix-factor normalizer lemma (SHA 91953562…): if the selected soft endogenous packet *already is* an exact traceless matrix factor of side dimension \(a\le N^{1/2-\zeta}\) for fixed ζ>0, then its intrinsic mixed commutator gap need NOT be assumed. The proof uses the true first-design and a modified tapered log-bin selection, obtaining Heisenberg normalizer error from the soft covariance rather than the weaker hard projector leakage. It does NOT prove that the actual endogenous V is such a factor, nor resolve the exactly balanced a≈√N borderline, nor close BGS.

## 1. Square-root log taper does not lose a power on average

Start with the exact positive operator-space covariance X(t) in the endogenous Lie-flow proof, trace 1. At the selected time/base the hard logarithmic bin width is \(w=(\log N)^{.9}\), clipped logs \(l=-\log\lambda\in[0,5\log N]\), and the underlying soft Hellinger winding energy of X is ≤\(N^{-1+o(1)}\) in the vanishing σ regime of raw Hilbert turn-0538. The entropy proof uses a random log-bin shift and bounds weighted hard crossing and retained soft mass. We modify only the taper.

Take \(h=N^{-A}\) with fixed A>1. Define f supported on [0,1], positive on (0,1), equals 1 on [.001,.999], approximately \(\sqrt{u/.001}\) from h to .001 near the left edge, regularized linearly on [0,h] with matching value, symmetrically at the right edge. Piecewise smooth is enough, or smooth its junctions preserving estimates. Then \(0\le f\le1\), and
\[
 \int_0^1|f'(u)|^2du\le C\log(1/h)=O(\log N).\tag{1}
\]
For shift τ uniformly in [0,w] write \(f_{j,\tau}(l)=f((l-\tau-jw)/w)\), squares sum ≤1. For any l,l' on the real line, integration of the squared derivative and FTC (Minkowski in the Hilbert space of j,τ, whose averaged derivative norm is shift independent) gives
\[
 \mathbb E_\tau\sum_j|f_{j,\tau}(l)-f_{j,\tau}(l')|^2
 \le (|l-l'|/w)^2\int_0^1|f'|^2.
\tag{2}
\]
For matrix square-root eigenvalues s,t≥0 define \(F_{j,\tau}(s)=s f_{j,\tau}(-2\log s)\), F(0)=0, using the true log (or clipped log, since clipping is 1-Lipschitz in l). Then
\[
 \mathbb E_\tau\sum_j|F_{j,\tau}(s)-F_{j,\tau}(t)|^2
 \le C(1+w^{-2}\log(1/h))|s-t|^2.\tag{3}
\]
When s,t comparable within factor 2, expand using \(s f(l)-t f(l')=(s-t)f(l)+t(f(l)-f(l'))\) and \(t|l-l'|\le C|s-t|\). Otherwise bound by \(2(s^2+t^2)\le C(s-t)^2\), including zero. The squared Hilbert-Schmidt divided-difference formula in eigenbases for positive matrices U,V says
\(\|F(U)-F(V)\|_F^2=\sum_{i,j}|F(s_i)-F(t_j)|^2|\langle u_i,v_j\rangle|^2\).
Apply (3) and sum. The averaged sum of soft-bin Hellinger energies is ≤the total Hellinger energy of X times \(C(1+w^{-2}\log N)=O(1)\). This is an averaged statement, not a false uniform Lipschitz bound at a fixed sharp edge.

Independently choose two relative edge widths: q=N^-x with fixed 0<x<.5, and q'=e^{-Bw} for fixed large B>3. Every log point falls within either relative width of a shifted bin boundary with probability ≤2q or 2q'. Thus expected total X-weighted mass in each type of edge is ≤2q or 2q'. By Markov with sufficiently large fixed multipliers, choose a single measurable shift simultaneously controlling the sum Hellinger energy by a constant multiple of its average, both edge masses by Cq and Cq', and the previous hard crossing estimates and retained soft mass. To see the retained mass intersection is nonempty: plateau f=1 on [.001,.999] implies mean lost mass ≤.002; Markov gives lost mass <1/2 with probability >.99. Take the other fixed Markov multipliers large enough that their bad probabilities sum <.1. As before a dense countable measurable choice may be used away from hard-edge eigenvalues; smooth energy continuity and piecewise constant hard bins suffice.

Select the heaviest smooth bin of mass p≥c(log N)^-.1. Its hard bin covariance \(Q_h=PX/p_h\) and soft \(Q=X f_j(l)^2/p\) have the same support V, hard condition number ≤e^w, normalized trace one, and the same prior bracket/Ward and dimension controls since \(0\le Xf^2\le PX\le X\). The soft Hellinger rate is still \(N^{-1+o(1)}\); the clipped bottom bin cannot be selected by its negligible mass. For a selected bin with d=dim V, its edge codimensions m_q,m_{q'} satisfy
\[
 m_q/d\le C e^w q/p_h=N^{-x+o(1)},\qquad
 m_{q'}/d\le C e^w q'/p_h\le e^{-(B-1-o(1))w}.\tag{4}
\]
Indeed its minimum hard eigenvalue is ≥\(p_h e^{-w}/d\), so the total weighted edge masses bound counts. Outside the q-edge, f²≥c q (since q≫h), giving \(\lambda_{\min}(Q|_{V_{\rm core}(q)})\ge c q e^{-w}/d=N^{-x-o(1)}/d\). Outside q'-edge the corresponding bound is \(e^{-O(w)}/d=N^{-o(1)}/d\). These two core bounds hold for the SAME soft Q and exact support.

## 2. Conditional exact matrix-factor hypothesis and coarse product approximation

At a given base, now assume the selected V is the full real traceless matrix space of a true factor \(\mathcal A=M_a\otimes I_b\subset M_N\), a b=N (unitary identification arbitrary). Add scalar I when discussing its matrix-algebra Hilbert projector; d=a²−1. Assume \(2\le a\le N^{1/2-\zeta}\) for fixed ζ>0. Keep the actual soft Q on V with moment \(\mathbb E_A A^2\le N^{o(1)}I\). The genuine external winding law used above includes with fixed positive mass a first-design h satisfying
\[
 \|\mathbb E_h U_h Y U_h^*-\operatorname{tr}_N Y I\|_{op}\le q_N\|Y\|_{op},\quad Y\ge0,\qquad q_N\le N^{-2}.
\]
If needed this law and its inverse are simply included with fixed weights in the symmetric external Lie-flow generator; their true frame defect is already available. Restrict all averaged bounds to its h branch with a fixed factor. This is a true physical first-design word law, independent of matrix tests.

Choose fixed x with \(1/2-\zeta<x<1/2\). The soft Hellinger rate and q-core eigenvalue bound in §1 give
\[
 \mathbb E_h\frac{\|(I-P_\mathcal A)u_hP_\mathcal A\|_F^2}{a^2}
 \le C(N^{-x+o(1)}+N^{x+o(1)}N^{-1+o(1)})=N^{-x+o(1)}.
\tag{5}
\]
For core directions use the eigenvalue lower bound to replace their equal-weight sum by the Q-weighted leakage, itself ≤the soft Hellinger squared motion; for the missing directions just use rank ratio (4). The identity direction leaks zero.

For a physical U, the exact operator-Schmidt channel identity in the weighted factor lemma in the special uniform case gives
\[
 \frac{\|(I-P_\mathcal A)u_UP_\mathcal A\|_F^2}{a^2}
 =1-\sum_j s_j^4,\qquad
 \operatorname{dist}_{2,N}(U,U(a)\otimes U(b))^2\le4(1-\sum_j s_j^4).
\]
No intrinsic gap hypothesis is needed for this purely unweighted total identity (it is the superoperator Frobenius norm of the induced channel on M_a). Thus choose product approximants \(\widehat U_h=V_h\otimes W_h\) with
\[
 \mathbb E_h\|\widehat U_h-U_h\|_{2,N}^2=:\epsilon_c^2\le N^{-x+o(1)},\qquad
 a\epsilon_c^2\le N^{-(x-(1/2-\zeta))+o(1)}.
\tag{6}
\]
Measurable approximants can be chosen by the leading Schmidt/polar formula or a countable dense approximation to the compact minimizer. This is only a coarse power approximation, not the Heisenberg target.

The same soft Q now has mean Hellinger motion \(N^{-x+o(1)}\) under the exact local conjugations \(V_h\). In fact
\[
 \|(u_{\widehat U}-u_U)\sqrt Q\|_F^2
 =\mathbb E_A\|\widehat U A\widehat U^*-UAU^*\|_{2,N}^2
 \le4\|\mathbb E_A A^2\|_{op}\|\widehat U-U\|_{2,N}^2,
\]
by splitting the unitary difference and integrating each trace term. The conjugated square-root difference includes the corresponding right-action term, bounded identically. Combine with the original Hellinger rate and (6). Everything here uses the same Q, not a new covariance chosen after looking at X below.

## 3. Bootstrap the intrinsic gap without uniform covariance condition number

Let Z be any traceless Hermitian matrix of the a-dimensional factor of normalized HS norm 1, and write its Q commutator energy
\[
 e_Z=\mathbb E_A\|[A,Z]\|_{2,a}^2.
\]
Let \(Y_h=V_h Z V_h^*\). Since \(\|\operatorname{ad}_Z\|_{op}\le2\|Z\|_{op}\le2\sqrt a\) on operator Hilbert space, transport through Q's just-proved local Hellinger bound gives
\[
 \mathbb E_h e_{Y_h}\le2 e_Z+C a N^{-x+o(1)}.
\tag{7}
\]
The error here is a fixed negative power, uniformly for all Z, because x>1/2−ζ.

We next homogenize this local orbit into a bounded observable without assuming V_h itself is an operator design. Its positive second moment B=\(\mathbb E_h Y_h^2\) has trace 1. The true first-design and (6) imply
\[
 B\le(2+o(1))I+E,\qquad E\ge0,\quad\operatorname{tr}_a E\le C a\epsilon_c^2.
\tag{8}
\]
Indeed in full H,
\(\widehat U Z^2\widehat U^*\le2 UZ^2U^*+2(\widehat U-U) Z^2(\widehat U-U)^*\),
using Z tensored I. Average the first term by actual h (op error ≤q_N a), apply E_\mathcal A, and bound the normalized trace of the second by \(a\epsilon_c^2\). This is why only aε², not a²ε², is required.

Let P=1_{B>4}, R=I−P. Tracing (8) on P gives \(\operatorname{tr}_a BP\le C\operatorname{tr}_a E=o(1)\) with a fixed power. Compress \(Y_h'=RY_hR\) and center \(Y_h''=Y_h'-\operatorname{tr}_a(Y_h')I\). Block expansion and Cauchy imply
\[
 \mathbb E_h\|Y_h-Y_h''\|_{2,a}^2\le C\operatorname{tr}_a BP=o(1),
 \qquad \mathbb E_h\|Y_h''\|_2^2=1-o(1),\quad\mathbb E_h(Y_h'')^2\le C I.
\tag{9}
\]
For the last bound \((RY_hR)^2\le RY_h^2R\), whose average ≤4I; the centered scalar term is bounded by the squared compression loss. Each op norm ≤2√a. By the Q-moment bound, squared commutator energy of any matrix H is at most \(4N^{o(1)}\|H\|_2^2\). Hence (7),(9) yield
\[
 \mathbb E_h e_{Y_h''}\le C e_Z+N^{-c_\zeta+o(1)}
\tag{10}
\]
for a fixed positive c_ζ depending on x−(1/2−ζ).

Draw n≥a independent h samples and independent Rademacher signs, and form \(S=n^{-1/2}\sum_i\varepsilon_i Y_{h_i}''\). Exact signs give \(\mathbb E\|S\|_2^2=1-o(1)\), \(\mathbb E e_S\le C e_Z+N^{-c_\zeta+o(1)}\), and \(\mathbb E\operatorname{tr}_a S^4\le C\). The fourth moment follows by the three sign pairings as in the actual random-sign homogenization theorem: same-index term ≤\(n^{-1}(4a)\mathbb E\operatorname{tr} (Y'')^2\), pair terms bounded by \(3\operatorname{tr}(\mathbb E (Y'')^2)^2\). By Paley-Zygmund and Markov, select one sample with \(\operatorname{tr}S^2\ge c>0\), \(\operatorname{tr}S^4\le C'\), and energy ≤\(C''e_Z+N^{-c_\zeta+o(1)}\).

Clip S by the fixed scalar 1-Lipschitz function \(f_M(s)=\max(-M,\min(M,s))\) for sufficiently large absolute M, and center \(T=f_M(S)-\operatorname{tr}f_M(S)I\). Since S is traceless, the normalized HS clipping-and-centering error is controlled by \(C'(\operatorname{tr}S^4)^{1/2}/M\). Choose M fixed so \(\|T\|_2\ge c'>0\), \(\|T\|_{op}\le2M\). The spectral divided-difference Lipschitz estimate shows \(e_T\le e_S\). No operator-Lipschitz assertion is needed, only ordinary HS commutators.

Use the SAME soft Q's second, subpower core from §1, of relative codim m/d=o(1) and eigenvalue lower \(N^{-o(1)}/d\). For a real orthonormal traceless Hermitian matrix basis in normalized trace on M_a, the full Casimir identity gives
\[
 \sum_{j=1}^{a^2-1}\|[M_j,T]\|_2^2=2a^2\|T\|_2^2.
\]
The omitted core-complement terms each ≤\(4\|T\|_{op}^2\) and there are o(a²) of them. Thus
\[
 e_T\ge\frac{N^{-o(1)}}{a^2-1}\big(2a^2\|T\|_2^2-o(a^2)\big)=N^{-o(1)}.
\]
Combined with the upper from (10), this proves uniformly over Z
\[
 \boxed{\inf_{\operatorname{tr}Z=0,\|Z\|_{2,a}=1}e_Z\ge N^{-o(1)}.}\tag{11}
\]
For complex Z apply the same bound to Hermitian real and imaginary parts; their commutator squared norms sum. This is the intrinsic mixed gap required by the weighted normalizer lemma. It is not inferred from self-orbit dispersion, and is proved here only under the exact matrix-factor and dimension hypothesis.

## 4. Endpoint and precise residual gaps

Apply the weighted factor lemma (91953562…) to the original Q and its original soft Hellinger rate, not to the coarse product law used for bootstrap. Equation (11) gives average squared product distance \(N^{-1+o(1)}\) under genuine winding labels. If the factor min(a,b) is polynomial and this rate is available for the calibrated Bott-test gates (or an averaged actual normalizer exclusion appropriate to the same genuine law), the tensor Bott arithmetic gives a contradiction. Averages may not be silently exchanged with a supremum over specific marks.

All arguments hold fiberwise on the good base packet if its exact factor identification and moment/Hellinger hypotheses are satisfied with common genuine labels. The actual endogenous V is presently only an approximate Lie support with weighted bracket leakage O(log^-.65), not an exact matrix factor. No rounding of that support follows from this theorem. The borderline a=N^{1/2+o(1)} lacks the strict power separation aε_c²=o(1); and if the true factor is larger than √N the argument does not automatically transfer to its commutant. These are explicit remaining risks, in addition to the actual approximate-algebra reconstruction. No full BGS result is claimed.
