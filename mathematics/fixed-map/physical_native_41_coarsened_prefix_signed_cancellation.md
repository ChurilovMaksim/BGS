# Exact coarsened prefix scattering and cancellation across nested prefixes

**Registry anchor:** `BGS-TRACE-818`.

This companion to [the fine-prefix Bessel formula](physical_native_41_full_prefix_bessel.md) concerns the same six isolated native Cartan ports, the literal zero-character operator \(U_N=e^{iN\tau A_N}M_N\) with \(\tau=10^{-80}\), and rare clocks \(m=kT\) for fixed \(k\in\mathbb N_{>0}\). All within-level insertions and all support cardinalities are retained inside the chosen prefix. The controls below are signed traces of these selected original words, not of the entire unitary or form factor.

Let \(p=41\), \(N=p^{2h}\), \(P=p^{h-1}\), \(Q=5p^h\), \(T=PQ=5p^{2h-1}\). At depth \(c\ge0\), put
\[
 q=h-c,\quad Q_c=5p^q,\quad P_c=p^{h+c-1},\quad
 L=p^{2c},\quad a=P_c/L=p^{h-c-1}.
\]
Within one port, a prefix is the set \(r_t=r_0+Q_ct\), \(0\le t<P_c\), \(0\le r_0<Q_c\). Each native row has one omitted digit modulo \(p^2\); other prefixes are called good. In the statements involving an asymptotic fixed \(c\), the exact reduction below applies for all sufficiently large \(h\).

**Theorem.** For each fixed \(c\), each of the six rows, and its coefficient modulus \(|C_0|\), put \(\alpha=\tau N|C_0|/5\). The good-prefix average of the phase-unwound \(P_c^{-1}\operatorname{Tr}\) of the physical compressed return is
\[
 J_0(2kQ\sin\alpha)+o(1)
 \qquad(h\longrightarrow\infty),
\]
on the entire even-dimensional tower \(N=p^{2h}\). The conditional weak-angle estimate below is uniform in growing \(c\) only in the stated shrinking window. For any two fixed depths \(c_1<c_2\), the normalized signed sum of original paths that cross the \(c_1\) prefix division but stay within one good \(c_2\) prefix and its selected port is \(o(1)\). A prefix-average, not a uniform per-prefix trace estimate, is asserted near \(|\sin\alpha|=1\).

## 1. Physical Gaussian coarsening

The six rows, with a forward ket shift/modulation \((u,v)\) and the adjoint antipode, are:
\[
\begin{array}{c|c|c|c|c|c}
r_0\bmod41&\text{port}&(u,v)\bmod41&4000c_{\rm raw}&x\mapsto x+u\bmod41&
\text{omitted }b,\ r_0\equiv r_*+41b\\\hline
24&5&(34,40)&10i&26\mapsto19&30\\
24&7&(34,40)&10i&22\mapsto15&30\\
29&1&(3,18)&5i&33\mapsto36&28\\
29&4&(3,18)&5i&5\mapsto8&28\\
30&1&(30,16)&-5i&2\mapsto32&7\\
30&4&(30,16)&-5i&9\mapsto39&7
\end{array}
\]
The complete incident-root check is the same as in the fine-prefix formula: for any pair of phase indices in the indicated residue, including equal indices, exactly these two mutually adjoint simple roots touch the indicated port, and no other root touches it. All phases are primitive; old annuli are absent. Distinct phase residues are disjoint, and the two ports sharing a residue give distinct reducing components inside the compression. No port reduces the full matrix by this argument.

