# Scalar spectral-residue lift and superpolynomial radial phase-volume scales

**Registry:** BGS-TRACE-1427.

# Scalar spectral-residue lift and superpolynomial radial scales {#sec:scalar-residue-radial-bound}

The preceding multiscale phase-volume theorem has a further improvement: its prefactor can be reduced to $\exp(CN\log(2N))$ by replacing the common eigenbasis lift with scalar spectral residues. With $D'=\lceil C N p^{1/10}\rceil$ and $r'(j)=\max(j,2j-D')$, the joint estimate (1) of Section [\[sec:full-phase-torus-multiscale-bound\]](#sec:full-phase-torus-multiscale-bound){reference-type="ref" reference="sec:full-phase-torus-multiscale-bound"} holds with this rank function and prefactor $\exp(CN\log(2N))$ for $R_j\le cN^{-1/20}$. Consequently $$\log B_N(\rho^2)\le CN\log(2N)+D'|\log(1-\rho)|
       +N\log(2+|\log(1-\rho)|),
 \quad \rho\ge\tfrac12,\quad 1-\rho\le cN^{-1/20}. \tag{1}$$ In particular the simultaneous normalized radial exponent tends to zero if $p_N\to0$ and $|\log(1-\rho_N)|/\log(2N)\to\infty$. This reaches superpolynomially small radial scales, not a fixed power of $N^{-1}$, the Planck radial scale, or the physical Heisenberg statistic.

#### Generic simplicity.

Every unitary $M$ admits a diagonal phase twist with simple spectrum. Indeed, at a repeated eigenvalue with spectral projection $P$ of rank $m\ge2$, choose a coordinate $x$ with $Pe_x\ne0$. The perturbation $e^{itE_{xx}}U$ has isolated-cluster Hermitian log differential $P E_{xx}P$, of rank one with one positive eigenvalue. For sufficiently small nonzero $t$, that direction splits from the other $m-1$ directions: the effective logarithm is $tP E_{xx}P+O(t^2)$, so this also follows by minmax. Other originally distinct clusters stay disjoint by spectral continuity. The number of distinct eigenvalues strictly increases. Iterating finitely often within the phase torus produces simplicity. The characteristic discriminant, or its squared modulus, is therefore a nonzero real analytic function on the connected phase torus. Its zero set has Haar measure zero. In deriving ensemble volume bounds, we may discard this multiple-spectrum set.

#### Relative effective-rank refinement.

For a rank-$m$ arc projection, write $\alpha_m=m/N$ and $b_m=\sqrt p/\alpha_m$. When $b_m\le1$, the relative estimate of Section [\[sec:double-rank-phase-cluster\]](#sec:double-rank-phase-cluster){reference-type="ref" reference="sec:double-rank-phase-cluster"} has deficit $$C m(\delta^2+b_m^{1/5})
 \le C N\delta^2+C Np^{1/10},$$ since $m b_m^{1/5}=m^{4/5}(N\sqrt p)^{1/5}$. Its singular threshold is $\alpha_m b_m^{1/5}=\alpha_m^{4/5}p^{1/10}\ge\sqrt p$. If $b_m>1$, then $m<N\sqrt p$ and the ordinary rank-$m$ singular bound suffices for $r'(m)$. Taking all cutoffs with angular radius $O(N^{-1/20})$ absorbs the width error in $C Np^{1/10}$, because $p\ge1/N$. The earlier universal rank-$m$ threshold $1/(4N)$ and the ambient Cayley divided difference therefore again give $r'(k)$ good singular directions at threshold $1/(8N)$ at every selected cutoff. Thus the successive derivative-row selection and joint area estimate require only the improved fiber count.

#### Characteristic residues and regular fibers.

In a rational half-angle phase chart $z_x=\pm(1+ix_x)/(1-ix_x)$, define $$\begin{aligned}
 \Delta(x)&=\operatorname{diag}(1-ix_x),\\
 A(w,x)&=\Delta(x)(wI-U)\\
       &=w\Delta(x)-\operatorname{diag}(\pm(1+ix_x))M,\qquad
 F(w,x)=\det A(w,x).
\end{aligned}$$ Its entries have total polynomial degree at most two, so $F$ has degree at most $2N$. As $\det\Delta(x)\ne0$ in the real chart, the simple roots $\xi_a$ of $F$ are exactly the simple eigenvalues. By the resolvent identity $(wI-U)^{-1}=A(w,x)^{-1}\Delta(x)$, their spectral projections are the residues $$P_a=\frac{\operatorname{adj}A(\xi_a,x)\,\Delta(x)}
                            {\partial_wF(\xi_a,x)}.
 \tag{2}$$ In particular no eigenvector variables are necessary.

Fix the rational chart, candidate cutoff choices, ranks and selected input/output rows as in the joint-area proof, treating all complementary inputs, radii, center and outputs as parameters. Introduce $N$ complex scalar root variables $\xi_a$, satisfying $|\xi_a|^2=1$ and $F(\xi_a,x)=0$. A single strict inequality $$\left|\prod_{a<b}(\xi_a-\xi_b)\right|^2>0$$ ensures distinctness; its degree is $N(N-1)$. Thus the list enumerates exactly the $N$ simple eigenvalues. Order the squared chord distances $d_a=2-2\operatorname{Re}(\overline\lambda\xi_a)$ using adjacent weak inequalities; tied chord distances are allowed. Impose the two strict inequalities per cutoff $d_{m_j}<c_j^2<d_{m_j+1}$, with the second omitted if $m_j=N$. For $a\le m_{\max}=\max_jm_j$, introduce complex scalars $y_a$ and real scalars $t_a$ subject to $$y_a\,\partial_w F(\xi_a,x)=1,\qquad
       t_a(1+\overline\lambda\xi_a)=i(1-\overline\lambda\xi_a).$$ Their uniqueness follows from simplicity and the small selected chord radii. The selected output coordinates of the ambient partial Cayley matrices are those of $$H_j=\sum_{a\le m_j}
            t_a y_a\,\operatorname{adj}A(\xi_a,x)\Delta(x),
 \tag{4}$$ by (2). Equating these coordinates to the output parameters gives real polynomial equations of degree $O(N)$. Include the chart bounds $|x_x|<1$.

There are $O(N+L)=O(N)$ weak and strict inequalities in all (ordering, distinctness, cutoffs and chart bounds). Replace $g\ge0$ by $g-u^2=0$ and $g>0$ by $gu^2-1=0$, each with one real slack variable. Together with the selected phase coordinates, root variables, reciprocals and half-angle tangents, the resulting affine real algebraic lift has $O(N)$ variables, and all defining degrees are $O(N^2)$. No eigenvector entries, matrix frame variables, spectral gap denominators in inequalities, or coefficient-size bounds enter.

The affine real algebraic component bound [@Milnor1964Betti Theorem 2] now gives at most $\exp(CN\log(2N))$ connected components of this lift, uniformly over the fixed fiber parameters. The auxiliary reciprocal variables can be unbounded, which is permitted by that bound. The continuous projection to the selected phase coordinates is precisely the selected-output fiber on the simple-spectrum strict-cutoff domain: every permissible phase point supplies its ordered simple roots and their uniquely determined residues and half-angle tangents; conversely (2)--(4) give the prescribed ambient Cayley outputs. Permutation choices among tied chord distances do not affect these outputs. Regular points of the selected-coordinate map are isolated in that phase fiber by the inverse function theorem. Each such point is a separate component of the fiber, so a connected lifted component cannot map to two distinct regular isolated phase points. Choosing one lift per regular point proves the same $\exp(CN\log(2N))$ bound on regular-preimage multiplicity.

The joint area argument of Section [\[sec:full-phase-torus-multiscale-bound\]](#sec:full-phase-torus-multiscale-bound){reference-type="ref" reference="sec:full-phase-torus-multiscale-bound"} is otherwise unchanged: there are at most $\exp(O(N\log(2N)))$ discrete chart, cutoff, rank and minor choices, and the inverse Jacobian and coordinate image-volume prefactors remain of that order. The joint radii factors therefore acquire only the $\exp(CN\log(2N))$ prefactor, uniformly over all radii and phase parameters. The null multiple-spectrum set does not enter the probability estimate. Dyadic summation with $r'$ gives (1), and $R_*=cN^{-1/20}$ contributes only another $\exp(O(N\log N))$ outer-factor bound. This proves the claimed stronger simultaneous normalized radial regime. The prefactor still prevents an inference at $|\log(1-\rho)|\asymp\log N$ or at Heisenberg coefficient scales. The independent-phase setting remains essential.
