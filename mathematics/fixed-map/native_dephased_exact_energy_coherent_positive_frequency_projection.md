# Positive exact-energy projection and microscopic concentration of dephased coherent paths

**Registry:** BGS-TRACE-1375.

## A positive exact-energy projection of the dephased coherent law {#sec:positive-exact-energy-projection}

Although the general dephased midpoint-energy measure is signed, its complete zero-energy-difference projection is positive. This assertion does not require exact global occupation independence of the generator energies.

::: corollary
[]{#cor:positive-equal-energy-dephased label="cor:positive-equal-energy-dephased"} Retain the earlier notation $W_{\mathbf i}$ for the stripped cyclic amplitude, $S_{\mathbf i}$ for the total kick energy, and $d_{\rm Ham}$ for same-clock Hamming distance. Let $0\le w<1,\ \delta=1-w^2$, $m\in[aN,bN]$, and $\delta\ge N^{-\alpha}$ with fixed $\alpha<1/3$. Define the exact-energy-class measure $$\omega=\sum_E c_E\delta_E,\qquad
 c_E=\sum_{S_{\mathbf i}=S_{\mathbf j}=E}
             w^{d_{\rm Ham}(\mathbf i,\mathbf j)}
             W_{\mathbf i}\overline{W_{\mathbf j}}.$$ Then $\omega$ is nonnegative and $$\omega(\mathbb R)=1+O(N^2e^{-c\delta m}),\qquad
 \sup_E \omega([E-(\tau N)^{-1},E+(\tau N)^{-1}])
                         \le C_\tau/(N\sqrt{m\delta}).$$ The weights remain dephased and the equality of total energies need not coincide with equality of global occupations.
:::

::: proof
*Proof.* The kernel $w^{d_{\rm Ham}(\mathbf i,\mathbf j)}$ on rooted words is the tensor product of $m$ copies of the positive matrix $(1-w)I+w\mathbf1\mathbf1^T$. Its compression to each exact-energy class is positive semidefinite, so $c_E\ge0$.

The same-center dephased trace $G(t)=\operatorname{Tr}_{\rm HS}F_{0,w,t}^m$ is the finite sum with phases $e^{iNt(S_{\mathbf i}-S_{\mathbf j})}$. At fixed $N,m,w$, its common-center Cesàro mean on $[-T,T]$, $T\to\infty$, removes exactly the nonzero energy differences. Therefore its mean is $\omega(\mathbb R)$. The established uniform all-real-$t$ dephased trace bound gives the mass assertion. It likewise gives for any fixed integrable Fourier test $f$, under ordinary Fourier inversion, $$\sum_{\mathbf i,\mathbf j} w^{d_{\rm Ham}}W_{\mathbf i}\overline{W_{\mathbf j}}\,
   e^{iNt(S_{\mathbf i}-S_{\mathbf j})} f(N(S_{\mathbf i}-S_{\mathbf j}))
  =\frac1{2\pi}\int\widehat f(s)G(t+s)\,ds
  =f(0)+O(N^2e^{-c\delta m}\|\widehat f\|_1).$$

Use the nonnegative sinc-square test $K(x)=(\sin(\tau x/2)/(\tau x/2))^2$, with triangular Fourier support $[-\tau,\tau]$ and a fixed positive lower bound on $|x|\le1/\tau$. The preceding signed midpoint local limit gives an unnormalized signed $K(N(\cdot-E))$ test bound $C/(N\sigma_{N,w,t}\sqrt m)$, uniformly in $t,E$, using $G(t)=1+o(1)$. The proved variance bound $\sigma_{N,w,t}^2\ge c\delta$ makes this at most $C/(N\sqrt{m\delta})$. Cesàro averaging in the common center is justified term by term at each finite $N,m$: it removes every nonzero energy difference, so the test becomes $\int K(N(x-E))\,d\omega(x)$. The bound is uniform in the center, and no limit of the center-dependent variance is assumed. Positivity of $\omega$ now permits the interval upper bound, unlike for the full signed midpoint measure. ◻
:::