Use \(\lambda=3+2\sqrt2\), \(\sqrt2\equiv17\bmod p\), and \(\eta=p^{-1}\log(\lambda^5)\in\mathbb Z_p^\times\). Let \(x_*\) be the forward stationary root for source and target both \(r_0\), \(y_*=x_*+u\), and \(\ell(x)\) the actual Cartan orbit index. On the chosen branch
\[
 \ell(x)-\ell(x_*)=\frac{5}{p\eta}\log(x/x_*).
\]
Here the index difference is read in its principal \(p\)-component; the residue modulo five is unchanged on that branch. Measured in the exponent with denominator \(N\), the base action has derivative \(v+r_0/(\eta y)-r_0/(\eta x)\) and at \(x_*\) second derivative \(K=(r_0/\eta)(x_*^{-2}-y_*^{-2})\), a unit. For target \(r_i\) and source \(r_j\), perturbation of the derivative at \(x_*\) is \(p^q B\), where \(B=5i/(\eta y_*)-5j/(\eta x_*)\). The continued root \(X\) satisfies \(X=x_*-p^qB/K\bmod p^{2q}\). The exact simple-root evaluation at even exponent uses \(x=x_h+p^h z\): the linear top sum vanishes away from the stationary residue and gives \(p^h/T\) times the stationary phase. For \(3q\ge2h\), Taylor expansion about \(x_*\) shows that the phase ratio relative to that fixed anchor is exactly
\[
 e_L\!\left(-B^2/(2K)\right),\qquad e_L(t)=\exp(2\pi it/L).
\]
Indeed the exponent change modulo \(p^{2h}\) is \(K(X-x_*)^2/2+p^qB(X-x_*)=-p^{2q}B^2/(2K)\). Every higher log term has valuation at least \(3q\): \(jq-v_p(j)\ge3q\) for \(j\ge3\), \(q\ge1\). This is an exact Gaussian phase, not a semiclassical remainder estimate.

Set \(d=\ell(y_*)-\ell(x_*)\), \(w_i=e_{P_c}(di)\), and let \(C_0\) be the forward coefficient times the anchor phase. The common diagonal gauge from the fine prefix gives the forward matrix
\[
  \frac{N\tau\sqrt N}{T}\,C_0 w_i W_{i\bmod L,j\bmod L},
 \qquad W_{ij}=e_L\!\left(-\frac{(5i/(\eta y_*)-5j/(\eta x_*))^2}{2K}\right).
\]
Its reverse is the adjoint. The subspace \(H_0\) of \(L\)-periodic vectors in \(\mathbb C^{P_c}\) and \(H_1=wH_0\) are orthogonal whenever \(d\) is a unit and \(a>1\). Moreover \(W/\sqrt L\) is unitary: diagonal chirps multiply the primitive Fourier matrix with mixed coefficient \(25/(\eta^2 x_* y_* K)\), a unit. In normalized residue coordinates the map \(H_0\to H_1\) has every singular angle equal to
\[
 \frac{N\tau\sqrt N}{T}|C_0|\,P_c/\sqrt L
 =\alpha=\tau N|C_0|/5 .
\]
In Fourier coordinates \(H_0,H_1\) are two defect layers at \(a j\) and \(a j+d_0\), \(d_0=d\bmod a\) in \(\{1,\ldots,a-1\}\). The reordering of upper indices from \(d\) to \(d_0\) is cyclic. Stripping the scalar \(C_0/|C_0|\), the internal matrix \(V\) from \(H_0\) to \(H_1\) is a finite choice for fixed \(c\): raw chirps, Fourier change of basis and cyclic reorder only use residues modulo \(L\). The kick is identity outside the layers and is
\[
 R=\begin{pmatrix}\cos\alpha\,I&i\sin\alpha\,V^*\\
 i\sin\alpha\,V&\cos\alpha\,I\end{pmatrix}
\]
inside them. The removed scalar of the bare operator is common to the prefix and has \(m\)-th power \(\gamma_N^k\).

