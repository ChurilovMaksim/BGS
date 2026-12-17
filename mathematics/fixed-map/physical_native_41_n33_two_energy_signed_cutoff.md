# Signed cutoff for the full original two-level Möbius subtotal at \(N=41^{33}\)

**Registry anchor:** `BGS-TRACE-815`.

Use \(p=41,N=p^{33},T=5p^{32},s=N10^{-80}\), the original zero-character \(U=e^{isA}M\), \(M^T=\gamma I\), and \(k=13\). Let \(E_r\) be the exact bare eigenspaces in the split dilation convention. For a set \(I\) of phase indices the compressed-kick unitary \(U_I=e^{isE_I A E_I}M_I\) acts on the indicated direct sum. The genuine two-level Möbius summand, including all onsite paths, is
\[
 w_{r,j}=\gamma^{-k}(\operatorname{Tr} U_{\{r,r+j\}}^{kT}-
              \operatorname{Tr} U_{\{r\}}^{kT}-\operatorname{Tr} U_{\{r+j\}}^{kT}).
\]
Every unordered pair is represented once by \(1\le j\le (T-1)/2\) and \(r\bmod T\). The exact signed normalized omitted sum \(N^{-1}\sum_{j>R,r}w_{r,j}\) has modulus below \(0.010\) at \(R=40000\), and below \(0.0089\) at \(R=50000\). This is finite, includes all old phases and tangencies, and neither evaluates the retained shell nor concerns any path visiting three or more levels.

Sources: the original map and 41-adic convention of [TRACE-786](physical_native_41power_two_clock_weights.md), the native orbit multiplicities and local skew-gauge error from §§2 and 4 of [TRACE-813](physical_native_41_n33_full_M_orbit_local_trace.md), and the precise energy-support interpretation from [two-level switching and onsite](physical_native_41_all_order_two_energy_switching.md). No use is made of TRACE-813's global static comparator, or of any narrower retained static theorem.

## 1. Uniform fourth moment including all old phases

For \(V=sT A\) write \(V_j\) for its exact bare mode. Global Schatten norms use \(\operatorname{tr}_N\). A single unweighted native split rail has label \((u\lambda^\ell,v\lambda^{-\ell})\) with \(u,v\) units and exact modal coefficient \(s e_T(-j\ell)\) at date \(\ell\). Its fourth moment is exactly \(257.8s^4T^2\), for every \(j\). To see this, group the Weyl expansion of \((V^{\rm raw}_j)^*V^{\rm raw}_j\) by difference. Strip \(u,v\) and write \(x,y\in\langle\lambda\rangle\), \(X=y-x\), \(Y=y^{-1}-x^{-1}\). When \(t=v_p(X)<33\), the nonzero difference \((X,Y)\) fixes \(xy\) modulo \(p^{33-t}\). The equation \(x(x+X)=xy\) has simple admissible root \(x\), since \(x+y\) is a unit, and its other root \(-y\) is outside the order-five residual track. Thus the difference fibre has exactly \(p^t\) elements. The temporal phase is fixed across it since \(y/x=1+X/x\) is fixed mod \(N\), and the Weyl cocycle is fixed since changing the reference by \(p^{33-t}\) times a vector wedges to zero with the difference. Zero difference has \(T\) equal terms. Since the Cartan order mod \(p^t\) is \(5p^{t-1}\) for \(t\ge1\), in units \(s^4T^2\) the primitive fibre portion is \(4/5\), the 32 nontrivial valuation ranges each contribute \((p-1)/5=8\), and zero contributes \(1\).

The native raw amplitudes satisfy \(\sum|c|<a=1.151\). Their exact bare-mode mass satisfies \(\|V_j\|_2^2\le s^2T\sigma_*\) with \(\sigma_*=66037/160000\), including the four nonidentical inverse aliases (TRACE-813). Thus
\[
 \|V_j\|_2< P_*:=.154,\qquad
 \|V_j\|_4^4\le F_*:=257.8a^4s^4T^2<1.443.
\]
At fixed \(j\), the source and destination blocks of \(V_j\) are disjoint. The rank cap per phase is 265, because the position annulus of depth \(h\) has eight cycles of length \(T/p^h\), plus the fixed zero coordinate. Consequently
\[
  \frac1N\sum_r\|E_{r+j}V_jE_r\|_F^4
  \le265\|V_j\|_4^4<383.
\]
This last bound also applies to onsite blocks with \(j=0\); it does not exclude a caustic or discard an annulus.

