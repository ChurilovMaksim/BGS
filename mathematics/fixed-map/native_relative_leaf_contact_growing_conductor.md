# Relative analytic leaf contact and logarithmic mixed clocks at polynomial resolution

**Claim:** `BGS-TRACE-1116`.

**Actual operator and scope.** \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), \(N=41^n\), zero character. Keep the actual classical \(G=S\Phi_g^\kappa\), \(F=G^{-1}\), \(\kappa=\tau/(2\pi)\), \(S=\begin{pmatrix}3&4\\2&3\end{pmatrix}\), and use the exact finite Weyl torus translations. This extends the reviewed [fixed macroscopic rate](native_log_clock_torsion_color_analytic_leaf_contact.md) to translations shrinking polynomially. Credit TRACE-1076 for prior all-shift mixed classical nonconjugacy, quantum trace localization, and triple-logarithmic adaptive row method. The new input is **relative finite-order analytic leaf separation with actual first parameter derivatives**, giving logarithmic clocks and power-small errors for growing conductor. No actual Pell clock, signed long trace, fixed-state bound, or BGS limit is claimed.

Let \(D=\max(|a|,|b|)\) for centered physical shifts on the torus. Fix \(0<\epsilon<1\). Then there exist \(c,\gamma,C>0\) (depending on \(\epsilon\) and fixed map, not the translations or conductor) such that
\[
 |\mathrm{tr}_N(W_a^* U_N^r W_b U_N^{-s})|\le C N^{-\gamma},
 \quad 1\le |r|+|s|\le c\log N,\quad D\ge N^{-\epsilon}.
\tag{1}
\]
At \(r=s=0\) use exact Weyl orthogonality instead. The torus shifts of the nonzero \(p\)-power torsion labels of conductor \(p^d\), \(p=41\), have minimum \(p^{-d}\) up to the fixed label convention, so all isotropic conductors \(p^d\le\sqrt N\) are covered. For unequal clocks the shift threshold can be omitted entirely. The new bound is mixed in both label and clock.

## 1. Centered analytic leaf graphs depend \(C^1\) on their real center into a fixed holomorphic Banach space

Use unstable/stable eigenvectors \(e_u=(1,1/\sqrt2),e_s=(1,-1/\sqrt2)\), eigenvalue \(\lambda=3+2\sqrt2\), and the reviewed recentered holomorphic maps
\[
 G(x+(u,v))-G(x)=(\lambda u,\lambda^{-1}v)+E_x(u,v),
 \quad E_x(0)=0,\quad |DE_x|\le C|\kappa|
\tag{2}
\]
on a fixed complex tube about each real x. For \(G^{-1}\) swap the adapted axes. On the fixed radius \(R\) longitudinal disc use the Banach sup norm \(B=H^\infty(D_R)\) on anchored holomorphic graphs \(\varphi(0)=0\), real on the real axis. The anchored cone of slope-bound \(1/100\) is contained in the open sup ball \(\|\varphi\|_B<.02R\); the transform is defined in that open ball, not merely on the cone. The longitudinal inverse \(u=u_\varphi(u')\) for the graph transform satisfies \(|u|<R/2\) by the same complex fixed point \(u=\lambda^{-1}(u'-E_{x,u}(u,\varphi(u)))\), uniformly with strict margin. Derivatives of any nearby holomorphic \(\varphi\) at these inputs are uniformly bounded by Cauchy. The stable output is \(\lambda^{-1}\varphi(u)+E_{x,v}(u,\varphi(u))\), centered at \(Gx\).

For graphs at the same center, \(|u_\varphi-u_\psi|\le C|\kappa|\|\varphi-\psi\|_B\), by their exact contraction equations. The anchored Schwarz lemma gives
\[
 |(\varphi-\psi)(u_\varphi)|\le \tfrac12\|\varphi-\psi\|_B,
\]
because \(|u_\varphi|<R/2\). Consequently the anchored graph transform \(\Gamma_x\) has contraction \(q\le\lambda^{-1}/2+C|\kappa|<1/10\) in B, uniformly even in a neighborhood of the invariant cone, by comparing the outputs and using the bounded interior derivatives. Its joint first and second Fréchet derivatives in x and \(\varphi\) are uniformly bounded in an open fixed neighborhood of the cone. One justification is the uniformly interior holomorphic fixed-point formula: evaluation \((\varphi,u)\mapsto\varphi(u)\) is jointly holomorphic with bounded derivatives on \(|u|\le R/2\) by Cauchy, and the Picard inverse iterates for \(u_\varphi\) converge uniformly on an open neighborhood of these inputs. The centers x have a small common complex tube by (2). Thus the graph transform is jointly holomorphic there (before restricting to real x and real-on-real graphs), and Cauchy on smaller neighborhoods bounds its first/second derivatives. In particular \(\|D_\varphi\Gamma_x\|_{B\to B}\le q\) by the same contraction estimate on open input neighborhoods. No boundary derivative loss in B is used.