The unit-slope mask and the distribution used below are exact. As a function of \(b=(r_0-r_*)/p\) on the chosen residue, the slope is
\[
 d(r_0)=\frac{\log((y_*/x_*)^5)}{p\eta},\qquad
 \frac{d d(r_*+pb)}{db}
 =\frac{5}{\eta}(y_*^{-1}-x_*^{-1})\,\frac{u}{\eta v(2x_*+u)}\in\mathbb Z_p^\times.
\]
The simple root gives the analytic derivative and Hensel expansion; all higher terms in a \(p\)-adic digit increment are integral, since the argument increment has a factor \(p\). The affine first-digit slopes in table order are \(24+32b,17+9b,25+24b,16+17b,18+15b,23+26b\bmod p\), so Hensel lifting gives the full bijection \(b\bmod p^{q-1}\mapsto d\bmod a\). Thus every unit \(d_0\bmod a\) appears exactly five times across \(r_0<Q_c\), and the good condition is determined by the phase residue modulo \(p^2\).

## 2. Sewing and counting the physical roots

Eliminate the free interior arcs of the Fourier cyclic shift. The low-to-high travel length is \(d_0\), and high-to-low is \(a-d_0\) followed by the cyclic cell permutation \(C\). The interior determinant is one, and the determinant of the return is
\[
 \det\left(I_{2L}-R
 \begin{pmatrix}0&z^{a-d_0}C\\z^{d_0}I&0\end{pmatrix}\right)
 =\det\big(I-i s z^{d_0}V^*-i s z^{a-d_0}VC-z^a C\big),\quad s=\sin\alpha.
\]
The block elimination in the second equality uses the scalar lower-left block; the \(s^2 C\) term and the \(\cos^2\alpha\,C\) term sum to \(C\). The scalar anchor can be absorbed into the angle of \(z^{d_0}\). Put \(z=e^{-it}\), \(b=e^{-iv}\), \(t=(2\pi l+v)/a\), \(0\le v<2\pi\), \(l\bmod a\), and
\[
 w=e^{-i\psi},\quad w'=b/w=e^{-i\psi'},\quad \rho=d_0/a,\quad
 x=\psi-\rho v,\quad x'=\psi'-(1-\rho)v=-x\bmod2\pi.
\]
The external \(x\) values form the full \(a\)-mesh up to a common phase; the alternate chart uses its opposite mesh. Write \(A=wV^*, A'=w'VC, B=bC\). The same pencil reads \(I-B-is(A+A^*B)=I-B-is(A'+BA'^*)\). Thus \(b\) is an eigenvalue of \(C^*G_s(w)\) or of \(C^*G'_s(w')\), where
\[
 G_s=(I+isA^*)^{-1}(I-isA),\qquad
 G'_s=(I-isA')(I+isA'^*)^{-1}.
\]
For \(|s|<1\) both matrices are unitary on the circle. The half-open \(v\)-cells avoid double counting.

