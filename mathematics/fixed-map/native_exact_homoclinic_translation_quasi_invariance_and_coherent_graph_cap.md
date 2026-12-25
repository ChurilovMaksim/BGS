# Exact homoclinic translation quasi-invariance and coherent graph caps

**Registry:** BGS-TRACE-1429.

## Exact homoclinic quasi-invariance and limits of translation atoms {#subsec:native-homoclinic-quasi-invariance}

The preceding contrast also gives an exact structural dichotomy for translations of the bare Gibbs law. Write $T_\delta x=x+\delta$ and $${\cal H}=\{\delta\in\mathbb T^2:L^j\delta\to0
                                  \text{ as }j\to\pm\infty\}.$$ This is the homoclinic group of the bare cat. Use the fixed actual potential $\psi$, its pressure-zero Gibbs law $\nu$, and the two nonzero basis-frequency coefficients $z_k=\nu(e_k)$ from the preceding result.

::: theorem
[]{#thm:native-homoclinic-quasi-invariance label="thm:native-homoclinic-quasi-invariance"} For $\delta\in{\cal H}$, $$(T_\delta)_*\nu=R_\delta\nu,\qquad
 R_\delta(x)=
 \exp\!\left(\sum_{j\in\mathbb Z}
             [\psi(L^jx-L^j\delta)-\psi(L^jx)]\right).
 \tag{*}$$ The density is positive bounded Hölder with positive minimum. For every $\delta\notin{\cal H}$ the measures $(T_\delta)_*\nu$ and $\nu$ are mutually singular. In particular there is no mixed case.
:::

::: proof
*Proof.* Fix $\epsilon_0>0$ with $(1+\|L\|)\epsilon_0$ less than the shortest nonzero lattice norm. Successive centered lifts in this ball obey the homogeneous recursion. A homoclinic point eventually lies in this ball in each signed tail, so the bounded recursion eliminates the expanding component appropriate to each tail and gives $d(L^j\delta,0)\le C_\delta\lambda_0^{-|j|}$. The exponent in $(*)$ is uniformly absolutely convergent by Hölder continuity of $\psi$. If the latter has exponent $b>0$, the difference of the $j$-th summand at points distance $r$ apart is bounded by $C_\delta\min(\lambda_0^{-b|j|},\lambda_0^{b|j|}r^b)$; split at $\log(1/r)/(2\log\lambda_0)$ to get a $b/2$-Hölder exponent.

For exact identification we extend the earlier fundamental-homoclinic periodic weight ratio argument. Periodize $\delta_m=\sum_{\ell\in\mathbb Z}L^{\ell m}\delta$ on the torus; the tails are summable, and $L^m\delta_m=\delta_m$. For $|j|\le m/2$, $d(L^j\delta_m,L^j\delta)\le C_\delta\lambda_0^{-m+|j|}.$ The normalized weighted measure on $\operatorname{Fix}(L^m)$ with weights $\exp(\sum_{j\in I_m}\psi(L^jx))$, $I_m$ a centered interval of $m$ consecutive dates, converges weakly to $\nu$ by the established periodic Gibbs equidistribution. Translation by $\delta_m$ permutes this finite set, and its exact density relative to that measure is the finite exponential sum in $(*)$ with $j\in I_m$ and $\delta$ replaced by $\delta_m$. The preceding geometric tail bound and Hölder continuity imply uniform convergence of the density to $R_\delta$. Since $\delta_m\to\delta$, weak convergence against continuous tests proves $(*)$. The positive continuous density has a positive minimum.

Conversely if a displacement lies in the $\epsilon_0$-ball eventually in one signed time direction, the homogeneous lift recursion forces convergence to zero in that direction. Hence a nonhomoclinic displacement has infinitely many informative dates in at least one signed direction. As in Theorem [\[thm:prescribed-log-coherent-tracks\]](#thm:prescribed-log-coherent-tracks){reference-type="ref" reference="thm:prescribed-log-coherent-tracks"}, select one of $k=e_1,e_2$ and infinitely many sufficiently separated dates $j_i$ on which $$D_j=z_k(1-e_k(L^j\delta)),\qquad \kappa\le |D_j|\le2 .$$ The tests $Y_q(x)=\Re\sum_{i\le q}\overline{D_{j_i}}e_k(L^{j_i}x)$ have $\nu$- and $(T_\delta)_*\nu$-expectations separated by $\sum_{i\le q}|D_{j_i}|^2\ge\kappa^2q$. For the second law the same summands merely gain the deterministic factors $e_k(L^{j_i}\delta)$. The separated-time Gibbs concentration estimate applies to both families: for signed dates sort each finite calendar and translate its initial date by invariance. At the midpoint of the expectations both wrong tails are $Ce^{-cq}$, summable in $q$. The event that $Y_q$ is on the $\nu$ side of that midpoint for all sufficiently large $q$ has $\nu$-probability one and translated probability zero by Borel--Cantelli. ◻
:::

::: corollary
[]{#cor:native-translation-graph-mass label="cor:native-translation-graph-mass"} For arbitrary probability couplings $\mu$ of $\nu$ with itself, $$\sup_\mu\mu\{v=u+\delta\}
  =(\nu\wedge (T_{-\delta})_*\nu)(\mathbb T^2)
  =1-\|\nu-(T_{-\delta})_*\nu\|_{\rm TV}.$$ Here total variation is the supremum of differences on measurable sets, and the minimum measure has the minimum of the two densities relative to their sum. The supremum is one at zero, strictly positive for homoclinic displacements, and zero for nonhomoclinic displacements. There is a fixed $c_1>0$ such that for every nonzero displacement the supremum is $\le1-c_1$.
:::

::: proof
*Proof.* The source projection of the graph-restricted coupling is dominated by both measures. Conversely put their common submeasure on the graph and couple the remaining positive submarginals by their product divided by their common mass, omitting this part if the mass is zero. This achieves the upper bound. The equivalence/singularity dichotomy now proves the qualitative assertions. For the uniform gap, every nonzero toral displacement has a signed date $j$ outside the $\epsilon_0$-ball; otherwise the bounded two-sided homogeneous lift recursion forces zero. One basis-frequency expectation then differs by $|z_k(1-e_k(L^j\delta))|\ge\kappa$. The difference of a modulus-one test is bounded by twice total variation, and the latter is invariant under replacing $\delta$ by $L^j\delta$. Take $c_1=\kappa/2$. ◻
:::

In particular any $L\times L$-invariant coupling has a displacement law with no atoms except possibly zero: an atom of an invariant displacement probability has a finite orbit, and a nonzero periodic point is nonhomoclinic. The optimal-coupling formula does not assert a quantum realization of the maximizing coupling.

## Finite all-clock moving-displacement consequences

The track proof with signed dates $|j|\le a\log N$ is unchanged: sort and translate the initial date for Gibbs concentration, and bound the grid-cell error by $C\lambda_0^{|j|}N^{-b_h}$.

If $\delta_*\notin{\cal H}$, $\delta_N\to\delta_*$, and $R_N\to0$, then $$\sup_V \mu_{V,N}\{d(v-u,\delta_N)\le R_N\}\longrightarrow0.
 \tag{**}$$ Indeed, for any fixed $q$ choose $q$ sufficiently separated informative signed dates of $\delta_*$. The shrinking-tube relation tracks this fixed offset with no defects at those fixed dates for sufficiently large $N$; grid-cell errors also vanish there. The previously proved concentration bound is $Ce^{-cq}$ independently of the retained dates and $q$. First take $N\to\infty$, then $q\to\infty$. Uniformity for centers in any fixed compact subset of $\mathbb T^2\setminus{\cal H}$ follows as well: each point has any required finite count of informative signed dates at the slightly smaller radius $\epsilon_0/2$; the corresponding open sets cover the compact set, so finitely many calendars suffice. Work in their common finite interval and use the same frequency selection and thinning.

There is also a strict upper cap uniformly in all nonzero centers on a shrinking polynomial annulus, without homoclinic or torsion-order conditions. Fix a small $\zeta>0$, choose $0<\kappa_2<a\log\lambda_0<\min(\zeta,b_h/2)$, and put $R_N=N^{-\zeta}$. Then $$\sup_{V,\ d(\delta,0)\ge N^{-\kappa_2}}
       \mu_{V,N}\{d(v-u,\delta)\le R_N\}\le1-c_2
 \tag{***}$$ for some $c_2>0$ and all sufficiently large $N$. To see this, put $J=\lfloor a\log N\rfloor$. If all iterates through $[-J,J]$ were in the small ball, the centered lift's stable and unstable components would both be bounded by $C\lambda_0^{-J}$ from the two endpoints, contradicting $d(\delta,0)\ge N^{-\kappa_2}$. Thus choose a signed date there and a basis frequency with $|D_j|\ge\kappa$. For the bounded real difference $$Z(u,v)=\Re\frac{\overline{D_j}}{|D_j|}
                 [e_k(L^jv)-e_k(L^j\delta)e_k(L^ju)]$$ the expectation under any continuum coupling of bare marginals $\nu$ is $|D_j|\ge\kappa$, and the exact mesh marginals change this expectation by $O(\lambda_0^JN^{-b_h})=o(1)$. On the admitted tube its absolute value is $O(\lambda_0^JR_N)=o(1)$, while globally it is at most two. The positive expectation therefore forces complement mass at least $\kappa/4$, after increasing $N$. Fixed radius multipliers cause no change in the argument.

For polynomial $R_N=N^{-\zeta}$ chosen as in the preceding actual holonomy echo theorem, its tent test differs from the true truncated operator echo by an inverse power uniformly in $V$. Equations $(**)$ and $(***)$ thus give vanishing operator echoes at a fixed or moving nonhomoclinic offset and a uniform strict upper cap on the stated annulus, in particular for every clock $V=U_N^m$. The zero displacement remains entirely uncontrolled by these nonzero translation arguments: a scalar unitary realizes a diagonal limiting coherent joining consistent with every estimate here. No bound on the full unmarked trace or on the positive Planck Abel mass follows.