The field of centered unstable graphs is the uniform fixed point of \(f_{n+1}(x)=\Gamma_{G^{-1}x}(f_n(G^{-1}x))\), beginning with the zero graph. The exact pullback is on the torus of centers (lifts differing by a lattice element have identical centered graph shapes). Because \(\mathrm{Lip}(G^{-1})<7\) in the adapted coordinate norm, \(q\mathrm{Lip}(G^{-1})<1\). On differentiation of the iteration, uniform \(D_x\Gamma\) bounds and this product give uniformly bounded \(Df_n\). In the difference of the derivative equations, the terms with altered derivative coefficients are \(O(\|f_n-f_{n-1}\|_\infty)\) by the bounded second derivatives and uniform derivative bound. The remaining term is at most \(q\mathrm{Lip}(G^{-1})\|Df_n-Df_{n-1}\|_\infty\). The supremum differences of the graphs are geometrically summable; this scalar inhomogeneous contraction makes the derivative differences geometrically summable as well (or \(n q^n\) if rates coincide). Hence the field \(x\mapsto\varphi_x\) converges in \(C^1(\mathbb T^2;B)\). Cauchy then gives \(C^1\) with values in every fixed \(C^K\) on a smaller longitudinal interval, uniformly. The same proof holds for the stable graphs by using \(G^{-1}\). In particular all these slope fields are \(C^1\) as scalar functions of x, and local leaf boxes are bi-Lipschitz. The uniform derivative of \(x\mapsto\varphi_x\) gives the specific propagated translated-initial-graph error needed below:
\[
 \|\text{transformed }T_b W^u(y)\text{ graph}
          -\text{true }W^u(G^r(y+b))\text{ graph}\|_{C^K}
       \le C_K q^r |b|.
\tag{3}
\]
Both image graphs are centered at the same true image point. At their initial common center \(y+b\), their exact holomorphic graph shapes are \(\varphi_y\) and \(\varphi_{y+b}\), differing by \(O(|b|)\) in B; iterate the contraction along their common centered orbit and use Cauchy. Reverse foliation handles negative r.

## 2. Relative finite-order separation of a translated and a true leaf

Use the reviewed fact that each stable/unstable slope field has two nonzero Fourier coefficients at an independent unimodular basis, so has no torus translation period, and each true analytic fixed-foliation leaf is dense. By analytic continuation of global lifted longitudinal graphs, no nonzero torus translation sends any open such leaf arc into any leaf of the same foliation. The periodic scalar slope field also has no nonzero constant direction a with \(\partial_a\ell\equiv0\): the two Fourier coefficients would require \(a\) to be orthogonal to two independent frequencies. This derivative implication uses the \(C^1\) just proved.

Align the longitudinal centers of a candidate translated graph and genuine graph, so \(x+a\) is the lifted translated center and \(x+a+t e_s\) is the genuine center on the same longitudinal coordinate (for the stable foliation exchange the basis axes). Their graph difference on the common central disc is
\[
 \Psi_{x,a,t}(u)=\varphi_x(u)-t-\varphi_{x+a+t e_s}(u).
\]
Here a is a shortest torus lift, and t is bounded by the fixed graph comparison radius. There exist \(K<\infty\), \(c_*>0\) such that, uniformly in the compact graph parameters and at every central longitudinal comparison point,
\[
 \max_{0\le j\le K}|\Psi^{(j)}_{x,a,t}(u)|\ \ge\ c_*(|a|+|t|),
 \qquad
 \|\Psi_{x,a,t}\|_{C^{K+1}}\le C_K(|a|+|t|).
\tag{4}
\]
The upper bound is the \(C^1\) base-center estimate and Cauchy. For parameters separated from \((a,t)=0\), failure of every finite order would produce a compact limit with identical analytic graph arcs. If \(a\ne0\) that would be a translation of a leaf to another, excluded above. If \(a=0,t\ne0\), equality would require different heights at the same longitudinal center to be equal, impossible. Multiple possible centered lifts only occur on a compact nonzero-shift seam; evaluate each actual lift with t, no continuity through a change in representative is needed.

