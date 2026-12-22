# A lower bound for the far-contact renewal remainder of the canonical form factor

**Claim:** BGS-TRACE-1012.

The exact anchors are [FM-001](fixed_model_symmetry_theorem.md), [TRACE-433](physical_native_coordinate_single_state_bridge.md) and [TRACE-1005](native_projective_phase_independence.md). TRACE-1005 is used only for the simple spectrum and not for a spacing estimate.

**Scope and prerequisites.** The proof uses FM-001 (the fixed literal map), TRACE-433 (the native short-power entry estimate), and TRACE-1005 (simple native eigenphases). It does not use a surrogate spectrum or a random-matrix comparison.

Let \(N=41^n\) and let \(U_N\) be the fixed literal zero-character quantization at \(\tau=10^{-80}\). Put \(V=\operatorname{Ad}_{U_N}\otimes I\) in the two-arm Liouville space, so the second arm does not evolve. Write \(D_\times\) for the diagonal position projector onto \((x,y;y,x)\). Let \(\Pi\) average the simultaneous translations of all four positions by \(d\in(N/41)\mathbf Z_N\), and set \(P=D_\times(I-\Pi)\). Since translations preserve the crossed support, \(P\) is orthogonal and has rank \(d_N=(40/41)N^2\). The weight is \(w(t)=(4-16|t-3/2|)_+^2\).

For a compressed spectral measure \(M(S)=P E_V(S)P\) on \(\operatorname{ran}P\), angular phases are in \(\mathbf R/(2\pi\mathbf Z)\); \(M\) is a positive operator-valued measure, not a projection-valued measure. Write
\[
B=M(\{0\}),\quad B_{\mathrm f}=M(\{|\theta|_{\mathbb T}\geq\Delta_N\}),
\quad B_{\mathrm n}=M(\{0<|\theta|_{\mathbb T}<\Delta_N\}).
\]
Thus \(B+B_{\mathrm f}+B_{\mathrm n}=I_P\). Set \(L_N=\lfloor\log N/(4\log 200)\rfloor\), choose \(K_N\to\infty\) with \(K_N=o(L_N)\), and let \(\Delta_N=o(L_N^{-1})\) and \(N L_N\Delta_N^2\to\infty\). For example \(\Delta_N=N^{-1/2}\) and \(K_N=\lfloor\sqrt{L_N}\rfloor\) suffice. Define on the unit disk
\[
 C_{\mathrm f,K}(z)
 =I_P+\sum_{r>K_N}z^r\left(B+\int_{|\theta|\geq\Delta_N} e^{ir\theta}\,M(d\theta)\right),
 \qquad
 H_{\mathrm f,K}(z)=I_P-C_{\mathrm f,K}(z)^{-1}.
\]
This is a selection of *contacts*, before forming any inverse. It is not selection by the resulting first-return length. The geometric series of \(H_{\mathrm f,K}\), whose constant term vanishes, identifies \(C_{\mathrm f,K}-I_P-H_{\mathrm f,K}\) with the sum of all return powers of degrees at least two. Each coefficient contains finitely many actual contact words. In those words all contacts have length greater than \(K_N\) and are either stationary or far in the displayed sense. In particular this grouping retains any number of far contacts and does not assume the selected words are individually nonnegative.

The canonical normalization is exact. Before subtracting simultaneous translations, the crossed diagonal matrix element at \((x,y;y,x)\) of \(V^m\) is \((U_N^m)_{xx}\overline{(U_N^m)_{yy}}\). Each nonidentity simultaneous translation has zero trace against \(D_\times V^m\): the spectator Liouville arm is unchanged by \(V^m\), whereas the translation moves both spectator coordinates. The only surviving group term in \(\Pi\) is therefore its identity coefficient \(1/41\). It follows that
\[
  \operatorname{Tr}(P V^m)=\frac{40}{41}\,|\operatorname{Tr}(U_N^m)|^2,
  \qquad
  \frac1{d_N}\sum_{m\ge1}w(m/N)\operatorname{Tr}(PV^m)=V_N
\]
with \(V_N=\sum_{m\ge1} w(m/N)|\operatorname{Tr}(U_N^m)/N|^2\). The same spectator argument for the stationary spectral projection, together with the \(N\) zero-gap eigenbasis vectors guaranteed by simple eigenphases, gives \(\operatorname{Tr}B=d_N/N\). Equivalently, average the exact trace identity over all nonnegative times and use the mean ergodic theorem in finite dimension.

**Theorem.** With the preceding definitions,
\[
 R_{\mathrm f,K}(N):=\frac1{d_N}\sum_m w(m/N)\,
 \operatorname{Tr}[z^m](C_{\mathrm f,K}-I_P-H_{\mathrm f,K})
 \quad\text{satisfies}\quad
 \liminf_{N=41^n\to\infty}R_{\mathrm f,K}(N)\ >\ 0.8886.
\]
All traces in this formula are real in the time domain: simultaneous adjoint on the two arms is antiunitary, commutes with \(V\), preserves \(P\), and reverses the angular sign in the even spectral selections. The theorem concerns the stated part of the unweighted canonical renewal expansion; it does not lower-bound its complement or the full canonical statistic.

