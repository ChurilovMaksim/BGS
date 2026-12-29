# Localized integer lifts for every cyclotomic block quotient and a one-sided exclusion for the raw W6 compensation

**Scope.** Original odd tower, literal coupling, true equal-clock W6 coefficients at the zero characteristic, on the canonical band (more generally a fixed positive Heisenberg band on which the uniform modulus inputs below hold). Factor \(m=kh\), with **both factors arbitrary**, including \(k\to\infty\) and \(h\to\infty\) arbitrarily slowly. No aperture smallness condition on \(k\), broad-monitor gap, or independent phases.

## The exact block quotient and a short-lift transversal

Let \(L=S^{-1}\), \(\lambda=3+2\sqrt2\), \(H=\log\lambda\), \(G_t=\ker(L^t-I:\mathbb T^2\to\mathbb T^2)\), \(D_t=|G_t|=\lambda^t+\lambda^{-t}-2\asymp e^{Ht}\). Define the surjection
\[
 \pi_h=P_k(L^h):G_m\longrightarrow G_h,\qquad P_k(A)=I+\cdots+A^{k-1}.
\]
In winding coordinates \(x=(L^m-I)^{-1}n\bmod\mathbb Z^2\), it sends \(n\bmod(L^m-I)\mathbb Z^2\) to \(n\bmod(L^h-I)\mathbb Z^2\), by exact factorization. It commutes with \(L\). The selected subgroup of TRACE1991 is precisely \(\ker\pi_h\). We do not use that theorem's fixed-\(k\) broad aperture approximation.

For every \(q\in G_h\) there is a lift \(v_q\in G_m\), \(\pi_h v_q=q\), whose cyclic orbit is localized on only \(h+O(1)\) sites, in the following quantitative sense. The matrix
\[
 B_h=(L^h-I)L^{-\lfloor h/2\rfloor}
     =L^{\lceil h/2\rceil}-L^{-\lfloor h/2\rfloor}
\]
has the **same integer image lattice** as \(L^h-I\) since the right factor is integral unimodular. Its columns have Euclidean length \(\le C\lambda^{h/2}\), including odd \(h\), because \(L\) is real diagonalizable with eigenvalues \(\lambda^{\pm1}\). Reduce the winding of \(q\) to a representative \(n\) in its centered fundamental parallelogram, so \(|n|\le C\lambda^{h/2}\). Put \(v_q=(L^m-I)^{-1}n\bmod\mathbb Z^2\). For \(0\le t<m\), diagonalization (in a fixed norm) gives the real-lift bound
\[
 \|L^t(L^m-I)^{-1}n\|
    \le C\lambda^{h/2}\big[\lambda^{-t}+\lambda^{-(m-t)}\big].
\tag{1}
\]
Indeed the two multipliers are \(\lambda^{-t}/(\lambda^{-m}-1)\) and \(\lambda^t/(\lambda^m-1)\); the denominator constants are uniform even at \(m=1\). This estimate concerns torus translates of structural labels, not translations of the perturbed quantum eigenvectors. No homomorphic choice of section is asserted.

