# Native block winding residue equidistribution and the macroscopic finite-holonomy obstruction

**Registry:** BGS-TRACE-1579.


**Status.** The exact arithmetic of rectangular Markov bridge winding panels and their uniform residue distribution on polynomially enlarged block scales are proved for a fixed sufficiently refined rectangular coding of the literal dual cat. A quantitative statement for the **finite truncated** macroscopic holonomies shows that their early logarithmic-time parts are asymptotically invisible to fixed smooth physical observables, even on an already residue-equidistributed window. The actual infinite holonomy on this window is not shown to have this property. No full high-sector bridge gap, compatible Heisenberg fourth moment, or pinned conclusion is inferred.

## 1. Rectangular Markov path panels and exact lattice law

Use the true dual automorphism $B$ of the literal $N=41^n$ map, its stable/unstable eigenlines $E^s,E^u$, their projections $P_s^B,P_u^B$, and $\lambda=3+2\sqrt2$. All real eigencoordinates have one fixed normalization. Use the actual finite future representative cocycle and the same-endpoint and common-terminal-reference winding constructions of the preceding bridge drafts, whose source inputs are:

- [TRACE-1249, §§2--3: true Markov charts and stable future gauge](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_exact_quantum_modulus_pressure_zero_bloch_transfer.md).
- [TRACE-1290, §§1--4: uniform symbolic estimates and genuine unitary representatives](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_uniform_near_peripheral_holonomy_bounds_and_obstructions.md).
- [TRACE-1522, §1: actual stable/unstable composition and covariance](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_full_bloch_holonomy_group_prime_power_monodromy.md).

These proofs allow the fixed sufficiently fine primitive Markov partition to be chosen. We specify a geometric choice here; no assertion for arbitrary pathological symbolic codings is required.

### Rectangular refinement and boundary convention

