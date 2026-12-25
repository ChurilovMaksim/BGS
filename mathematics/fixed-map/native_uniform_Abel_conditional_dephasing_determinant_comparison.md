# Uniform Abel determinant comparison for arbitrary vanishing conditional dephasing

**Registry:** BGS-TRACE-1367.

## An Abel determinant comparison at all vanishing dephasing strengths {#sec:native-Abel-dephasing-comparison}

The conditional dephasing channel $F_t(w)=(D+w(I-D))Q_t$, $0\le w<1$, has an exact determinant relation with $wQ_t$. The uniform one-step singular gap improves this relation by controlling a compressed Abel resolvent uniformly up to the unit circle. Let $P_t(h)=D Q_t^hD$ on the diagonal space, and write the subscript $0$ for centered restrictions.

::: theorem
[]{#thm:native-Abel-dephasing-comparison label="thm:native-Abel-dephasing-comparison"} Let $w_N\uparrow1$ with $w_N<1$ (monotonicity is not required), and let $t$ range over the fixed compact interval of the temporal-arc theorem. Define $$K_w(z)=(1-w)\sum_{h\ge1}w^{h-1}z^hP_t(h)
       =D(1-w)zQ_t(I-wzQ_t)^{-1}D.$$ There exists $\rho_1<1$ independent of $N,w_N,t$ such that $\sup_{|z|\le1}\|K_{w_N,0}(z)\|\le\rho_1$ for all large $N$. The analytic logarithm $\mathcal L_w(z)=\log\det(I-K_{w,0}(z))$, with value zero at zero, satisfies $$\sup_{|z|\le1}|\mathcal L_{w_N}(z)|=o(N),\qquad
 \mathcal L_w(z)=\log\det(I-zF_t(w)|_0)-\log\det(I-wzQ_t|_0).$$ For every fixed bounded clock weight $v$ compactly supported in $(0,\infty)$ for which $xv(x)$ is continuous with distributional second derivative a finite measure, one has uniformly in $t$ $$\frac1{N^2}\sum_{m\ge1}v(m/N)
 \left[\operatorname{Tr}_{\mathrm{HS}}F_t(w_N)^m
                -w_N^m\operatorname{Tr}_{\mathrm{HS}}Q_t^m\right]=o(1).$$ In particular this applies to the actual squared triangular canonical weight. This is an uncompensated comparison at every vanishing dephasing strength, not an evaluation of the unmarked statistic.
:::

::: proof
*Proof.* Take a centered unit diagonal matrix $X$, and its spectral probability $\sigma_X$ for the unitary $Q_t$. The one-step singular gap gives $\left|\int u\,d\sigma_X(u)\right|=|\langle X,DQ_tDX\rangle|\le\rho<1$. For every unit $z$, therefore, $$\int|1-zu|^2\,d\sigma_X\ge2(1-\rho)=d>0.$$ Choose $\delta^2=d/2$; at least $d/8$ probability lies on $|1-zu|\ge\delta$, since the squared integrand is at most four. The scalar filter $g_{w,z}(u)=(1-w)zu/(1-wzu)$ has modulus at most one, and on the latter set at most $(1-w)/(\sqrt w\,\delta)$, by $|1-wzu|^2=(1-w)^2+w|1-zu|^2$. For $w_N\to1$ this gives $\|K_{w,0}(z)X\|^2\le\|g_{w,z}(Q_t)X\|^2\le1-d/16$ uniformly on the unit circle. Holomorphy and the maximum principle for scalar pairings extend the norm bound to the disk, with $\rho_1=\sqrt{1-d/16}$.

At $z=1$, $K_w(1)$ is entrywise nonnegative, and is the convex combination of prefix averages $\overline P_H=H^{-1}\sum_{h=1}^H P_t(h)$ with coefficients $H(1-w)^2w^{H-1}$, which sum to one. This holds by summing these coefficients divided by $H$ over $H\ge h$. The total coefficient of $H<\lfloor(1-w_N)^{-1/2}\rfloor$ tends to zero. The temporal-arc theorem gives $\operatorname{Tr}\overline P_H+\|\overline P_H\|_{\mathrm{HS}}^2=o(N)$ uniformly over all larger $H$ and the specified $t$ (otherwise an offending sequence has $H\to\infty$); for smaller $H$ both quantities are at most $N$. By trace linearity and convexity of squared HS norm, $\operatorname{Tr}K_w(1)+\|K_w(1)\|_{\mathrm{HS}}^2=o(N)$. For all $|z|\le1$, each entry modulus of $K_w(z)$ is bounded by the corresponding entry of $K_w(1)$; hence $|\operatorname{Tr}K_w(z)|+\|K_w(z)\|_{\mathrm{HS}}^2=o(N)$ uniformly. Removing the scalar eigenvalue $(1-w)z/(1-wz)$, of modulus at most one, preserves these bounds.

The uniform norm bound gives the analytic logarithm $$\mathcal L_w(z)=-\sum_{k\ge1}\tfrac1k\operatorname{Tr}K_{w,0}(z)^k .$$ The first term is $o(N)$, and the higher absolute traces are at most $\rho_1^{k-2}\|K_{w,0}\|_{\mathrm{HS}}^2$, proving the uniform $o(N)$ bound. The series converges on the closed disk and extends to a neighborhood for each $N$. Factor on centered HS, $$I-zF_t(w)=
 [I-(1-w)zDQ_t(I-wzQ_t)^{-1}](I-wzQ_t).$$ The first bracket is identity plus an operator of range in the centered diagonal space, so its determinant is that of its compression to this space, $I-K_{w,0}(z)$. The centered dephasing gap and $w<1$ make the factors nonzero on the disk. Taking the logarithms at zero gives the stated relation and the exact coefficient identity $$\operatorname{Tr}_0F_t(w)^m-w^m\operatorname{Tr}_0Q_t^m
 =-m[z^m]\mathcal L_w(z).$$

Finally put $\varphi(x)=xv(x)$ and $a_m=N\varphi(m/N)=mv(m/N)$, extended by zero outside the support. One has $\sum_m|a_m|\le CN^2$, and $\sum_m|\Delta^2 a_m|\le C\|\varphi''\|_{\rm TV}$: each second difference equals $N$ times the translated triangular kernel of width $1/N$ integrated against $\varphi''$, and the sum of these nonnegative kernels is bounded by $1/N$. Two discrete summations by parts therefore give $$H_N(\theta)=\sum_m a_m e^{-im\theta},\qquad
 |H_N(\theta)|\le\min(CN^2,C|1-e^{-i\theta}|^{-2}),\qquad
 \|H_N\|_{L^1(d\theta/(2\pi))}\le CN.$$ The last bound follows by splitting at $|\theta|=1/N$. Cauchy's coefficient formula on the unit circle bounds the full centered weighted sum divided by $N^2$ by $N^{-2}\sup|\mathcal L_w|\,\|H_N\|_1=o(1)$. The omitted scalar trace difference $1-w^m$ has normalized weighted sum $O(N^{-1})$. The actual weight $v(x)=16(1-4|x-3/2|)_+^2$ meets the stated finite-measure derivative condition. ◻
:::

For real $w\in[0,1)$, the full trace difference in each clock is nonnegative, because each nonzero conditional-dephasing marker trace is the exact trace of a product of stochastic matrices at its cyclic gaps. Neither this positivity nor the determinant bound allows division by the potentially tiny factor $w_N^m$. In particular the theorem does not extrapolate the compensated weak-marker response to arbitrarily strong dephasing or settle the original unmarked limit.