For a real phase lift \(e^{-iv_j(\psi)}\) of \(C^*G_s(w)\),
\[
 -2|s|/(1-|s|)\le v'_j(\psi)\le 2|s|/(1+|s|)<1.
\]
Diagonalize the fixed \(V\) in the Cayley function; the scalar generator is \(-2\Re(u/(1-u))\), \(|u|=|s|\), and passage to \(C^*G_s\) takes its expectation in the eigenvector. The alternate chart obeys the same bounds. Hence \(x=\psi-\rho v_j(\psi)\) and \(x'=\psi'-(1-\rho)v_j(\psi')\) are strictly monotone. Multiplicity is preserved also at collisions: with \(U=C^*G_s\), \(J=iU^*U'\), and \(E\) the eigenspace at the root, the derivative of \(e^{-iv}I-U(x+\rho v)\) compressed to \(E\) is \(-i e^{-iv}(I_E-\rho EJE)\), which is invertible. Elimination of the invertible complement gives precisely \(\dim E\) as multiplicity of the physical root. The alternate statement is identical with \(1-\rho\). Only the eigenvalues of the actual finite pencil are counted.

Here is the compact-chart justification used in the estimates. At fixed \(L\), extract a sequence with \(V,C\) fixed, \(s\to s_*\), \(\rho\to\rho_*\). For the primary or alternate monic characteristic polynomial in \(b\) over the rational function field in the corresponding unit-circle variable and \(s\), use its squarefree factor to label distinct analytic roots. Strip maximal powers of \(s-s_*\) from nonzero denominators and discriminant numerator/denominator. The exceptional points of these limiting polynomials are finite; if \(s\equiv s_*\) on a subsequence use the specialized squarefree factor instead. On compact disks away from these points and Cayley poles, bounded holomorphic root labels converge locally with derivatives after extraction, by Cauchy's estimates, allowing repeated limiting roots. Keep their original multiplicities. For the half-open cell, also discard the finite limiting cuts at \(b=1\), or choose continuous lifts as in the small-sine case. For any \(|s|<1\) the fixed algebraic degree bounds the number of segments separated by discriminants and cuts. Each strictly monotone external chart has bounded range after choosing \(v\in[0,2\pi)\); each external grid point therefore meets \(O_L(1)\) roots counting multiplicity even near poles. These facts also apply when the arguments below exclude short arcs.

## 3. Regular sine and the two endpoints

Write \(M=m/a\in\mathbb Z\), \(C_{kc}=m/a^2=5kp^{2c+1}\). The physical phase on the external mesh is \(e^{iM v_j}\), since the common cell phase \(e^{2\pi i M l}\) is one.

**Compact regular sine.** Suppose \(\epsilon\le|s|\le1-\epsilon\). In the primary chart \(\psi\mapsto x\) is uniformly bi-Lipschitz even when \(\rho\to0,1\). No analytic inverted phase \(v_j(x)\) is affine on an arc: the Laurent determinant in \(b,w\) has all four nonzero Newton vertices \((0,0),(0,L),(L,0),(L,-L)\). If \(\psi\) were constant on a candidate affine branch, its varying \(b\) would force a polynomial identity whose constant coefficient is \(\det(I-is wV^*)\ne0\). Otherwise \(v=v_0+u\psi\); the frequency functional \(u\deg_b+\deg_w\) has a unique extremal vertex unless \(u=1\). At \(u=1\), substitution \(b=b_0w\) leaves constant coefficient \(\det(I-is b_0VC)\ne0\). Thus the limiting inverted phases on compact charts have only isolated curvature zeros. Excise arbitrarily short neighborhoods of these and the algebraic chart cuts. By the uniform distortion and bounded chart count this costs \(O_L(\varepsilon a+1)\) roots with multiplicity for total excised arc length \(O(\varepsilon)\). On the remaining finitely many arcs the second derivative of the sampled real phase has fixed sign and is comparable to \(1/a\), since \(M/a=C_{kc}\). The elementary second-derivative sum estimate \(O(n\sqrt{\lambda}+\lambda^{-1/2})\) when the second derivative is comparable to \(\lambda\) gives \(O(\sqrt a)\) on each retained arc. This estimate follows by dropping increments near \(2\pi\mathbb Z\) and telescoping along the other monotone increments. Let the cut size tend to zero. The compactness argument proves \(o(1)\) per normalized prefix uniformly. The Bessel value is also \(o(1)\) in this regime.

**Endpoint \(|s|\to1\).** Keep slopes \(\rho\in[\delta,1-\delta]\) and separated from the finitely many resonances \(C_{kc}/\rho\in\mathbb Z\) or \(C_{kc}/(1-\rho)\in\mathbb Z\) there. The exact unit slope permutation shows the discarded prefix fraction can be made arbitrarily small. The two Cayley limits off their finitely many poles are
\[
 G_{s_*}(w)=-is_* wV^*,\qquad G'_{s_*}(w')=-is_*w'VC,\qquad s_*=\pm1.
\]
Each limiting eigenangle has derivative one in its internal angle, even with repeated eigenvalues. On compact chart arcs away from poles, addition of the squarefree cuts just described gives convergence of the lifted phases and their derivatives. The mesh increments divided by \(2\pi\) then tend to \(C_{kc}/(1-\rho)\) or to \(\pm C_{kc}/\rho\), at fixed distance from the integers. Their total variation is bounded; telescoping with the reciprocal of \(e^{i\Delta}-1\) yields bounded exponential sums on each chart, also with a bounded-variation weight.

