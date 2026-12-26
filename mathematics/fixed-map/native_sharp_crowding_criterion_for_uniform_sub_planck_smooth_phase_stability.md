# Sharp microscopic crowding criterion for uniform sub-Planck phase stability

**Registry:** BGS-TRACE-1422.

# A minimax characterization of microscopic phase stability {#sec:minimax-crowding-phase-stability}

The positive Planck stability estimates above have a converse for the entire class of allowed phase perturbations, not merely for the explicit periodic-cluster example. Let $C_N=N^{-1}\sum_k n_k^2$ be the original local bin-collision cap. For every sufficiently large $N$, every angular multiset $\boldsymbol\theta$, and every $0<\eta\leq\eta_0$, there is a smooth orientation-preserving circle diffeomorphism $g$ with periodic displacement lift such that $$\sup_x d(g(x),x)\leq\eta/N,\qquad
 \|g'-1\|_\infty\leq C_*\eta,\qquad
            V_N(g(\boldsymbol\theta))\geq c_*\eta^2 C_N .
                                                               \label{eq:minimax-crowding-lower}$$ Here $\eta_0,c_*,C_*>0$ depend only on the fixed positive clock band and weight. In the same displacement range the proved weighted matching upper bound is $$\sup_{\max_i d(\phi_i,\theta_i)\leq\eta/N}
 V_N(\boldsymbol\phi)
          \leq\big(\sqrt{V_N(\boldsymbol\theta)}
                                  +C\eta\sqrt{C_N}\big)^2 .    \label{eq:minimax-crowding-upper}$$ In particular these bounds identify the scale $1/(N\sqrt{C_N})$ for uniform perturbation stability of bounded canonical values when the occupancy factor grows.

#### Construction.

Choose a small constant $h>0$ so that $b h<1/4$ for the positive clock band $[a,b]$. Partition the circle into $Q_N=\lceil2\pi N/h\rceil$ equal cells of width $l_N=2\pi/Q_N\asymp h/N$, with a common offset to be selected. For each cell $B$ take a nonnegative smooth bump $\chi_B\leq1$, equal to one on its central half, vanishing near its boundary, and satisfying $\|\chi_B'\|_\infty\leq C/l_N$. The translated scaled bumps are periodic and have disjoint supports.