## 2. Intermediate shell: exact pairwise static control variate

Use \(L=10^{13}\). For each oriented cyclic pair in this range, remove the common scalar of its source index: the bare energy on the pair is \(D=0\oplus2\pi j\), even through a global wrap. Write \(A_0=X\oplus Y\) for its onsite blocks of \(V_0\), \(O\) for its offdiagonal with transition \(Z=E_{r+j}V_jE_r\). The static pair comparator is \(D+A_0+O\), at time \(k\). The one-step Lie discrepancy is at most \(\|[D,O]\|_1/(2T^2)\) in the ordinary nuclear norm. Since \(\|[D,O]\|_1=4\pi j\|Z\|_1\) and \(\sum_r\|Z\|_1/N=\|V_j\|_1\), after telescoping every pair the total normalized discrepancy is at most \(\pi k L(L+1)P_*/T<3.10\cdot10^{-26}\). Singletons are already exact.

Put \(d=2\pi j\) and solve \([D,K]=-O\) for offdiag skew \(K\). Exact conjugation gives \(D+A_0+C+B/2+\mathcal E\) with \(C=[A_0,K]\) offdiag, \(B=[O,K]\) diagonal, and \(\|\mathcal E\|_1\le\|[C,K]\|_1/2+\|[B,K]\|_1/3\) by twice integrating the unitary adjoint and the derivative of \(D\). First trace Duhamel about \(D+A_0\) kills \(C\), leaving \(ik\operatorname{Tr}(e^{ikA_0}B/2)\). Second Duhamel contributes at most \(k^2(\|C\|_F^2+\|B/2\|_F^2)/2\), using their exact block orthogonality. Schatten Hölder and Cauchy over \(r\) give, for each \(j\), normalized error
\[
 \frac{k(4+8/3)P_*\sqrt{F_*}+5k^2F_*}{(2\pi j)^2}.
\]
Indeed, the direct sum over pairs has \(\|A_0\|_2^2=2\|V_0\|_2^2\) and \(\|A_0\|_4^4=2\|V_0\|_4^4\), likewise for \(O\) with \(V_j\), all using the same normalization \(N\), not the doubled sum dimension. Also \(\|K\|_4=\|O\|_4/d\), and \(\|B/2\|_F^2=2\operatorname{Tr}[(Z^*Z)^2]/d^2\). Summing this error for \(R<j\le L\) gives \(<31.32/R\). The first terms retain their signs and sum to \(ik\operatorname{tr}_N(e^{ikV_0}Q_0)\), with \(Q_0=\frac12\mathcal E_0[V,K]\) for the cyclic signed reciprocal kernel on that shell. The mode-zero bound in §3 gives \(\|Q_0\|_2\le(5/2)s^2T/\sqrt R\), hence leading error \(<1.83515/\sqrt R\).

## 3. Exact mode-zero kernel bound (reciprocal and cotangent)

Let \(\mathcal E_0\) denote projection onto the commuting mode. With \(K_j=-g_j V_j\) set \(Q_0=\mathcal E_0[V,K]/2\). For the intermediate shell take \(g_j=(2\pi j)^{-1}\) on \(J<|j|\le L=10^{13}\); for the discrete tail take \(g_j=\cot(\pi j/T)/(2T)\) on \(J<|j|\le(T-1)/2\). Both are odd and bounded by \(1/(2\pi |j|)\). We prove respectively \(2.5s^2T/\sqrt J\) and \(s^2T(2.6/\sqrt J+1.6\cdot10^{-5})\); here \(1024\le J\le10^{14}\), and the reciprocal shell is understood empty if \(J\ge L\).

For a fixed ordered pair \(a=(u,v)\), \(b=(x,y)\), let \(o_\ell=S^\ell a+b\), \(z=\lambda^\ell\), \(\lambda=3+2\sqrt2\) with the fixed \(41\)-adic root. Its commutator phase factors are \(e_N(\pm\omega(S^\ell a,b)/2)\), where \(\omega=u y z-x v/z\). The kernel in output mode zero is, up to overall commutator sign,
\[
 F_\ell = \sum_{j}g_j e_T(-j\ell).
\]
Thus the pair contributes \(s^2T c_a c_b\) times the projected signed Weyl combination with kernel \(F_\ell\). The phase/normalization follow by expanding both spectral multipliers and doing the common clock average; no replacement kernel is used.