One must not discard one chart's poles alone: its forward distortion can grow at this endpoint. Use smooth cutoffs \(\chi(\psi),\chi'(\psi')\), zero in \(\varepsilon\)-neighborhoods of their finite exceptional sets and one outside \(2\varepsilon\)-neighborhoods. Partition unity as \(\chi+(1-\chi)\chi'+(1-\chi)(1-\chi')\). The first two terms are on regular charts, with uniformly bounded variation of the weights (in the second chart use \(\psi=v-\psi'\)). In the last term both internal angles are near finite points. The identity \(x=(1-\rho)\psi-\rho\psi'\) up to a finite number of lift corrections shows these roots are in \(O_L(1)\) external grid intervals of total length \(O_L(\varepsilon)\). The bounded count per mesh point from Section 2 gives \(O_L(\varepsilon a+1)\) roots with multiplicity, without any estimate on forward chart distortion at a pole. First send \(\varepsilon\to0\), then let the discarded slope fraction go to zero. The good-prefix average is \(o(1)\); no such claim is made for every resonant prefix. The Bessel value tends to zero as well.

**Endpoint \(s\to0\).** At \(s=0\), \(C^*\) has its simple equally spaced phases \(v_{j0}\). Perturbation gives globally periodic lifts
\[
 v_j(\psi;s)=v_{j0}+2s\Re(e^{-i\psi}\langle u_j,V^*u_j\rangle)+O_L(s^2)
\]
in any fixed \(C^r\) norm, where \(u_j\) is a cyclic Fourier eigenvector and \(|\langle u_j,V^*u_j\rangle|=1/\sqrt L\) exactly: undoing the defect Fourier change of basis gives one diagonal entry of \(W/\sqrt L\), with at most a phase from the upper cyclic permutation. A lift near zero may be negative; shifting the lift through \(2\pi\) merely permutes the external grid index and preserves the rare phase. Thus the \(L\) global lifts each use one complete mesh. The inverse chart gives the same single cosine with shifted argument and \(O_L(s^2)\) in \(C^r\), uniformly in \(\rho\). If \(a|s|\to\infty\), the two simple leading curvature zeros persist. Remove short arcs and use the second derivative of size \(\asymp |s|/a\) in mesh index elsewhere; normalized estimates \(O(\sqrt{|s|/a}+1/\sqrt{a|s|})\) for every fixed excision give \(o(1)\) per prefix. If \(a|s|\) is bounded at fixed \(c\), the weak-angle calculation next gives \(J_0(2kQ s)+o(1)\) per prefix. All possible sequences have subsequences in one of these regimes, establishing the claimed full-tower profile. No arithmetic recurrence of the angle to a specified regime is assumed.

## 4. Quantitative weak-angle coarsening

For \(3q\ge2h,\ q\ge2\), the Gaussian reduction remains exact for growing \(c\). Write \(\alpha=n_0\pi+\delta\), \(|\delta|\le\pi/2\), and \(M_c=m/P_c=kQ_c\). Let \(K\) be the Hermitian defect generator with offdiagonal blocks \(V,V^*\), norm 1 and \(K^2\) the projection onto the two defect layers. Then \(e^{i\alpha K}=e^{i\delta K}R_0\), where \(R_0\) equals \((-1)^{n_0}\) on the defects and 1 elsewhere. The signed shift \(R_0S\) is diagonally conjugate to the ordinary cyclic shift \(S\): the accumulated sign is \((-1)^{2n_0L}=1\). In this gauge the defect offdiagonal acquires at most a common sign, since the two layers alternate in the cyclic order. Write \(K_j=S^jK'S^{-j}\), \(0\le j<P_c\), for the translated generators. Each meets the support of at most \(3L\) others (their supporting residue pairs modulo \(a\) can meet only at relative shift \(0,\pm d_0\)). The commutator has trace norm \(O(L)\). Double Duhamel gives \(\|e^{i\delta A}e^{i\delta B}-e^{i\delta(A+B)}\|_1\le\delta^2\|[A,B]\|_1/2\); iteration and unitary telescoping yield
\[
 P_c^{-1}\left\|U_{\rm block}^{m}-e^{iM_c\delta\sum_j K_j}\right\|_1
 \ll M_c L^2\delta^2
\]
after removing the common bare scalar.

The summed generator is circulant. For Fourier index \(j\), its eigenvalue is \(2L\,\Re(e_{P_c}(\pm d_0j)\langle u_r,V' u_r\rangle)\), where \(r=j\bmod L\), \(u_r\) is a cell Fourier character, and the diagonal modulus is \(1/\sqrt L\) as above. For fixed \(r\), \(j=r+Lb\) runs the full \(a\)-mesh of phases. The Lipschitz Riemann sum for the resulting scalar exponential therefore proves
\[
 P_c^{-1}\operatorname{Tr}U_{\rm block}^{m}
 =J_0(2\sqrt L M_c\delta)
  +O_{k,p}\big(M_c L^2\delta^2+(1+\sqrt L M_c|\delta|)/a\big).
\]
Here \(\sqrt L M_c=kQ\). In the window \(\delta=O(P^{-1})\), the first error is \(O_{k,p}(p^{3c}/P)\). Thus the Bessel formula is uniform in growing depths with \(p^{3c}/P\to0\) in that window. Replacing \(\delta\) by \(\sin\alpha\) only changes the argument by a sign and \(O(P|\delta|^3)\); \(J_0\) is even. This weak-window result alone says nothing about growing-depth crossings on the entire tower.

## 5. Original path subtraction and exact checks

For any row, \(G_c=5(p-1)p^{h-c-2}\) good prefixes and \(G_cP_c/N=5(p-1)/p^3\) exactly. Thus its normalized original confined trace, including zero-generator paths, is \(5(p-1)J_0(2kQ\sin\alpha)/p^3+o(1)\). Excluding only the zero-generator paths subtracts \(5(p-1)/p^3\); onsite singleton words with insertions are not subtracted. Different rows add on their disjoint selected ports. For \(c_1<c_2\) fixed, the good finer blocks partition the good coarser blocks, as both masks depend on the same residue modulo \(p^2\). Inserting the bare resolutions after each original \(A_N\) identifies identical Taylor words and weights for those confined to one smaller block, using absolute convergence at finite dimension. Subtract the finer from the coarser trace: the common Bessel profile and the bare words cancel, leaving precisely the signed sum of paths crossing the finer boundary while confined to the chosen larger block and that physical port. This proves \(o(1)\) for that family and no comparison for paths leaving it.

Two independent receipts (ordinary Python and optimized \(-OO\) both exit zero with identical stdout):

| Replay | Exact checks | Source SHA-256 | stdout SHA-256 |
| --- | --- | --- | --- |
| [Native modular phase](../../computations/verification/replay_native_41_coarse_prefix_modular_phase.py) | 3150 exact modular stationary phase equalities, six literal rails, \((h,c)=(3,1),(4,1),(6,2)\) | 88899c9f9265cac9072ca4ade5473e25b63fdfead7c8f9b0896a0581f4a5bf28 | 44c1f4074ea69ac0aa01d55fc05239f5117a1296ebed69822e23d9f12a03c944 |
| [Structural sewing](../../computations/verification/replay_native_41_coarsened_prefix_regular_pencil.py) | 48 exact full shift matrices versus reduced determinant over \(\mathbb F_{1801}\), \(L=9,25\), plus Gaussian monomial and unitary checks | 30a0b560bdce09dc1c3942511c6cbdb0ef3a0c366ffb55acc050081653ad035a | 698562c65e1f95b1fa85b16b6f18c90479f8a61c36020bec563b4a2c85925a5f |

The replays verify the arithmetic reduction and independent finite sewing identities. The entire-tower and crossing conclusions use the analytic argument, not extrapolation from these fixtures.