There is a choice of offset such that $$\sum_B\left(\sum_i\chi_B(\theta_i)\right)^2
                                  \geq c\sum_k n_k^2 .         \label{eq:plateau-pair-offset}$$ Indeed choose the offset uniformly in one cell width. For any ordered pair of angles at shorter distance $d\leq l_N/4$, the probability that both fall in the central half of the same cell is at least $(l_N/2-d)/l_N\geq1/4$. Thus the expected left side is at least one quarter the number of such pairs. Subdivide each original bin of width $2\pi/N$ into at most $C_h$ pieces of diameter at most $l_N/4$. Their internal pairs qualify, and Cauchy--Schwarz gives at least $n_k^2/C_h$ pairs in the pieces of bin $k$. This proves [\[eq:plateau-pair-offset\]](#eq:plateau-pair-offset){reference-type="eqref" reference="eq:plateau-pair-offset"} by choosing an offset attaining the mean lower bound.

At this offset take independent signs $\varepsilon_B=\pm1$, with equal probabilities, and set $$G(x)=x+\frac{\eta}{N}
                            \sum_B\varepsilon_B\chi_B(x).$$ At most one bump is nonzero at any point. It follows that $G$ has the displacement and derivative bounds in [\[eq:minimax-crowding-lower\]](#eq:minimax-crowding-lower){reference-type="eqref" reference="eq:minimax-crowding-lower"}, and for sufficiently small $\eta_0$ it is strictly increasing, giving a smooth orientation-preserving circle map $g$. For each clock $m$ its trace satisfies the exact identity $$\sum_i e^{imG(\theta_i)}=C_m+i\sum_B\varepsilon_B S_{m,B},
 \qquad
 S_{m,B}=\sum_{\theta_i\in B}e^{im\theta_i}
                     \sin\big(m\eta\chi_B(\theta_i)/N\big),$$ where $C_m$ is the deterministic sum with cosine factors. The signs' orthogonality therefore gives $$\mathbb E_{\varepsilon}\left|\sum_i e^{imG(\theta_i)}\right|^2
                     =|C_m|^2+\sum_B|S_{m,B}|^2 .$$ For $aN\leq m\leq bN$, after shrinking $\eta_0$, every sine factor is nonnegative and at least $c_a\eta\,\chi_B(\theta_i)$. Within one cell the phases $m\theta_i$ lie on a common lifted arc of length at most $ml_N\leq bh<1/4$. Projection along its midpoint direction thus yields $$|S_{m,B}|\geq c\eta\sum_i\chi_B(\theta_i).$$ By [\[eq:plateau-pair-offset\]](#eq:plateau-pair-offset){reference-type="eqref" reference="eq:plateau-pair-offset"}, the expected squared trace at each such clock is at least $c\eta^2 N C_N$. Multiplication by the nonnegative weight, division by $N^2$, and $\sum_m w(m/N)\geq c_w N$ for large $N$ give $\mathbb E_\varepsilon V_N(g(\boldsymbol\theta))\geq c_*\eta^2 C_N$. Some deterministic sign choice achieves this bound. The upper estimate [\[eq:minimax-crowding-upper\]](#eq:minimax-crowding-upper){reference-type="eqref" reference="eq:minimax-crowding-upper"} is the previously proved weighted matching inequality.

#### Sharp logical characterization.

The clock-kernel bound and the bin comparison give $0\leq V_N(\boldsymbol\theta)\leq C_w C_N$. Hence $C_N=O(1)$ implies bounded original canonical values and, by the positive stability theorems, vanishing canonical changes under every matched uniform $o(1/N)$ displacement sequence or every smooth near-isometry with $\|g_N'-1\|\to0$. Conversely if $C_N$ is unbounded, pass to a subsequence with $C_N\to\infty$ and take $\eta_N=C_N^{-1/4}$ in [\[eq:minimax-crowding-lower\]](#eq:minimax-crowding-lower){reference-type="eqref" reference="eq:minimax-crowding-lower"}. The resulting deterministic smooth near-isometries have uniform sub-Planck displacement and divergent comparison values at least $c_*\sqrt{C_N}$. Take the identity on discarded dimensions if needed. Thus bounded microscopic collision cap is equivalent to uniform boundedness over either of these perturbation classes. When the original canonical values are bounded, it is also equivalent to additive stability under every such perturbation sequence; the lower bound proves a divergent difference on the selected subsequence if the crowding cap fails. If the original values are unbounded, the lower estimate makes no assertion about divergence of the difference itself; uniform boundedness has already failed.

More quantitatively, for divergent $C_N$ the critical displacement amplitude $\eta_N=C/\sqrt{C_N}$ gives arbitrary fixed lower targets by increasing the fixed constant $C$ in [\[eq:minimax-crowding-lower\]](#eq:minimax-crowding-lower){reference-type="eqref" reference="eq:minimax-crowding-lower"}. Conditional on original values below a chosen target by a fixed margin, continuity in the amplitude with the chosen deterministic signs interpolates to that target. Conversely $\eta_N\sqrt{C_N}\to0$ forces stability of bounded original values by [\[eq:minimax-crowding-upper\]](#eq:minimax-crowding-upper){reference-type="eqref" reference="eq:minimax-crowding-upper"}.

For a simple original spectrum, exact integer nonresonance of the comparison may be enforced by an arbitrarily tiny secondary smooth correction. Its distinct output angles admit disjoint smooth bump neighborhoods. Choose individual additional angle changes sufficiently smaller than these widths times $\eta_N$ and than $N^{-10}$, avoiding the countable union of integer-relation hyperplanes. The secondary map and its composition with g retain the vanishing derivative discrepancy and the sub-Planck displacement. The canonical change is $o(1)$ by the trivial trace telescope. Every original eigenvector may be retained in these spectral changes.

In particular, for the actual literal simple-spectrum unitary these comparison phase deformations yield nonnative bare matrices by multiplication on the left with the inverse original kick phase. They preserve all original eigenvectors, the structural stochastic and positive Cooperon gaps, polynomial entry cap, annealed minor bound, and qualitative all-energy angular projector escape as in the lattice-rounding argument. They do not preserve the exact original bare quantization or its full holonomy and arithmetic. Conditional on the original canonical values being bounded, the sharp characterization says that stability against all arbitrarily sub-Planck phase errors is exactly the boundedness of the positive microscopic collision cap. Equivalently, by the previous positive Poisson-kernel comparison, it is the boundedness of full normalized positive noisy Abel mass at the Planck width. The requisite original bound or its failure remains open; no comparison here decides the fixed-map BGS law.

#### Deterministic sign choice (26 December)

After choosing the offset, collect the mode contributions in vectors
\(C\) and \(S_B\), with the fixed imaginary factor absorbed into the
latter. Let \(Q\) be the weighted squared norm defining the statistic.
Starting at \(C\), choose at each cell the sign maximizing
\(Q(x\pm S_B)\). By the parallelogram identity this maximum is at
least \(Q(x)+Q(S_B)\). Induction gives the random-sign lower bound
for a single deterministic choice, simultaneously across the weighted
sum of modes. This is the [Lean sign lemma](../../formalization/Bgs/HistoricalProofKernels.lean)
applied to the negative energy. The offset argument and the smoothness
estimates are unchanged.
