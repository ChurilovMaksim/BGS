# Actual chronological quantum aperture marks: trace-norm saving and the critical-strip anti-Wick obstruction

Keep the original literal zero-character native unitary \(U_N=e^{iN10^{-80}A_N}M_N\), \(N=41^n\), and its true physical Anosov map, with the original ordinary Weyl convention. Fix a true hyperbolic fixed point \(p\) of \(F\), expanding multiplier \(\lambda_p>5\), and a sufficiently small fixed product-coordinate box \(U\) around it, contained in the exact local covariance chart of TRACE599/772. Choose once a fixed smooth physical symbol \(0\le\chi\le1\) supported inside \(U\), equal to one on a smaller product box. It is not a spectral cutoff depending on the unknown spectrum.

Let \(G_z\) be the actual normalized periodized isotropic Gaussian packets at the discrete full Weyl orbit \(X_N=(N^{-1}\mathbb Z/\mathbb Z)^2\); their exact tight frame resolution is \(N^{-1}\sum_{z\in X_N}|G_z\rangle\langle G_z|=I\). Use the exact finite coherent-state quantization
\[
 {\cal A}_N(b)=N^{-1}\sum_{z\in X_N}b(z)|G_z\rangle\langle G_z|,\qquad
 A_N^{\rm loc}={\cal A}_N(\chi),\qquad A_j=U_N^{-j}A_N^{\rm loc}U_N^j .
\]
This notation \(A_N^{\rm loc}\) is the local aperture effect, not the kick generator \(A_N\). Set
\[
 K_l=A_{l-1}A_{l-2}\cdots A_0,\qquad
 b_l(x)=\prod_{j=0}^{l-1}\chi(F^j x).
 \tag{1}
\]
Use the ordinary Egorov orientation for which \(U^{-1}\operatorname{Op}_N(b)U\) compares to \(\operatorname{Op}_N(b\circ F)\); if the inverse physical convention is chosen, reverse the orbit direction and interchange stable and unstable coordinates below. The run measure estimates are identical.

