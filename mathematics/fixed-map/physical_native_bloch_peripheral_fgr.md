# Damping of the nontrivial compatible-boundary return modes: an explicit fixed-kick fourth-moment limit

**BGS-TRACE-525 (scoped).**

Let \(T,R,\Theta_m,V_{\theta,m}\) be the actual torus cocycle of the [positive compatible return theorem](physical_native_bloch_near_grid_energy.md). Write \(a_s(m;t)=|\Theta_m|^{-1}\sum_{\theta}|\operatorname{Tr}V^{(t)}_{\theta,m}|^{2s}\). This note is about the **single-clock average over all compatible twists at fixed odd dimension**. No average over phases within the pinned spectrum, or limit at \(m\asymp N\), is substituted for it.

* For every odd \(N\ge3\) and every fixed integer \(s\ge1\), there is a positive radius \(t_{N,s}\) such that at **every** real \(0<|t|<t_{N,s}\),
\[
        a_s(m;t)=\int_{U(N)}|\operatorname{Tr}V|^{2s}\,dV+O_{N,s,t}(\rho_{N,s,t}^{\,m}),\qquad \rho_{N,s,t}<1.       \tag{1}
\]
The Haar value equals \(s!\) when \(s\le N\). This holds for the stated native kick, not just for perturbations in generic directions.
* For \(s=2\) a fully sufficient uniform condition is \(0<|t|N^4\le10^{-16}\). In particular the **literal** \(t=10^{-80}\) and every odd \(3\le N\le10^{16}\) satisfy
\[
                  \lim_{m\to\infty}a_2(m;10^{-80})=2.                                 \tag{2}
\]
There is no useful time of onset asserted, and (2) is not uniform convergence when \(N\) grows. Indeed [neighboring genuine finite Heisenberg clocks](physical_native_bloch_adjacent_moment_contrast.md) have entirely different fourth moments in this same perturbative regime. The broader generic-coupling, all-class-functions theorem is [separate](physical_native_bloch_generic_projective_haar.md).

