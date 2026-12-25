# Coherent exclusion of prescribed native displacement tracks and low torsion

**Registry:** BGS-TRACE-1426.

# Coherent exclusion of prescribed displacement tracks {#sec:native-coherent-track-exclusion}

The translation likelihood contrast has a direct consequence for the positive quantum kernel at every clock, independently of a long-time Egorov formula. Let $F=hLh^{-1}$ be the fixed nonlinear map in bare linear coordinates, $\lambda_0>1$ the expanding eigenvalue of $L$, and $\nu=(h^{-1})_*\mathrm{area}$ the pressure-zero Gibbs measure of the geometric potential. We use the nonzero coefficients of $\nu$ at both integral basis frequencies, as established by the fixed-pin Fourier calculation, and a positive Hölder exponent $b_h$ for $h^{-1}$. Distances below are the flat torus distance, or an equivalent norm with fixed constants.

Write $X_N=(N^{-1}\mathbb Z/\mathbb Z)^2$. The normalized physical packets $\psi_x$, $x\in X_N$, have exact frame resolution $\sum_x|\psi_x\rangle\langle\psi_x|=NI$. For any unitary $V$ on the physical $N$-dimensional space put $$\mu_{V,N}(x,y)=N^{-3}|\langle\psi_y,V\psi_x\rangle|^2,
 \qquad u=h^{-1}x,\quad v=h^{-1}y .$$ By the frame identity and unitarity this probability has both marginals exactly uniform on $X_N$. In particular, $V$ may be any power of the original Floquet operator, including at Heisenberg clocks.

