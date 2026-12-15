# Two physical occupation profiles in the post-Heisenberg minor expansion

BGS-TRACE-754. Quantitative project proof, 15 December 2026. This is a signed truncation result for the physical numerator, not a value or a sign of the whole complement. The marked application retains the entire bosonic reciprocal.

## A1. Actual matrix, marked expansion and shells

Let \(U=KM,\ K=\exp(iN\tau A_N),\ \tau=10^{-80}\), and take the actual zero-character metaplectic \(M\), along all odd dimensions. Write \(\operatorname{tr}=\operatorname{Tr}/N\). Use up to \(N^{1/64}\) disjoint intervals partitioning the coordinate circle, and a second such partition independently, allowed to depend on \(N\). In each partition the grid sites are assigned by the selected endpoint convention (no site repeated). Write \(D_o(u),D_i(v)\) for diagonal matrices multiplying the grid sites by the indeterminates of the corresponding output or input interval of the **kick**. Set
\[
 B(u,v)=D_o(u)K D_i(v)M,\qquad
 D(z;u,v)=\det(I-zB(u,v)).
\]
For \(a\) a position site let \(D_{\hat a}\) be the principal determinant after deleting row and column \(a\) from \(I-zB\). For any polynomial \(F=D,D_{\hat a}\), a shell is the signed coefficient
\[
 f_{r,\mathbf n,\mathbf n'}=[z^r u^{\mathbf n}v^{\mathbf n'}]F .
