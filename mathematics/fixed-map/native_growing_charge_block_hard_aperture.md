# Growing short-shift scalar graph-charge block controlled by the physical hard aperture

**Registry:** BGS-TRACE-1444.

## The scalar charge in a growing clock window and physical diagonal mass {#subsec:native-growing-charge-physical-hole}

Let $U=U_N$ be the literal quantization, $h=N^{-1}$, and use normalized matrix traces and Hilbert--Schmidt norms. Let $B_{r,N}$ denote the actual hard projection onto physical Weyl chords of distance less than a fixed $r>0$ from zero. With the reflected second-copy convention of the doubled quantization, its classical hole is the physical difference $x-y$ of length less than $r$. Nothing below depends on the convention at its boundary.

We use two earlier estimates: the uniform positive-clock trace bound $\lvert\operatorname{Tr}U^j\rvert\leq C a^j$ with fixed $a>1$, valid for all integers $j\geq1$ and all sufficiently large admitted dimensions, and the logarithmic product dephasing estimate. In the latter, if $A,B$ are the quantizations of two fixed smooth observables and $\Pi_U$ is the normalized Hilbert--Schmidt orthogonal projection onto the exact $U$-commutant, then for $|j|\leq c\log N$, $$\left\|\Pi_U\left(O_j-\operatorname{tr}_N(O_j)I\right)\right\|_{2,N}
 \leq \frac{C_{A,B}}{\sqrt{\log N}},
 \qquad O_j=B U^j A U^{-j},$$ and likewise with the two factors reversed. The constants are uniform over that clock interval. Replacement of fixed Weyl quantizations by their positive anti-Wick quantizations changes this estimate by $O(N^{-1})$. We retain the exact same logarithmic Egorov orientation.