### Arc mass and uniform accretivity

Before compression to \(\operatorname{ran}P\), the crossed position block of \(V^r\) is diagonal with entries \((U_N^r)_{xx}\overline{(U_N^r)_{yy}}\). The native short-power bound gives
\[
 \sum_{1\leq r\leq L_N}\|PV^rP\|=O(N^{-1/2}).
\]
Use the positive Fejér kernel \(F_L(\varphi)=(L+1)^{-1}|\sum_{j=0}^L e^{ij\varphi}|^2\), of angular mean one. Its integral against \(M\), after any angular shift, is \(I_P+O(N^{-1/2})\) in operator norm by the preceding Fourier bound. On \(|\varphi|\leq 1/(L+1)\) the sine quotient gives \(F_L(\varphi)\geq c(L+1)\) for an absolute \(c>0\). Positivity therefore implies \(\|M(I)\|\leq C/L_N\) on every such arc. In particular both \(\|B\|\) and \(\|B_{\mathrm n}\|\) are \(O(1/L_N)\). Summing arcs of that length in the far region gives
\[
 \left\|\int_{|\theta|\geq\Delta_N}|\theta|_{\mathbb T}^{-2}\,M(d\theta)\right\|
 \leq C\big((L_N\Delta_N^2)^{-1}+L_N\big).                    \tag{1}
\]
There is no uniform microscopic eigenphase counting assumption in this estimate.

Before deleting the contact prefix, the exact selected contact function \(C_{\mathrm f}\) satisfies
\[
 C_{\mathrm f}(z)=\frac{B}{1-z}+\int_{\mathrm f}
 (1-ze^{i\theta})^{-1}M(d\theta)+B_{\mathrm n},
\qquad \operatorname{Re}C_{\mathrm f}(z)\succeq(I_P+B_{\mathrm n})/2.
\]
The deleted contact coefficient at any \(r\leq K_N\) is \(PV^rP-\int_{\mathrm n}e^{ir\theta}M(d\theta)\). Thus its entire prefix has norm \(O(N^{-1/2}+K_N/L_N)\) uniformly on the disk. In particular after deletion the inverse remains uniformly bounded, and the difference of the two first-return functions is \(O(N^{-1/2}+K_N/L_N)\). For an accretive \(C\) with \(C+C^\ast\succeq I_P\), the identity
\[
 I_P-(I_P-C^{-1})^\ast(I_P-C^{-1})
 =C^{-\ast}(C+C^\ast-I_P)C^{-1}
\]
gives the Schur bound. We use it for the uncut function and for the static comparison below; the cut function need only have uniformly bounded inverse.

### Transfer of the far spectral contacts

Set
\[
 A=I_P-\tfrac12 B_{\mathrm f}+\tfrac i2\int_{\mathrm f}
 \cot(\theta/2)\,M(d\theta),\qquad C_{\mathrm e}(z)=A+\frac{zB}{1-z}.
\]
This is the actual far resolvent evaluated at \(z=1\), with the stationary pole unchanged. In general \(A\) is nonnormal and its skew part need not have bounded norm. The relation \(A+A^\ast-B=I_P+B_{\mathrm n}\) nevertheless gives accretivity and makes \(H_{\mathrm e}=I_P-C_{\mathrm e}^{-1}\) Schur. For \(|1-z|\leq c\Delta_N\), exact subtraction of the scalar resolvents, followed by (1), bounds the transfer by
\[
 \|C_{\mathrm f}(z)-C_{\mathrm e}(z)\|
 \leq C|1-z|\big((L_N\Delta_N^2)^{-1}+L_N\big).
\]
Here positivity of the compressed measure bounds the integral by the corresponding positive weighted operator, with no elementwise exchange of matrix phases.

Put \(\eta_N=(N L_N\Delta_N^2)^{-1}+L_N/N=o(1)\) and \(a_N=\eta_N^{-1/2}\). On \(|\arg z|\leq a_N/N\), at radii tending to one with \(1-|z|\leq a_N/N\), this gives \(O(a_N\eta_N)\) after taking inverses. This arc lies within the scalar subtraction regime because \(a_N/(N\Delta_N)\leq\sqrt{L_N/N}\). Write \(F_N(\alpha)=\sum_m w(m/N)e^{-im\alpha}\). Twice finite differencing yields
\[
 |F_N(\alpha)|\leq C N(1+N|\alpha|_{\mathbb T})^{-2}.
\]
Its normalized circle integral is bounded, and the integral outside \(|\alpha|\leq a_N/N\) is \(O(a_N^{-1})\). Pair the analytic coefficients radially with that original tent, then let the radius tend to one in the finite band. The Schur bounds and the exact prefix bound give
\[
 \frac1{d_N}\sum_m w(m/N)\operatorname{Tr}[z^m]
   (H_{\mathrm f,K}-H_{\mathrm e})=O(K_N/L_N+N^{-1/2}+\sqrt{\eta_N}).
                                                               \tag{2}
\]
We do not expand \(H_{\mathrm e}\) into all returns: its constant coefficient need not vanish. Only its linear weighted band is used in (2).