Let \(f=2g=-H+2\log\gamma_0\) be the actual fixed Hölder squared-modulus potential in structural coordinates. The native Gaussian ground-state bounds \(.9998<\gamma_0<1.0002\) and exact modulus comparisons (TRACE625, TRACE1249, TRACE1921 and [primitive joint modulus, §1 (1),(3),(4)](physical_primitive_diagonal_phase_modulus_joint_20261208.md), [physical dense winding, §1](physical_dense_winding_mass_and_sign_20261202.md)) give
\[
 \omega=2\log(1.0002/.9998)<.000801;\qquad
 \operatorname{osc} f\le\omega;\qquad
 |\beta(x)|^2=e^{S_m f(x)}\exp[O(m/N^2+e^{-cm})]
\tag{2}
\]
uniformly on **all** roots, including imprimitive roots, on this band. Use the small-oscillation ground gauge or its identical complete-period Birkhoff sums; no uniform small oscillation of an arbitrary coboundary representative is required. The fixed positive Hölder exponent and seminorm of \(f\) suffice below. For \(t\) with \(\min(t,m-t)\le h/2\) there are at most \(h+1\) dates: bound the per-date Birkhoff difference by \(\omega\). Outside them (1) and Hölder continuity cost a convergent geometric tail independently of \(h,k,N,x,q\). Consequently
\[
 \sup_{x,q}|S_m f(x+v_q)-S_m f(x)|\le \omega h+C .
\tag{3}
\]
Translations are bijections between the full fibers even though they need not preserve primitive roots. For the probability \(\nu^a\) proportional to the actual all-root \(|\beta|^2\), (2),(3) imply that **any two** masses of \(\pi_h\)-fibers differ by a factor at most \(C e^{\omega h}\). Summing those comparisons over the \(D_h\) fibers proves
\[
 \boxed{\quad C^{-1}e^{-\omega h}/D_h\le
     (\pi_h)_*\nu^a(q)\le C e^{\omega h}/D_h,\qquad q\in G_h.\quad}
\tag{4}
\]
This is a uniform min-/max-density comparison, **not** asymptotic equiprobability in variation. For primitive probability \(\nu\) proportional to \(|\beta|^2\,1_{P_m}\), the upper bound in (4) survives with a uniform constant since the primitive mass \(Z_m=1+O(e^{-cm})\) and all-root mass \(1+O(e^{-cm})\) (TRACE1249 and primitive deletion). We do not transfer the fiberwise lower bound to \(\nu\).

## The native diagonal on compressed displacements