The positive-eigenvalue two-dimensional hyperbolic toral automorphism admits a geometric two-rectangle Berg Markov partition; see Siemaszko--Wojtkowski, [Counting Berg partitions, Theorem 4.2 and introduction](https://arxiv.org/abs/1007.3984). Refine by a fixed number of both forward and backward symbols and separate the finitely many connected lift components. Intersections of the lifted rectangles and their images are products of intervals in eigencoordinates. Membership in the finite past and future bounds the stable and unstable widths of a connected component by the respective inverse powers of $\lambda$ determined by the refinement length. Make the refined charts small enough that $BR_i$ and $R_j$ admit at most one intersecting pair of relevant lattice lifts in a transition (alternatively retain the finite parallel-edge labels).

The Markov full-strip property survives this refinement. For the forward image of a refined stable plaque, the only new future itinerary restriction is at the last date, and it holds on the whole mapped segment by the original forward stable Markov inclusion there. All old restrictions shift forward; connected lift membership is preserved along the mapped interval. The reverse argument holds for unstable plaques. Hence each component is a genuine Markov rectangle. The refined finite transition is primitive by mixing and the open-interior itinerary argument. All constants may depend on this fixed coding.

Write $w_i^u,w_i^s>0$ for its finitely many unstable/stable widths. For a future word $s$ of length $v-1$, its matched-lift cylinder has full stable width of its first rectangle and unstable width
$$L_s^u=\lambda^{-(v-2)} w_{s_{v-2}}^u.$$
Indeed in a transition the image of the unstable plaque covers the terminal unstable plaque, and the image of the full stable plaque is contained in the terminal stable plaque. Thus the transition restriction has the starting stable interval and the pulled-back terminal unstable interval; iterate using the unique affine lifts. For a fixed admissible past its canonical start segment is therefore a real unstable interval of length $L_s^u\asymp\lambda^{-(v-1)}$.

Choose the reference past for each first symbol on an interior unstable plaque whose stable coordinate avoids the countably many global unstable boundary leaves and their iterates. Each such leaf meets a local stable cross-section in a countable set, so this is possible. The whole canonical plaque then avoids unstable-side boundaries at every iterate. For each terminal word choose a generic canonical future point, avoiding the countably many stable-boundary intersections of its possible inverse lattice lifts. This avoids all relevant exact coding ambiguities, while leaving every finite path's representative matrices unchanged.

### Theorem 1 (native exact rectangular winding law and residues)

Let $s,q$ be fixed initial/terminal word states, $t\ge v-1$. Supply every admissible path with the same generic terminal future continuation of $q$ and the deterministic common canonical initial past for $s$. In the actual reference-winding comparison choose either a reference path ending in $q$, or the common initial reference path across all terminal words from the audited all-terminal alignment proof. There is a translated real eigenframe rectangle $\mathcal R_{s,q,t,u}$ such that, after integer time shift $u$ nearest $(t+v-1)/2$, the path multiset of integer windings $B^u l_P$ is exactly
$$\boxed{\mathcal R_{s,q,t,u}\cap\mathbb Z^2.}$$
Boundary points can be avoided by the generic choices above, and every point occurs once. The stable and unstable sides are comparable respectively to $\lambda^{t-u}$ and $\lambda^{u-(v-1)}$. Thus both sides are comparable to $R=\lambda^{(t-v+1)/2}$. The conditional Parry bridge law is the uniform probability on this lattice panel.

Writing $p_{s,q}(a)$ for the probability of residue $a\bmod N$, for sufficiently large $R$ this gives
$$\boxed{\sup_a|N^2p_{s,q}(a)-1|\le C\big(N/R+N^2/R^2\big).}$$
Constants are uniform in the endpoint words, reference path and generic continuation. The same holds after any fixed integral unimodular reindexing of the bare Weyl label. Thus $t-v+1\ge2(1+\epsilon)\log_\lambda N$, fixed $\epsilon>0$, gives uniform relative error $O(N^{-\epsilon})$ and the same total variation bound on residues. This is block residue availability, not independent per-step labels.

**Proof.** Lift the canonical start interval. Its $B^t$ image on the cover is one unstable segment of length $\lambda^t L_s^u$. The common terminal future selects a canonical point $\zeta_q$; each true arrival with that future in the terminal rectangle lies on its full local stable interval $J_q$, of width $w_{q_0}^s$. The intersections of the expanded unstable interval with $J_q+k$, $k\in\mathbb Z^2$, are unique when they exist. Existence consists exactly of two independent real projection conditions on $k$: its unstable projection is in an interval of length $\lambda^t L_s^u$ and its stable projection in an interval of width $w_{q_0}^s$. This is a translated rectangular lattice panel. By the boundary choices, each such intersection pulls back to one unique point in the canonical start interval whose terminal future is the prescribed one; its intermediate itinerary is the unique admissible bridge. Conversely concatenation of any path with the canonical start past and fixed terminal tail gives its unique lifted intersection.

Check the physical winding sign. If $b_P$ is the initial unstable difference to the reference, $d_P$ the stable terminal correction, and $b'_q$ the fixed unstable component of the displacement between reference terminal representative and $\zeta_q$ (zero in the same-endpoint case), the exact relation is
$$B^t b_P-b'_q-d_P=k_P-k_0.$$
The preceding actual reference comparison therefore uses $l_P=-B^{-t}(k_P-k_0)$. Integer $B$ is unimodular, so $k\mapsto-B^{u-t}(k-k_0)$ is a lattice bijection. The resulting sides are $\lambda^u L_s^u$ and $\lambda^{t-u}w_{q_0}^s$, proving the panel statement.

Forward Parry path weights are products of $\lambda^{-1}$ and consecutive Perron eigenvector ratios for the appended symbols. The ratios telescope, leaving only endpoint last symbols, so every path has identical conditional weight. Thus sampling is uniform.

A real aligned rectangle of sides comparable to $R$ has area $A_R\asymp R^2$ and perimeter $O(R)$. For coset $a+N\mathbb Z^2$, surround each counted point by its square lattice cell of side $N$. The union differs from the rectangle only inside a boundary neighborhood of width $CN$, with area $O(NR+N^2)$ uniformly in rotation and translation. Therefore the coset count is $L_a=A_R/N^2+O(R/N+1)$, and the total lattice count is $L=A_R+O(R+1)$. Now
$$|N^2p_{s,q}(a)-1|=|N^2 L_a-L|/L\le C(NR+N^2+R+1)/R^2.$$
This gives the claimed relative and total variation bounds. $\square$

## 2. Arithmetic precision barrier for simultaneously freezing early words and true tails

The true normalized short-leaf transport differs from its fractional Weyl transport by $O(\tau|d|)$ for real dual displacement $d$. Same-leaf composition gives the same Lipschitz bound in a change of the final displacement of a normalized long leaf transport, regardless of its total original displacement. Thus a stable tail after $J$ dates can be frozen using the sufficient estimate $C\lambda^{-J}|\Delta|$, for a change $\Delta$ in the starting stable displacement.

Conversely, an initial change decomposed as integer gauge shift $k$ plus small fractional residual $r=\Delta-k$ allows an exact integer Weyl chart change. Replacing the remaining early chronological word by the reference via the usual product telescope costs at most $C\lambda^J|r|$. Both bounds are the true quantum relative-step estimates of TRACE-1290 rather than classical approximations.

These two sufficient norm accuracy conditions cannot simultaneously be inverse-power small on a nonzero stable-direction integer near-return. The fixed quadratic irrational eigendirections of the cat satisfy
$$|P_s^Bk|\,|P_u^Bk|\ge c_B>0,\qquad k\in\mathbb Z^2\setminus\{0\},$$
by the half-integral (or integral-conjugate) quadratic norm form. Since $\Delta$ lies on the stable eigenline, $P_u^Bk=-P_u^Br$ and $|P_s^Bk|\le C(|\Delta|+|r|)$. Hence $|r|(|\Delta|+|r|)\ge c'>0$. If one requires $|\Delta|\le C\eta_N\lambda^J$ and $|r|\le C\eta_N\lambda^{-J}$ to guarantee both displayed estimates are $O(\eta_N)$ with $\eta_N\to0$, their product contradicts this inequality for nonzero $k$. The inverse unstable statement is identical. This limits a specific word-freezing strategy: it does not assert that actual early word errors cannot cancel, nor rule out other approximations.

## 3. Quantitative macroscopic finite-holonomy FIO comparison

Literal physical area entropy obeys $\chi<\log\lambda$. Use [TRACE-1303, equations critical-tail-5 and critical-tail-6](https://github.com/ChurilovMaksim/BGS/blob/91d25a6b39052faefd2650cfec09c28cf475b730/mathematics/fixed-map/native_critical_winding_good_center_holonomy_tail.md) for the actual strict entropy gap, exponential measure of bad Lyapunov-growth centers and local distortion on good centers. The actual forward map $F$ and inverse have adapted derivative bound $\Lambda=\lambda^{1+10^{-70}}$, as in that source. Their translated-kick versions satisfy the same uniform derivative bounds. Use the exact finite Weyl normalized-HS Egorov estimate critical-tail-1 through critical-tail-3 of that source. Every assertion in this section is for a **finite truncated** holonomy.

For winding $l$ let $S_{l,J}(\xi)$ be the true finite stable comparison at $J$ dates and $U_{l,J}(\xi)$ the true finite unstable comparison at $-J$ dates, with the exact fractional physical Weyl middle transports. Write $W_{l,J}=S_{l,J}^*U_{l,J}$. Choose the consistent physical translation matrix $\mathcal J$ sending a real dual displacement $b$ to physical translation $\mathcal J b/N$, so for the bare physical cat $L$, $L\mathcal J=\mathcal J B$. All scalar phases disappear in the conjugation and balanced actions below.

### Theorem 2 (quantitative early macro holonomy invisibility)

Fix $\kappa_0\in(\chi,\log\lambda)$ and $0<c_0<1/6$. Choose strictly positive $\epsilon$ satisfying
$$\epsilon<\frac{c_0(\log\lambda-\kappa_0)}{2\log\Lambda}.$$
Let $J_N=\lfloor c_0\log N/\log\Lambda\rfloor$. For each fixed smooth physical observable $f$ there is $\delta_f>0$ such that
$$\boxed{\sup_{\xi,|l|\le C N^{1+\epsilon}}
\|[W_{l,J_N}(\xi),\operatorname{Op}_N^\xi(f)]\|_{2,N}
\le C_f N^{-\delta_f}.}$$
The normalized HS norm is $\|A\|_{2,N}^2=N^{-1}\operatorname{Tr}A^*A$. The supremum over twists is interpreted in bounded fractional physical charts (the commutator norm is gauge invariant). In particular this covers the whole inverse-power residue-equidistributed block width of Theorem 1 for a sufficiently small fixed positive $\epsilon$. It gives **no** identical estimate for the actual infinite holonomy $W_l$.

**Proof.** Let $b_s=P_s^Bl$, $b_u=-P_u^Bl$. The finite true stable comparison is
$$S_{l,J}(\xi)=(V_{\xi+b_s}^{(J)})^*T_{B^Jb_s}V_\xi^{(J)}.$$
The middle physical fractional translation is $\mathcal J B^J b_s/N$. In physical bounded-twist charts each actual step quantizes $F$ with a translated-kick classical change $O(N^{-1})$ in fixed derivatives: dual twist is bounded and physical displacement is divided by $N$. If the next-step lift is reduced to a bounded chart, its integer gauge change is a bounded label for that *one step* and its physical translation is likewise $O(N^{-1})$. Exact fractional Weyl covariance supplies these factors, while the middle displacement above is not discarded. Thus the finite stable comparison's model classical map is
$$\Phi_{s,J}=F^{-J}\circ\operatorname{trans}(\mathcal J B^J b_s/N)\circ F^J,$$
up to the cumulative explicitly controlled one-step $O(N^{-1})$ classical errors. The inverse-time unstable comparison has model map
$$\Phi_{u,J}=F^J\circ\operatorname{trans}(\mathcal J B^{-J} b_u/N)\circ F^{-J}.$$
The finite loop model is the appropriate composition $\Phi_{s,J}^{-1}\Phi_{u,J}$. These identifications use the exact finite Egorov of the fractional Weyl translations and the ordinary kick Heisenberg Egorov, not a classical approximation to the infinite holonomy.

For $|l|\le C N^{1+\epsilon}$ the stable middle physical displacement is bounded by $C N^\epsilon\lambda^{-J}$. At a good centre $w=F^J z$ for the inverse map, local distortion TRACE-1303 gives expansion at most $C e^{\kappa_0 J}$ for perturbations of size at most $c_1e^{-\kappa_0 J}$. The choice of $\epsilon,J_N$ makes the middle displacement lie within that threshold. Hence
$$d(\Phi_{s,J}z,z)\le C N^\epsilon e^{-(\log\lambda-\kappa_0)J}$$
on the good set. Its complement has area at most $Ce^{-cJ}$ by the actual inverse geometric Gibbs large-deviation estimate and Haar invariance of $F$. Apply the forward version in the same way to $\Phi_{u,J}$. These maps preserve area, as do their inverses. For fixed smooth $f$, the triangle inequality and area changes of variables bound the $L^2$ difference after the model loop composition by
$$C_f\big(N^\epsilon e^{-(\log\lambda-\kappa_0)J}+e^{-cJ/2}\big).$$
For the inverse comparison the same bound follows by writing the difference after changing variables by $\Phi$. This uses the area good-center result only to bound the symbol in $L^2$, not a presumed concentration of any particular quantum vector.

Control the quantum time scale explicitly. The finite loop contains at most $4J$ genuine forward/backward physical steps and a fixed number of exact translations. Uniform adapted first derivative bound $\Lambda$ and the fixed-order chain rule give $C_q\Lambda^{4qJ}$ for derivatives of all these composed symbols (the derivative of a translation is identity). Comparing the slightly shifted classical one-step maps to the above model maps costs at most $CN^{-1}\Lambda^{4J}$ in final $C^0$ symbol norm by the geometric telescope. For the quantum Egorov error apply at each step the exact normalized-HS Weyl sine estimate of TRACE-1303. The $N^{-2}$-weighted $H^3$ term and negligible $N^{-2-s}$ alias correction telescope to $C_f N^{-2}\Lambda^{12J}$, since $\Lambda^{4J}\ll N$. Both signed directions and translated kick symbols satisfy the same derivative estimates. The finite fractional translations on integer Weyl modes require no Egorov approximation.

Finally the alias inequality of TRACE-1303 bounds the normalized HS norm of the resulting quantized difference symbol $g$ by $C_s(\|g\|_{L^2}+N^{-s}\|g\|_{H^s})$, $s>1$. The composed derivative bounds make the last term at most $C_s(\Lambda^{4J}/N)^s$. Thus the total error is bounded by a fixed multiple of
$$N^\epsilon e^{-(\log\lambda-\kappa_0)J}+e^{-cJ/2}
+N^{-1}\Lambda^{4J}+N^{-2}\Lambda^{12J}+(\Lambda^{4J}/N)^s.$$
For the stated $c_0,\epsilon$ every term decays by a fixed positive power. The HS norm of the conjugation difference equals that of the commutator by unitarity. $\square$

### Corollary (early residue-equidistributed panels do not give bare Weyl twirling)

For comparison replace the true winding panel $R\asymp N^{1+\epsilon}$ of Theorem 1 by the finite $W_{l,J_N}$ above. The bare Weyl deck matrix $D_l$ associated to a winding residue has label given by a fixed invertible modular reindexing (up to scalar). For a fixed primitive physical axis Weyl $T_e$, a fixed positive fraction of the uniformly distributed residues have $\|[D_l,T_e]\|_{2,N}\ge1$, since the commutation characters run uniformly over the $N$ roots of unity. The power-small commutators of Theorem 2 therefore imply on that fraction
$$\inf_{|c|=1}\|W_{l,J_N}-cD_l\|_{2,N}\ge\tfrac12-o(1),$$
by the norm-two commutator triangle. This excludes a naive small FIO deformation to the bare Weyl deck panel for this early truncated ensemble despite its full block residue equidistribution.

For a direct high-sector consequence in that same truncated ensemble, take the normalized high projection of $T_a\otimes T_a^*$ for any fixed nonzero primitive label. Its projection loss is $1/(N^2-1)$ onto the trivial span, with zero adjoint component, as checked in the modular-dephasing obstruction proof. Tensor telescoping and Theorem 2 show each balanced $W_{l,J_N}$ action almost fixes this tensor in normalized HS to inverse-power accuracy. The averaged high matrix therefore has operator norm at least $1-O(N^{-\delta})$. Thus even a residue-equidistributed panel does not produce high twirling if its genuine late quantum tail is discarded.

**Essential limit restriction.** The true remaining holonomy tail has operator bound $C\tau |l|\lambda^{-J_N}$, which can be large on this block width. There is no estimate above allowing it to be removed. The actual infinite panel's high-sector average can therefore differ drastically from this early comparison. There is also a transparent iterated-limit statement for $|l|/N$ bounded: hold $J$ fixed as $N\to\infty$ in fixed-time Egorov, then let $J\to\infty$ using the good-centre estimate. The commutator norm tends to zero in that order. The bare cat violates the strict entropy-gap premise and its finite loops give bare Weyl translations. This illustrates why interchanging the true infinite holonomy limit and a macroscopic FIO limit would be unjustified.

## Remaining native problem and guard suggestions

Block residue coverage is arithmetic, not unitary design. The unknown is the true high-sector relative two-color moment of the normalized stable/unstable transports at these macroscopic winding widths, including their unavoidable long quantum tails. The independently matched modular innovation CP channel of TRACE-1338 has the exact arithmetic norm gap, but the separate dephasing-obstruction proof explains its independent internal Weyl insertions; the true bridge is a different physical word. Theorem 1 ensures enough endpoint paths for a block dephasing mechanism if one can establish its actual quantum decorrelation. Theorem 2 shows that the early semiclassical truncation alone does not establish it.

Suggested checks: fixed rectangular generating refinement and unique lift branches; exact sign $l_P=-B^{-t}(k_P-k_0)$; lattice cell count for rotated aligned rectangles and all coset shifts; quadratic irrational norm product and incompatible sufficient freezing inequalities; finite comparison displacement orientation $\mathcal J B^{\pm J}b/N$; normalized-HS sine/alias error and strict good-area distortion exponent. A finite lattice computation would test arithmetic coverage only, not the literal $10^{-80}$ quantum holonomy tail.
