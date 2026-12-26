# Generic three-cycle energy contact and all-branch certificate

**Registry:** BGS-TRACE-1432.

#### An actual three-cycle contact criterion.

Let $a,b=a\circ L^{-1}$ and $J=\{a,b\}_{\log}$ denote the literal Laurent symbols and logarithmic-coordinate Poisson bracket used in the preceding joint-energy and swapped-fibre arguments. For energies $x,y,z$ let $w=J(x,y),u=J(y,z),v=J(z,x)$ be arbitrary local branches of the bracket in the corresponding ordered joint-energy fibres. There is a nonzero polynomial of the three energies, outside whose zero set all these branches satisfy $${\cal K}:=u w_y-v w_x+w(v_x-u_y)+v u_z-u v_z\ne0 .
 \tag{*}$$ In particular all three bracket values are nonzero there.

To give the geometric interpretation, let $S(E,E')$ be a local generating action for the consistently oriented bare-cat graph on a regular real joint-energy branch, expressed in energy coordinates. Its mixed second derivative is a common nonzero constant times $1/J$. Indeed the derivatives of the generating action are the canonical angles multiplied by the respective action-energy derivatives. When differentiating a source angle at fixed source energy with respect to the other energy, the energy frequency divided by the physical Poisson bracket appears; the action-energy derivative cancels this frequency. The canonical and physical conventions account for a single common constant.

For the cyclic phase $\Phi=S(x,y)+S(y,z)+S(z,x)$ write $A=\Phi_{xy},B=\Phi_{yz},C=\Phi_{zx}$. The projections $(x,\Phi_x),(y,\Phi_y),(z,\Phi_z)$ have kernel directions $$(0,C,-A),\qquad (B,0,-A),\qquad (B,-C,0).$$ These span a plane rather than three independent directions. Its annihilator is $\alpha=dx/B+dy/C+dz/A$. As $A,B,C$ are proportional to $1/w,1/u,1/v$ with the same constant, the coefficient of $\alpha\wedge d\alpha$ is a nonzero constant times ${\cal K}$. Thus (\*) certifies the contact property on every generic actual cyclic branch triple. It is invariant under changes from regular energy to local action coordinates.

#### Exact all-branch certificate.

Use the degree-1296 pair-fibre quotient and the quadratic Laurent reduction established above. In that quotient put $H=J$, $$H_1=J_E=\frac{\{J,b\}_{\log}}{J},\qquad
 H_2=J_{E'}=\frac{\{a,J\}_{\log}}{J}.$$ This is simply inverse differentiation of the two-dimensional energy map. The two Laurent numerators are reduced by the same quadratic recurrence as $J$, followed by multiplication by the modular inverse of $H$. We use the exact specialization in $\mathbb F_{1009}$ with $i=469$ and the ordered energy pairs $(7,11),(11,13),(13,7)$. In each case the monic quotient polynomial $R$ is squarefree of degree 1296, with exactly the known 71 degrees of fixed denominator factors removed. The requisite denominator and $H$ inverses exist.

The exact distinct-degree factorization of $R$ gives the following lists. Each displayed pair consists of the common irreducible degree $d$ and total degree of its squarefree factor group $R_d$: $$\begin{array}{c|l}
(7,11)&(1,1),(2,2),(25,25),(215,215),(1053,1053)\\
(11,13)&(1,2),(2,4),(14,14),(29,29),(45,45),(119,119),
                     (440,440),(643,643)\\
(13,7)&(1,1),(2,2),(6,6),(7,7),(37,37),(48,48),(1195,1195).
\end{array}$$ For clarity the computation is the standard exact iteration: at step $d$, after removing all smaller degrees, take the gcd of the remaining squarefree polynomial with $T^{1009^d}-T$, using iterated modular Frobenius. This extracts precisely the irreducible factors of degree $d$, since the irreducible factors of the latter polynomial have degrees dividing $d$. Once the remaining degree is less than twice the next possible factor degree, a nonconstant remainder is a single irreducible. The factor groups reconstruct $R$ exactly.

A triple of groups has respective irreducible degrees $d_i$. Set $g_i=\gcd(d_i,\operatorname{lcm}_{j\ne i}d_j)$. For any root of a constituent irreducible in group $i$, its finite field $\mathbb F_{p^{d_i}}$ intersects the compositum of the other two root fields in precisely $\mathbb F_{p^{g_i}}$. The two extensions are linearly disjoint over that intersection. When $d_i/g_i\ge4$, compute the relative Moore determinant $$\det\bigl(\xi_j^{p^{k g_i}}\bigr)_{0\le k,j\le3},
 \qquad (\xi_0,\xi_1,\xi_2,\xi_3)=(1,H,H_1,H_2)$$ modulo $R_{d_i}$. Coprimality of this determinant with $R_{d_i}$ verifies linear independence of these four elements over the intersection field at every constituent root. Indeed a linear dependence makes the determinant vanish; conversely a singular Moore matrix would give a nonzero linearized polynomial of ordinary degree at most $p^{3g_i}$ vanishing on an independent four-dimensional span, which has $p^{4g_i}$ elements. Independence remains valid over the compositum of the other fields. Grouping ${\cal K}$ as a linear combination of the four values from the $i$-th fibre gives coefficients in that compositum; in particular the coefficients of the two derivatives are nonzero bracket values with signs. It cannot vanish.

Selecting a factor of largest relative degree, every required Moore determinant gcd test succeeds. This covers every triple of factor groups with some $d_i/g_i\ge4$. There are exactly thirteen remaining triples: $$\begin{gathered}
(1,1,1),(1,1,2),(1,2,1),(1,2,2),(1,2,6),(1,14,7),\\
(2,1,1),(2,1,2),(2,1,6),(2,2,1),(2,2,2),(2,2,6),(2,14,7).
\end{gathered}$$ For one of these, use the monomial bases of the three full factor-group quotient algebras. Their tensor dimension is at most 196. Denote multiplication by the computed residue triples respectively by $(w,w_x,w_y),(u,u_y,u_z),(v,v_z,v_x)$. Multiplication by ${\cal K}$ on the tensor algebra is then the exact matrix $$\begin{aligned}
 &w_y\otimes u\otimes I-w_x\otimes I\otimes v
 +w\otimes I\otimes v_x-w\otimes u_y\otimes I\\
 &\quad+I\otimes u_z\otimes v-I\otimes u\otimes v_z .
\end{aligned}$$ Exact modular elimination gives a nonsingular matrix in every one of the thirteen cases. All $5\cdot8\cdot7=280$ triples of groups have therefore been certified, without enumerating the billions of individual algebraic root triples.

To lift the certificate, take the full tensor product of the three generic pair-fibre quotient algebras over $\mathbb Q(i)(x,y,z)$. The determinant of multiplication by ${\cal K}$ is a rational function of the three energies. Its specialization to $(7,11,13)$ modulo 1009 is well-defined by the preceding denominator checks. The computation proves that the specialized element is a unit: after passage to the algebraic closure every scalar root-triple evaluation is nonzero. Hence the generic determinant of multiplication is a nonzero rational function. Clearing denominators and including the three previous pair-fibre exceptional polynomials proves (\*) for every complex branch triple over the complementary generic energy region.

This is a classical nonintegrability statement for the common plane field of the cyclic energy phase. It does not by itself bound the third diagonal-phase trace harmonic. Such an implication would require uniform actual action-lattice WKB kernels, control of exact multi-component spectral clusters, and exclusion of concentration on the contact-zero energy strata. In particular no enlargement of the inverse determinant radius or unmarked Heisenberg-scale conclusion is inferred here.

#### Discrete oscillatory gain on a contact patch.

Here is a portable analytic consequence of the preceding contact criterion. Let $\Phi$ be a smooth real phase on an open subset of $\mathbb R^3$, and let $a_0$ be a fixed smooth compactly supported amplitude. Assume that $A=\Phi_{xy},B=\Phi_{yz},
C=\Phi_{zx}$ are nonzero and that $\alpha=dx/B+dy/C+dz/A$ is contact on a neighborhood of the support. Put $h=N^{-1}$. On three equally spaced action lattices $x_i=h(i+\zeta_1)$, $y_j=h(j+\zeta_2)$, $z_l=h(l+\zeta_3)$ with arbitrary real shifts, for arbitrary finitely supported sequences one has $$\left|h^3\sum_{i,j,l} a_0(x_i,y_j,z_l)e^{i\Phi(x_i,y_j,z_l)/h}
                  f_i g_j k_l\right|
 \le C h^{7/12}\|f\|_{\ell^2_h}\|g\|_{\ell^2_h}\|k\|_{\ell^2_h},
 \qquad
 \|f\|_{\ell^2_h}^2=h\sum_i|f_i|^2 .
 \tag{C1}$$ Fixed nonzero spacing factors can be absorbed in the variables. For a cyclic phase of three pair generating actions this is stronger than the borderline $h^{1/2}$ phase-average scale: three model kernels of the form $h^{1/2}a_{ij}e^{iS_{ij}/h}$ with a smooth contact-patch energy-triple cutoff and bounded one-variable multipliers thus have normalized cyclic trace $O(h^{1/12})$.

Write $\pi_i=(x_i,\partial_i\Phi)$, now with $x_i$ denoting the $i$-th real coordinate. Each pair of these projections gives a rank-three immersion into two dual-angle planes, and hence locally a smooth hypersurface incidence relation. Both projections are submersions. Their distinct kernel lines span $\ker\alpha$, and the bracket of nonvanishing spanning vector fields leaves this plane since $\alpha([V_i,V_j])=-d\alpha(V_i,V_j)\ne0$. This is exactly the nonvanishing rotational curvature criterion for the planar generalized Radon transform. Theorem 1.1(i) of Bak, Oberlin and Seeger [@BakOberlinSeeger2002Radon], with left and right degrees $m=n=2$, gives the local $L^{3/2}\to L^3$ estimate for a smooth compact incidence density. A finite cover of the compact patch therefore gives for each pair, with nonnegative functions and any fixed compact $K$ inside it, $$\int_K F_i(\pi_i(s))F_j(\pi_j(s))\,ds
             \le C\|F_i\|_{3/2}\|F_j\|_{3/2}.$$ Hölder with the three factors $(F_i^{3/2}F_j^{3/2})^{1/3}$ implies $$\int_K \prod_{i=1}^3 F_i(\pi_i(s))\,ds
                  \le C\prod_{i=1}^3\|F_i\|_{9/4}.             \tag{C2}$$

Normalize the three discrete norms in (C1) to one. Put $L=\lfloor\sqrt N\rfloor$, $\delta=hL\asymp\sqrt h$, and $P=8L$. On each index line use a fixed smooth partition of unity into overlapping blocks centered at $bL$, supported in $|j-bL|\le2L$; all derivatives in the scaled block coordinate are bounded. On the centered interval of $P$ consecutive indices take the exact length-$P$ Fourier coefficients $c_{b,s}$ of the localized sequence, extended by zero within that interval: $$c_{b,s}=\frac1P\sum_{j\ {\rm in\ interval}}
 f_j\chi((j-bL)/L)e^{-2\pi i s(j-bL)/P},\qquad 0\le s<P.$$ Discrete Parseval and bounded block overlap give $\sum_{b,s}|c_{b,s}|^2\le CP^{-1}\sum_j|f_j|^2\le C\sqrt N$. Put $d_{b,s}=N^{-1/4}|c_{b,s}|$, and similarly for the other two sequences; the three ordinary $\ell^2$ norms are bounded.

On a triple of blocks insert additional fixed smooth scaled cutoffs equal to one on the localized sequence supports and compactly supported inside their Fourier periods. Expand the localized sequences by the exact inverse discrete Fourier transforms. If $s_0$ is the center of the physical action triple, the phase residual after subtraction of the constant and linear terms is $$h^{-1}(\Phi(s)-\Phi(s_0)-d\Phi(s_0)(s-s_0)).$$ Its scaled derivatives of every fixed order are uniformly bounded, since $\delta^2/h=O(1)$; the same holds for the residual exponential times amplitude and cutoffs. Discrete summation by parts in the three index directions consequently bounds the normalized length-$P^3$ kernel coefficient by $$C_M\prod_{\ell=1}^3
 \left(1+\operatorname{dist}_{\mathbb R/P\mathbb Z}
       (s_\ell,-P\,\partial_\ell\Phi(s_0)/(2\pi))\right)^{-M}.
 \tag{C3}$$ Indeed each difference of the residual amplitude costs $C/L$; the linear phase denominator has modulus bounded below by a constant times circular distance divided by $P$. Use the trivial bound at circular distance below one. Compact support eliminates the boundary terms even when the central frequency is not an integer. Mixed difference bounds permit successively applying these estimates in all three directions. Since $h^3P^3=O(N^{-3/2})$ and each coefficient $c$ has been normalized by $N^{1/4}$, it remains to bound the triple-block sum of weighted $d$-products in (C3), with overall prefactor $CN^{-3/4}$.

For each leg form on its action and dual-angle plane the nonnegative function $$F_i(X,\theta)=\sum_{b,s}d_{b,s}\,
 {\bf1}_{|X-x_b|\le C_0\delta}
 \left(1+\delta^{-1}\operatorname{dist}_{2\pi}
                 (\theta,-2\pi s/P)\right)^{-M}.$$ Take $C_0$ fixed sufficiently large and $M>2$. The angle is circular, respecting the exact lattice aliasing; finitely many angle lifts suffice on the bounded range of the phase gradients. Bounded overlap in action and Young's discrete convolution inequality with the summable circular frequency sequence $(1+|s|)^{-M}$ yield $$\|F_i\|_{9/4}
     \le C\delta^{8/9}\|d\|_{\ell^{9/4}}
     \le C\delta^{8/9}\|d\|_{\ell^2}.$$ Here each action/angle cell has measure $O(\delta^2)$; frequency cell width $2\pi/P\asymp\delta$. In the central action cube of side $\delta$ about each block triple, the phase gradients differ from their center values by $O(\delta)$, by the fixed Lipschitz bound. The weights in (C3) are thus comparable to the corresponding summands in the three $F_i$'s throughout that cube. The central cubes have disjoint interiors; those meeting the amplitude support lie within a fixed enlarged compact contact region for small h. The entire remaining triple-block sum is at most $$C\delta^{-3}\int_K\prod_i F_i(\pi_i(s))\,ds
       \le C\delta^{-3}\delta^{8/3}
       =C\delta^{-1/3}=O(N^{1/6})$$ by (C2). Multiplying by $N^{-3/4}$ proves (C1).

#### Excision of contact-degenerate surfaces.

A useful conditional extension concerns bounded sequences $|f_i|,|g_j|,|k_l|\le1$. Assume now the phase is real analytic on a neighborhood of the compact amplitude support, the three mixed derivatives are nonzero there, and the analytic contact coefficient is not identically zero on any connected open patch. Suppose its zero set contains no open two-dimensional analytic integral surface of $\ker\alpha$. Then the normalized sum in (C1) is $o(h^{1/2})$, uniformly in the bounded sequences. This additional geometric hypothesis is not an implication of the generic contact criterion alone.

The preceding block coefficient analysis applies even on degenerate contact patches, with no use of a Radon estimate there. In the bounded sequence case it gives additionally, for any action interval $I$ of length $r$, $$\sum_{b:x_b\in I}\sum_s d_{b,s}^2\le C(r+\delta);
 \tag{C4}$$ each block has mass $O(\delta)$ by Parseval, and there are $O(1+r/\delta)$ blocks. Convolve each frequency row with the summable decay sequence in (C3), obtaining nonnegative arrays $D_i$; ordinary $\ell^2$ bounds and (C4) persist. Choose the nearest dual-angle cell for each source block center. After this convolution the bound for any selected set of block cubes is $C\delta^{3/2}$ times the sum of three associated $D_i$-products. Fixed additional smooth amplitude cutoffs, bounded by one, incur no derivative-dependent factor in the limiting estimates for any prescribed finite list, because every positive-order cutoff derivative is multiplied by the corresponding power of $\delta$ in the rescaled kernel.

Every pair $(\pi_i,\pi_j)$ is an immersion on the compact regular patch, since the two kernel lines are distinct. In fixed finitely many local image-coordinate neighborhoods its inverse is Lipschitz uniformly. Hence any two prescribed dual target cells have uniformly boundedly many primal block centers mapping into them. The single projection $\pi_i$ is a submersion. On a physical ball of radius $r$ it has at most $C(1+r/\delta)$ block centers over a target cell, using local submersion coordinates $(\pi_i,t)$. Both counts follow by packing disjoint small balls in those coordinates.

For a smooth cutoff supported in a ball of radius $r$, Cauchy--Schwarz, with two of the arrays grouped together and the third separate, gives $$\begin{split}
 \sum_{\rm blocks}D_1D_2D_3
 &\le\left(\sum_{\rm blocks}D_1^2D_2^2\right)^{1/2}
       \left(\sum_{\rm blocks}D_3^2\right)^{1/2}\\
 &\le C(r+\delta)\big[(1+r/\delta)(r+\delta)\big]^{1/2}
       \le C(r+\delta)^2\delta^{-1/2},
 \end{split}$$ using (C4) and the pair and single projection counts. The phase subtotal is at most $C\delta(r+\delta)^2$. Thus any compact set of zero two-dimensional Hausdorff measure costs arbitrarily little after normalization by $\delta^{-1}$: cover it by finitely many open balls of arbitrarily small quadratic radius sum (compactness permits a finite subcover), and use a smooth subordinate partition of unity.

For a compact smooth surface patch transverse to one of the projection kernels, say $\ker d\pi_i$, take fixed tubular coordinates $(\pi_i,t)$, with $t=0$ on the surface and bounded inverse derivative. In an $\epsilon$-tube the number of source block centers over one $\pi_i$-cell is $O(1+\epsilon/\delta)$. Grouping the other two arrays and applying Cauchy--Schwarz as above, now using their global bounded $\ell^2$ norms, gives a tube subtotal bounded by $C\delta\sqrt{\epsilon+\delta}$. Its normalized limsup cost is $C\sqrt\epsilon$.

For the assumed real-analytic phase, the contact-zero set and the tangency loci of the analytic strata are locally subanalytic on the compact patch. Use the real-analytic subanalytic stratification on a compact neighborhood. The contact-zero set has dimension at most two; its two-dimensional strata have lower-dimensional frontiers. On such a stratum the simultaneous tangency of all three kernel lines is the analytic condition that their common two-plane equals the tangent plane of the stratum. The absence hypothesis precludes an open subset with that condition. Its locus consequently has dimension at most one on each connected analytic stratum. The union of its closure, lower strata and frontiers is a compact lower-dimensional subanalytic subset, of zero two-dimensional Hausdorff measure. Delete a small open neighborhood with the preceding ball-cover bound. The remaining compact portion of the contact-zero set lies on smooth surface patches each transverse to some projection kernel; cover by finitely many with strict local transversality margins and remove thin tubes with the second bound. Use a smooth finite partition subordinate to these neighborhoods and their complement; the complement is compact inside the nonzero-contact region and obeys (C1). Choosing the ball radius-square sum and then the tube thicknesses small before taking $h\to0$ proves the uniform $o(h^{1/2})$ assertion.

This argument identifies the needed handling of contact exceptions. It has not assumed a global WKB description of the native kick-eigenbasis bare-cat matrix. In particular these discrete analytic estimates alone do not prove uniform cancellation of its full third diagonal-phase trace harmonic.