**Theorem.** There are fixed system/aperture constants \(C,C'>0\) such that for every \(l\ge1\)
\[
 \|K_l-{\cal A}_N(b_l)\|_{\rm op}\le C N^{-1}e^{C'l},
 \qquad
 \|K_l\|_1\le C(N\lambda_p^{-l}+1+e^{C'l}).
 \tag{2}
\]
Here \(\|\cdot\|_1\) is the unnormalized matrix trace norm. Moreover with \(\epsilon_l=C N^{-1}e^{C'l}\), the actual singular values satisfy
\[
 \#\{j:s_j(K_l)>t\}
      \le {C(N\lambda_p^{-l}+1)\over t-\epsilon_l}
                         \quad(t>\epsilon_l).
 \tag{3}
\]
Consequently one may choose a fixed \(c_*>0\) so small that at \(l_*=\lfloor c_*\log N\rfloor\) the trace norm is \(O(N^{1-\delta})\) for a fixed \(\delta>0\). Since every further factor is a contraction, for all \(l\ge l_*\), including the **critical** insertion duration \(r=\lceil\log_{\lambda_p}N\rceil+b\), one has
\[
      \|K_l\|_1=O(N^{1-\delta}),
 \qquad \#\{j:s_j(K_l)>t\}=O_t(N^{1-\delta})
             \quad(t>0\text{ fixed}).
 \tag{4}
\]
In particular the genuine chronological marked trace, at **any** integer \(m\ge l-1\), has the unconditional bound
\[
 \big|\operatorname{Tr}(U_N^mK_l)\big|
   =\left|\operatorname{Tr}\big(U_N^{m-l+1}
                   A_N^{\rm loc} U_N A_N^{\rm loc}\cdots U_N A_N^{\rm loc}\big)\right|
    \le \|K_l\|_1 .
 \tag{5}
\]
There are exactly \(l\) aperture effects at consecutive dates; (5) is an identity of actual quantum operators, not a phase-averaged semiclassical trace.

**Critical scale obstruction.** At \(r=\lceil\log_{\lambda_p}N\rceil+b\) with fixed \(b\), the classically collapsed mark in (1) is supported on a strip of physical area \(O(N^{-1})\), but its **isotropic** coherent-state quantization satisfies
\[
       \operatorname{Tr}{\cal A}_N(b_r)\le C,\qquad
       \|{\cal A}_N(b_r)\|_{\rm op}\le C N^{-1/2}.
 \tag{6}
\]
Thus at the critical area scale this positive anti-Wick effect is norm-small, not a sharp rank-one localization with unit effect. Furthermore there are exact axis-aligned strip symbols of this same width for which the ordinary Weyl quantization is a rank-one projection \(P\), while their isotropic coherent-state quantizations \(Q\) are trace one and satisfy
\[
                 \|P-Q\|_{\rm op}\to1,\qquad
                 \|P-Q\|_1\to2 .
 \tag{7}
\]
The two quantizations cease to be interchangeable at width \(N^{-1}\), even for a nonnegative smooth symbol with trace one. These explicit obstructions delimit (2): its error at the critical duration is not controlled by the subcritical Egorov argument. **No equality or small trace-error comparison of the true critical chronological marked operator and the W6 sharp orbit-run subtotal is claimed.** In particular neither (4) nor (5) bounds that orbit subtotal without a further, scale-sensitive trace theorem.

## 1. Exact coherent quantization versus ordinary Weyl at controlled derivatives

For a smooth symbol \(b\) let \(M_s(b)=\sum_{k\in\mathbb Z^2}(1+|k|)^s|\widehat b(k)|\), using the ordinary integer Weyl labels before finite aliasing. We use the coherent overlap identity in the ordinary midpoint convention of TRACE2249 §2: for the normalized \(G_0\), its Weyl expectation obeys
\[
 \langle G_0,W_N(k)G_0\rangle=e^{-\pi|k|^2/(2N)}+O(e^{-cN})
 \quad (|k|_\infty\le N/4).
\tag{8}
\]
At higher labels use only the exact unitary bound. The coherent frame analysis operator \(v\mapsto(N^{-1/2}\langle G_z,v\rangle)_z\) is an isometry; \({\cal A}_N(b)\) is its compression of the diagonal multiplier \(b(z)\). In particular \(\|{\cal A}_N(b)\|_{\rm op}\le\|b\|_\infty\) also for complex \(b\). For \(0\le b\le1\) it is a positive contraction.

By the actual Weyl covariance \(\langle G_z,W_N(k)G_z\rangle=e^{2\pi i k\cdot z}\langle G_0,W_N(k)G_0\rangle\), the coherent quantization of an individual character \(e_k(z)=e^{2\pi i k\cdot z}\) equals a scalar times the corresponding ordinary Weyl matrix. For \(|k|_\infty\le N/4\) that scalar is \(\langle G_0,W_N(k)^*G_0\rangle\): take the normalized trace against each of the orthogonal finite Weyl matrices; the discrete character sum vanishes at every other residue, and the matching coefficient is precisely that expectation. Thus (8) gives
\[
 \|{\cal A}_N(e_k)-W_N(k)\|\le C |k|^2/N+C e^{-cN}
\]
on the low box. This derivation does not assume the same scalar formula at an aliased label. Outside the box the difference is bounded by two, using the coherent multiplier contraction and exact Weyl unitarity, so its weighted Fourier tail is bounded by \(C N^{-2}M_2(b)\) for any smooth \(b\). Summing the two parts, with \(e^{-cN}\) absorbed, yields the actual operator-norm estimate
\[
                 \|{\cal A}_N(b)-\operatorname{Op}_N(b)\|
                                      \le C N^{-1}M_2(b).
 \tag{9}
\]
For real nonnegative \(b\), the exact trace is \(N^{-1}\sum_{z\in X_N} b(z)\) and its trace norm is this trace.

## 2. A subcritical true chronological marking estimate

The ordinary Weyl product inequality
\[
 \|\operatorname{Op}_N(c)\operatorname{Op}_N(d)
                  -\operatorname{Op}_N(cd)\|
                        \le C N^{-1}M_1(c)M_1(d)
\]
and the exact cubic-sine, ordinary Egorov estimate for true forward dates are established for the literal model in TRACE1388/2218/2249. Applied to the fixed smooth aperture, the latter gives
\[
 \|U_N^{-j}\operatorname{Op}_N(\chi)U_N^j
                       -\operatorname{Op}_N(\chi\circ F^j)\|
                          \le C N^{-2}e^{Cj}.
 \tag{10}
\]
The exponential derivative cost is genuine: each fixed-order chain derivative of the actual smooth iterate is bounded by \(C_s e^{C_sj}\); the one-step Duhamel error involves only fixed derivative/Wiener orders and telescopes by unitarity. Ordinary integer labels are used before aliasing, as in those sources. For the fixed aperture itself (9) then gives
\[
               \|A_j-\operatorname{Op}_N(\chi\circ F^j)\|
                                \le C N^{-1}e^{Cj}.
 \tag{11}
\]

For each fixed derivative order, \(b_l\) in (1) has derivative norms bounded by \(C_s e^{C_s l}\). This follows by the Leibniz rule: since each undifferentiated \(\chi\circ F^j\) has sup norm at most one, a derivative of fixed order \(s\) involves at most \(s\) differentiated factors, \(O_s(l^s)\) choices, and exponential growth bounded by \(e^{C_s l}\). Thus its needed Wiener norms also grow at most exponentially in \(l\), by a fixed larger derivative order and the Fourier tail estimate. In particular there is no product cost \(e^{Cl^2}\).

Let \(K_0=I,b_0=1\). With \(e_j=\|K_j-\operatorname{Op}_N(b_j)\|\), telescope
\[
 \begin{split}
 K_{j+1}-\operatorname{Op}_N(b_{j+1})
   ={}&A_j(K_j-\operatorname{Op}_N(b_j))\\
      &+(A_j-\operatorname{Op}_N(\chi\circ F^j))\operatorname{Op}_N(b_j)\\
      &+\operatorname{Op}_N(\chi\circ F^j)\operatorname{Op}_N(b_j)
                                   -\operatorname{Op}_N(b_{j+1}).
 \end{split}
\]
The first term costs at most \(e_j\) by contraction; the other two cost \(C N^{-1}e^{Cj}\) by (11), the Wiener product bound, and the exponential derivative estimates. Therefore \(e_l\le C N^{-1}e^{C'l}\). Applying (9) to \(b_l\) adds the same type of error and proves the first assertion of (2).

The classical support is controlled at every duration without a quantum approximation: if every \(\chi(F^j x)\) is nonzero for \(0\le j<l\), then the whole run is inside the fixed box \(U\). Exact local covariance forces its starting unstable coordinate to have magnitude \(\le C_U\lambda_p^{-(l-1)}\), with stable coordinate in the fixed inner chart range. Thus \(b_l\) is supported on a curvilinear rectangle of width \(O(\lambda_p^{-l})\) and fixed length. Since the product chart is uniformly bi-Lipschitz on a larger compact neighborhood, the union of square grid cells of side \(1/N\) attached to grid centers in this strip lies in the same chart with its widths enlarged by \(O(1/N)\). Its area is \(O(\lambda_p^{-l}+N^{-1})\). Hence the number of grid centers is at most \(C(N^2\lambda_p^{-l}+N)\), including any boundary centers, and
\[
       {\rm Tr}\,{\cal A}_N(b_l)\le C(N\lambda_p^{-l}+1).
\tag{12}
\]
No derivative estimate at scale \(\lambda_p^{-l}\) is needed for this exact discrete count.

Because \({\cal A}_N(b_l)\) is positive, combine (12) with \(\|K_l-{\cal A}_N(b_l)\|_1\le N\|K_l-{\cal A}_N(b_l)\|\), proving the trace-norm bound in (2). The elementary singular-value stability inequality \(s_j(K_l)\le s_j({\cal A}_N(b_l))+\epsilon_l\) follows directly from the variational characterization of singular values by subspaces of codimension \(j-1\); for the positive comparison its singular values are its eigenvalues. Markov's bound on these positive eigenvalues by their sum (12) gives (3).

Choose \(c_*>0\) so small that \(c_*(C'+\log\lambda_p)<1\). At \(l_*=\lfloor c_*\log N\rfloor\), the term \(e^{C'l_*}\) is \(O(N\lambda_p^{-l_*})\), and \(N\lambda_p^{-l_*}=O(N^{1-\delta})\) with \(\delta=c_*\log\lambda_p>0\). In particular \(\epsilon_{l_*}=o(1)\). Extra chronological factors on the left are contractions, so \(K_l\) for all \(l\ge l_*\) has trace norm and each singular value bounded by those of \(K_{l_*}\) (use the same variational characterization). This proves (4). Finally \(U^{l-1}K_l=A_N^{\rm loc}U A_N^{\rm loc}\cdots U A_N^{\rm loc}\) by cancellation of the Heisenberg conjugations; multiply by \(U^{m-l+1}\) and use the exact trace dual norm inequality to obtain (5). This is a true chronological positive mark at each date, despite \(K_l\) itself not being selfadjoint.

## 3. Exact critical scale of the collapsed isotropic mark

The periodized coherent overlap formula underlying (8) also bounds, for any pair of grid centers \(z,z'\), the absolute overlap
\[
           |\langle G_z,G_{z'}\rangle|
                   \le C e^{-cN\,{\rm dist}(z,z')^2}.
 \tag{13}
\]
Indeed express the difference by its centered ordinary Weyl label in the box \([-N/2,N/2]^2\). The exact Gaussian completion and Poisson summation of TRACE2249 §2 give a sum of deck Gaussians of magnitudes \(C e^{-\pi|k+N n|^2/(2N)}\), \(n\in\mathbb Z^2\). Every term is bounded by an absolute convergent Gaussian tail times the exponential of a fixed fraction of the minimal displacement squared. This proves (13) on the full finite torus, even when several deck terms share the minimum.

At \(r\) as in the theorem the support strip has width \(O(1/N)\). The number of grid centers in its intersection with any ball of radius \((R+1)/\sqrt N\) is at most \(C(R+1)\sqrt N+C\), for all integers \(R\ge0\). To see this, enlarge the strip and the ball by a grid-cell diameter \(O(1/N)\). In the larger fixed product chart their intersection has unstable width \(O(1/N)\), stable length \(O((R+1)/\sqrt N+1/N)\), by the Lipschitz inverse chart. Multiply the resulting area bound by \(N^2\). For a ball crossing a coordinate seam use its bounded number of local lifts; for \(R\ge\sqrt N\) the global strip count \(O(N)\) gives the same bound. All constants are uniform in the center.

Write \(Q_b\) for the matrix with columns \(\sqrt{b_r(z)}G_z\) for the grid centers of the strip. Then \({\cal A}_N(b_r)=N^{-1}Q_b Q_b^*\), and its op norm is \(N^{-1}\|Q_b^*Q_b\|\). Because all weights are between zero and one, the absolute row sums of this Gram matrix are bounded by sums of the overlaps (13). In successive Gaussian shells about any row center, the above count gives
\[
 \sum_{z'\ {\rm in\ strip}}|\langle G_z,G_{z'}\rangle|
     \le C\sqrt N\sum_{R\ge0}(R+1)e^{-cR^2}\le C'\sqrt N .
\]
The Hermitian row-sum bound proves the op-norm assertion in (6). The trace assertion is (12) at the critical duration. This is a property of the **collapsed isotropic coherent effect**, not of the noncommuting chronological product \(K_r\).

## 4. A sharp finite strip example and what is missing for orbit-run deletion

Choose a fixed smooth real bump \(\vartheta\) supported in \((-a,a)\) with \(0<a<1/2\), \(0\le\vartheta\le1\), \(\vartheta(0)=1\), and consider the ordinary torus symbol
\[
                      c_N(q,p)=\sum_{\ell\in\mathbb Z}
                                      \vartheta(N(q-\ell)).
\]
It is nonnegative smooth and supported in an axis-aligned strip of width \(2a/N\). In the ordinary Weyl convention its quantization is multiplication by \(c_N(j/N)\) in the position basis (or the corresponding polarization after a fixed coordinate exchange); this follows directly from the Fourier series in the position coordinate alone. Exactly one sampled position has value one and all others have value zero. Thus \(P=\operatorname{Op}_N(c_N)\) is a rank-one orthogonal projection. The exact coherent effect \(Q={\cal A}_N(c_N)\) is positive and has trace \(N^{-1}\cdot N=1\), because the strip has exactly one row of \(N\) phase-space grid centers. The Gaussian Gram estimate just proved for a width-\(O(1/N)\) strip gives \(\|Q\|\le C N^{-1/2}\). Consequently \(\|P-Q\|\ge1-O(N^{-1/2})\); since both \(P,Q\) are positive contractions, this norm is at most one. For the trace norm use the test operator \(2P-I\), of norm one:
\[
 \|P-Q\|_1\ \ge\
   \big|\operatorname{Tr}((2P-I)(P-Q))\big|
           =2(1-\operatorname{Tr}(PQ))\ge2-O(N^{-1/2}).
\]
The upper bound is two by the triangle inequality and their positive traces one. This proves (7) by a concrete ordinary finite-quantization calculation. This strip example is not an assertion that the curved physical strip has this same rank-one Weyl symbol; it demonstrates why the two quantizations cannot simply be interchanged based only on equal area and positivity at this scale.

In the physical fixed-point insertion theorem the r-date run criterion is geometric and exact for the true periodic roots. Its smoothed classical product analogue is precisely \(b_r\), supported on the critical strip just analyzed. The exact chronological **quantum** product is \(K_r\). Estimate (2) links the two quantizations only at a sufficiently short subcritical logarithmic duration; at \(r\sim\log N/\log\lambda_p\) its operator error need not tend to zero and its trace error is not controlled. The isotropic collapsed effect at that scale obeys (6), and the elementary example (7) rules out a generic critical-strip Weyl/anti-Wick replacement in operator or trace norm. A genuinely anisotropic or local hyperbolic quantum propagation estimate, together with a trace formula that preserves the actual run insertion through the Heisenberg return, is necessary to turn the exact quantum operator bound (5) into a bound for the selected signed orbit-run total. No such transfer is assumed, and the result does not settle the unmarked canonical plateau or the fine signed complement.