At \((a,t)\to0\), divide by \(|a|+|t|\) and choose a limit \((a_0,t_0)\), \(|a_0|+|t_0|=1\). The normalized analytic functions converge in every fixed \(C^K\) on the central interval to
\[
 -t_0-D_x\varphi_x(\,\cdot\,)[a_0+t_0 e_s].
\tag{5}
\]
It cannot vanish identically. Evaluation at u=0, where all graphs are anchored, would give \(t_0=0\), so \(D_x\varphi_x(\cdot)[a_0]=0\). The recentering identity provides the needed propagation of this vanishing without assuming transverse real analyticity. For \(y=x+u_0e_u+\varphi_x(u_0)e_s\), on overlapping leaf charts,
\[
 D_y\varphi_y(v)[a_0+D_x\varphi_x(u_0)[a_0]e_s]
   =D_x\varphi_x(u_0+v)[a_0]-D_x\varphi_x(u_0)[a_0].
\tag{6}
\]
This follows by differentiating \(\varphi_y(v)=\varphi_x(u_0+v)-\varphi_x(u_0)\) at a fixed \(u_0\), using the established Banach-valued \(C^1\). When the derivative graph vanishes in the x chart, (6) makes it vanish locally in the y chart with direction \(a_0\) unchanged, and holomorphic identity extends it throughout that chart. Iterate along the global leaf. Differentiating \(\varphi'_x(u)=\ell(x+u e_u+\varphi_x(u)e_s)\) then shows \(\partial_{a_0}\ell\equiv0\) on that full leaf, hence globally by density and continuity. This contradicts the two Fourier witnesses and \(|a_0|=1\). Thus (5) is nonidentically zero for every limiting normalized direction. If no uniform finite \(K\) and lower constant worked in (4), a sequence of normalized contact jets of growing order would converge (through the preceding compact families) to an analytic limit with all derivatives zero at a point, impossible. The dependence in (4) includes the case \(|t|\gg|a|\).

A perturbation with \(C^{K+1}\) norm at most \(\tfrac12 c_*(|a|+|t|)\) keeps the finite-order lower bound and a uniform upper bound for the normalized difference. Subdivide comparison intervals at a sufficiently small fixed mesh; on each piece one derivative stays above a uniform constant for this normalized difference, by the upper next-derivative bound. Divided differences then bound length of \(\{|\Psi+\mathrm{perturbation}|\le C\delta\}\) by
\(C(\delta/(|a|+|t|))^\alpha \le C(\delta/|a|)^\alpha\) for some \(\alpha>0\). If the ratio is not small use the trivial length cap. The same reasoning applies to the stable foliation.

## 3. Relative two-clock area bound

Uniformly for \(D>0\), integer r,s not both zero, and \(0<\delta\le1\),
\[
 \mathrm{area}\{y:d_\mathbb T(G^r(y+b),G^s(y)+a)\le\delta\}
  \le C e^{C(|r|+|s|)}(\delta/D)^\alpha.
\tag{7}
\]
First arrange \(|a|\ge|b|\): if not, reparametrize \(x=G^s y\) and apply \(G^{-r}\) to the nearby target points. This changes the event into
\(G^{-r}(x+a)\) near \(G^{-s}(x)+b\), with radius enlarged by at most \(e^{C|r|}\) and no area loss. Both clocks are now negated, translations swapped. If only the right exponent s has large modulus, set \(y'=y+b\) and interchange sides: \(G^s(y'-b)\) near \(G^r(y')-a\), preserving \(|a|\ge|b|\) and area. Thus whenever a clock is large, use \(|r|\ge r_0\) on the left and \(|a|=D\). By replacing G with \(G^{-1}\) when \(r<0\), use the appropriate unstable (originally stable) foliation.

Fubini in bounded leaf flow boxes. On each initial native unstable arc \(y(v)\), the right image is exactly the translation of a true unstable leaf even for arbitrary signed s. The left image is a graph \(C^{K+1}\)-close, within \(C q^{|r|}|b|\), to the true unstable graph through its image center, by (3). Divide the initial arc into \(O(e^{C(|r|+|s|)})\) pieces small enough that both images and their intermediate image pieces stay in fixed-radius graph charts (use the exact global bound on real derivatives of iterates and inverse iterates). On any piece with a hit at small \(\delta\), one lattice offset aligns the two image charts; the offset is unique on that short piece. Take the true approximating graph for the left image and recenter it at the **same longitudinal coordinate** as the translated right center, at a point in the central overlap. Its height differs from the translated center's height by some t; this is precisely the comparison of §2. Recentring this true graph is translation in the longitudinal coordinate; it does not change the \(C^{K+1}\) error between actual left and approximating graph on the slightly smaller overlap. Since \(|b|\le|a|\le |a|+|t|\), choose \(r_0\) fixed so \(C q^{|r|}|b|\le\tfrac12 c_*(|a|+|t|)\). At a hit, longitudinal difference is \(O(\delta)\); comparing heights at the same longitudinal coordinate incurs only \(O(\delta)\) by bounded graph slope. Section 2 then estimates sublevel length by \(C(\delta/D)^\alpha\) in the right image longitudinal parameter. Its pullback costs at most \(e^{C|s|}\), since any signed G-iterate along this invariant foliation has longitudinal derivative bounded below by the inverse map derivative bound in its fixed cone. Sum pieces and integrate the leaf transverse coordinate. This proves (7) for at least one large clock.

For the finite residual \(r\ne s\), the torus maps being compared have different homology \(S^r,S^s\), so are nonidentical for every shift including zero. The squared-sine displacement is periodic and analytic, and its finite-order sublevel constant is uniform by compactness of the shifts. Its absolute \(C\delta^\alpha\) bound is stronger than required up to fixed constants. For \(r=s\ne0\) finite, use the periodic analytic functions
\[
 D^{-2}\sum_{\ell=1}^2\sin^2(\pi [G^r(y+b)-G^r(y)-a]_\ell).
\]
At nonzero separated D, mixed nonconjugacy of TRACE-1076 excludes any identically zero member. At \(D\downarrow0\) with normalized shifts \((a_0,b_0)\), the family extends in every fixed derivative order to \(\pi^2\sum_\ell[(DG^r(y)b_0-a_0)_\ell]^2\) on compact normalized parameter sets (Taylor on the finite-r analytic tube, squared sine has a quadratic zero). This limit is not identically zero: an identity \(DG^r(y)b_0=a_0\) implies by integration \(G^r(y+t b_0)=G^r(y)+t a_0\) for all real t. For sufficiently small nonzero t this contradicts the audited all-shift mixed nonconjugacy, as \(\max(|a_0|,|b_0|)=1\). Hence normalized finite-type compactness and real directional slicing, as in §2, give \(C(\delta/D)^\alpha\). This finishes (7), also for F by reversing time. The case \(r=s=0\) is deliberately excluded from (7); use exact quantum orthogonality there.

## 4. Quantum estimates and growing-color consequences

Repeat the TRACE-1076 fixed-derivative trace localization on \(T_{-a} F^r T_b F^{-s}\) with mesh \(\delta_N=N^{-1/40}\). Operator errors are bounded by \(C N^{-1}\delta_N^{-20}e^{C(|r|+|s|)}\), and after the area-preserving change \(x=F^s y\), (7) bounds the near set by \(C e^{C(|r|+|s|)}(\delta_N/D)^\alpha\) (any further Lipschitz enlargement is absorbed into the exponential). If \(D\ge N^{-\epsilon}\), \(\epsilon<1/40\), choose c sufficiently small in \(|r|+|s|\le c\log N\). Both terms are \(O(N^{-\gamma})\) for a fixed positive \(\gamma\). Exact Weyl covariance and the genuine actual map, not a random kick iteration, are used throughout.

In particular the mixed centered short Gram of TRACE-1076 holds through \(H\asymp\log N\) with \(\epsilon_N=O(N^{-\gamma})\) for the entire growing isotropic group \(p^d\le N^{1/100}\) (for \(n\ge2d\)); the smallest translation length is \(p^{-d}\). All its dimension-free row/adaptive Frobenius proofs transfer with that H and \(\epsilon_N\). Arbitrary adaptive permutations are thus permitted whenever \(kH N^{-\gamma}\to0\) with \(k=p^{2d}\), a genuinely polynomial color range below the smaller conductor/Gram exponent. Sparse Fourier permutations may have mean complexity \(o(N^\gamma/H)\). This gives \(O(1/\log N)\) shifted interval collision excess and analogous oldform concentration bounds. Constants/exponents are not claimed numerically practical at the literal tiny coupling.

For clarity, the local-eigenstate bound of the fixed-macroscopic proof also now holds **uniformly for growing d**. For one nonzero torsion source \(W_b\) use \(C_b=H^{-1}\sum_{h<H}\mathrm{Ad}(U)^h W_b\). For all \(|j|\le H\), after choosing H smaller than the corridor by a fixed factor, (1) and cyclicity give
\(\mathrm{tr}_N(U^j C_b^*C_b)=\mathbf1_{j=0}/H+O(N^{-\gamma})\), uniformly in b. A nonnegative degree \(<H\) arc majorant from the Fejér convolution gives
\[
 N^{-1}\sum_{\theta_j\in I}|\langle\psi_j,W_b\psi_j\rangle|^2
   \le C(|I|+H^{-1})/H .
\]
Finite color-character Parseval is a normalized \(1/k\) average over the nonzero b's, not a sum losing k. Therefore
\[
 N^{-1}\sum_{\theta_j\in I}\sum_\chi
       |\langle\psi_j,P_\chi\psi_j\rangle-1/k|^2
       \le C(|I|+H^{-1})/H
\tag{8}
\]
uniformly in every moving spectral arc I, every \(k=p^{2d}\) as above, and all orthonormal eigenbases (repeated levels are harmless). For each resolved arc with \(\#I\gtrsim N|I|\) and \(|I|\gtrsim H^{-1}\), or simply the full circle, Markov gives for all but \(O_\varepsilon(H^{-\varepsilon})\) of its eigenstates
\[
 \sum_\chi |\langle\psi_j,P_\chi\psi_j\rangle|^2
   \le 1/k+H^{-1+\varepsilon}.
\]
Thus when \(k\ge H\), the actual individual color Rényi-2 entropy on this density-one set is \(\ge(1-\varepsilon)\log H-\log 2\). This is not a no-condensation bound for *every* eigenstate; (8) at microscopic arcs bounds normalized mass, not the exceptional unweighted square tail or a fixed Pell date.


## 5. Stable open finite-Fourier class and all large odd dimensions

The logarithmic estimate is not confined to the single algebraic generator. Fix the finite Fourier coefficient space of the previous open kicked-cat class (include the actual real \(g\)); there is a possibly smaller open neighborhood \(\mathcal O\) of \(g\) in this finite-dimensional real coefficient space such that (1) holds uniformly for the actual quantizations
\[
 U_N(f)=\exp(i\tau N\operatorname{Op}_N(f))M_N,\quad f\in\mathcal O
\]
on all sufficiently large **odd** N. No arithmetic spectral simplicity is assumed. The color specialization still requires the stated isotropic torsion sectors (for example \(N=41^n\)); the arbitrary-shift quantum estimate is for all odd N.

Here is the order of the argument, to avoid choosing the neighborhood circularly. First take a small closed coefficient ball \(B_0\) about \(g\) inside the analytic structural stability neighborhood of the cat. The recentered complex map estimates hold uniformly on this compact family, still with \(q\mathrm{Lip}(G_f^{\pm1})<1\). Finite graph iterates and their x derivatives depend continuously on f in the Banach norms above; uniform convergence of the graphs and their derivatives is given by the same uniform inhomogeneous contraction. Hence both centered holomorphic leaf fields are jointly continuous in \((f,x)\) with their x derivative in B. In particular stable/unstable slope functions and the two selected nonzero Fourier coefficients for each vary continuously. Take \(B_0\) smaller if needed so all four witnesses remain nonzero. All native leaves remain dense by structural stability. Thus for **every** f in this compact initial ball there are no translated leaf coincidences or constant directional kernels of the slope. The relative finite-order graph argument of Section 2 works jointly on this compact family and gives **uniform** \(K,c_*\). Now choose one common \(r_0\) in the large equal/unequal clock comparison; no short mixed nonconjugacy for perturbed f has yet been used.

Only after fixing \(r_0\), shrink \(B_0\) further to a positive-radius ball \(B_1\) if necessary. For each of the finitely many short equal nonzero r, at the literal g the normalized squared-sine displacement family of Section 3, including the small-shift normalized-direction limits, has a strictly positive compact min-sup. It depends jointly continuously on f and all these compact parameters: away from \(D=0\) this is finite iterate continuity, and at \(D\downarrow0\) the uniform C² bound on the same finite iterate gives the directional derivative limit uniformly in f. Thus this same nonidentity/min-sup condition persists on \(B_1\). The corresponding normalized finite-jet estimates follow by the same analytic compactness in parameters. For finitely many unequal short clocks, different homology actions exclude identity for all f in the ball even at zero shifts. All previous uniform leaf estimates are inherited by the smaller ball. This proves (7) uniformly on \(B_1\).

Finally the ordinary midpoint product/commutator estimates use a bounded fixed number of symbol derivatives; on \(B_1\) the finite-support Hamiltonians and their fixed-time flows lie in a bounded compact family, with uniform fixed-composition derivatives, and metaplectic and Weyl covariance are exact for the same odd-N conventions as FM-001. Thus the TRACE-1076 normalization, square partition and exponential error constants in Section 4, and the coherent-state localization below, are uniform on the family. Set \(\mathcal O\) to the interior of \(B_1\). The estimate (1) holds for all grid shifts with physical \(D\ge N^{-\epsilon}\); it makes no claim for smaller translations (in particular the smallest one-cell shifts). The color, Bessel and local spectral consequences follow without requiring simple eigenvalues or algebraic coefficients.


## 6. Adaptive colour return at polynomially growing resolution

By (1), for centered Weyl positions with max physical shift ≥N^-ε (ε=1/100), for every equal signed clock 1≤|r|≤H_N=floor(c logN), mixed conjugated trace magnitude ≤ε_N=C N^-γ. Constants fixed at literal tau. On N=p^n, p=41, choose any conductor d≤ε n, n≥2d, nonzero torsion characters have macroscopic-in-the-polynomial-sense shift at least p^-d≥N^-ε. Let k=p^{2d} be the number of commuting colours, W_b the exact character reps with normalized Hilbert--Schmidt norm one.

For an arbitrary consecutive block I, h≤H_N, source character b≠0 and arbitrary adaptive centered target unit vector Z_m in span of the nonzero W_a, write Z_m=Σ_a z_{ma}W_a and L_m=Σ_a|z_{ma}|. The vectors Ad(U)^(-m)Z_m each have norm one; for unequal m,m' their inner-product magnitude ≤ε_N L_m L_m' by the log mixed trace estimate. For any vector of coefficients v, off-diagonal Gram quadratic form bounded by ε_N (Σ|v_m| L_m)^2 ≤ε_N||v||²Σ L_m². Its norm ≤1+ε_NΣ L_m². Apply Bessel to W_b:
Σ_{m∈I}|<Z_m,Ad(U)^mW_b>|² ≤1+ε_NΣ_{m∈I}L_m².
This is the exact TRACE1076 argument with larger H; arbitrary time origins allowed because only differences enter.

For adaptive affine reference V_m, covariance implies its coarse Weyl chord probability Fourier coefficient at b≠0 is a unit scalar times <W_{a(m,b)},Ad(U)^m W_b> (allow time reversal as in TRACE1076), a(m,b)≠0; hence L_m=1. Parseval and averaging over b give
Σ_{m∈I} sup_{V_m} ||π_{m,d}-unif||₂² ≤(k-1)/k (1+h ε_N).
This is uniform in d≤ε n and any integer block, and sup is legitimate since each date can be optimized independently. At h=H, if k≥H and η>0, all but O(H^{1-η}) clock dates have collision ≤1/k+H^{-1+η} for every affine reference. Rényi-2 entropy ≥(1-η)log H−O(1). Same spotwise conclusions about finite grades and normalized adaptive overlaps from TRACE1076 with H=logN. No full total variation conclusion.

For arbitrary adaptive permutations of all k colours, in the centered Weyl basis the corresponding unitary columns have l1²≤k-1, and the block-return probability R_m(σ) is k^-1 + k^-1 ReΣ_{b≠0}<Z_{mb},Ad(U)^m W_b>. Jensen with Bessel gives
(1/h) Σ_{m∈I} |R_m(σ_m)-1/k|² ≤1/h+ε_N k.
In particular choose d≤ε' n, ε'=min(ε,γ/4,1/4)>0, k≤N^{γ/2}. Then H k ε_N→0. For every such conductor (grows polynomially in N if d=floor(ε'n)) and every h≤H, the bound is ≤(1+o(1))/h, and for larger consecutive windows partition blocks, gives O(1/min(h,H)). This is genuine uniform logarithmic-clock suppression of all adaptive permutation fits at polynomially growing color resolution, rather than triple-log. Every unit normalized operator supported entirely in the chosen permutation blocks has squared overlap with U^m ≤R_m, by block Cauchy. It gives at most O(1) large adaptive fits per H-block at any fixed excess, no assertion on isolated Pell dates or unweighted BGS. All derivation uses only proven equal-clock mixed estimate, no extension to both shrinking unequal clocks.

For centered unit X in this same growing torsion span at the reduced depth, the compressed spectral measure of Ad(U) on arcs of radius 1/H is at most O(1/H), uniformly in rotations: the nonzero short Fourier coefficients of its measure have modulus at most C N^-γ ||coeff X||₁² ≤C k N^-γ, and a normalized positive Fejér test bounds the arc by C(H^-1+kN^-γ). This is an operator compressed angular-mass bound, not a local law for individual Floquet eigenphases.


## 7. Gaussian-state localization: the two-clock threshold improves to any exponent below 1/2

This replaces the conservative quantum partition in Section 4 if desired. All results of Sections 1–3, including the relative classical numerator \(\delta/D\), are unchanged. Fix \(0<\alpha<1\). On the position lattice use the normalized periodized real Gaussian fiducial \(g_{N,\alpha}(x)\) with raw envelope \(\sum_{m\in\mathbb Z}\exp[-\pi(x+mN)^2/\sigma^2]\), \(\sigma=N^{1-\alpha}\). In q,p order its physical uncertainties are \(N^{-\alpha},N^{-(1-\alpha)}\). More precisely, for modulation \(M_k=e_N(kx)\) and shifts \(S_\ell\),
\[
 \|(M_k-I)g_{N,\alpha}\|\le C |k|\,N^{-\alpha},\qquad
 \|(S_\ell-I)g_{N,\alpha}\|\le C|\ell|\,N^{-(1-\alpha)}.
\tag{9}
\]
The first follows from the centered position second moment \(\sum_x |x|_N^2|g(x)|^2=O(\sigma^2)\); periodized tails beyond the central fundamental interval are exponentially small compared with the norm, and Gaussian lattice sums give normalization square \(\asymp\sigma\). For the second, telescope integer shifts from the one-step norm. Before normalization the one-step square sum is bounded by the \(L^2\) integral of the derivative of the periodized Gaussian on one period, using Cauchy on each unit interval. The integral is \(O(\sigma^{-1})\) by scaling the ordinary Gaussian derivative and summing the exponentially small overlaps; after normalization this is \(O(\sigma^{-2})\).

The ordinary midpoint Weyl matrix for Fourier mode \((k,\ell)\) is a product \(M_k S_\ell\) times a unit scalar with exponent of size \(O(k\ell/N)\), using the ordinary half phase rather than the raw modular representative. Its action on the fiducial differs from the identity by at most
\[
 C( |k|N^{-\alpha}+|\ell|N^{-(1-\alpha)}).
\tag{10}
\]
Indeed the phase bound is their product up to an absolute constant; if both summands are \(\le1\) use the sum, otherwise the trivial bound 2 suffices. For exact Weyl translates \(\psi_z^\alpha\) of the fiducial label the grid centers \(z\) so conjugating any ordinary Weyl Fourier mode multiplies it by \(e^{2\pi i(k,\ell)\cdot z}\); this is just the exact modular symplectic label orientation. Then for fixed smooth f
\[
 \|(\operatorname{Op}_N(f)-f(z))\psi_z^\alpha\|
       \le C N^{-\mu}\|f\|_{C^4},
       \qquad \mu=\min(\alpha,1-\alpha).
\tag{11}
\]
Apply (10) termwise; \(\sum_v |v||\hat f(v)|\le C\|f\|_{C^4}\) on the two-dimensional torus. If f depends only on q, replace \(N^{-\mu}\) by \(N^{-\alpha}\), and if only on p use \(N^{-(1-\alpha)}\). The exact tight frame resolution is the Weyl twirl
\[
 \operatorname{Av}_{z\ {\rm grid}}|\psi_z^\alpha\rangle\langle\psi_z^\alpha|=I/N.
\tag{12}
\]
It follows from Weyl orthogonality or irreducibility, for any unit fiducial.

Let \(V=W_a^* U^r W_b U^{-s}\) and \(C=T_{-a}F^rT_bF^{-s}\), with the corresponding exact Egorov orientation. Use \(\alpha=1/2\). For each of the four fixed real coordinate functions \(f=\sin 2\pi q,\cos 2\pi q,\sin 2\pi p,\cos 2\pi p\), apply actual fixed-derivative logarithmic Egorov and (11) also to \(f\circ C\):
\[
 \|(\operatorname{Op}_N(f)-f(Cz))V\psi_z^{1/2}\|
       \le C N^{-1/2}e^{C(|r|+|s|)}.
\]
Indeed the \(C^4\) derivatives of the pullback grow at most exponentially in both clocks, while the Egorov remainder is \(O(N^{-2}e^{C(|r|+|s|)})\). The corresponding initial state error in (11) is \(O(N^{-1/2})\). Subtract the two matrix elements of the same selfadjoint Op(f). At least one of the four coordinate differences has size at least \(c\delta\) if \(d(Cz,z)>\delta\). Consequently
\(|\langle\psi_z,V\psi_z\rangle|\le C N^{-1/2} e^{C(|r|+|s|)}/\delta\) off that near-set. In (12), the fraction of grid points in the near-set is bounded by the area of its full grid-cell enlargement, contained in the displacement sublevel of radius \(\delta+C e^{C(|r|+|s|)}/N\) by the Lipschitz bound on C. Thus relative (7), with the area-preserving reparametrization described earlier, yields
\[
 |\mathrm{tr}_N V|\le
 C N^{-1/2} e^{C(|r|+|s|)}/\delta
 +C e^{C(|r|+|s|)}
       \left(\frac{\delta+C e^{C(|r|+|s|)}/N}{D}\right)^{\alpha_*},
\tag{13}
\]
where \(\alpha_*>0\) denotes the relative leaf exponent, not the Gaussian squeezing. For every fixed \(\epsilon<1/2\), choose \(\epsilon<\beta<1/2\), set \(\delta=N^{-\beta}\), then choose c small in \(|r|+|s|\le c\log N\): (13) is \(O(N^{-\gamma})\) whenever \(D\ge N^{-\epsilon}\). Unlike the direct phase-space partition, Gaussian localization uses no derivatives of \(\delta\)-dependent cutoffs. All constants are uniform on the compact open-class sub-ball from Section 5.

Even using only this result, all fixed-depth **normalized averages** and the local eigencolor variance in Section 4 extend to the maximal isotropic depth \(p^d\le\sqrt N\) by discarding tiny labels. For \(\vartheta=N^{-\epsilon}\) with \(\epsilon>0\), uniformly in such d the fraction of nonzero labels with norm below \(\vartheta\) is \(O(\vartheta^2)\): either the grid spacing \(p^{-d}>\vartheta\) excludes them, or the disk contains at most \(C(\vartheta p^d)^2\) points. Their variance contributions cost at most this fraction after character Parseval, \(o((\log N)^{-2})\). For an affine adaptively fitted coarse law the target label map at each time is a permutation, so the discarded target fraction per date is also \(O(\vartheta^2)\); retain only non-tiny target dates in the fixed-source Bessel estimate, then pay the same total after averaging in sources. This preserves the dimension-free collision excess and local eigencolor conclusions through full isotropic depth. The stronger pointwise-label estimate below avoids even this removal.

## 8. Small translations with different clocks: a uniformly transverse bare-reference fixed set

Fix, e.g., \(\epsilon_0=1/10\). When \(D<N^{-\epsilon_0}\) and \(|r|+|s|\le c\log N\) with c small, \(C=T_{-a}F^rT_bF^{-s}\) is \(C^1\)-close (distance \(\le C D e^{C'(|r|+|s|)}\)) to \(F^{m}\), \(m=r-s\); this follows by differentiating the actual composition and its fixed derivative growth. If \(m\ne0\), \(DF^m-I\) has a uniform positive lower singular value in the adapted coordinate norm. To see it, swap axes when needed so F^m expands the horizontal unstable cone and its inverse expands the vertical cone. For \(A=DF^m\), write \(A_{11}=A_0\ge4^{|m|}\), \(|A_{21}|\le\theta A_0\) with fixed \(\theta<1/10\), by the cone bound. Apply the inverse cone to the vertical vector at the image point: \(A^{-1}e_s=(-A_{12},A_0)\), so \(|A_{12}|\le\theta A_0\). Area preservation gives \(A_{22}=(1+A_{12}A_{21})/A_0\), hence \(\operatorname{tr}A\ge(1-\theta^2)A_0+A_0^{-1}\), \(\|A-I\|\le C A_0\), and \(|\det(A-I)|=|\operatorname{tr}A-2|\ge c_0 A_0\). Their ratio bounds the smaller singular value below by a uniform constant. This argument uses only the actual hyperbolic derivative cones and determinant one, uniform over the compact open class.

Thus \(D(C-\mathrm{Id})\) on each lift has minimum singular value \(\ge c_1>0\) in this small-shift, unequal-clock regime, after lowering c so the perturbation tends to zero. Cover the torus by \(O(e^{C(|r|+|s|)})\) sufficiently small convex boxes of side comparable to \(e^{-C'(|r|+|s|)}\) such that throughout a box the lift derivative varies in norm by \(<c_1/2\); fixed-order derivative growth ensures this. The mean-value integral relative to the center derivative gives a bi-Lipschitz lower bound on that box (a pointwise derivative lower bound alone would not suffice). The range of the lift difference over the box has bounded diameter after the same size choice, hence meets only boundedly many integer-centered unit neighborhoods. For each such integer, preimage of a displacement disk of radius \(\delta\) has diameter \(O(\delta)\) by the lower bound, so area \(O(\delta^2)\). Sum the boxes:
\[
 \operatorname{area}\{d(Cz,z)\le\delta\}\le C e^{C(|r|+|s|)}\delta^2
       \qquad (r\ne s,\ D<N^{-\epsilon_0}).
\tag{14}
\]
Thus isotropic Gaussian localization gives \(O(N^{-\gamma})\) for these unequal clocks even with both shifts zero, using \(\delta=N^{-1/4}\) and small enough c. For \(D\ge N^{-\epsilon_0}\), Section 7 already gives a power bound. This unequal-clock result has no shift threshold.

## 9. Equal clocks with small physical shifts: squeezed directional resolution covers every exponent below 1

Take \(r=s\ne0\), \(N^{-\epsilon}\le D<N^{-\epsilon_0}\) for any fixed \(0<\epsilon<1\) (the regime is empty when \(\epsilon<\epsilon_0\)). The canonical map \(C=T_{-a} F^r T_b F^{-r}\) now has a periodic lift \(C(z)=z+w(z)\) with
\[
 \|w\|_{C^K}\le C_K D e^{C_K|r|}
\tag{15}
\]
for each fixed K: difference \(F^r(y+b)-F^r(y)-a\) followed by \(y=F^{-r}z\), with linear lift derivatives and the actual finite-clock composition estimates. Choose c small enough that the right side is \(o(1)\) through the log corridor for the finitely many required derivatives. A choice of the centered small shortest lifts of a and b realizes this periodic lift. Thus periodic coordinate displacements \(\sin,\cos\) can be bounded below by the corresponding small component of w at every point.

Choose \(\max(1/2,\epsilon)<\alpha<1\), \(\mu=1-\alpha\), and \(\eta=N^{-\nu}\) with a small fixed \(\nu>0\) to be set. Use the two squeezed tight frames from (12), \(\psi_z^q=\psi_z^\alpha\) narrow in q, \(\psi_z^p=\psi_z^{1-\alpha}\) narrow in p. Fix a smooth nonnegative partition \(\chi_0(z)+\chi_q(z)+\chi_p(z)=1\) built on the scaled displacement \(w(z)/(D\eta)\): \(\chi_0\) is supported on \(|w|\le 2D\eta\); \(\chi_q\) is supported where \(|w_q|\ge c D\eta\), and \(\chi_p\) where \(|w_p|\ge c D\eta\). For example take a radial near cutoff equal to one on the unit disk in the scaled displacement, and split its complement by a smooth partition of the squared directional ratios supported where the chosen ratio exceeds \(1/5\). These fixed smooth functions have bounded derivatives in their scaled argument (constant on a neighborhood of its origin); by (15) the resulting \(\|\chi_\iota\|_{C^4}\le C e^{C|r|}\eta^{-4}\).

For \(\chi_q(z)\ne0\), at least one of \(\sin2\pi q,\cos2\pi q\), denoted f, satisfies \(|f(Cz)-f(z)|\ge cD\eta\). Its initial quantum fluctuation on \(\psi_z^q\) is \(O(N^{-\alpha})\) by the directional form of (11). The pullback observable is \(f\circ C=f+h\) with \(\|h\|_{C^4}\le C D e^{C|r|}\) by (15). Its fluctuation on the same initial state is \(\le C(N^{-\alpha}+D e^{C|r|}N^{-\mu})\). Actual Egorov on the fixed f, then the subtraction of two coordinate matrix elements as in §7, makes
\[
 |\langle\psi_z^q,V\psi_z^q\rangle|
 \le \frac{C(N^{-\alpha}+D e^{C|r|}N^{-\mu}
                       +N^{-2}e^{C|r|})}{D\eta}
 \quad\text{on }\operatorname{supp}\chi_q ,
\tag{16}
\]
and the same bound holds on \(\operatorname{supp}\chi_p\) in the p-frame. There is no claim of switching fiducials pointwise in an exact frame trace; the following quantized partition resolves that.

For a real symbol \(\chi\), let
\(Q_\iota(\chi)=N\operatorname{Av}_z \chi(z)|\psi_z^\iota\rangle\langle\psi_z^\iota|\), and choose also any one of these frames for \(\iota=0\). Finite Weyl Fourier inversion gives for every ordinary Fourier mode \(e_v(z)=e^{2\pi i v\cdot z}\) (including aliases)
\[
 Q_\iota(e_v)=\langle g_\iota,W_v^*g_\iota\rangle W_v,\qquad
 \|Q_\iota(\chi)-\operatorname{Op}_N(\chi)\|
      \le C N^{-\mu}\|\chi\|_{C^4}.
\tag{17}
\]
Indeed \(\mathrm{tr}_N(W_u^*Q_\iota(e_v))=\mathbf1_{u\equiv v(N)}\langle g_\iota,W_u^*g_\iota\rangle\) by (12) and the phase of a translated characteristic. Representatives \(W_{v+Nw}\) may differ by a scalar sign, which cancels between the coefficient and matrix in (17). Then use (10) and the Fourier weighted sum as in (11). The sum of the three Op-symbols is I exactly, so the sum of the three \(Q_\iota(\chi_\iota)\) equals I up to operator error \(C N^{-\mu} e^{C|r|}\eta^{-4}\). Taking normalized trace with unitary V gives the three actual positive weighted frame sums and that error. The near-frame sum is bounded by the fraction of grid points with \(|w|\le 2D\eta\); full cell inflation adds at most \(D e^{C|r|}/N\) by (15). For \(e^{C|r|}/N\le \eta\), relative (7) bounds this fraction by \(C e^{C|r|}\eta^{\alpha_*}\), since in the present small lift it is indeed a torus displacement sublevel.

Choose \(\nu<\min(\alpha-\epsilon,\mu,2-\epsilon)/10\), then choose the log clock coefficient c sufficiently small for every exponential derivative factor and for \(\eta^{\alpha_*}\). In (16) \(D\ge N^{-\epsilon}\); every contribution, including (17) and the near frame, is then \(O(N^{-\gamma})\) for a fixed positive \(\gamma\). For equal clocks with \(D\ge N^{-\epsilon_0}\), use §7. This proves power-small **equal-clock mixing for every threshold \(D\ge N^{-\epsilon}\) with \(\epsilon<1\)**. In particular it still does not reach \(D\asymp N^{-1}\) one-cell translations; there \(\alpha>\epsilon\) cannot be chosen with \(\alpha<1\).

Combining Sections 7–9, the two-clock quantum bound (1) holds for every \(\epsilon<1\) on the uniform open class. At unequal clocks there is no shift threshold, while zero clocks remain exact Weyl orthogonality. Consequently the adaptive Gram and the **pointwise-in-source-label** estimate for local spectral variance apply also at the maximal isotropic depth \(p^d\le\sqrt N\), with no tiny-label removal and with the same \(H\asymp\log N\) and dimension-free fixed-source row estimate. This does not claim uniformity of arbitrary Fourier-dense target frames on all \(N\) possible colors; their existing \(\ell^1\) complexity factor still applies. No individual nearly pure state, rare Pell clock, or microscopic unmarked UI bound follows.
