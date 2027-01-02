# Actual complete Weyl occupation energy and fine phase covariance

**Native scope.** The literal U_N, actual one-ball positive AW aperture C=AW(g) with buffered half plateau, proportional m, $a=\operatorname{Tr}C/N$, $B=C(I-C)$, $\bar b=\operatorname{Tr}B/N\asymp a$, and exact physical occupation polynomial $K_w=[I+(w-1)C]U_N$ from 9cb55550. This is an actual Weyl-complete signed coefficient constraint, including a limiting energy constant. It does not evaluate the identity Weyl component alone or the signed canonical direction.

For each ordinary Weyl label v and occupation degree k write
$$\ell_{v,k}=[w^k]\operatorname{Tr}(W_v^* K_w^m).$$
The identity label v=0 is the physical scalar signed occupation vector. Exact Weyl Parseval and circle Fourier Parseval give
$$\sum_{v,k}|\ell_{v,k}|^2=N\int_{\mathbb T}\operatorname{Tr}(K_w^m(K_w^m)^*)\,dw.$$
We prove the sharp actual asymptotic
$$\boxed{\quad \sum_{v,k}|\ell_{v,k}|^2=(1+o(1))\frac{N^2}{2\sqrt{\pi m\bar b}}.\quad}\tag{1}$$

## 1. Quantum time-average damping gives actual normalized matrix Gram on the q scale

For $w=e^{i\theta}$ near zero angle, use the exact polar decomposition of 9cb55550
$$K_w=e^{-H_\theta}V_\theta,\quad H_\theta=-\frac12\log(I-|1-e^{i\theta}|^2 B),\quad V_\theta\text{ unitary},\quad \|V_\theta-U_N\|=O(|\theta|).$$
For fixed q and $\theta=q/\sqrt{ma}$, $\|H_\theta\|=O(\theta^2)$ and $H_\theta=(\theta^2/2)B+O(\theta^4)$ in norm. Use the same exact finite coboundary similarity with L=c logN from 9cb §3/c3d1e08e: an invertible exponential whose two directions differ from identity by $O(L\theta^2)=o(1)$ transforms K_w into
$$e^{-H_{\theta,L}}V_\theta+O(L^2\theta^4),\quad H_{\theta,L}=L^{-1}\sum_{t<L}V_\theta^t H_\theta V_\theta^{-t}.$$
Through m steps the remainder costs $O(m L^2\theta^4)=o(1)$ in normalized HS and operator norm, since a^-1 is iterated-log scale and the actual matrices are contractions up to the harmless similarity perturbation.

The actual relative QE of B from 9cb §2, uniform for this Vθ by the elementary power telescope, gives
$$\|B_L^{V_\theta}-\bar b I\|_{2,N}=a\,o(1).$$
Consequently
$$\|H_{\theta,L}-(\theta^2\bar b/2)I\|_{2,N}
\le \theta^2 a\,o(1)+O(\theta^4).$$
Both H and its scalar comparison are nonnegative. The exponential difference in normalized HS is at most this difference (Duhamel with norm≤1 exponentials). Telescope m products, which are contractions, to deduce
$$\|K_{e^{i\theta}}^m-e^{-m\theta^2\bar b/2} V_\theta^m\|_{2,N}
\le m\theta^2 a\,o(1)+O(mL^2\theta^4+L\theta^2)=o(1),\tag{2}$$
uniformly on fixed compact q ranges, moving centers and proportional clocks. In particular
$$N^{-1}\operatorname{Tr}(K_{e^{i\theta}}^m(K_{e^{i\theta}}^m)^*)
=e^{-m\theta^2\bar b}+o(1).$$
This is an actual matrix-Gaussian normalization using relative QE of damping and the full physical Weyl sum, not a normalized scalar signed trace approximation.

## 2. Integrable angular tails via hard cusp and singular-power majorization

