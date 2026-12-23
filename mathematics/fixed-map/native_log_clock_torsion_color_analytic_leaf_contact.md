# Logarithmic-clock quantum Weyl-color mixing via analytic leaf contact

**Claim:** `BGS-TRACE-1114`.

**Scope.** The actual \(U_N=e^{iN\tau A_N}M_N\), \(\tau=10^{-80}\), zero character, \(N=41^n\). Use FM-001's ordinary midpoint classical map \(F=G^{-1}\), \(G=S\Phi_g^\kappa\), \(S=\begin{pmatrix}3&4\\2&3\end{pmatrix}\), \(\kappa=\tau/(2\pi)\), and \(g\) the actual symbol. The nonconstant unstable and stable slope fields, and the graph comparison in §§1–3, are the new inputs. TRACE-1020 previously proves \(o(1)\) mean eigenstate color variance and fixed-time mixed Gram; TRACE-1076 proves quantitative mixed Gram at \(H=O(\log\log\log N)\) even for growing-conductor Weyl labels. The present fixed-depth result attains \(H\asymp\log N\). It does not claim uniform rates when both physical translations go to zero, individual no-color concentration, a clock \(5N/41\), or BGS.

For every fixed \(d\ge1\) set \(p=41\), \(K_{d,N}=p^{n-d}(\mathbb Z/N)^2\), with joint Weyl character projections \(P_\chi\) indexed by \(k=p^{2d}\) colors (assume \(n\ge2d\)); put \(\eta=1/k\). With the fixed-depth torus shifts \(a,b\), and their exact Weyl representatives \(W_a^{(N)},W_b^{(N)}\), there exist \(c_d,\gamma_d,C_d>0\) such that
\[
 |c_{a,b,N}(m)|=
 |\mathrm{tr}_N((W_a^{(N)})^*\,U_N^m W_b^{(N)}U_N^{-m})|
 \le C_d N^{-\gamma_d},\quad
 1\le|m|\le H_N:=\lfloor c_d\log N\rfloor,\quad (a,b)\ne(0,0).
\tag{1}
\]
In fact the estimate holds uniformly for all Weyl labels with the larger of the two centered physical shifts bounded below by any fixed \(\eta_0>0\). A zero label mixed with a nonzero one gives exactly zero regardless of time. For every eigenbasis \((\psi_j)\) of the native U and each nonempty consecutive integer window \(\mathcal I\), uniformly in the initial date,
\[
 \frac1N\sum_{j,\chi}
 |\langle\psi_j,P_\chi\psi_j\rangle-\eta|^2
       \le \frac{1+o(1)}{H_N},
 \quad
 \frac1{|\mathcal I|}\sum_{m\in\mathcal I}
 \big|\eta^{-1}\mathrm{tr}_N(P_\psi U_N^m P_\chi U_N^{-m})-\eta\big|^2
       \le\frac{C_d}{\min(|\mathcal I|,H_N)} .
\tag{2}
\]
The labels \(\psi,\chi\) in the second expression denote colors, not vectors. All norms/trace in physical space are normalized by N.

## 1. Uniform analytic cone graphs and slope no-period certificate

Use eigenvectors \(e_u=(1,1/\sqrt2),e_s=(1,-1/\sqrt2)\), eigenvalues \(\lambda=3+2\sqrt2,\lambda^{-1}\) of S. Use coordinates \((u,s)\) in this basis on the lift, not a change of torus lattice. On a fixed complex tube about every real center x the recentered map has form
\[
 G(x+(u,s))-G(x)=(\lambda u,\lambda^{-1}s)+E_x(u,s),\quad
 E_x(0)=0,\quad\sup |DE_x|\le C|\kappa|.
\tag{3}
\]
This follows from the complex short-time Hamiltonian flow for fixed finite Fourier g on, e.g., a coordinate tube inside its strip of width .001, and uniform complex Duhamel; τ is much smaller than all fixed strip or cone constants. The inverse with axes interchanged has the same structure, from \(G^{-1}=\Phi_g^{-\kappa} S^{-1}\), shrinking the tube by a fixed factor if needed. No iteration of (3) on a growing complex physical tube is required.

