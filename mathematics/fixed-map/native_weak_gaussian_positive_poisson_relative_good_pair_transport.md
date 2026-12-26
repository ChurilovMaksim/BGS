# Positive relative Poisson transport at the weak physical noise width

**Registry:** BGS-TRACE-1415.

# Positive relative Poisson transport at the weak physical noise width

Let $T_s=e^{-sG}Q$ with $G=(\operatorname{ad}A_N)^2\ge0$, $s=N^2\sigma^2>0$, and $D=N^2$. For any contraction $T$ and $|z|<1$, write $R_T(z)=(I-zT)^{-1}$ and define the positive operator $$K_T(z)=2\Re R_T(z)-I=R_T(z)^*(I-|z|^2T^*T)R_T(z)\succeq0 .$$ The exact identity follows by expanding $I-|z|^2T^*T=(I-zT)+(I-zT)^*-(I-zT)^*(I-zT)$. For a scalar $a$ let $p(za)=(1-|za|^2)/|1-za|^2$. In particular $\operatorname{Tr}K_Q(z)=\sum_{ij}p(z\lambda_{ij})$ for the true unmarked pair phases $\lambda_{ij}=\lambda_i/\lambda_j$. For real $z=r$ this is $D+2\sum_{m\ge1}r^m|\operatorname{Tr}U_N^m|^2$. The noisy trace likewise has nonnegative clock coefficients as the exact independent physical Gaussian expectation.

::: lemma
[]{#lem:full-gaussian-poisson-comparison label="lem:full-gaussian-poisson-comparison"} For every fixed $c>0$, and $z=e^{-cs+i\varphi}$, sufficiently small $s>0$, uniformly in $\varphi,N$ and all Floquet pairs, $$c_1 p(z\lambda_{ij})\le \langle E_{ij},K_{T_s}(z)E_{ij}\rangle\le C_1p(z\lambda_{ij}),$$ where $c_1,C_1>0$ depend only on $c$ and the fixed upper bound of $\|G\|$. The same comparison follows for the complete traces.
:::

::: proof
*Proof.* For $E=E_{ij}$, $\lambda=\lambda_{ij}$, the exact column division is $R_{T_s}E=(E+zR_{T_s}(T_s-Q)E)/(1-z\lambda)$. Contractivity implies $\|R_{T_s}\|\le1/(1-|z|)$ and $\|T_s-Q\|=O(s)$, giving the upper bound $C_c/|1-z\lambda|$ on the column norm. In the opposite direction $$1=|\langle(I-zT_s)^*E,R_{T_s}E\rangle|
      \le (|1-z\lambda|+Cs)\|R_{T_s}E\|,$$ and $|1-z\lambda|\ge1-|z|\asymp_c s$. Thus its norm is at least $c'_c/|1-z\lambda|$. The positive middle factor $I-|z|^2T_s^*T_s$ lies between $(1-|z|^2)I$ and $C_csI$ because $T_s^*T_s=Q^*e^{-2sG}Q$. Substituting proves the comparison and summing proves the trace assertion. ◻
:::

::: theorem
[]{#thm:relative-weak-gaussian-poisson-transport label="thm:relative-weak-gaussian-poisson-transport"} Let $L\asymp\log N$, $sL\to0$, $\mu=2\operatorname{Var}_{\rm area}(g)>0$, and let $S_N$ be the common density-one sets of the preceding localized pair theorem, with $\sup_{i,j\in S_N}\|(\bar G_L-\mu I)E_{ij}\|=\eta_N\to0$. Take $0<c_N\le c_0$ with $(\eta_N+sL)/c_N\to0$. For the selfadjoint cohomological gauge $B_L$ from that theorem put $u_{ij}=e^{-sB_L}E_{ij}$. At $z=e^{-c_Ns+i\varphi}$, uniformly in all centers and all good pairs, $$\langle u_{ij},K_{T_s}(z)u_{ij}\rangle
                   =(1+o(1))p(z e^{-s\mu}\lambda_{ij}).$$ The positive relative comparison holds after any nonnegative weighting over selected good pairs. The full noisy trace is at least $(1-o(1))\sum_{i,j\in S_N}p(z e^{-s\mu}\lambda_{ij})$. Moreover with normalized Haar center measure, $$\frac1D\int_{\mathbb T}\left|\operatorname{Tr}K_{T_s}(e^{-c_Ns+i\varphi})
     -\operatorname{Tr}K_Q(e^{-(c_N+\mu)s+i\varphi})\right|d\varphi\longrightarrow0 .$$
:::

::: proof
*Proof.* By the already established gauge $e^{sB_L}T_se^{-sB_L}=e^{-s\bar G_L}Q+O_{\rm op}(s^2L)$, $\|B_L\|=O(L)$. Restricted Duhamel on each good column therefore gives $T_su=fu+r$, with $f=e^{-s\mu}\lambda_{ij}$, $\|r\|\le Cs(\eta_N+sL)$, and $\|u\|^2=1+O(sL)$. Exact column division gives $R_{T_s}(z)u=(u+h)/(1-zf)$ where $h=zR_{T_s}(z)r$. Since $1-|z|\asymp c_Ns$, $\|h\|=o(1)$ uniformly by contractivity and the hypothesis. Write $M_z=I-|z|^2T_s^*T_s\succeq0$. Its op norm is $O(s)$ uniformly as $c_N\le c_0$, and exact substitution gives $$\langle u,M_zu\rangle=\|u\|^2-|z|^2\|fu+r\|^2
          =(1-|zf|^2)(1+O(sL))+O(s(\eta_N+sL)).$$ Here $1-|zf|^2=1-e^{-2(c_N+\mu)s}\asymp s$, since $\mu>0$. Adding $h$ changes this quadratic form by $o(s)$. Dividing by the exact $|1-zf|^2$ in the positive kernel identity proves the relative estimate, even in far angular tails.

Sum with nonnegative weights for the stated relative result. In the whole frame, positivity gives $$\sum_{ij}\langle u_{ij},K_{T_s}(z)u_{ij}\rangle
      =\operatorname{Tr}(e^{-2sB_L}K_{T_s}(z))
      =(1+O(sL))\operatorname{Tr}K_{T_s}(z),$$ using $e^{\pm CsL}$ bounds on the positive gauge factor. Dropping the nonnegative bad terms yields the full lower bound by good terms. For the angular integral, the resolvent series gives $\int K_{T_s}(e^{-c_Ns+i\varphi})d\varphi=I_D$. Every bad gauged column has positive integral $\|u_{ij}\|^2=1+O(sL)$, every reference scalar Poisson kernel integral one, and the number of bad pairs is $o(D)$. Thus their summed absolute angular difference is $o(D)$. The good relative errors integrate to $o(D)$ by the reference means, and replacing the full gauged frame by the ordinary trace costs $O(sL)D=o(D)$ in the integral. This proves the last assertion. ◻
:::

This is a relative estimate for localized positive spectra, not an absolute trace error on the $D$-population. In particular the angular $L^1$ conclusion does not determine its value at the physical center zero, where a narrow peak of small total mass is possible. Even when $c_N\to0$, the mean drift $\mu s$ fixes an angular width at least of order $s$. Moreover the existing strong-noise trace mixing at clocks of order $N$ does not bound the earlier clocks in the positive Abel trace. No full microscopic count or noiseless canonical limit follows.