For a regular pair, all output labels are primitive; the inverse alignments and orbit conventions are as in TRACE-813 §2. Norm fibres come from
\((u y) z+(x v)/z=\mathrm{constant}\), with tangent depth \(t=\operatorname{ord}_p(u y z-x v/z)\). For \(t\le16\), each fibre consists of at most two branches, each a full progression \(\ell=\ell_0+T_{33-t}k\), \(k\bmod p^t\) (the two branches may belong to separate exact Weyl orbits). For \(t\ge17\) the fibre is a single progression of length \(p^{16}\) and step \(T_{17}\). These are the exact quadratic root laws modulo \(p^{33}\). On each branch the labels are indeed in the same exact Weyl orbit: at \(t\ge1\) the two split coordinates are units, because the ratio between the two summands in each coordinate agrees mod \(p\) and its value is not \(-1\) for the regular (non-inverse) pairs; within a branch the first-coordinate quotient is principal and the full norm is equal. For \(t=0\), the simpler at-most-two lag bound and primitive orbit normalization suffice.

Writing \(r=t\) for \(1\le t\le16\), and \(r=16\) in the singular \(t\ge17\) branch, each of the two Weyl commutator phase factors is *exactly linear in \(k\bmod p^r\)* with slope
\[
 \pm\rho_r,\qquad
 \rho_r=\tfrac{\eta}{2}(u y z_0+x v/z_0)\bmod p^r,\quad \eta=p^{-1}\log(\lambda^5).
\]
Indeed \(\lambda^{T_{33-r}k}\equiv1+p^{33-r}\eta k\bmod N\) and its reciprocal has the opposite linear part. At depth at least \(r\), \(\rho_r\) depends only on the unique tangent residue mod \(T_r\) (the track has odd order). Summing the entire branch **before** absolute values now restricts its input \(j\) exactly to \(j\equiv\pm\rho_r\pmod{p^r}\); the result is \(p^r F_{\mathrm{filtered}}(\ell_0)\) times its outside Weyl phase.
For the reciprocal shell, on a full tangent progression modulo \(T_t\), Parseval is exactly diagonal because \(T/T_t\ge p^{17}>2L\) for every effective \(t\le16\). For either signed frequency residue at depth \(t\), an integral plus the first term bounds the squared kernel by \((J^{-2}+p^{-t}/J)/(2\pi^2)\). Cauchy over the two phase signs and at most two orbit branches gives factor 4. Replacing each branch representative with its \(p^t\) dates and using \((T/T_t)p^t/T=p/5\) gives the squared depth cap \(4p(J^{-2}+p^{-t}/J)/(5\pi^2)\). The depth-zero squared cap is \(4/(\pi^2 J)\) by primitive orbit normalization and at most two dates (commutator magnitude at most 2). Summing over the at most 16 positive effective depths, with the deepest already merged by norm fibre, gives regular norm per pair \(<.75/\sqrt J\).

For the cotangent tail, the same restricted Parseval may alias (Fourier modulus \(q=p^{33-t}\)). Keep the nearest positive and negative terms in each allowed residue mod \(q\) after restriction modulo \(p^t\), and charge all other terms by \((1+\log T)/(\pi q)\) per residue. There are at most \(q/p^t\) such residues. Thus for each signed frequency filter, the Euclidean residue kernel norm is bounded by
\[
 \pi^{-1}\sqrt{J^{-2}+p^{-t}/J}+\frac{122}{\pi\sqrt N}.
\]
Indeed the nearest positive or negative term at any residue appears only once in its \(p^t\)-progression, and the two signs are combined using the triangle inequality in residue space. The remaining reciprocal tails are bounded by their integrals; the cotangent magnitude is pointwise smaller. The same branch/sign factors and depth-zero bound yield regular norm \(<1/\sqrt J\) uniformly for \(J\le10^{14}\).

### Exact inverse alignments