For all principal θ, the actual soft hard-cutoff gap 9cb55550 gives $\|K_{e^{i\theta}}^m\|\le C e^{-cm\theta^2/J}$, J=O(log N). In the larger inner range $|\theta|\le\theta_0=C_2\sqrt{J\log\log N/m}$, the similarity estimate in (2) still has $m$ times its op remainder o(1). For the similar matrix $\widetilde K=e^{-H_{\theta,L}}V_\theta+O(L^2\theta^4)$, the singular values of $\widetilde K^m$ are multiplicatively majorized by the m-th powers of singular values of $\widetilde K$ (apply the norm inequality for exterior powers; all matrices here are invertible). Log-majorization and the convex exponential imply
$$\|\widetilde K^m\|_{\rm HS}^2\le\sum_j s_j(\widetilde K)^{2m}\le C\operatorname{Tr}e^{-2mH_{\theta,L}}.$$
The last inequality uses additive singular-value stability and $mL^2\theta^4=o(1)$, with smallest ideal singular value near1. Similarity condition is 1+o(1). Since $H_{\theta,L}\ge c\theta^2 B_L^{V_\theta}$, the actual relative variance bound $\sigma_B^2\le(\log N)^{-1+o(1)}$ of 9cb §3 gives
$$N^{-1}\|K_{e^{i\theta}}^m\|_{\rm HS}^2\le C[e^{-cma\theta^2}+\sigma_B^2]\quad(|\theta|\le\theta_0).$$
The exceptional spectral fraction uses only the genuine Hermitian time-average variance (mean $\bar b\asymp a$), not an assumption of quantum unique ergodicity.

Integrate in θ after rescaling q=θ√(ma). For each fixed compact q interval, (2) gives the Gaussian integrand with parameter $\bar b/a$ (bounded above/below; no existence of its limit is required for the asymptotic with actual parameter). Outside a fixed rescaled cutoff, the first term of the upper envelope has a Gaussian tail. The second term contributes at most $\sigma_B^2\theta_0\sqrt{ma}=O(\sigma_B^2\sqrt{aJ\log\log N})=o(1)$. Outside θ0 the hard cusp integral is negligible by large fixed C2. Thus normalized Haar integration gives
$$\int N^{-1}\|K_w^m\|_{\rm HS}^2 dw=(1+o(1))/(2\sqrt{\pi m\bar b}).$$
Together with exact Weyl and circle Parseval this proves (1).

## 3. Fine cross-phase covariance and the unresolved amplified difference

For $\theta,\varphi=O((ma)^{-1/2})$, and additionally $|\theta-\varphi|=O((ma)^{-1})$, one has the actual fine cross-phase identity
$$N^{-1}\operatorname{Tr}(K_{e^{i\theta}}^m(K_{e^{i\varphi}}^m)^*)
=e^{ima(\theta-\varphi)-m\bar b(\theta^2+\varphi^2)/2}+o(1).\tag{3}$$
Indeed their commuting functional-calculus polar phases satisfy $\Phi_\theta-\Phi_\varphi=(\theta-\varphi)C+O((|\theta|+|\varphi|)^2|\theta-\varphi|)$ by the scalar near-zero log expansion. Thus $V_\theta$ is, to per-step negligible error, $e^{i(\theta-\varphi)C}V_\varphi$. Apply the same triangular coboundary similarity (now imaginary generator, giving a unitary similarity) to replace C by its L-time average under $V_\varphi$; the remainder costs O($mL^2(\theta-\varphi)^2$)=o(1) over m clocks. The actual relative QE of C gives normalized HS deviation of this average from aI equal to a o(1); times $m|\theta-\varphi|=O(1/a)$, the cumulative HS error is o(1). Hence $V_\theta^m$ differs in normalized HS from $e^{ima(\theta-\varphi)}V_\varphi^m$ by o(1), and (2) supplies the two scalar dampings. This proves (3), again for the complete Weyl-marked matrix covariance, not the identity trace alone.

At genuine different q,s of order one, $\theta-\varphi=(q-s)/\sqrt{ma}$ instead. The last cumulative error bound is then $O(\sqrt{ma}\,\sigma_C)$, not o(1) with the actual logarithmic relative QE. This is precisely where a long-time coherent quantum fluctuation/fidelity law would be required. Likewise (1) does not give the identity component: the summed Weyl energy is of order $N^2/\sqrt{ma}$, whereas a single scalar positive geometric diagonal occupation trace has mass of order $m/\sqrt{ma}$. Their ratio is order N. No distribution of this exact Weyl energy across the physical scalar and nonzero modes follows from Parseval. This is an actual matrix-wide constraint absent from the abstract phase-copy library, but not a proof of scalar phase cancellation, canonical J₂, or Sine₂.