::: theorem
[]{#thm:native-growing-charge-hole label="thm:native-growing-charge-hole"} For every integer sequence $H_N\geq1$ with $H_N=o(\log N)$, there is a fixed constant $C_r$ such that, uniformly over all contractions $V$ commuting exactly with $U_N$, $$\sum_{|j|\leq H_N}\left|\operatorname{tr}_N(U_N^j V)\right|^2
 \leq C_r \left\|B_{r,N}\frac{\operatorname{vec}(V)}{\sqrt N}\right\|^2
      +o(1).$$ The error is bounded by $O_r(\sqrt{(2H_N+1)/\log N})$ plus an inverse-power error for this range of $H_N$. In particular, if some sequence of actual signed clock powers $U_N^{m_N}$ has vanishing physical diagonal hole mass, then its entire scalar charge block at the clocks $m_N-H_N,\ldots,m_N+H_N$ tends to zero in squared Euclidean norm. There is no assumption on the growth of $|m_N|$.
:::

::: proof
*Proof.* Choose a fixed smooth $0\leq f\leq1$ supported in a ball of diameter less than $r/2$ about an actual classical fixed point $x_*$, with $f(x_*)>0$. Such a point exists by the established topological conjugacy. Choose a smooth function $0\leq p\leq1$ of the physical difference, supported strictly inside the radius-$r$ hole and equal to one on the difference of $\operatorname{supp}f$ with itself. Thus $f(x)f(y)\leq p(x-y)$.

Put $A=\mathcal A_N(f)$, a positive anti-Wick contraction, and define the positive form $$\mathcal H_f(X)=\operatorname{tr}_N(A X A X^*)\geq0.$$ The exact normalized coherent frame identifies this form with the doubled anti-Wick expectation of $f(x)f(y)$ on $\operatorname{vec}(X)/\sqrt N$. Its quantization is dominated by that of $p(x-y)$ by positivity. In the doubled chord convention the ordinary Weyl quantization of a smooth physical-difference function is the diagonal character multiplier on the normalized Weyl basis. Since $p$ is supported strictly in the hole, this exact multiplier lies between zero and $B_{r,N}$. The fixed-symbol Weyl--anti-Wick norm comparison consequently gives $$\mathcal H_f(V)
 \leq \left\|B_{r,N}\frac{\operatorname{vec}(V)}{\sqrt N}\right\|^2
       +O_r(N^{-1})\|V\|_{2,N}^2.                         \tag{1}$$ This comparison uses a lower interior multiplier for the hole, rather than a purported norm comparison of discontinuous indicator symbols.

For any signed integer $j$, the classical graph integral $c_j=\int f(x)f(F^j x)\,dm_0(x)$ is positive. For a fixed $j$, a neighborhood of $x_*$ has both factors positive, and as $|j|\to\infty$ classical mixing gives $c_j\to(\int f\,dm_0)^2>0$. Hence $c_*=\inf_{j\in\mathbb Z} c_j>0$. The established logarithmic Egorov and fixed-symbol trace calculus give, uniformly for $|j|\leq H_N$, $$\operatorname{tr}_N(A U^{-j} A U^j)=c_j+o(1)\geq c_*/2.
                                                               \tag{2}$$ The opposite orientation of the Egorov map makes no difference, since $c_{-j}=c_j$.

Write $K_N=2H_N+1$. The short powers $\{U^{-j}:|j|\leq H_N\}$ have normalized Hilbert--Schmidt Gram matrix $G_N=I+E_N$, where $$\|E_N\|\leq C K_N a^{2H_N}/N=N^{-1+o(1)}$$ by the uniform short trace bound, negative-clock conjugation and row/column Schur. Orthogonally project onto their span, $$V=\sum_{|j|\leq H_N}z_j U^{-j}+Z .$$ The projection equations give $\operatorname{tr}_N(U^j Z)=0$ for every admitted $j$, $\|Z\|_{2,N}\leq\|V\|_{2,N}\leq1$, and $\sum_j|z_j|^2\leq1+o(1)$, hence $\sum_j|z_j|\leq (1+o(1))\sqrt{K_N}$. In terms of $b_j=\operatorname{tr}_N(U^jV)$, these same equations express $b$ as $G_N z$, with a transpose if using the opposite inner-product convention. Thus $$\left|\sum_j|b_j|^2-\sum_j|z_j|^2\right|\leq N^{-1+o(1)}.
                                                               \tag{3}$$ The residual $Z$ commutes exactly with $U$; its operator norm need not be uniformly bounded, and will not be used.

For the mixed retained terms of $\mathcal H_f(V)$, cyclicity gives $$\operatorname{tr}_N(A U^{-j} A U^k)
 =\operatorname{tr}_N(O_j U^{k-j}),
 \qquad O_j=(U^j A U^{-j})A .$$ Set $O_j^0=O_j-\operatorname{tr}_N(O_j)I$. For fixed $j$, the powers $\{U^{k-j}:|k|\leq H_N\}$ also have Gram operator $I+O(N^{-1+o(1)})$, by the same difference calculation. They commute with $U$, so the Bessel bound and the logarithmic dephasing estimate show $$\sum_{|k|\leq H_N}
   \left|\operatorname{tr}_N(O_j^0 U^{k-j})\right|^2
 \leq (1+o(1))\|\Pi_U O_j^0\|_{2,N}^2
 \leq C_r/\log N .$$ The matrix of these terms, restricted to $k\ne j$, has Frobenius norm $O_r(\sqrt{K_N/\log N})$, by summing the squared row norms. Its operator norm is bounded by its Frobenius norm, so the full quadratic contribution with the vector $z$ has the same $o(1)$ bound. The omitted scalar off-diagonal terms $\operatorname{tr}_N(O_j)\operatorname{tr}_N U^{k-j}$ have operator norm $O(K_N a^{2H_N}/N)$ by Schur. This second Bessel summation permits the full range $H_N=o(\log N)$, without a count of absolute mixed terms.

For every retained-residual cross term, cyclicity and commutation similarly give $$\operatorname{tr}_N(A U^{-j} A Z^*)
 =\operatorname{tr}_N(O_j Z^* U^{-j}).$$ The last matrix factor is an exact commuting matrix of normalized Hilbert--Schmidt norm at most one and trace zero by the projection equation. The dephasing estimate bounds each such term by $C_r/\sqrt{\log N}$. Summing with the coefficients $z_j$ costs $O_r(\sqrt{K_N/\log N})$, and the conjugate cross term obeys the same bound. Finally $\mathcal H_f(Z)\geq0$ for any matrix $Z$, without any additional assumption. Equations (2)--(3) therefore yield $$\mathcal H_f(V)\geq
   \frac{c_*}{2}\sum_j |z_j|^2+\mathcal H_f(Z)-o(1)
 \geq \frac{c_*}{2}\sum_j|b_j|^2-o(1).$$ Combining with (1) proves the result. ◻
:::

The result is a quantitative connection between physical chord localization and scalar traces of the actual powers at arbitrary clock positions. It neither shows that those powers eventually lie in the hard exterior nor gives the $N^{-1}$-scale accuracy required to sum the canonical $N$-clock window. The hard-avoiding joinings realized by merely asymptotically commuting unitaries need not meet the exact commutation assumption here. This estimate is compatible with their existence and with the unresolved complete positive Abel problem.

::: corollary
[]{#cor:native-growing-charge-approx label="cor:native-growing-charge-approx"} The conclusion of Theorem [\[thm:native-growing-charge-hole\]](#thm:native-growing-charge-hole){reference-type="ref" reference="thm:native-growing-charge-hole"} remains valid for contractions $V_N$ not assumed to commute exactly with $U_N$, provided $$d_N\log N\sqrt{2H_N+1}\longrightarrow0,\qquad
 d_N=\|[U_N,V_N]\|_{2,N},\qquad H_N=o(\log N).$$ The additional error is $O_r(d_N\log N\sqrt{2H_N+1})$. In particular, the defect condition $d_N=o((\log N)^{-3/2})$ used in the logarithmic stopped-frame argument is sufficient.
:::

::: proof
*Proof.* The short-power projection continues to give a residual $Z$ of Hilbert--Schmidt norm at most one, exactly orthogonal to every short power, and its commutator with $U_N$ has normalized Hilbert--Schmidt norm $d_N$. The mixed retained terms are unchanged. For a retained-residual cross term the traceless matrix $X=Z^*U^{-j}$ has $\|X\|_{2,N}\leq1$ and $\|[U,X]\|_{2,N}=d_N$, since the adjacent short power commutes with $U$ and $U$ is unitary.

Use the stronger form of the logarithmic dephasing argument: before the projection onto the commutant, the centered product $O_j^0$ averaged under its first $L=\lfloor c\log N\rfloor$ unitary conjugates has Hilbert--Schmidt norm $O_r((\log N)^{-1/2})$, uniformly in the present $j$-range. By telescoping, $$\|U^\ell X U^{-\ell}-X\|_{2,N}\leq \ell d_N.$$ The difference between the original pairing $\operatorname{tr}_N(O_j^0 X)$ and its conjugate-average pairing is consequently $O_r(Ld_N)$ by Hilbert--Schmidt Cauchy--Schwarz. The first pairing is therefore bounded by $O_r((\log N)^{-1/2}+d_N\log N)$. Since the coefficients of the short projection have sum of absolute values at most $(1+o(1))\sqrt{2H_N+1}$, the stated additional error follows. Positivity of the residual test does not require commutation, so the rest of the proof is unchanged. ◻
:::

A qualitative sequence of asymptotically commuting unitaries obtained by finite-height tower transport need not satisfy this sharper rate. In that construction the available normalized squared commutator bound includes the tower endpoint fraction $O(H^{-1})$ at height $H$, in addition to the uncovered and approximation terms. Even a logarithmic-height version of that estimate alone would not establish the $o((\log N)^{-3})$ squared defect required here. This is a limitation of the available estimate, not a lower bound on the best achievable defect or a claim that improved tower constructions are impossible.