The Fourier-anisotropic trace-class framework is classical ([Faure–Roy](https://arxiv.org/abs/nlin/0601010)). More general compact extensions of hyperbolic systems are studied by [Dolgopyat](https://math.umd.edu/~dolgop/extcompfc.pdf). Our inputs below are an actual native equivariant finite matrix fiber, an exact isolated-orbit damping calculation and a graph estimate for its second tensor. No compact-group mixing hypothesis is imposed or checked by numerical fit.

## Reduce the whole constant fiber at once

On the \(N\)-fold coordinate cover \(x\in\mathbb T^2\), use the [exact equivariant transfer](physical_native_bloch_higher_moment_floor.md) for \(D=(\operatorname{End}\mathbb C^N)^{\otimes s}\), or any finite-dimensional unitary projective representation of \(U(N)\) occurring as a subrepresentation of such tensor powers. For such other representations the formulas mean restriction, or the corresponding Lie differential. The bare transfer \(L_0 f(x)=D_0 f(Rx)\) has constant unitary internal multiplier \(D_0=(\operatorname{Ad}M_N)^{\otimes s}\). Write \(\beta=Nt\); then
\[
    L_\beta=e^{i\beta K} L_0,\qquad
    (Kf)(x)=\sum_n e(n\cdot x)\widehat g_n\,[J_n,f(x)],\qquad
    J_n=\sum_{j=1}^s W_n^{[j]},                                                       \tag{3}
\]
viewing \(D=\operatorname{End}((\mathbb C^N)^{\otimes s})\). This bounded multiplication is self-adjoint on ordinary base \(L^2\); no self-adjointness on the anisotropic space is presumed. There is no base-zero score, \(\widehat g_0=0\).

On the Fourier Hilbert space weighted by \(w(v)=\exp((|v_1-v_2/\sqrt2|-|v_1+v_2/\sqrt2|)/16)\), let \(P\) retain all equivariant base Fourier-zero vectors, \(Q=1-P\). The norm on \(P\) is the original Hilbert norm. For every \(v\ne0\) the ratio \(w(Tv)/w(v)\le e^{-1/20}<20/21\); hence \(\|Q L_0 Q\|\le20/21\). Denote \(D_0|_P\) by \(D\) within the Schur calculation; it is unitary. Each support shift changes the weight by at most \(e^{18/16}<31/10\), the native absolute coefficient sum is \(\le117/100\), and the collective commutator norm is at most \(2s\) for each unitary Weyl matrix. Thus \(\|K\|_w\le G_s=2s(31/10)(117/100)\); for \(s=2\) use \(G=15\).

The subspace \(\mathcal I\) of all **constant** vectors fixed by the whole collective \(U(N)\) lies in \(P\) and reduces the weighted transfer at every real coupling. For a constant \(p\in\mathcal I\), its weighted pairing with a function equals its ordinary base-zero pairing; ordinary unitarity, or pointwise adjoint invariance, gives \(\langle p,L_\beta f\rangle=\langle p,f\rangle\) first for polynomials and then by density. Constant invariants persist exactly. In what follows work on their weighted orthogonal complement. There is no need to estimate the angular separation or multiplicity of the bare constant eigenphases.

Suppose \(|z|=1\) were a peripheral eigenvalue of the complement. Put \(V=(e^{i\beta K}-I)L_0\) and \(R_0(z)=(z-Q L_0 Q)^{-1}\), \(R_\beta(z)=(z-Q L_\beta Q)^{-1}\) on \(Q\). For \(G_s|\beta|\) small, \(\|R_0\|\le21,\ \|R_\beta\|\le42\). The eigenvector's constant component \(f\) cannot vanish, by invertibility on \(Q\). Set \(g=D f\), so \(\|g\|=\|f\|\). Its finite Schur equation is
\[
 z f=g+\beta^2 S(z)g+\mathcal E f,
\quad S(z)=-\tfrac12 PK^2P-\sum_{j\ge1}P K\,(z^{-1}L_0)^j KP,\quad
 \|\mathcal E\|=O_s(|\beta|^3).                                                       \tag{4}
\]
Indeed the exact Schur terms are \(PVP + PVQ R_\beta QVP\). Use \(PKP=0\), expand the first term to order two and replace the two cross factors by \(i\beta K L_0\) and the resolvent by \(R_0\). The geometric expansion of \(Q L_0 Q\,R_0\) is legitimate on \(Q\). All generated modes \(K g\) are nonzero base frequencies. In particular (4) makes sense on the full finite \(P\) space for an arbitrary \(g\), without assuming \(g\) lies in a single eigenspace of the bare constant matrix. This is essential for avoiding small spectral denominators.

## An exact second-order orbit-square with strictly positive loss

In the expectation of (4), use the ordinary unweighted inner product, which agrees on the output \(P\). Self-adjointness there of the original multiplication under the finite Fourier pairing gives
\[
 -\operatorname{Re}\langle g,S(z)g\rangle
 =\tfrac12\|Kg\|_2^2+\sum_{j\ge1}\operatorname{Re}\langle Kg,(z^{-1}L_0)^j Kg\rangle_2
 =\lim_{h\to\infty}\frac1{2h}\Big\|\sum_{j=0}^{h-1}(z^{-1}L_0)^j Kg\Big\|_2^2.         \tag{5}
\]
The correlations have finite support in \(j\): each seed is nonzero and has finite intersection of its \(T^\mathbb Z\)-orbit with the finite native support. Indeed both eigencoordinates of a nonzero integer vector are nonzero, ensuring escape in both time directions. Thus the last equality is an ordinary finite-correlation unitary polarization, not an assertion that the full anisotropic map is unitary.

The four seeds \(n\in\{\pm(1,0),\pm(0,1)\}\) are each alone in their orbit among the 32 native Fourier modes, all in \(|n_2|\le1\). To see this, \(T\) preserves \(2k^2-c^2\) and the sign of \(k+c/\sqrt2\). At \((\pm1,0)\) the equation \(2k^2-c^2=2\) in the strip admits only \((\pm1,0)\); at \((0,\pm1)\) the equation is \(2k^2-c^2=-1\) and the only candidates are \((0,\pm1)\). The sign distinguishes them. The real scores at opposite modes can be complex conjugates; what matters is that all four magnitudes are nonzero. Splitting (5) over disjoint base Fourier orbits, each singleton contributes exactly its own squared norm divided by two and the other complete orbits make nonnegative contributions. Hence, uniformly for **every** \(|z|=1\),
\[
 -\operatorname{Re}\langle g,S(z)g\rangle \ge
   \tfrac12\sum_{n\in\{\pm e_1,\pm e_2\}} |\widehat g_n|^2\|[J_n,g]\|^2.                \tag{6}
\]
A vector annihilated by those four commutators commutes with the full collective Lie algebra. Indeed the commutator of two Weyl carriers is a nonzero scalar times \(W_{v+w}\) whenever \(\sigma(v,w)\not\equiv0\pmod N\); the collective sum over tensor slots is an exact Lie representation. From \(W_{(0,1)}\), repeated horizontal brackets produce every \(W_{(a,1)}\). For each \(a\ne0\bmod N\), vertical brackets then produce every \(W_{(a,b)}\): \(a\) need only be **nonzero**, not a unit. Finally bracket \(W_{(1,b)}\) with \(W_{(-1,0)}\) for \(b\ne0\). All \(N^2-1\) traceless Weyl directions have thus been obtained, in composite as well as prime dimensions. The center acts trivially. This proves that the nullspace in (6) is precisely \(\mathcal I\). Compactness of the unit sphere in the remaining finite \(P\) gives a strictly positive constant \(c_{N,s}\), independent of \(z\). The same statement holds on invariant subrepresentations with the corresponding Lie differential.

Equation (4), squared in the ordinary \(P\)-norm, is now incompatible with \(|z|=1\) for sufficiently small nonzero \(\beta\): its order-\(\beta^2\) term is \(\le -2c_{N,s}\beta^2\|g\|^2\), while the remainder is \(O_{N,s}(|\beta|^3)\|g\|^2\). There is no diagonalizability hypothesis or replacement of a numerical-range bound by an eigenvalue bound. The [compact analytic trace argument](physical_native_bloch_higher_moment_floor.md) excludes spectrum outside the unit circle at real parameters (for an arbitrary subrepresentation, bound the absolute flat trace by its dimension). Thus the complement has spectral radius strictly below one at fixed \(N,s,t\). Its weighted trace at power \(m\) decays geometrically; the remaining trace is exactly \(\dim\mathcal I\), the Haar moment by integrating the unitary representation to project onto its fixed vectors. If \(s\le N\), this dimension is \(s!\): a commuting matrix sends \(e_1\otimes\cdots\otimes e_s\) into its span of \(s!\) permutations by the diagonal torus. Commutation with the complexified Lie algebra and \(GL_N(\mathbb C)\) then forces that same linear combination of tensor permutations on every independent input tuple, hence by continuity on all tensors. Their independence follows on the displayed input. This proves (1).

## Uniform quantitative fourth-moment guard at the literal coupling

For \(s=2\), an equivariant constant has coordinates \(g=\sum_{v\bmod N} f_v W_v\otimes W_{-v}\); use normalized Hilbert–Schmidt inner products so this is an orthonormal basis. The basis tensors are exactly periodic in \(v\): the two ordinary-half-shift alias signs cancel. The identity and swap span corresponds to the origin and the constant off-origin vector (indeed \(\mathrm{Swap}=N^{-1}\sum_vW_v\otimes W_{-v}\)). On their complement \(f_0=0\) and \(\sum_{v\ne0}f_v=0\). For any \(n\) the native Weyl commutator gives exactly
\[
 \|[J_n,g]\|^2=4\sum_v\sin^2(\pi\sigma(n,v)/N)\,|f_v-f_{v+n}|^2.                           \tag{7}
\]
The two contributions share the carrier \(W_{v+n}\otimes W_{-v}\), after translating the second starting index by \(n\). On changing the lift of \(v\), that carrier acquires the same sign as the sine; its squared coefficient in (7) is well-defined. No modular square root convention is imposed.

Here is an elementary weighted Poincaré bound. On \(v\ne0\) let \(E\) be the sum of (7) for positive horizontal and vertical steps **without** native coefficient weights. Take centered coordinates and put \(b=(N-1)/2\). From each nonzero point reach \((b,b)\) as follows: when \(|v_2|\ge|v_1|\), first travel horizontally at its nonzero second coordinate to the column \(b\), taking a shortest circular path of length \(\le b\); otherwise do the transposed operation to the row \(b\). Finish along the corresponding root column or row. No such path hits the origin. On a first-leg row or column with fixed magnitude \(|a|\ge1\) there are at most \(2|a|+1\le3|a|\) starting points sending that type of first leg. Its edge weight \(w(a)=4\sin^2(\pi a/N)\ge16a^2/N^2\). Cauchy along each leg, summed over these starts, bounds the squared first-leg changes by \((3/32)N^3 E\). Each second-leg root line has load at most \(N^2\) and edge weight \(w(b)\ge16b^2/N^2\), so its two-direction total is at most \(N^4/(16b) E\le(3/16)N^3 E\); the horizontal and vertical contributions use disjoint oriented edge energies. Adding both legs costs a factor two. Since the sample mean minimizes squared distance to a constant,
\[
             \sum_{v\ne0}|f_v|^2\le \sum_{v\ne0}|f_v-f_{(b,b)}|^2\le (9/16)N^3 E.         \tag{8}
\]
Both retained native weights \(|\widehat g_{(1,0)}|,|\widehat g_{(0,1)}|\) are at least \(1/200\). By (6), (8) one may therefore use \(c_{N,2}=1/(80000N^3)\) as a convenient rounded lower bound **with perturbation parameter \(\beta=Nt\)**.

For explicit remainder bounds take \(G=15\) and \(0<|\beta|N^3\le10^{-16}\). Write \(h=G|\beta|\). Then \(\|V\|\le2h\), the error after the linear term is at most \(h^2\), and the one after the quadratic term at most \(h^3/3\). Neumann gives \(\|R_0\|\le21,\ \|R_\beta\|\le42\) and \(\|R_\beta-R_0\|\le42\cdot21\cdot2h=1764h\). Replacing the two cross factors and the resolvent in (4) costs at most \((84+42+1764)h^3\), so including the polynomial remainder gives \(\|\mathcal E\|\le7\cdot10^6|\beta|^3\). Also \(\|S(z)\|\le15^2(1/2+21)<5000\). Normalize \(\|g\|=1\). An eigenvalue on the unit circle would imply
\[
  1=\|zf\|^2\le 1-2\beta^2/(80000N^3)+14\cdot10^6|\beta|^3
                       +(5000\beta^2+7\cdot10^6|\beta|^3)^2 <1.
\]
For the last strict inequality divide by \(\beta^2/(80000N^3)\): the cubic term is at most \(14\cdot10^6\cdot80000\cdot10^{-16}<0.001\), and \((5000+7\cdot10^6|\beta|)^2\,80000 N^3\beta^2<0.001\) from the same assumption and \(|\beta|\le10^{-16}\). This proves the claimed sufficient window without an asymptotic perturbative remainder of unspecified sign. It proves a fixed-\(N\) spectral gap, not an operational mixing time uniform in \(N\).

[Native graph, phase and arithmetic replay](../../computations/verification/replay_native_fgr_graph.py); [independent perturbation controls](../../computations/verification/replay_native_fgr_quantitative.py). The latter also checks a weaker, individual-bare-phase perturbation bound at \(N\le10^5\); no such separation is needed in the all-constant proof. Finite checks are not a formalization of the infinite-clock transfer theorem.