::: theorem
[]{#thm:prescribed-log-coherent-tracks label="thm:prescribed-log-coherent-tracks"} Fix $\epsilon>0$ and $0<\gamma\le1$. For a prescribed $\delta\in\mathbb T^2$, suppose $$\#\{0\le j<n:d(L^j\delta,0)\ge\epsilon\}\ge\gamma n.$$ There are fixed $r_0,\kappa_0,a,c,C>0$ such that the relation $${\cal T}_n(\delta)=
 \{(x,y):\#\{0\le j<n:d(L^jv,L^ju+L^j\delta)>r_0\}
                      \le\kappa_0 n\}$$ satisfies $$\mu_{V,N}({\cal T}_n(\delta))\le Ce^{-cn}$$ uniformly in $1\le n\le a\log N$, in the admitted displacements, and in all $V$. The same estimate holds for every continuum coupling of physical area with itself, for all $n$. More generally, if $q$ informative dates are retained with sufficiently large fixed separation, the bound is $Ce^{-cq}$ when no defects are permitted, or when the number of defects is at most a sufficiently small fixed multiple of $q$.
:::

::: proof
*Proof.* Set $e_k(w)=e^{-2\pi i k\cdot w}$ and $z_k=\int e_k\,d\nu$. Compactness away from the $\epsilon$-ball and the two nonzero coefficients give a fixed gap at one of $k=e_1,e_2$ on a positive fraction of the informative dates. Choose one $k$ and thin by a sufficiently large fixed separation $M$, retaining $q\ge c_{\gamma,M}n$ dates (bounded short calendars are absorbed in constants) on which $$D_j=z_k(1-e_k(L^j\delta)),\qquad \kappa\le |D_j|\le2$$ with $\kappa>0$ fixed. Consider the real statistics, summing over these dates only, $$Y(v)=\Re\sum_j\overline{D_j}e_k(L^jv),\qquad
 X(u)=\Re\sum_j\overline{D_j}e_k(L^j\delta)e_k(L^ju).$$ Their equilibrium expectations differ by exactly $\mathbb E_\nu Y-\mathbb E_\nu X=\sum_j|D_j|^2\ge\kappa^2q$. Each statistic is a sum of uniformly bounded, uniformly Lipschitz functions of separated dates of the Gibbs orbit. The separated-time Gibbs concentration estimate proved for the affine-normalizer likelihood contrast (its equilibrium form, before transfer to periodic-point measures) bounds each wrong tail at any fixed sufficiently small positive fraction of $\kappa^2q$ by $Ce^{-cq}$, uniformly in the deterministic coefficients and selected times. Its separation requirement is met by the original choice of $M$.

For a related pair the Fourier Lipschitz estimate gives $$|Y(v)-X(u)|\le C_k r_0q+4\kappa_0n .$$ Choose $r_0,\kappa_0$ sufficiently small, after the thinning constants, so this is at most $\kappa^2q/4$. If both statistics were within $\kappa^2q/4$ of their own equilibrium expectations, their difference would instead be at least $\kappa^2q/2$. Thus every related pair belongs to a union of two atypical marginal events. For a continuum coupling both bare marginals are $\nu$, proving the estimate without any assumption about the dependence of $u,v$.

For the finite frame, couple area to the uniform mesh by equal-area nearest mesh cells. The physical distance is $O(N^{-1})$, hence the bare distance is $O(N^{-b_h})$. Since $\|L^j\|\le C\lambda_0^j$, choose $a\log\lambda_0<b_h/2$. The statistics change by at most $CqN^{-b_h/2}=o(q)$ under this coupling for all dates $j<n\le a\log N$. The discrete marginal exceptional event at a fixed threshold is thus bounded by the continuum event at half that threshold. Apply the same marginal union bound, using the exact frame marginals. In the sparse informative-date variant the expectation gap and approximation costs are proportional to $q$; replace $4\kappa_0n$ by four times the admitted number of defects. All other estimates are identical. ◻
:::

For example a union of at most $N^{ca/2}$ predetermined tracks of length $\lfloor a\log N\rfloor$ has polynomially small coherent mass. The theorem also applies with a fixed constant in the bound if each mesh marginal is merely dominated by a fixed multiple of uniform.

::: corollary
Let $\mu$ be an $F\times F$-invariant coupling of area with itself supported on $\{(x,y):d(F^j x,F^j y)\ge r\text{ for all }j\in\mathbb Z\}$, $r>0$. Its bare displacement law $\eta=(h^{-1}y-h^{-1}x)_*\mu$ has $h_\eta(L)\ge c_r>0$.
:::

::: proof
*Proof.* The law $\eta$ is $L$-invariant and, by uniform continuity of $h$, supported on a compact invariant set $D_\epsilon=\{\delta:d(L^j\delta,0)\ge\epsilon,\ j\in\mathbb Z\}$ for some fixed $\epsilon>0$. Every length-$n$ forward Bowen ball about a point of $D_\epsilon$, of radius $r_0$ from Theorem [\[thm:prescribed-log-coherent-tracks\]](#thm:prescribed-log-coherent-tracks){reference-type="ref" reference="thm:prescribed-log-coherent-tracks"}, pulls back to its no-defect track. Hence its $\eta$-mass is at most $Ce^{-cn}$. Choose a finite measurable partition into sets of diameter $\le r_0$. Every positive-mass atom of its $n$-fold forward join lies in the Bowen ball of a point of $D_\epsilon$, so the partition entropy is at least $cn-\log C$. Division by $n$ and the partition entropy limit prove the claim. ◻
:::

The same reasoning applies to a nonzero full-trap component of a limiting invariant coherent joining after normalization: the marginals of its restriction are invariant and dominated by area, so area ergodicity makes the normalized marginals exactly area. This excludes finite, periodic, and zero-entropy displacement supports for that component. It does not exclude positive-entropy trapped joinings.

## Simultaneous exclusion of nonzero low-order bare torsion {#subsec:coherent-low-torsion}

The sparse informative-date version gives a concrete arithmetic family on which the track count is affordable.

::: theorem
[]{#thm:coherent-low-torsion-tubes label="thm:coherent-low-torsion-tubes"} There exist fixed $\zeta,c_*,c',C>0$ such that, if $$R_N=N^{-\zeta},\qquad H_N=\lfloor e^{c_*\sqrt{\log N}}\rfloor,\qquad
 {\cal D}_{H_N}=\{\delta\in\mathbb T^2:2\le\operatorname{ord}\delta\le H_N\},$$ then, uniformly in every unitary $V$, $$\sum_{\delta\in{\cal D}_{H_N}}
       \mu_{V,N}\{d(v-u,\delta)\le R_N\}
                     \le Ce^{-c'\sqrt{\log N}} .
 \tag{*}$$ A fixed constant multiple of $R_N$, in particular a square in place of the ball, is also admissible.
:::

::: proof
*Proof.* Fix $\epsilon_0>0$ so small that $(1+\|L\|)\epsilon_0$ is below the shortest nonzero lattice norm. A nonzero rational point of order at most $H$ cannot have $2J_H+1$ consecutive iterates in this ball for $J_H=C_0\lceil\log(2H)\rceil$, with $C_0$ sufficiently large. Indeed consecutive centered small lifts then obey the homogeneous linear recursion. From the two end lifts of that block, the middle lift's stable and unstable coordinates are each bounded by $C\epsilon_0\lambda_0^{-J_H}$, so the middle lift has ordinary sup norm $<1/H$. The linear integral automorphism preserves the point's nonzero order, which makes this impossible. Every length-$n$ calendar therefore contains at least $cn/\log(2H)-1$ informative dates at radius $\epsilon_0$, with the same form after the basis-frequency selection and fixed-gap thinning.

Choose a fixed $\zeta>0$ sufficiently small and $a$ with $a\log\lambda_0<\min(\zeta,b_h/2)$; set $n=\lfloor a\log N\rfloor$. A displacement initially within $R_N$ of $\delta$ stays within $C\lambda_0^nR_N=o(1)$ of its bare track during this calendar. Thus the no-defect sparse estimate of Theorem [\[thm:prescribed-log-coherent-tracks\]](#thm:prescribed-log-coherent-tracks){reference-type="ref" reference="thm:prescribed-log-coherent-tracks"} bounds each tube by $C\exp[-cn/\log(2H_N)]$. There are at most $\sum_{h\le H_N}h^2=O(H_N^3)$ such offsets. Taking $c_*^2$ sufficiently small compared with the fixed exponent constants proves $(*)$. A fixed radius multiplier changes neither argument. Nonzero centers have distance $\ge c/H_N$ from zero; distinct centers have mutual distance $\ge c/H_N^2$. Thus these neighborhoods exclude zero and are disjoint for large $N$. ◻
:::

## Actual holonomy echo observable

The preceding estimate also controls a genuine operator test. Use the native unitary bare-character holonomy insertions $D_{N,b}$ in the ordinary-half convention. The previously proved growing-square symbol approximation (with the raw sign removed) is $$\|D_{N,b}-\operatorname{Op}^{\square}_N(f_b)\|_{2,N}
        \le CN^{-.009},\qquad
 f_b(x)=e^{2\pi i b\cdot h^{-1}(x)},\quad
 \|b\|_\infty\le N^{.001}.$$ Here $\|\cdot\|_{2,N}$ denotes normalized Hilbert--Schmidt norm and $\operatorname{Op}^{\square}_N$ uses the centered physical Weyl square. Set $B_N=\lfloor N^\beta\rfloor$, $0<\beta<\min(.001,b_h/8)$, reducing $\zeta<\beta/2$ and $a$ above as necessary. Write the exact anti-Wick map $A_N(f)=N^{-1}\sum_x f(x)|\psi_x\rangle\langle\psi_x|$. Uniformly in $\|b\|_\infty\le B_N$, $$\|A_N(f_b)-D_{N,b}\|_{2,N}\le CN^{-\omega}
                 \tag{**}$$ for some fixed $\omega>0$. Indeed $f_b$ has Hölder norm at most $C(1+|b|)$ at exponent $b_h$. Positive tensor Jackson smoothing at degree $O(N^{1/4})$ has sup error $C(1+|b|)N^{-b_h/4}$. Anti-Wick quantization contracts the sup norm and centered-square Weyl quantization contracts $L^2$ to normalized Hilbert--Schmidt norm. On the smoothed polynomial the exact packet covariance gives, in the consistent physical ordinary convention, $$A_N(e_\ell)=a_{\ell,N}W_\ell,\qquad
 |a_{\ell,N}-1|\le C|\ell|N^{-1/2}
 \quad (|\ell|\le CN^{1/4}).$$ The reference packet's modulation defect follows from its $O(\sqrt N)$ position support, and the translation defect from telescoping its first-difference norm $O(N^{-1/2})$; the ordinary half-phase costs $O(|\ell|^2/N)$, which is smaller in this range. The smooth polynomial has $L^2$ norm at most one; its alias-free Weyl expansion is orthogonal. The quantization difference on that polynomial is therefore $O(N^{-1/4})$ in normalized Hilbert--Schmidt norm. Together with the two smoothing errors and the native symbol estimate this proves $(**)$.

Define $${\cal E}_{N,b}(V)=\operatorname{tr}_N(D_{N,b}VD_{N,b}^*V^*),
 \qquad
 P_R(w)=\prod_{i=1}^2(1-\|w_i\|_{\mathbb R/\mathbb Z}/R)_+ ,$$ where $\operatorname{tr}_N=N^{-1}\operatorname{Tr}$ and $R=R_N<1/2$. The exact coherent product identity gives $$\int e^{2\pi i b\cdot(v-u)}d\mu_{V,N}
          =\operatorname{tr}_N(A_N(f_b)V A_N(\bar f_b)V^*).$$ Two telescoping factors, $(**)$, and Hilbert--Schmidt Cauchy--Schwarz bound its difference from ${\cal E}_{N,b}(V)$ by $CN^{-\omega}$. No approximation of $V$ itself is used.

The tensor tent has nonnegative Fourier coefficients $\alpha_b=R^2\operatorname{sinc}^2(Rb_1)\operatorname{sinc}^2(Rb_2)$, with $\operatorname{sinc}(t)=\sin(\pi t)/(\pi t)$ and value one at zero. They sum to one, and their sum outside the square $\|b\|_\infty\le B_N$ is $O((RB_N)^{-1})$ by the elementary one-dimensional squared-sinc tail. Thus the real test $${\cal F}_{\delta,N}(V)=
  \Re\sum_{\|b\|_\infty\le B_N}\alpha_b e^{-2\pi i b\cdot\delta}
                                              {\cal E}_{N,b}(V)$$ obeys $$\left|{\cal F}_{\delta,N}(V)
           -\int P_R(v-u-\delta)d\mu_{V,N}\right|
       \le C\big(N^{-\omega}+(RB_N)^{-1}\big).$$ The integral is positive and supported in the corresponding small square. Summing this polynomial error over $O(H_N^3)=N^{o(1)}$ centers and using Theorem [\[thm:coherent-low-torsion-tubes\]](#thm:coherent-low-torsion-tubes){reference-type="ref" reference="thm:coherent-low-torsion-tubes"} yields the actual all-clock estimate $$\boxed{\displaystyle
  \sum_{\delta\in{\cal D}_{H_N}}
                |{\cal F}_{\delta,N}(U_N^m)|
              \le Ce^{-c'\sqrt{\log N}}\qquad(m\in\mathbb Z).}$$ In fact it holds for every unitary $V$ in place of $U_N^m$. The test concerns the actual low bare-character holonomy correlations on the unmarked clock, not a replacement periodic-root affine sum. The translation is in bare topological coordinates, not a physical ordinary Weyl translation in the nonlinear map. No estimate here includes zero or the full $N$-torsion grid.

The concentration exponent is not shown to pay the entropy $\log\lambda_0$ of the unrestricted displacement Bowen-cell cover. In particular allowing every offset chosen separately for each packet pair would simply cover the pair space; the diagonal has zero discriminatory gap. These results therefore do not estimate the full scalar trace or establish the positive Planck Abel upper bound.