Here is a direct local unstable graph construction. Choose a fixed small complex disc \(|u|<R\) inside the tube, and the centered holomorphic graphs \(s=\varphi(u)\) with \(\varphi(0)=0\), real on the real axis, \(\sup|\varphi'|\le 1/100\). On each such graph the longitudinal map \(u'=\lambda u+E_{x,u}(u,\varphi(u))\) has for \(|u'|<R\) a unique holomorphic inverse with \(|u|<R/2\): the fixed point \(u=\lambda^{-1}(u'-E_{x,u})\) is a contraction on \(|u|\le R/2\). The forward transformed stable graph is \(\lambda^{-1}\varphi(u)+E_{x,s}(u,\varphi(u))\), centered at \(Gx\). Its derivative is bounded by \((\lambda^{-1}/100+O(\kappa))/(\lambda-O(\kappa))<1/100\). For two graphs at the **same center**, the difference between their inverses is at most \(C|\kappa|\|\varphi-\tilde\varphi\|_\infty\), by their exact inverse equations and \(\sup|\varphi'|\le1/100\). Hence sup norm differences of transformed graphs contract by \(\lambda^{-1}+C|\kappa|<1/3\), uniformly at all real centers. Iterating from the backwards orbit gives the actual invariant unstable graph, analytic on the uniform disc (and continuous in basepoint by uniform convergence and finite-step continuity). Points on it track the base backwards along the longitudinal inverse, which identifies it with the unstable manifold. Cauchy gives uniform bounds on its fixed-order derivatives and continuity of those derivatives on smaller discs. Importantly, the forward image of a *translated* true unstable graph, recentered at the shifted basepoint and propagated along its own orbit, is \(O_K(3^{-r})\)-close in \(C^K\) on a smaller fixed disc to the genuine unstable graph through its image center, after r steps, by exactly the same centered contraction. This concerns a local graph at the image center, not the entire exponentially long image. The analogous conclusions for \(G^{-1}\) give the stable leaves of G.

The slope \(\ell_u(x)\) of the unstable directions, measured as \(e_u+\ell_u e_s\), is globally Lipschitz. Indeed the projective slope transform is \(\ell(x)=\Xi(G^{-1}x,\ell(G^{-1}x))\), with \(\sup|\partial_\ell\Xi|\le\lambda^{-2}+C|\kappa|\) and \(\mathrm{Lip}_x\Xi\) fixed. Since in these adapted coordinates \(\mathrm{Lip}(G^{-1})\le\lambda+C|\kappa|<7\) and \(7(\lambda^{-2}+C|\kappa|)<1\), graph iteration starting with zero slope has uniformly bounded Lipschitz seminorm, so does its uniform limit. The stable slope is Lipschitz by the inverse argument. In small real boxes, flow by \(ds/du=\ell_u\) along leaves gives a bi-Lipschitz foliation coordinate map \((u,s_0)\mapsto (u,s(u;s_0))\) with bounded constants, by the Lipschitz ODE estimates in both directions. Thus area sublevels can be bounded by uniform one-dimensional leaf estimates and ordinary Fubini, without a delicate foliation disintegration.

Let \(p_s(x,y)=(x-\sqrt2\,y)/2\) and \(p_u(x,y)=(x+\sqrt2\,y)/2\), dual to the adapted basis. The leading unstable slope is
\[
 \ell_u(x)=\kappa\ell_{u,1}(x)+O(10^{16}|\kappa|^2),
 \qquad
 \ell_{u,1}(x)=\sum_{j\ge1}\lambda^{-2j}b_u(S^{-j}x),
 \quad b_u=p_s DX_g\,e_u.
\tag{4}
\]
For explicit size control, on the real torus use the FM bounds \(\|X_g\|_\infty\le400,\ \|DX_g\|_\infty\le3000,\ \|D^2X_g\|_\infty\le10^7\). The flow derivative is \(I+\kappa DX_g+O(10^{10}|\kappa|^2)\) in fixed original coordinates: integrate the derivative equation, \(\|\Phi_g^s-\mathrm{Id}\|\le400|s|\), and first derivative growth \(e^{3000|s|}\). The adapted coordinate matrices cost <9. The slope fixed point has \(\|\ell_u\|_\infty\le10^6|\kappa|\) from the invariant cone for the projective derivative map, and expanding that bounded fractional ratio gives
\(\ell_u(Gx)=\lambda^{-2}\ell_u(x)+\kappa\lambda^{-2}b_u(x)+O(10^{13}|\kappa|^2)\).
The series in (4) has bounded Lipschitz norm \(<10^9\) from \(\|D b_u\|<9\cdot10^7\), \(\|S^{-j}\|\le2\lambda^j\), and the geometric sum. Since \(\|G^{-1}-S^{-1}\|\le400|\kappa|\) in original coordinates, substituting the series into the exact slope equation and taking the contractive sup norm gives the coarse error in (4). For the stable field write \(e_s+\ell_s e_u\). The derivative equation for \(G^{-1}\) in swapped adapted coordinates gives
\[
 \ell_s(G^{-1}x)=\lambda^{-2}\ell_s(x)-\kappa b_s(S^{-1}x)+O(10^{13}|\kappa|^2),
\quad b_s=p_u DX_g e_s.
\]
Thus \(\ell_{s,1}(x)=-\sum_{j\ge0}\lambda^{-2j}b_s(S^j x)\), with the same coarse quadratic error, now using \(\|G-S\|\le 7\cdot400|\kappa|\). These constants are not optimized.

To check the two Fourier witnesses explicitly, with \(X_g=J\nabla g\), \(p_s J=(1/\sqrt2)e_u^{\mathsf T}\), and \(p_u J=-(1/\sqrt2)e_s^{\mathsf T}\). Hence \(\widehat b_u(\nu)=-(2\pi)^2(\nu\cdot e_u)^2\widehat g(\nu)/\sqrt2\) and \(\widehat b_s(\nu)=+(2\pi)^2(\nu\cdot e_s)^2\widehat g(\nu)/\sqrt2\). FM-001 gives \(|\widehat g(e_1)|\ge1/20\), \(|\widehat g(e_2)|=1/200\) for the standard coordinate frequencies, and support \(|k|\le9,|l|\le1\). No nonzero iterate \((S^{\mathsf T})^j e_i\) lies in the support (the second coordinates first jump to absolute value at least 3 in each time direction, then grow in the invariant sign cones; same fact used in TRACE-1076). So in (4) the two frequencies \((S^{-\mathsf T})e_i\) receive exactly the \(j=1\) term, of magnitude at least \(\lambda^{-2}(2\pi)^2/(400\sqrt2)>0.001\) before multiplying by \(|\kappa|\). In the stable leading series frequencies \(e_i\) receive exactly the \(j=0\) term, with an even larger lower bound. The literal error leaves both coordinates nonzero. Each pair of frequencies is a unimodular basis. Therefore neither the stable nor unstable slope field has any nonzero torus translation period.

Every lifted unstable leaf is a global real analytic graph in u: the fixed cone gives a monotonically oriented nonzero longitudinal speed, its arclength is complete in both directions by the global foliation, and the uniform local analytic charts give real analyticity everywhere. It is dense after projecting to the torus, since structural conjugacy carries the unstable leaf (the set with converging backward orbit) to a dense linear cat unstable leaf. The same holds for stable leaves with reversed roles. If a torus translation \(T_a\) mapped any analytic leaf arc onto an arc in the same foliation, choose the corresponding lifts. Their graph functions, once translated, agree on an interval and hence on the entire real graph by analytic continuation. Then the original leaf, translated, has the same slope as native directions on that entire projected dense leaf, so continuity gives \(\ell(x+a)=\ell(x)\) on the torus. By the Fourier certificate above this forces \(a=0\). Thus **no nonzero translation maps any leaf arc to another**, for either foliation.

## 2. Uniform finite order of translated/native leaf intersections

Fix \(\eta_0>0\) and allow any \(a\) whose centered torus length is at least \(\eta_0\). In a fixed small real graph box (adapted coordinates), consider any translated unstable graph \(T_a W^u(x)\) and any true unstable graph \(W^u(z)\), with lift centers within a fixed small fraction of R, and the comparison of vertical coordinates at a common longitudinal u in the central subdiscs. These data vary over a compact family: x and a on the torus, bounded differences for lifted centers, and u in fixed closed smaller discs. Analytic graph shapes and all their fixed derivatives on the smaller discs vary continuously by the uniform transform. The difference \(D(u)\) of the graph functions cannot have every derivative zero at a point in this comparison range, as that would make the arcs identical, excluded by §1. Compactness then gives one finite \(K\ge1\) and one \(\epsilon_*>0\) such that
\[
 \max_{0\le j\le K}|D^{(j)}(u)|\ge\epsilon_*
\tag{5}
\]
uniformly for the whole family. For clarity, if no K worked, a sequence with \(k\)-jets tending to zero through growing k would have a convergent subsequence and an analytic limit with all derivatives zero. The same (5), with half the constant, holds when the true graph is perturbed by less than \(\epsilon_*/2\) in \(C^K\). All \(C^{K+1}\) norms in the graphs under consideration are uniformly bounded, including the graph-transformed ones in §1. Subdivide the one-dimensional comparison domain into intervals of fixed sufficiently small length so a derivative identified at a midpoint stays \(\ge\epsilon_*/4\) in modulus throughout that piece; endpoints may use one-sided chart boundaries in the strictly smaller discs. A k-th derivative lower bound (\(k\ge1\)) gives real length \(O_K(\delta^{1/k})\) for \(\{|D|\le C\delta\}\) by the usual divided-difference argument on k+1 sublevel points spaced in measure. For k=0 the small sublevel is empty there. The result is a uniform \(C\delta^{1/K}\) bound, also for the perturbed family. This uses finite order of local leaf contact, not uniform analyticity of \(G^r\) on a fixed tube. It applies identically to the stable graphs for \(G^{-1}\).

## 3. Classical mixed commutator displacement with single exponential clock cost

Take positive r first for G. For \(|a|\ge\eta_0\), any b, and \(0<\delta\le1\) we claim
\[
 \mathrm{area}\{y:\ d_{\mathbb T^2}(G^r(y+b),\,G^r(y)+a)\le\delta\}
     \le C e^{Cr}\delta^\alpha
\tag{6}
\]
for fixed \(C,\alpha>0\). For sufficiently large fixed \(r_0\), use the local leaf flow boxes from §1 and take a real unstable leaf arc \(y(v)\) at unit longitudinal derivative. Note \(G^r(y(v))+a\) runs on an exactly translated true unstable leaf. The other curve \(G^r(y(v)+b)\) runs on an image of a translated unstable leaf. In each output chart centered at any point of this image, its graph is \(C^K\)-close to the true unstable graph through that point by §1, uniformly less than \(\epsilon_*/2\) for \(r\ge r_0\). Subdivide the initial arc into \(O(e^{C r})\) subarcs of length \(c e^{-C r}\) so the varying parts of **both** image arcs stay within a small fraction of R of their individual image centers at the final and every intermediate date (global \(\|DG^{\pm r}\|\le C e^{Cr}\) suffices). Use lifts throughout. If a subarc contains a hit and δ is smaller than the fixed chart radius, one lattice translate, the only possible one on that subarc, aligns the two near image charts; their centers are within the small fraction of R needed in (5). At a hit the longitudinal coordinates of the two compared points differ by \(O(\delta)\); as the first graph has bounded slope on a fixed larger domain, compare their heights at the **same** longitudinal coordinate of the second point and get \(|D|\le C\delta\). This comparison ranges inside the central subdiscs by the chosen size of subarc and near hit. Section 2 bounds the length of these longitudinal coordinates by \(C\delta^{1/K}\). The original parameter v is expanded monotonically under both the true and initially translated unstable curves (until the chart considered), with derivative \(\ge1\) in adapted coordinates since the expansion in its cone is \(\lambda-O(\kappa)>1\) at each step. Thus the same length upper bound holds in initial v. Sum subarcs and use the bounded flow-box area constants. For δ larger than the fixed chart thresholds (6) is trivial after enlarging C. This proves it for \(r\ge r_0\). The same proof for \(G^{-1}\) uses its analytic unstable graphs (the stable foliation of G).

For the finitely many remaining \(0<|r|<r_0\), TRACE-1076 §1 establishes quantitative classical *mixed* nonconjugacy \(G^r T_b G^{-r}\ne T_a\) for every nonzero pair, uniformly away from \(a=b=0\) at fixed r. The analytic compact-parameter sublevel proof in TRACE-1076 §2 supplies a finite positive (possibly small) exponent, uniformly for \(|a|\ge\eta_0\) and all b. Take the minimum exponent and enlarge C. To allow |b| rather than |a| large, rewrite the event with \(x=G^r y\) and apply \(G^{-r}\) to the nearby outputs. This gives
\(d_{\mathbb T^2}(G^{-r}(x+a),G^{-r}(x)+b)\le C e^{Cr}\delta\);
area is preserved by the real change \(y\mapsto x\), and the inverse version of (6) now has its output shift b macroscopic. Thus (6) holds whenever \(\max(|a|,|b|)\ge\eta_0\), with adjusted C. It holds for F as well.

## 4. Quantum localization and log-clock color variance

Use the audited TRACE-1076 §2 fixed-derivative quantum trace partition, with (6) in place of its three-circle sublevel bound. The exact Weyl translation action is a pullback on symbols; the mixed trace in (1) quantizes \(T_{-a}F^m T_b F^{-m}\). Its displacement sublevel, after the area-preserving reparametrization by \(F^m\) and at most an \(e^{C|m|}\) enlargement of distances, is bounded by (6). A real smooth square partition of mesh \(\delta_N=N^{-1/40}\) yields conservative error \(C N^{-1}\delta_N^{-20}e^{C|m|}\), as in TRACE-1076, plus area of a displacement near-set at radius \(O(e^{C|m|}\delta_N)\), bounded by \(C e^{C|m|}\delta_N^\alpha\). Egorov here is fixed-derivative composition of the actual kick, exact Weyl translates and bare metaplectic map, at log clocks small enough for its explicit exponential remainder. No classical correspondence through Heisenberg times is used. Taking \(H_N=c_{\eta_0}\log N\) with c sufficiently small makes both errors \(O(N^{-\gamma_{\eta_0}})\) uniformly. This proves (1), including the fixed-level p-torsion group as its nonzero shifts have a fixed positive minimum.

Normalize Hilbert–Schmidt on operator space. For each nonzero source \(W_b\), the \(H_N\) conjugates \(\mathrm{Ad}(U)^j W_b\) have Gram op norm at most \(1+O(H_N N^{-\gamma})=1+o(1)\). Pair them with the normalized orthogonal projection of \(W_b\) onto the full \(U\)-commutant: every inner product has magnitude equal to the commutant-projection norm. Thus this norm squared is at most \((1+o(1))/H_N\). Eigenbasis diagonals lie in the commutant. Use the honest modular Weyl representatives of the isotropic torsion group for character inversion; scalar differences from ordinary half translations are absorbed in the character coefficients and do not affect squared moduli. Finite Parseval over the k colors gives exactly
\[
 \frac1N\sum_{j,\chi}|\langle\psi_j,P_\chi\psi_j\rangle-\eta|^2
 =\frac1k\sum_{b\in K_{d,N}\setminus\{0\}}\frac1N
       \sum_j|\langle\psi_j,W_b\psi_j\rangle|^2.
\]
The right hand side is bounded by \((k-1)/k\) times the above bound, proving (2), first assertion. In addition every individual color-marked trace \(|\mathrm{tr}_N(W_b^* U^m)|\le H_N^{-1/2}(1+o(1))\), uniformly over all signed physical m. This follows by pairing the commutant projection with the normalized HS-unit \(U^m\); it is not an eigencolor bound for each individual \(\psi_j\).

For each shifted window of length \(h\le H_N\), apply the same Bessel frame to \(\mathrm{Ad}(U)^{-m_0}W_a\), where \(m_0\) shifts the block; then \(\sum_m |c_{a,b,N}(m)|^2\le1+o(1)\) regardless of shift, and for arbitrary fixed target W_a. Expand two fixed color projections in their finite Weyl character basis: constant contribution is \(\eta\) in the normalized transition, single identity terms vanish, and Cauchy on the remaining finite terms gives (2). For longer intervals partition into these blocks. The bounds also imply \(O_d((\log N)^{-1/2})\) expected sum of absolute eigencolor deviations in any fixed bounded microscopic interval at a uniform random spectral origin, by Cauchy and each label's exact interval entry probability \(O(1/N)\). They do not address intervals with rare unweighted marginal peaks at a deterministic origin, nor control the full microscopic square.

Proof credits: [FM-001](fixed_model_symmetry_theorem.md) gives exact g, bare convention and structural conjugacy; [TRACE-1020](native_fixed_torsion_weyl_echo.md) qualitative torsion-echo and eigencolor mean; [TRACE-1076](native_mixed_growing_conductor_adaptive_budget.md) prior triple-log mixed nonconjugacy, finite-small-r analytic sublevel and exact quantum trace partition. The new faster rate uses nonperiodic stable/unstable foliations and finite-order contact of distinct analytic leaf graphs, not a claim that the earlier analytic-propagation method automatically improves. The independent analysis review covers both the classical leaf geometry and the two-clock quantum extension.


## Optional short spectral-measure consequence

If \(E_Q\) is the spectral projection-valued measure of \(Q=\mathrm{Ad}(U)\) on normalized HS, and \(X\) is any unit vector in the centered span of the fixed nonzero torsion characters, the positive scalar Fejér test gives
\[
 \sup_{\vartheta}\langle X,E_Q(\{|\theta-\vartheta|_{\mathbb T}\le 1/H_N\})X\rangle
       \le C_d/H_N.
\]
Indeed the normalized Fejér kernel \(H_N^{-2}|\sum_{j<H_N}e^{ijx}|^2\) is uniformly bounded below on this arc, while its integral against the measure is \(H_N^{-1}+O_d(N^{-\gamma})\) by (1) and the finite Weyl \(\ell^1\) bound for X. This statement is uniform in rotations, not a local law or control of a single actual eigencolor row.


## 5. Two different evolution clocks and local eigencolor variance in every Floquet arc

The same proof in §3 gives the strictly more general classical estimate
\[
 \operatorname{area}\{y:d_\mathbb T(G^r(y+b),G^s(y)+a)\le\delta\}
 \le C e^{C(|r|+|s|)}\delta^\alpha,\qquad |a|\ge\eta_0,
\tag{7}
\]
for integer \(r,s\), not both zero. If \(|r|\ge r_0\), use the unstable foliation when \(r>0\), stable when \(r<0\), treating the long left graph as in §3. The right curve, after \(G^s\) and translation, is still a translated native leaf in that same foliation for *any* signed s. In the pullback of a longitudinal sublevel, even if the right arc contracts, its longitudinal Jacobian is bounded below by \(c e^{-C|s|}\) by uniform inverse derivative along the invariant cone, so the loss is absorbed in (7). The number of paired local arc pieces is at most \(C e^{C(|r|+|s|)}\), by the same uniform subdivision applied to both signed clocks. If \(|r|<r_0\) and \(|s|\ge r_0\), reparametrize \(y'=y+b\) and interchange sides: the sublevel becomes \(G^s(y'-b)\) near \(G^r(y')-a\), with left s large and output translation \(-a\) macroscopic. For the finite remaining cases, if r=s≠0 use TRACE-1076 mixed nonconjugacy; if r≠s the respective maps have different homology actions \(S^r,S^s\), hence are never identical for any fixed shifts. The finite-case real-analytic compact-parameter sublevel proof then applies (nonidentity has strictly positive minimum of its sup torus displacement over the compact parameter set). This establishes (7) for either G or its inverse F. Two zero clocks are handled directly by Weyl orthogonality instead.

Thus the same localization gives
\[
 |\mathrm{tr}_N(W_a^* U^r W_b U^{-s})|\le C N^{-\gamma}
 \quad (|r|+|s|\le c\log N,\ (r,s)\ne(0,0),\ |a|\ge\eta_0),
\tag{8}
\]
uniform any Weyl source b. The quantized canonical map is \(T_{-a} F^r T_b F^{-s}\) and its fixed condition is exactly (7) after the change \(x=F^s y\); area is preserved. The finite derivative Egorov loss is exponential in \(|r|+|s|\), harmless in the short corridor. This is a relative-clock extension, not joint traces at two Heisenberg clocks.

Choose \(H\asymp_{\eta_0}\log N\) smaller by a fixed factor than the corridor in (8). For one fixed macroscopic nonzero Weyl label b let \(C_b=H^{-1}\sum_{h=0}^{H-1}\mathrm{Ad}(U)^h W_b\). For any integer \(|k|\le H\), cyclic expansion gives
\[
 \mathrm{tr}_N(U^k C_b^* C_b)
  =H^{-2}\sum_{i,j=0}^{H-1}
       \mathrm{tr}_N\!\big(W_b^* U^{j-i} W_b U^{k+i-j}\big)
  =\frac{\mathbf 1_{k=0}}{H}+O(N^{-\gamma}).
\tag{9}
\]
The only zero-clock contributions are \(i=j,k=0\), each normalized trace 1. In all others the two clock exponents in (8) are \(r=j-i,s=j-i-k\), and \(|r|+|s|\le3H\). There is no sum loss since (9) is a normalized \(H^{-2}\) average.

In each actual Floquet eigenstate, \(\langle\psi_j,C_b\psi_j\rangle=\langle\psi_j,W_b\psi_j\rangle\) exactly. If \(I\) is any Floquet arc and \(|I|\) its length in radians, positive spectral calculus and Cauchy in each state give
\[
 \frac1N\sum_{\theta_j\in I}|\langle\psi_j,W_b\psi_j\rangle|^2
   \le \mathrm{tr}_N(P_I C_b^* C_b)
   \le \mathrm{tr}_N(p_I(U) C_b^* C_b).
\]
Here \(p_I\) is a nonnegative trigonometric polynomial of degree \(<H\) majorizing the indicator. One explicit choice is a sufficiently large absolute constant times the convolution of the positive Fejér probability kernel \(H^{-1}|\sum_{\ell=0}^{H-1}e^{i\ell x}|^2\) with the arc enlarged by \(1/H\) at both ends. On I all offsets of length at most \(1/H\) lie in the enlarged arc, and their Fejér mass is uniformly bounded below. Thus \(\widehat p_I(0)\le C(|I|+H^{-1})\) and \(|\widehat p_I(k)|\le\widehat p_I(0)\) by positivity. Applying (9) gives
\[
 \boxed{
 \frac1N\sum_{\theta_j\in I}|\langle\psi_j,W_b\psi_j\rangle|^2
   \le C (|I|+H^{-1})/H .
 }
\tag{10}
\]
The accumulated \(O(H N^{-\gamma}\widehat p_I(0))\) is absorbed into the stated bound. This is uniform in position, length and N-dependent arcs, including arcs containing eigenvalue endpoints. For fixed-depth joint Weyl colors, finite Parseval converts the left side to the sum over \(\chi\) of squared eigencolor deviations, up to the exact \(1/k\) factor averaged over nonzero b. For arcs with \(\#I\gtrsim N|I|\) and \(|I|\gtrsim H^{-1}\), this is \(O(1/H)\) conditional-on-arc variance, and is stronger than the global mean by \(|I|+H^{-1}\). At a microscopic arc the normalized total is at most \(C H^{-2}\); this bounds neither the unscaled count nor an individual color weight there. Equations (7)–(10) do not imply UI of the unmarked microscopic intensity.