\]
Thus for \(D\) it is the full sum
\[
 (-1)^r\!\!\sum_{\substack{|I|=|J|=r\\n_o(I)=\mathbf n,\ n_i(J)=\mathbf n'}}
             \det K_{I,J}\det M_{J,I},                                      \tag{1}
\]
and for \(D_{\hat a}\) add the restriction \(a\notin I\). This is Cauchy–Binet, not a positivity replacement. In particular with native Jacobi chain partitions \(n_o(I)=n_i(J)\) is necessary. For arbitrary intervals no such equality is assumed. The complementary-minor identity for a unitary \(W\) is
\(\det W_{I^c,J^c}=(-1)^{\sum I+\sum J}\det W\,\overline{\det W_{I,J}}\), as follows from Jacobi's inverse-minor identity. Applying it separately to \(K\) and \(M\) cancels both signs. The complementary summand, including its \((-1)^{N-r}\), is exactly \(\det(-U)\) times its conjugate. This takes \(\mathbf n\) and \(\mathbf n'\) to the respective interval capacity vectors minus these counts. On marked minors \(a\notin I\) becomes \(a\in I^c\). No phase-averaging step is present. For background on the unmarked identity see Waltner–Gnutzmann–Tanner–Richter, arXiv:1209.3131v2. Braun–Haake, arXiv:1206.4222v1, discusses the self-inversive secular polynomial in a different semiclassical approach. No diagonal or random-phase premise is used here.

For a consecutive union \(E\) of cells (wrap allowed) in either one of the two partitions, put \(\mu_{E,N}=\#\{a:a/N\in E\}/N\). Say a shell has discrepancy
\[
 d(f)=\max_{E}\left|\sum_{\ell\subset E} n_\ell-r\mu_{E,N}\right|
\]
with \(\mathbf n'\) used for input cells. Complementation preserves the discrepancy. All constants below are uniform in the intervals, phases and site \(a\).

**Extensive exclusion.** For every fixed \(\delta>0\) and every \(B_0>0\), for all sufficiently large odd \(N\),
\[
       \sum_{d(f)\ge\delta N}|f_{r,\mathbf n,\mathbf n'}|\le e^{-B_0N}.       \tag{2}
\]
The sum includes all ranks. Superexponential here means exactly these quantifiers, not a specified growing exponent.

**Sublinear exclusion.** With
\(\kappa_N=\sqrt{\log\log N/\log N}\)
there is a fixed \(C_0<\infty\) such that
\[
       \sum_{d(f)\ge C_0 N\kappa_N}|f_{r,\mathbf n,\mathbf n'}|
                    \le e^{-N\kappa_N}.                                  \tag{3}
\]
The conclusion is on the signed coefficient after the two occupation vectors and rank have been specified, not a sum of the moduli of individual minors.

For the literal plateau let \(h_j=[z^j]\det(I-zU)^{-1}\), \(h_j=0\) for \(j<0\). Then
\[
 (U^m)_{aa}=\sum_{r,\mathbf n,\mathbf n'}
                  (D_{\hat a})_{r,\mathbf n,\mathbf n'}\, h_{m-r}.         \tag{4}
\]
Therefore the discarded terms of (4), for \(0\le m\le 2N\), total at most \(e^{-cN\kappa_N}\) in absolute shell norm in (3), and at most \(e^{-B_0N}\) for any fixed \(B_0\) in (2). The proof of the required bound on \(h_j\) is below. This applies to \(p_m=\operatorname{Tr}U^m\) and \(z_m=p_m/N\), including the exact centered full mark \(z_m-\overline z_1 z_{m+1}\) and centered position marks \(N^{-1}(U^m)_{aa}-N^{-1}\overline{U_{aa}}\,z_{m+1}\). Deleting the same shells and all their cross terms from the canonical band \(V_N=\sum_m w(m/N)|z_m|^2\), \(w(t)=16(1-4|t-3/2|)_+^2\), costs \(e^{-c'N\kappa_N}\), respectively superexponentially little, since the total original amplitude is bounded by one and the clock count is \(O(N)\). In the adjacent TRACE-696 (G1) identity this estimates the full coherent term only, after passage to these marked traces; the subtracted transfer is not altered. This is not a partition of the bare primitive pairs into disjoint individual-minor events and does not determine the balanced coherent contribution.

## A2. A tilted determinant bound

Fix a real \(h\) and one interval union \(E\). Let \(B_h\) be \(B\) at arbitrary unit-modulus phases, with exactly one multiplier (on the selected shore) also multiplied by
\(\exp(hQ_{E,N})\), \(Q_{E,N}=1_E-\mu_{E,N}\). The following statements allow an extra output factor \(I+(t-1)|a\rangle\langle a|\) with \(|t|=1\). Its coefficient of \(t^0\) in the determinant is the deleted determinant. Thus no lower singular-value estimate for a compression is needed. The eigenvalues of \(B_h\) counted with multiplicity are \(\lambda_\ell\), with
\(e^{-|h|}\le|\lambda_\ell|\le e^{|h|}\) and \(\sum\log|\lambda_\ell|=0\).
We will prove
\[
 \sup_{|z|=1}\frac1N\log|\det(I-zB_h)|\le C_h\kappa_N.                    \tag{5}
\]
Taking joint Fourier coefficients of the polynomial in \(z\), the interval phases, and if needed \(t\), gives
\[
 \left| f_{r,\mathbf n,\mathbf n'} \right|
 \le \exp\left(C_h N\kappa_N-h\left(\sum_{\ell\subset E}n_\ell
                                              -r\mu_{E,N}\right)\right).
\]
Choose the detecting shore, interval, and sign for each coefficient separately. There are at most \((N+1)^{1+2N^{1/64}}=e^{o(N\kappa_N)}\) coefficients. This proves (3) by taking \(h=\pm1\), and (2) by choosing \(|h|\delta>B_0+1\) fixed before \(N\) grows. Only the qualitative \(o(1)\) version of (5) for each fixed \(h\) is needed in (2).

The short bound of TRACE-113, \(|p_j|\le C b_*^j,\ 1<b_*<\sqrt{3+2\sqrt2}\), implies, with \(J=\lfloor.004\log N\rfloor\) and \(\rho=\exp(-4\log J/J)\),
\[
  \sup_{|z|=\rho}\log|\det(I-zU)^{-1}|
  \le \sum_{1\le j<J} C b_*^j/j + N\sum_{j\ge J}\rho^j/j
  \ll N^{.01}+N J^{-4}.
\]
Indeed \(J(1-\rho)\to\infty\). Cauchy now gives \(\log^+|h_j|=O(N\log\log N/\log N)=o(N\kappa_N)\) uniformly up to \(j=2N\), as used in (4).

## A3. Concrete packet transfer for the tilted products

Use the physical basis and ordinary midpoint signs of TRACE-747 §§1–2 and TRACE-749 (immediately before (Z0)). Denote the bare packet-center map by \(L_0=S^{-1}\), and the physical one by \(F=C L_0\), where \(C\) is the time-\(\tau\) canonical kick. The input multiplier samples \(L_0 F^b x\) and the output multiplier samples \(F^{b+1}x\) on step \(b\). In particular the real centered test on the classical torus is
\[
 Q(x)=1_E(q(L_0 x))-|E|
 \quad\text{or}\quad Q(x)=1_E(q(F x))-|E|,
\]
and \(\int Q\,dx=0\). The grid discrepancy of a single interval from its area is \(O(1/N)\). Here \(q\) denotes the position coordinate. The real magnitudes below are independent of all the other phases, even when the two partitions differ.

Take \(L=\lfloor c_h\log N\rfloor\) with \(c_h>0\) sufficiently small. The unit packets \(v_x\), indexed by the \(N\)-grid of positions and momenta, have \(N^{-2}\sum |v_x\rangle\langle v_x|=I/N\). Equivalently one may use the tent packets of TRACE-393 §2, which have the same \(O(1/\sqrt N)\) initial errors on the two Weyl generators and the same exact tight resolution. Couple the grid to area by jittering each grid point \(x\) uniformly within its grid square, writing \(y\) for the result. By TRACE-749's packet propagation, \(U^j v_x\) and \(MU^j v_x\) have Weyl-generator errors at their centers at most \(C8^{j+1}/\sqrt N\) up to \(L\). The displacement in each center due to the jitter is \(O(6^{j+1}/N)\). Ignore the optional rank-one mark for now.

Outside an area \(O(L N^{1/64} N^{-1/16})\), all the input and output positions for \(y\) to time \(L\) stay at distance \(>2N^{-1/16}\) from their corresponding cell boundaries, by area invariance and a union bound. On this good set each conjugated multiplier acts on \(v_x\) as its scalar at the classical trajectory of \(y\), to vector-norm error at most \(C_h N^{1/16}8^{L+1}/\sqrt N\). In fact on any site outside the correct interval the position Weyl eigenvalue differs from the central one by \(\gg N^{-1/16}\), so the total norm there is bounded by generator error divided by this separation. The same holds for adjoint multipliers. Conjugation is by \(U^{b+1}\) or \(MU^b\) according to the shore.

In \(T_j=U^{-j}B_h^j\) the exact product therefore has these conjugates, with the latest step leftmost and output left of input. Telescoping costs \(O_h(L e^{C_h L})\) times the one-factor error, also for the product \(T_L^*T_L\); no approximation to an individual long-time matrix kernel is used. On good points
\[
 \|(T_L^*T_L-e^{2h S_L Q(y)})v_x\|
       \ll_h L e^{C_h L}(N^{-7/16}+N^{-1}),\qquad
 S_L Q=\sum_{b=0}^{L-1}Q\circ F^b,
\]
where the extra \(N^{-1}\) accounts for centering and the growth of \(8^L\) is absorbed into \(C_h\). On bad points the trivial bound is \(2e^{C_hL}\). Hence for some \(\eta>0\), decreasing \(c_h\) as needed, the empirical law of eigenvalues \(s_j\) of \(T_L^*T_L\) couples to \(e^{2hS_LQ(y)}\) with mean absolute error \(O_h(N^{-\eta})\): sample \(j\) with conditional probability \(|\langle v_x,w_j\rangle|^2\) in a spectral basis, and apply Cauchy conditional on \(x,y\). Both arguments lie in \([e^{-2|h|L},e^{2|h|L}]\). On this interval \(u^{M/(2L)}\) for \(1\le M\le 2L\), and \(\log^+ u\), have Lipschitz constants at most \(e^{2|h|L}\). Choosing \(c_h\) smaller in advance thus gives
\[
 \frac1N\sum_{j=1}^N \sigma_j(B_h^L)^{M/L}
  =\int e^{h(M/L)S_LQ}\,dx+O_h(N^{-\eta'}),\qquad 1\le M\le2L.           \tag{6}
\]
Likewise the mean of \(L^{-1}\log^+\sigma_j(B_h^L)\) equals
\(\int(h S_LQ/L)_+\,dx+O_h(N^{-\eta'})\). The optional extra output phase changes the \(L\)-th power by rank at most \(L\) and its squared singular matrix by at most \(2L\). Interlacing or a direct normalized HS estimate preserves the stated power errors after decreasing \(c_h\) once more.

We also have
\[
      |\operatorname{tr} B_h^j|\le C_h N^{-\eta'},\qquad 1\le j\le L.       \tag{7}
\]
Indeed on good packets the matrix element is the one for \(U^j\) multiplied by a scalar of modulus \(\le e^{|h|j}\) up to the same power error. If \(F^j y\) is separated from \(y\) by \(>2N^{-1/16}\), the two Weyl generators give overlap \(O(8^{j+1}N^{-7/16})\), using the jitter estimate. For closer centers the area is \(O(36^jN^{-1/16})\): on a bounded lift count \(O(36^j)\) possible deck translates by the Lipschitz bound, and for each translate and fixed stable coordinate use \(\partial_u[(F^j y-y)_u]\ge5^j-1\) in the expanding-first eigenbasis from the cone bound of TRACE-749 §§F2–F4. The thin-strip estimate on each slice suffices; no Jacobian change in both coordinates is needed. Multiply the bad area by \(e^{|h|j}\) and take \(c_h\) small. The output mark costs \(O(j e^{C_h j}/N)\) in normalized trace by rank. All finitely many requirements on \(c_h\) have the form \(C_h c_h\) less than a fixed positive exponent, so they are simultaneous.

## A4. Independent qualitative argument for (2)

The sorted vectors \((\log|\lambda_\ell|)\) and \((L^{-1}\log\sigma_\ell(B_h^L))\) satisfy additive majorization, with the former majorized by the latter. Indeed the product of the largest \(j\) eigenvalue moduli of the power is bounded by the norm of its \(j\)-th exterior power, the product of its \(j\) largest singular values. Equality for \(j=N\) follows by the determinant. The positive-part sum and the convex exponential sum inherit the comparison (e.g. integrate the positive-part inequalities). Thus the mean \(\log^+|\lambda|\) tends to zero by the preceding singular comparison and ergodicity of \(F\) for area. This is uniform in \(E\) since the family of all intervals is compact in \(L^1\) after taking the closure and the averaging operator is an \(L^1\)-contraction. The absolute mean also tends to zero by the determinant modulus. Any subsequential weak limit of the eigenvalue law is supported on the unit circle, and (7) gives zero positive Fourier moments, so the limit is Haar. For the upper determinant bound, truncate \(\log|1-z\lambda|\) from below at \(-R_0\), use compactness of \(z\) and of the fixed annulus to pass to Haar, then send \(R_0\) to infinity. Its Haar integral is zero. This proves (5) with \(o_h(1)\), enough for (2), independently of the quantitative concentration step.

## A5. A bounded-interval exponential moment without a smooth-indicator premise

For either \(Q\) in A3, uniformly over intervals \(E\), we have
\[
  \log\int e^{v S_L Q}\,dx \le C(|v|+L v^2)
      \qquad(|v|\log^3(2L)\le c).                                        \tag{8}
\]
Here is a direct proof. A change of sign can be absorbed at the outset by using the upper approximation for \(-Q\). Use the mixing finite Markov coding of the literal toral map \(F\), with area lifted as the Gibbs measure of the Hölder unstable geometric potential, as in TRACE-393 §4, physical_primitive_diagonal_phase_modulus_joint_20261208.md §3. The relative word mixing input is the one proved in physical_native_dense_phase_joint_bootstrap.md, paragraph beginning “We use the stationary **relative** mixing estimate”. More explicitly, on the two-sided coding, conditional on all symbols through date \(a\), a nonnegative function \(g\) on a later finite word beginning at \(a+1+b\) satisfies
\[
   \left|\mathbb E(g\mid\mathcal F_a)-\mathbb E g\right|
       \le C\rho^b \mathbb E g,\qquad b\ge0,\quad 0<\rho<1.                \tag{9}
\]
For \(b=0\) the needed adjacent upper bound is the Gibbs cylinder inequality \(\nu([AB])\le C\nu([A])\nu([B])\), immediate for admissible concatenations by evaluating both Gibbs sums on the same path and automatic otherwise. For \(b\ge1\) transfer an arbitrary past word \(A\) by its own length with the normalized future Hölder potential. Its resulting density divided by \(\nu([A])\) has uniformly bounded Hölder norm: use Gibbs comparison and the bounded geometric sum of the variations of the potential in a common continuation; admissibility of the next letter is a cylinder condition. The mixing transfer gap gives \(1+O(\rho^b)\) in sup norm after \(b\) more steps. Integration on each later word, positive summation, and martingale convergence in the growing past yield (9). For signed \(g\), replace the last expectation by \(\mathbb E|g|\).

On the symbolic space let \(g_d\) be the supremum of \(Q\) within each word on dates \([-d,d]\). Then \(g_d\ge Q\) and \(\mathbb E(g_d-Q)\le Ce^{-c_1d}\). In fact the physical image diameter of a radius-\(d\) cylinder decays exponentially by hyperbolicity; a nonzero difference requires the position under the fixed smooth map \(L_0\) or \(F\) to be within that scale of one of two endpoints. Area invariance gives the estimate uniformly. Put \(g_{-1}=0,\ f_d=g_d-g_{d-1}-\mathbb E(g_d-g_{d-1})\), so \(\|f_d\|_\infty\le C\) and \(\mathbb E|f_d|\le Ce^{-c_1d}\), also for \(d=0\) after enlarging \(C\). Choose \(d_*\le C_*\log(2L)\) with \(L\mathbb E(g_{d_*}-Q)\le1\). Pointwise \(S_L Q\le1+\sum_{d=0}^{d_*} S_L f_d\).

Fix \(d\) and split the dates into residues modulo \(D=2d+1\). For one residue write \(Z_i=f_d\circ\sigma^{a+iD}\), \(i\in\mathbb Z\), and \(\mathcal G_i=\mathcal F_{a+iD+d}\). By (9), for \(k\ge1\),
\[
 \|\mathbb E(Z_{i+k}\mid\mathcal G_i)\|_\infty
        \le Ce^{-c_1d}\rho^{(k-1)D},\qquad
 \|\mathbb E(Z_i^2\mid\mathcal G_{i-1})\|_\infty \le Ce^{-c_1d}.
\]
Thus \(H_i=\sum_{k\ge1}\mathbb E(Z_{i+k}\mid\mathcal G_i)\) has sup norm \(O(e^{-c_1d})\); \(X_i=Z_i+H_i-H_{i-1}\) is a martingale difference, bounded by a fixed constant with conditional variance \(O(e^{-c_1d})\). For \(|u|\le1\) the scalar Taylor inequality for \(e^{u X_i}\), followed by conditional expectation, gives \(\mathbb E(e^{u X_i}\mid\mathcal G_{i-1})\le\exp(Cu^2 e^{-c_1d})\). Iteration with the endpoint cost \(2|u|\sup_i\|H_i\|_\infty\) bounds the logarithm of the exponential moment of the sum of any \(n\) successive \(Z_i\)'s by \(C e^{-c_1d}(|u|+nu^2)\).

Hölder over the \(D\) residues at \(u=Dv'\), including empty residues if necessary, now gives
\[
 \log\mathbb E e^{v' S_L f_d}\le C e^{-c_1d}\big(D|v'|+LD(v')^2\big),
              \qquad D|v'|\le1.
\]
Use Hölder over \(0\le d\le d_*\) with weights \(\alpha_d=(d+1)^{-2}/\sum_{j=0}^{d_*}(j+1)^{-2}\) and \(v'=v/\alpha_d\). The restriction in (8) ensures \(D|v|/\alpha_d\le1\) for each term. The sums of \(D e^{-c_1d}\) and \(D e^{-c_1d}/\alpha_d\) are bounded uniformly in \(d_*\). Including the initial \(v\) cost proves (8). No uniform sup-norm approximation to the discontinuous \(Q\) was used.

## A6. Radial and angular recombination

Take \(M_*=\lceil\sqrt{L\log L}\rceil\), so \(M_*\le L\) eventually. By A4, (6), and (8) with \(v=hM_*/L\), the actual eigenvalues satisfy
\[
       N^{-1}\sum_\ell |\lambda_\ell|^{M_*}
          \le L^{C_h}.
\]
Take \(b=C'_h\sqrt{\log L/L}\) with \(C'_h>C_h+5\). For \(|z|=1\), on \(|\lambda|\le e^b\),
\[
  |1-z\lambda|\le e^b |1-e^{-2b}z\lambda|
\]
by squaring. Expand the logarithm of the last factor through degree \(M_*\), with tail \(\le e^{-b M_*}/(M_*(1-e^{-b}))\). On \(|\lambda|>e^b\) the original log is bounded above by \(\log(1+e^{|h|})\), and for \(0\le j\le M_*\),
\[
       e^{-2bj}|\lambda|^j\le e^{-b(M_*+j)}|\lambda|^{M_*}.
\]
Thus replacing the good-root polynomial sum by the full trace moments costs at most \(C_h(1+\log M_*)e^{-bM_*}L^{C_h}\) in normalized mean, also covering the original bad-root upper cost. By (7) the resulting polynomial has normalized absolute value \(O_h((1+\log M_*)N^{-\eta'})\). This proves (5), since \(b=O_h(\kappa_N)\). The logarithmic zeros at a boundary root only improve an upper bound.

## Limits of this estimate

At \(m\in[5N/4,7N/4]\) the \(h_{m-r}\) in (4) still have indices at least \(N/4\). Complementation in (1) does not identify a bosonic coefficient with a complementary one. For a common fugacity in both determinant and reciprocal, \(D H=1\) kills the unmarked convolution at each nonzero occupation vector, but a derivative of \(D\) alone leaves a factor of the fermionic count. In an exact total-occupation shell \(\mathbf n\), the derivative of \(H\) contributes the factor \(\mathbf n-\mathbf a\) when the fermionic count is \(\mathbf a\). Adding the two derivatives recovers only \(\mathbf n[D H]_{\mathbf n}=0\). There is no bound here on the remaining balanced signed convolution at order \(N^{-2}\) summed over the band. In particular these results neither establish nor contradict the required negative distinct-primitive complement.
