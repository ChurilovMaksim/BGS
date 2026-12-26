# Exact compound-Poisson factorized overlap for microscopic spectral packets

**Registry:** BGS-TRACE-1390.

## Microscopic spectral packet compound-Poisson overlap

Combine the all-generator-eigenstate spectral-arc escape with the preceding factorized overlap theorem. For any sequence $d_N\downarrow0$, write $$\epsilon_N=
 \sup_{\substack{A_N\psi=E\psi,\ \|\psi\|=1\\ |I|\le d_N}}
          \|\mathbf1_I(U_N)\psi\|^2=o(1).$$ Let $H=H^*$ commute with the actual $U=ZM$, be uniformly bounded in operator norm, and satisfy $H=\Pi_I H\Pi_I$ for a spectral projector $\Pi_I$ of width at most $d_N$. Put $B=Z^*HZ$, $\mu=\operatorname{tr}_NH$ and $q=\|H-\mu I\|_{2,N}^2$. Then the true spectral-angle perturbation $Ze^{isB}M=e^{isH}U$ has tangent variance $$q\le v_N(B)\le(1+C\epsilon_N)q$$ and, uniformly on a fixed sufficiently small complex disc, its isolated mixed transfer root satisfies $$\boxed{\quad \log\lambda(s)=\operatorname{tr}_N(e^{-isH}-I)
                                  +O(\epsilon_N q |s|^2).\quad}$$ The actual cyclic factorized overlap equals this root raised to $m$, up to $O(N\rho_0^m)$ for fixed $\rho_0<1$.

To prove the assertions, any $T=\Pi_I T\Pi_I$ satisfies $$|\langle e_j,Te_j\rangle|^2
 \le \langle e_j,\Pi_Ie_j\rangle\langle e_j,T^*Te_j\rangle
 \le\epsilon_N\langle e_j,T^*Te_j\rangle$$ in the generator basis. Thus $\|DT\|_{2,N}^2\le\epsilon_N\|T\|_{2,N}^2$ and $R=\operatorname{tr}_N\Pi_I\le\epsilon_N$. In particular $\mu^2\le R\|H\|_{2,N}^2$, so $\|H\|_{2,N}^2\le q/(1-\epsilon_N)$. The two centered tangent diagonal vectors $a,b$ coincide with $DH-\mu I$, because $M^*BM=H$ and $Z$ is diagonal. Centering gives $$\|a\|_\pi^2=\|DH\|_{2,N}^2-\mu^2
      \le\epsilon_N(q+\mu^2)-\mu^2\le\epsilon_N q .$$ For $h=(I-P|_0)^{-1}a$, the fixed gap and exact gauge identity imply $$0\le v_N(B)-q
   =2\langle a,h\rangle_\pi=\|D_h-MD_hM^*\|_{2,N}^2
   \le C\epsilon_N q.$$ For the analytic mixed transfer, the scalar block is exactly $a_s=\operatorname{tr}_N e^{-isH}$, and its centered row and column blocks are the centered diagonals of $e^{-isB}-I$ and $M^*(e^{-isB}-I)M=e^{-isH}-I$. Both have the same diagonal as $T_s=e^{-isH}-I$. Because $T_s$ is supported on $\Pi_I$ and $\|T_s\|_{2,N}\le C|s|\sqrt q$, the preceding diagonal inequality bounds both off-diagonal block norms by $C\sqrt{\epsilon_N q}|s|$. The centered resolvent in the scalar Schur equation is uniformly bounded by the same fixed gap and small-disc analytic perturbation argument. Hence $\lambda(s)=a_s+O(\epsilon_N q|s|^2)$. Moreover $|a_s-1|^2\le R\|T_s\|_{2,N}^2\le C\epsilon_N q |s|^2$, proving the logarithmic formula.

For a true spectral subprojection $H$ of rank $r$, $q=(r/N)(1-r/N)$ and $e^{-isH}-I=(e^{-is}-1)H$. The actual overlap is consequently $$\exp\!\left[\frac{mr}{N}(e^{-is}-1)
       +O(\epsilon_N(mr/N)|s|^2)\right]+O(N\rho_0^m).$$ In particular for rank one, at $m/N\to t>0$ and fixed small real $s$, it converges to $\exp[t(e^{-is}-1)]$, the negative-Fourier-sign Poisson characteristic of intensity $t$. For any bounded spectral packet direction with $mq\to\infty$, the relative tangent estimate and variance-scaled Taylor formula at $s=u/\sqrt{mq}$ instead give the phase-removed overlap $e^{-u^2/2}+o(1)$ for bounded real $u$. Both describe deterministic factorized overlaps of exact spectral perturbations of the literal map, not the coherent scalar trace sum or its unmarked canonical law.