Using the stationary trace \(\operatorname{Tr}B=d_N/N\) proved above, the raw stationary band is \(N^{-1}\sum_m w(m/N)\). The far contact band is \(O(\eta_N)\) after normalization by \(d_N\), by (1) and the tent tail; the weights vanish on the deleted prefix. Consequently the selected multiple band is
\[
 R_{\mathrm f,K}(N)=\frac1N\sum_m w(m/N)
                 -\frac1{d_N}\sum_m w(m/N)\operatorname{Tr}[z^m]H_{\mathrm e}
                 +o(1).                                      \tag{3}
\]

### A noncommuting defect estimate

Put \(X=A^{-1}B^{1/2}\), \(Y=B^{1/2}A^{-1}\), \(S=I_P-B^{1/2}A^{-1}B^{1/2}\); these are internal operators, not a historical terminal. Direct multiplication, with the order of factors unchanged, gives
\[
 I_P-S^\ast S=B^{1/2}A^{-\ast}(A+A^\ast-B)A^{-1}B^{1/2}\succeq X^\ast X,
\quad
 I_P-SS^\ast\succeq YY^\ast.
\]
Thus \(S\) is a contraction. Factoring \(C_{\mathrm e}=[A-z(A-B)]/(1-z)\) at zero gives
\([z^m]H_{\mathrm e}=X S^{m-1}Y\) for \(m\geq1\). Splitting the power at each \(r=0,\ldots,m-1\), applying Hilbert–Schmidt Cauchy–Schwarz, and summing yields
\[
 m|\operatorname{Tr}(X S^{m-1}Y)|
 \leq\Big(\sum_{r<m}\|XS^r\|_2^2\Big)^{1/2}
      \Big(\sum_{r<m}\|S^rY\|_2^2\Big)^{1/2}
 \leq d_N .
\]
The two sums telescope by the two different ordered defect inequalities; each is bounded by \(d_N-\|S^m\|_2^2\). No relation \(Y=X^\ast\) or commutation of \(A\) with \(B\) is needed.

Both Hilbert--Schmidt sums in the preceding Cauchy--Schwarz estimate are bounded by the same trace defect \(d_N-\|S^m\|_2^2\). That defect can be retained. Write \(Z=B^{1/2}A^{-1}B^{1/2}\), so \(S=I-Z\), \(\|Z\|\leq2\|B\|=o(1)\), and \(\|Z\|_1\leq 2\operatorname{Tr}B=2d_N/N\). The convergent determinant logarithm series gives
\[
 -\log|\det S|\leq\frac{2d_N}{N(1-2\|B\|)}.
\]
The arithmetic--geometric mean inequality for the squared singular values of \(S^m\) then yields
\[
 \frac{\|S^m\|_2^2}{d_N}\geq |\det S|^{2m/d_N}
 \geq \exp\!\left[-\frac{4m}{N(1-2\|B\|)}\right].
\]
The two-sided trace estimate and (3) consequently give
\[
 \liminf R_{\mathrm f,K}(N)
 \geq \frac83-\int\frac{w(t)}t\,dt
                 +\int \frac{w(t)e^{-4t}}t\,dt .
\]
For \(s=t-3/2\) in the tent, the even moments after normalizing \(w\,dt\) to probability are
\(\mathbb E[(s/(3/2))^{2j}]=6/[36^j(2j+1)(2j+2)(2j+3)]\).
Bounding the positive reciprocal series after degree four by the geometric tail of ratio \(1/36\) gives the upper bound \(1.782755709\) on the first integral. For the second, \(f(t)=e^{-4t}/t=\int_4^\infty e^{-u t}du\) is completely monotone. Hence its symmetric average is bounded below by \(f(3/2)+s^2 f''(3/2)/2\), from \(\cosh(us)\geq1+(us)^2/2\). With \(\mathbb E[s^2]=1/160\) and the directed bound \(\displaystyle e^6\leq\sum_{j=0}^{45}6^j/j!+(6^{46}/46!)\,47/41<40343/100\) (the second inequality is rational), this gives the lower bound \(0.004712675\) on the second integral. The resulting directed lower bound exceeds \(0.8886\). The weaker rational \(464/525\) follows already by omitting the determinant term and using \(\int w(t)/t\,dt\leq312/175\).

With the common cutoff, the all-contact multi-return part (not including its separate first-return term) differs from this selected sum by precisely the words with at least one true nonzero near spectral contact. Deletion of the short prefix in the **all-contact** expansion changes its multi-return band by \(o(1)\): the direct contact difference is a polynomial supported at \(m\le K_N\), outside the tent, and the difference of the two uniformly accretive inverses is \(O(N^{-1/2})\) in disk supremum norm by the short-power sum and the resolvent identity. The radial tent pairing has bounded \(L^1\) norm. Thus the near-containing terms, and separately the canonical first-return term, remain part of the uncut comparison. The near-containing terms may cancel all of the selected lower bound. In particular the theorem does not determine the sign of the full multi-return correction, the limit of \(V_N\), or any Sine₂ law.