Let \(D_{m,h}(q)\) be the genuine same-geometric primitive opposite-sign mass with \(\pi_h(y-x)=q\), including \(y=x\). Exact cyclicity and primitivity give
\[
 D_{m,h}(q)=Z_m\sum_{j=0}^{m-1}
     \nu\{x:(L^j-I)\pi_h(x)=q\}.
\tag{5}
\]
The \(k\) lags divisible by \(h\) give \(kZ_m\) at zero, no mass elsewhere. For each other lag put \(d=\gcd(j,h)<h\). Each nonempty fiber of \(L^j-I\) on \(G_h\) is a coset of \(G_d\) of order \(D_d\) (integer Bézout and invertibility). Thus for any \(F:G_h\to\mathbb C\), \(|F|\le1\), writing \(M=\sum_{q\in G_h}|F(q)|\) **in counting measure**, (4) gives
\[
 \left|\sum_qF(q)D_{m,h}(q)-kZ_m F(0)\right|
 \le C Z_m k\!\!\sum_{r=1}^{h-1}
   \min\{1,C M e^{\omega h}D_{\gcd(r,h)}/D_h\}.
\tag{6}
\]
In particular, for a singleton \(q\), uniformly even for growing \(k\),
\[
 D_{m,h}(q)= kZ_m1_{q=0}+O(m e^{-(H/2-\omega)h}).
\tag{7}
\]
For \(\log M\le (H-\omega-\delta)h\), fixed \(0<\delta<H-\omega\), (6) gives
\[
 \left|\sum_qF(q)D_{m,h}(q)\right|
       \le C_\delta k+C_\delta m e^{-\delta h/2}.
\tag{8}
\]
Indeed the residues with \(\gcd(r,h)>\delta h/(2H)\) number at most \(\sum_{1\le d'<2H/\delta}\varphi(d')\) independently of \(h\) (classify by \(d'=h/\gcd(r,h)\)); all other terms cost \(Ce^{-\delta h/2}\). These are deterministic for the actual root weights; no \(k\) or \(m/h\) is hidden in the constants.

## A one-sided exclusion for large raw distinct-geometric sectors

For \(F\) positive definite in the finite abelian sense, normalized by \(F(0)=1\), write \(F(q)=\sum_\xi a_\xi \xi(q)\), \(a_\xi\ge0\), \(\sum a_\xi=1\); in particular \(|F|\le1\). Define the real raw score \(R_F\) by summing \(F(\pi_h(y-x))\beta(y)\overline{\beta(x)}\) over all ordered **distinct primitive geometric orbits** (with both endpoints rooted as in W6, with the original phases). Then exactly
\[
 R_F+\sum_q F(q)D_{m,h}(q)=
       \sum_\xi a_\xi \left|\sum_{x\in P_m}\beta(x)\xi(\pi_h x)\right|^2\ge0 .
\tag{9}
\]
The diagonal itself is real and nonnegative for such \(F\), by grouping each primitive orbit and using the same positive Fourier weights. Equation (9) is a positivity property of the specified **original signed sum**, not a change of ensemble to approximate the unweighted answer. In particular with \(F=1_{\{0\}}\) the sharp-in-its-pedestal one-sided bound is
\[
 \boxed{\quad R_{1_{\{0\}}}\ \ge -k Z_m-C m e^{-(H/2-\omega)h} .\quad}
\tag{10}
\]
More generally, under the size hypothesis of (8), \(R_F\ge-C_\delta(m/h+m e^{-\delta h/2})\). This includes **unweighted** membership of the displacement in \(\pi_h^{-1}(B)\) for any subgroup \(B\le G_h\) with \(|B|\le e^{(H-\omega-\delta)h}\); its indicator is the positive average of annihilator characters. If \(h=o(m)\), even the unweighted \(B=\{0\}\) selects \(D_m/D_h=e^{H(m-h)+O(1)}\) distinct displacement labels, of full topological entropy in \(m\). The small-library diagonal theorem at entropy \(\chi<H\) does not give (10) for this regime. Choosing any \(F\) or subgroup after seeing the phases does not change these uniform estimates as long as it satisfies the stated conditions.

To compare with the all-root nonradical distinct-geometric sector of TRACE1958: W17 and divisor inversion give the uniform all-character cap \(O(\mathrm{poly}(N)e^{-cm})\) for the all-imprimitive transform on a fixed band (as detailed in TRACE1991 §2). Each full transform is bounded by \(N\). Thus the RHS of (9) changes by exponentially little upon adding the imprimitive endpoints. The imprimitive same-orbit diagonal costs at most \(m\) times the exponentially small imprimitive squared mass, since \(|F|\le1\). Removing nonzero arithmetic-radical displacements costs at most the unweighted absolute radical bound \(O(N^2e^{-c_\tau m/\log(2N)})\) of TRACE1958 and its physical radical input; no diagonal \(v=0\) lies on distinct orbits. This extension relies on positivity-normalization, i.e. a unit Fourier coefficient sum (and \(|F|\le1\)), not an arbitrary coset-union deletion.

For one choice at each canonical clock, with nonnegative bounded original weight and \(m\asymp N\), if the minimum selected \(h\to\infty\) (or the weighted average of \(1/h+e^{-\delta h/2}\) with weights \(N^{-2}m w(m/N)\) tends to zero), the **negative parts** of all those raw signed sector scores, not merely their signed mean, contribute \(o(1)\) after \(N^{-2}\) summation. The same applies to a selection of clocks only. Thus no such family, even with arbitrarily slowly diverging \(h\) and full displacement entropy, can supply the needed negative canonical compensation \(-4/3\). If the full canonical target holds then the complementary interference must supply at least that negative amount in the limit superior (split using \(1-F\); the latter need not be positive definite). **Positive** contributions of the selected sectors are not bounded at this scale. Neither a two-sided deletion, a bound for one arbitrary translated coset or general non-PD mask, nor the pinned limit or BGS is proved.

Dependencies: exact true W6 square-modulus input (2), canonical all-root and primitive mass, and optionally W17/TRACE1958 radical deletion for the all-root extension. TRACE1972/1991 identify the previous fixed-block sector; their broad static transfers, narrow raw congruence bounds, and fixed-\(k\) aperture estimates are not assumptions. The localized winding section, quotient comparison uniform in both factors, gcd aggregate and one-sided growing-\(k\) raw result are given here. Separate finite algebra/Lean checks do not formalize the native W6 analytic inputs.