For each of 36 exact inverse raw pairs, lag valuation layers \(e\ge1\) are the exact progressions \(\ell=\ell_*\bmod T_e\) with \(\ell_*=0,\pm1\), and the center is a zero commutator. Eigenspace projection normalization in the reduced output Weyl orbit is \(p^{e_\ell}/T\), and there are at most two lags per such orbit (the reduced output quadratic's derivative is a unit; see TRACE-813 §2). Thus the squared projection contribution, all layers, is at most
\[
 8T^{-1}\sum_\ell p^{e_\ell}|F_\ell|^2
\]
with the exact commutator center omitted. Expand the weight as \(1+\sum_{e\le e_\ell}(p^e-p^{e-1})\). Base mass is \(T\sum_j |g_j|^2\le T\sum_{|j|>J}(2\pi j)^{-2}\). On each progression with \(q=p^{33-e}\), exact restricted Parseval gives
\[
 \sum_{\ell=\ell_*\bmod T_e}|F_\ell|^2
 =q\sum_{a\bmod q}\left|\sum_{\substack{j\equiv a\bmod q}}
         e_T(-j\ell_*)g_j\right|^2 .
\]

At center \(\ell_*=0\), positive and negative absolute indices interlace in each residue. Monotonicity of either positive kernel bounds the signed sum by the first retained magnitude; each positive absolute index is the first for at most two residues. The squared Euclidean bound is \(1/(2\pi^2J)\). Each layer multiplier is \((p^e-p^{e-1})q/T=8\), and there are at most 32 layers. In the reciprocal shell the shifted centers \(\ell_*=\pm1\) cost inner Euclidean norm at most \((2L/\sqrt q+2\sqrt q)/T\) when \(q\le2L\), by the factor \(|e_T(-j\ell_*)-1|/(2\pi|j|)\le1/T\). When \(q>2L\) there is no alias and the phase does not affect the Euclidean mass. These corrections fit the same \(10.3/\sqrt J\) inverse bound. In the cotangent tail, use \(2|\sin(\pi j/T)|\,|g_j|\le1/T\). Each residue contains at most \(T/q\) terms, so the inner Euclidean perturbation is at most \(1/\sqrt q\); its layer-summed squared norm is at most \(64\sum_{e=1}^{32}p^{-(33-e)}<64/40\). Only four nonidentical inverse native pairs have such centers, with total product amplitude \(1/40000\).

Ordinary antipodes have total product amplitude \(66033/160000\); the four nonidentical inverse aliases complete it to \(\sigma_*\). Bound the regular amplitude sum by \(a^2-\sigma_*\). Combining the reciprocal caps and the extra half gives \(<2.5/\sqrt J\). Combining the cotangent caps and the four shifts yields \(<2.6/\sqrt J+1.6\cdot10^{-5}\). Both carry the common factor \(s^2T\), as claimed. This step genuinely uses signed kernel sums, not absolute \(1/j\) estimates.

## 4. Discrete physical far tail

On an unordered pair \(r,r+j\) let \(X,Y\) denote its two Hermitian onsite blocks of \(sT A\), \(Z=E_{r+j}sT A E_r\), and \(\mathcal V\) the Hermitian off-diagonal pair part. Gauge the physical single step first by the skew
\(K-\operatorname{Ad}_M K=i\mathcal V/T\).
Set \(R=i(X\oplus Y)/T\), \(D=i\mathcal V/T\), \(W=R+D\). The exact second small-interval gauge expansion after conjugation is \(R+Y_{\rm skew}\), with
\[
 Y_d=-[K,D]/2,\qquad Y_o=-[K,R]-[R,D]/2 .
\]
In Hermitian static-energy units, \(-iT Y_d\) has blocks \(-f_j Z^*Z,+f_j ZZ^*\), where \(f_j=\cot(\pi j/T)/(2T)\) is odd and positive for positive centered \(j\). Thus after all pair shifts \(j>J\) the first diagonal trace response is exactly the *signed* \(ik\,\mathrm{tr}_N(e^{ik V_0} Q_0)\), with \(Q_0\) the sum of these Gram shifts on the full physical space (all onsite through the exponential).

For clarity all pair-local norms in the following argument are ordinary and the sum over pairs is then divided by \(N\). Let \(d=j>J\), \(u=\|X\|_F+\|Y\|_F\), \(z=\|Z\|_F\), \(b=\|W\|_{\rm op}+\|D\|_{\rm op}\). Then \(b\le(u+3z)/T,\ b\le3(1.151)s,\ \|K\|_F\le z/d\). The exact two-interval first-gauge comparison of TRACE-813 §4 is bounded before trace by \(2b^3\) in operator norm plus \(2b\|K\|_F^2+4b^2\|K\|_1\) in the pair's ordinary nuclear norm (unitary adjoints, no large-\(K\) exponential factor). Here the double-insertion term uses two Frobenius factors. The single-insertion term uses \(\|K\|_1\le\sqrt{530}\|K\|_F\) because the pair dimension is at most 530. Equivalently, applying TRACE-813 in normalized pair norms and then converting to ordinary norms gives the same \(\sqrt{530}\) factor in this term. For \(\sum b^2/N\), summing onsite terms over partners and using the global modal mass gives at most \(13\sigma_*s^2<6s^2\). Hence \(\sum b^3/N\le18(1.151)s^3\). Pair rank \(\le530\) converts the op term; the summed \(b\|K\|^2\) term uses per-mode Hölder with \(\|u+3z\|_{\ell^2_N}\le5P_*\), \(\|z\|_{\ell^4_N}\le M_*\). The single-insertion term uses the stated \(\sqrt{530}\) rank conversion, one uniform \(b\), and Cauchy in the summed pair triangle with \(\sum\|K\|_F^2/N\le s^2T\sigma_*/J\). Thus after \(kT\) powers the first error is at most
\[
 E_1=1060\cdot18 kT(1.151)s^3+
       10kP_* M_*^2/J+
       12k(1.151)\sqrt{530}\sqrt{6\sigma_*}(s\sqrt T)^3/\sqrt J .
\]

For the second skew gauge solve its denominator equation on \(Y_o\) exactly. The simple bounds
\[
 \|Y_d\|_F\le2z^2/(Td),\quad
 \|Y_o\|_F\le3uz/(Td),\quad
 \|K_2\|_F\le uz/d^2
\]
follow from \(|1-e_T(j)|\ge4d/T\) and HS products. Put \(B=R+Y_d+Y_o\). Comparing its exact second conjugated step to \(e^{B-Y_o}M\) costs at most
\(\|K_2\|_F(2\|B\|_F+\|Y_o\|_F)+\|B\|_F\|Y_o\|_F\): commute the adjoint on \(B\) by unitary Duhamel and use two skew Lie-product comparisons on the remaining factors. With \(\|B\|_F\le[u+(2z^2+3uz)/d]/T\), sum using \(\|u\|_{\ell^4_N}\le2M_*\), \(\|z\|_{\ell^2_N}\le P_*\), and integral sums of \(d^{-2},d^{-3}\), and \(\sum d^{-1}<122\). The post-power bound is
\[
 E_2=k[8P_*M_*^2/J+22M_*^4/J^2+12P_*M_*^2\cdot122/T+48M_*^4/(TJ)] .
\]
The diagonal gauged onsite comparison is exact evolution of \(R+Y_d\) up to these errors, and \(kT\) multiplication removes the bare scalar \(\gamma^k\). Its first derivative is the signed \(Q_0\) term above; second Duhamel costs at most \(k^2\|TY_d\|_F^2/2\) by HS products and unitarity. Since \(\sum_r z^4/N\le M_*^4\) at each \(d\), this adds at most \(E_3=2k^2 M_*^4/J\). Adding \(E_1,E_2,E_3+k\|Q_0\|_2\) yields the stated far bounds. This argument covers the actual far pair unitary rather than using a high-mode continuous simulator.


Use the block moment just proved, \(M_*^4=383,\, M_*^2\le20\), throughout (these are upper caps). The exact rational envelopes for the actual discrete tail are \(0.010232636356566\), \(0.002962400716192\) and \(0.000039962781295\) at \(J=10^8,10^9,10^{13}\), respectively. At \(J=L\), add the intermediate-shell error and signed mode-zero cap of §2 and its tiny static bridge. This gives, respectively, \(0.009998616910527\) at \(R=40000\) and \(0.008873325895308\) at \(R=50000\), with the displayed upper envelopes rounded outward.
