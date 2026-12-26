# Coherent finite high-harmonic word cancellation in the subcritical product regime

**Registry:** BGS-TRACE-1456.

# Coherent finite words with subcritical growing harmonics

## Coherent words with several growing subcritical kick harmonics {#subsec:coherent-fixed-word-subcritical}

Let $K_N=\exp(iN\tau A_N)$ be the literal kick and let $M_N$ be the actual bare metaplectic, both expressed in an arbitrary exact orthonormal generator eigenbasis. Here $\tau=10^{-80}$ is fixed, and $N=41^n$. For a matrix $W$, write $\mathcal P(W)=(|W_{ij}|^2)_{ij}$, and put $\|X\|_{2,N}=N^{-1/2}\|X\|_{\mathrm{HS}}$. The stochastic matrix $\mathcal P(W)$ is formed only after taking the coherent product $W$.

::: theorem
[]{#thm:coherent-fixed-word-subcritical label="thm:coherent-fixed-word-subcritical"} Fix $r\geq1$, signs $\sigma_0,\ldots,\sigma_r\in\{-1,1\}$, and sequences $H_N\to\infty$ and $\varepsilon_N\to0$. For the integer vectors satisfying $$\min_{1\leq s\leq r}|k_s|\geq H_N,\qquad
 \prod_{s=1}^r |k_s|\leq \varepsilon_N N,$$ form the unitary word $$W=M_N^{\sigma_0}K_N^{k_1}M_N^{\sigma_1}
       \cdots K_N^{k_r}M_N^{\sigma_r}.$$ Then, uniformly on this integer range and over the choice of exact generator eigenbasis, $$\frac1N\operatorname{Tr}\mathcal P(W)\longrightarrow0,\qquad
 \frac1N\|\mathcal P(W)\|_{\mathrm{HS}}^2\longrightarrow0.$$ The word length is fixed. No assertion is made about growing word length, operator norm decay of $\mathcal P(W)$, or the original Heisenberg-scale power $U_N^m$.
:::

::: proof
*Proof.* Write $h=1/N$, absorbing fixed normalization factors in the phases. We use the regular action-lattice completeness and one-step transverse WKB formula established above, including the reverse completeness of regular clusters and the uniform row and column deletion of exceptional joint-energy pairs. We also use the nonpolynomiality of the analytic inverse-action energy on every regular action component. In particular its second derivative has only finitely many zeros on each compact subinterval of the regular component (enlarged slightly within that component).

#### Deletion in normalized Hilbert--Schmidt norm.

For a single factor $M_N^{\sigma_t}$, multiply its entries by a fixed smooth compactly supported mask $\chi_t(E_i,E_j)$ with values in $[0,1]$, supported in the regular transverse set for that sign; the negative sign uses the reciprocal transpose charts. Choose the support away from critical energies, exceptional vertical and horizontal values, and zeros of the second derivatives of the inverse-action energies for every retained component. This mask may be chosen so that $$F_t=\bigl(\chi_t(E_i,E_j)(M_N^{\sigma_t})_{ij}\bigr)_{ij},
 \qquad
 \limsup_{N\to\infty}\|M_N^{\sigma_t}-F_t\|_{2,N}$$ is arbitrarily small, uniformly in the exact generator basis. Indeed, first remove narrow one-variable energy bands using the atomless Weyl energy law and the finite number of excluded values on compact regular intervals. The stochastic row and column sums bound the squared Hilbert--Schmidt cost by the number of omitted labels. On the remaining compact regular energy slabs the uniform joint-energy deletion estimate controls arbitrarily small neighborhoods of the pair exception set. A smooth mask equal to one away from slightly larger neighborhoods gives the assertion. All finite chart refinements are fixed after the mask is chosen.

For each such fixed mask its two-variable Fourier transform is integrable. Expressing its entrywise multiplication as an integral of unitary left and right diagonal energy multipliers gives $$\|F_t\|\leq C_t<\infty$$ with $C_t$ independent of $N$ and of the basis. We do not require $C_t$ to stay bounded when the deleted neighborhoods shrink. Fix $\delta>0$. Choose the masks successively from $t=0$ to $r$, with limsup error less than $$\frac{\delta}{(r+1)\prod_{s<t}\max(1,C_s)}.$$ Telescoping the actual product, leaving the right factors unitary and using the fixed bounds on the already masked left factors, gives $$W_F=F_0K_N^{k_1}F_1\cdots K_N^{k_r}F_r,\qquad
 \limsup_{N\to\infty}\|W-W_F\|_{2,N}\leq\delta,
 \tag{1}\label{eq:fixed-word-masked-hs}$$ uniformly in the harmonic vector. This procedure avoids any assumption of a cutoff-independent Schur multiplier norm.

#### Reduction to regular action lattices.

The compact supports of all retained factors lie within a finite collection of regular energy annuli. Use the all-orders regular action construction with enlarged margins. Its exact orthonormal polar-mode bases span each full exact cluster, have uniformly bounded cluster multiplicity, and match the sampled action modes to arbitrary order. Choose cluster diameter $O(h^J)$ for a sufficiently large fixed $J$. Replacing the masks by their values on the corrected action labels costs $O(h^J)$ entrywise in the cluster expansions, and at most $O(Nh^J)$ in operator norm. A cluster operator $K_N^{k_s}$ differs in norm from multiplication by the corresponding mode phases by $O(N|k_s|h^J)$, since all the energies in a cluster, exact or corrected, are within $O(h^J)$ of one another. This is $O(N^2h^J)$ on the stated range. Full orthogonal clusters can be used in the enlarged domains, so no arbitrary intermediate mixing of exact eigenvectors remains. Errors of these orders are negligible for fixed $r$.

Use the reciprocal transverse formula for $M_N^{-1}$ and the ordinary one for $M_N$. On each of the finitely many chart rectangles each entry is $h^{1/2}$ times a finite branch sum with smooth fixed-order bounded symbols, plus arbitrarily small power remainders. Smooth chart partitions and smaller rectangles ensure compact amplitude support in enlarged product action intervals. In each intermediate action interval the inverse-action energy $e_s(I;h)$ converges in every fixed $C^j$ norm to $e_s(I)$, and $e_s''$ has constant sign with magnitude bounded above and bounded away from zero. Endpoint modes are parameters in fixed compact intervals, and any original exact endpoint eigenvector is a combination of boundedly many polar modes. Consequently it suffices, up to finitely many such terms and negligible remainders, to bound a sum $$h^{(r+1)/2}\sum_{\mathbf{j}}
   a(\mathbf{I}_{\mathbf{j}};h)
      e^{2\pi i N\Phi(\mathbf{I}_{\mathbf{j}};h)},
 \qquad
 \Phi(\mathbf{I};h)=
    \tau\sum_{s=1}^r k_s e_s(I_s;h)+\psi(\mathbf{I};h).
 \tag{2}\label{eq:fixed-word-action-sum}$$ The lattice in each action variable has spacing $h$ and may have a shift. The amplitude $a$ is compactly supported in an enlarged product chart. All fixed derivatives of $a$ and $\psi$ are bounded uniformly in endpoint parameters and $N$; they do not involve any growing harmonic. The fixed word length and arbitrary-order one-step remainders justify the replacements in operator norm.

#### Anisotropic Poisson estimate.

Put $d_s=|k_s|$ and $D=\operatorname{diag}(d_1,\ldots,d_r)$. Pass to $\mathbf{y}=D^{1/2}\mathbf{I}$ and write $\phi(\mathbf{y})=\Phi(D^{-1/2}\mathbf{y};h)$. The diagonal entries of its Hessian are $$\tau\operatorname{sgn}(k_s)e_s''(I_s;h)+O(d_s^{-1}),$$ and the off-diagonal entries are $O((d_s d_t)^{-1/2})$. Every fixed derivative of order at least two of the scaled phase is bounded uniformly in the harmonics. This remains true for every fixed derivative of the scaled amplitude. Let $J_0$ be the diagonal matrix of the signs of $k_s e_s''$. Since $\min_s d_s\to\infty$, the symmetric part of $J_0\nabla^2\phi$ is bounded below by $c\tau I$ on the enlarged product rectangle for all sufficiently large $N$, with $c>0$ fixed per chart. Thus $G=\nabla\phi$ is injective there, and $$|G(y)-G(y')|\geq c\tau |y-y'|.
 \tag{3}\label{eq:fixed-word-gradient-bilip}$$ Indeed, integrate the Hessian along the segment between the two points and pair $J_0(G(y)-G(y'))$ with $y-y'$. The upper Lipschitz bound is also uniform.

For an ordinary Poisson alias $\ell\in\mathbb Z^r$, put $b=D^{-1/2}\ell$. Set $A(y)=a(D^{-1/2}y;h)$. We claim that for every fixed $L>0$, $$\left|\int a(I;h)e^{2\pi iN(\Phi(I;h)-\ell\cdot I)}\,dI\right|
 \leq C_L(\det D)^{-1/2}N^{-r/2}
 \bigl(1+\sqrt N\,\operatorname{dist}(b,G(\operatorname{supp}A))\bigr)^{-L}.
 \tag{4}\label{eq:fixed-word-alias-bound}$$ If the support is empty the integral is zero. Otherwise use a smooth dyadic partition of the scaled integral according to $|G(y)-b|$, beginning at radius $N^{-1/2}$. By [\[eq:fixed-word-gradient-bilip\]](#eq:fixed-word-gradient-bilip){reference-type="eqref" reference="eq:fixed-word-gradient-bilip"}, each region with $|G(y)-b|\leq R$ has volume at most $C R^r$. The innermost region therefore gives $O(N^{-r/2})$. On an annulus of radius $R\geq N^{-1/2}$ integrate by parts using $$\mathcal L=
 \frac{(G-b)\cdot\nabla_y}{2\pi iN|G-b|^2}.$$ For $R\leq1$, derivatives of order $j$ of its coefficients are bounded by $C_jN^{-1}R^{-1-j}$; the dyadic cutoffs cost at most $C_jR^{-j}$. For $R\geq1$, the coefficients and all their fixed derivatives are bounded by $C_j(NR)^{-1}$, and the cutoff derivatives are bounded. Together with the uniform scaled amplitude derivatives, $p$ integrations by parts give an integral bound $C_pR^r(NR^2)^{-p}$ for $R\leq1$, and $C_pR^r(NR)^{-p}$ for $R\geq1$. There are no boundary terms because the amplitude is compactly supported in the enlarged chart. Summing the dyadic estimates, starting at the greater of $N^{-1/2}$ and a fixed constant multiple of the distance in [\[eq:fixed-word-alias-bound\]](#eq:fixed-word-alias-bound){reference-type="eqref" reference="eq:fixed-word-alias-bound"}, gives arbitrary decay in that distance multiplied by $\sqrt N$ on choosing $p$ sufficiently large. The factor $(\det D)^{-1/2}$ is the scale-change Jacobian. This proves [\[eq:fixed-word-alias-bound\]](#eq:fixed-word-alias-bound){reference-type="eqref" reference="eq:fixed-word-alias-bound"} without any presumption that a given alias possesses a stationary point.

On the scaled chart $|G_s(y)|\leq C\sqrt{d_s}$. Hence $$\sqrt N\,\operatorname{dist}(b,G(\operatorname{supp}A))
 \geq
 \max_s\left[
 \sqrt{N/d_s}\, (|\ell_s|-Cd_s)_+
 \right].$$ The hypotheses imply $1\leq d_s\leq N$ eventually. Choose $L>2r$ in [\[eq:fixed-word-alias-bound\]](#eq:fixed-word-alias-bound){reference-type="eqref" reference="eq:fixed-word-alias-bound"}; the inequality $(1+\max_s u_s)^{-L}\leq\prod_s(1+u_s)^{-L/r}$ for $u_s\geq0$ bounds the sum over all aliases by a constant times $\prod_s(1+d_s)$, apart from the prefactors in [\[eq:fixed-word-alias-bound\]](#eq:fixed-word-alias-bound){reference-type="eqref" reference="eq:fixed-word-alias-bound"}. Ordinary shifted-lattice Poisson summation gives an overall lattice density $N^r$; the shifts add only unit-modulus multipliers to the aliases. Combining these observations with the prefactor in [\[eq:fixed-word-action-sum\]](#eq:fixed-word-action-sum){reference-type="eqref" reference="eq:fixed-word-action-sum"} bounds each branch sum by $$C N^{-(r+1)/2}N^r N^{-r/2}
       (\det D)^{-1/2}\prod_s(1+d_s)
 \leq C'\sqrt{\frac{\prod_s d_s}{N}}\longrightarrow0.
 \tag{5}\label{eq:fixed-word-product-bound}$$ All constants here may depend on the fixed masks, chart rectangles and $r$. The bound is uniform in the permitted harmonics, even with different signs and widely separated sizes.

#### Removal of the masks.

The finite branch and endpoint mode expansions now yield $a_N=\sup_{i,j}|(W_F)_{ij}|\to0$ for the fixed masks. Equation [\[eq:fixed-word-masked-hs\]](#eq:fixed-word-masked-hs){reference-type="eqref" reference="eq:fixed-word-masked-hs"} gives $$\frac1N\sum_i |W_{ii}|^2
 \leq 2a_N^2+2\|W-W_F\|_{2,N}^2.$$ For the other conclusion split the entries of $W$ according to whether $|W_{ij}|\leq2a_N$. In this part the sum of the fourth powers is at most $4a_N^2\sum_{ij}|W_{ij}|^2=4a_N^2N$ by unitarity. In the complementary part, $$|W_{ij}|^4\leq |W_{ij}|^2
       \leq4|W_{ij}-(W_F)_{ij}|^2.$$ Thus the respective limsups of the two normalized quantities are at most $2\delta^2$ and $4\delta^2$. The masks could be chosen for every $\delta>0$; letting $\delta$ decrease proves the theorem. ◻
:::

The result concerns coherent products before taking squared absolute values; no stochastic-power identification is used. The original word $U_N^m$, with all kick harmonics equal to one and a number of factors of order $N$, is outside the assumptions. The fixed-dimensional estimates above do not supply a growing-length bound.
