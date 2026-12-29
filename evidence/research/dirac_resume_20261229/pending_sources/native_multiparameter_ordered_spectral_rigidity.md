# Simultaneous ordered local spectral rigidity on a whole noncommuting smooth parameter cube

**Problem and prior boundary.** The one-dimensional physical coupling direction of the genuine map, including the $o(\sqrt{\log N})/N^2$ scalar-coupling window and weak endpoint transfer, is already TRACE416; TRACE420 controls its entire critical path and the common-origin visitor formula, and TRACE428 localizes its scalar velocity/current estimate. The following is a *joint* theorem, with one ordering of the true unmarked spectrum valid on the entire parameter cube, for arbitrary finitely many fixed smooth perturbations, not required to commute. It cannot be inferred by proving an independent matching along each of the coordinate axes. No parameter averaging is used in the theorem's conclusion, and the parameter may be chosen after inspecting the spectrum.

Let $U_N=e^{iN10^{-80}A_N}M_N$ be the original zero-characteristic map, $N$ odd. Fix $d\ge1$ real smooth ordinary torus symbols $b_1,\ldots,b_d$ with Hermitian quantizations $B_{\ell,N}=\operatorname{Op}_N(b_\ell)$ and area means $m_\ell=\int b_\ell\,dm$; write $m=(m_1,\ldots,m_d)$. Define the *actual* unitary family
$$
 W_N(s)=\exp\left(\frac{i}{N}\sum_{\ell=1}^d s_\ell B_{\ell,N}\right) U_N,
 \qquad s\in[-S_N,S_N]^d,\qquad 1\le S_N=o(\sqrt{\log N}).
$$
The literal scalar coupling is its distinguished direction when one $B_\ell=A_N$ (there $m_\ell=0$ and the new coupling is exactly $10^{-80}+s_\ell/N^2$ if the other coordinates vanish). Write $y_j(s)$ for the *actual* eigenphases in unfolded turns, cyclically ordered on the entire cube with continuous lifts $y_{j+N}(s)=y_j(s)+N$. At the origin fix any ordered periodic lift; the uniquely compatible lift is constructed below. For **every** fixed $1\le p<\infty$,
$$
 D_j=\sup_{s\in[-S_N,S_N]^d}|y_j(s)-y_j(0)-s\mathbin{\cdot}m/(2\pi)|,
 \qquad \left(N^{-1}\sum_j D_j^p\right)^{1/p}
      \le C_{b,d,p}\,S_N/\sqrt{\log N}.                                      \tag{1}
$$
Thus the entire continuum of perturbations has one common matching, even with repeated phases, crossings, closed parameter loops and adversarial direction selection. No joint differentiable eigenbasis in $d$ parameters is assumed. The operator-norm bound would be of order $S_N$ in mean-spacing units; the result is nontrivial even when $S_N$ diverges.

For every integer lag $h$, $G_{j,h}(s)=y_{j+h}(s)-y_j(s)$ is the actual ordered cyclic $h$-spacing. Then
$$
 \sup_{h\in\mathbb Z}\left(N^{-1}\sum_j\sup_s|G_{j,h}(s)-G_{j,h}(0)|^p\right)^{1/p}
 \le 2C_{b,d,p}\,S_N/\sqrt{\log N}.                                        \tag{2}
$$
This is deterministic, including arbitrary growing lags, and gives a quadratic Wasserstein bound for empirical nearest-neighbor and every other fixed-index-lag distribution without assuming moments of either individual spectrum. For any $r_N$ prescribed lags the corresponding mean of the $p$th power of the joint maximum is at most $r_N(2C_{b,d,p}S_N/\sqrt{\log N})^p$. It bounds ordered neighborhoods of a uniformly selected actual eigenphase (indexed/Palm viewpoint), not a claim that every individual gap is stable.

For the allowed **one** common origin $X$ uniform on $[0,N]$ in unfolded units set $\Xi_N^s=\sum_{j,a\in\mathbb Z}\delta_{y_j(s)-s\cdot m/(2\pi)-X+aN}$, where $j$ in this sum is restricted to $1,\ldots,N$. Every compactly supported Lipschitz test satisfies
$$
 \mathbb E_X\sup_s|\langle f,\Xi_N^s-\Xi_N^0\rangle|
 \le C_{b,d,f}\bigl(S_N/\sqrt{\log N}+S_N^2/\log N\bigr)=o(1).              \tag{3}
$$
The normalized supremum extends over the whole cube, not a discretized list of paths. All marginal spectra therefore share exactly the same subsequential weak local laws after the common-origin unfolding; the deterministic centering does not change any one marginal. This does not identify a law with Sine$_2$, prove total variation for moving atoms, or imply an unbounded factorial-moment or canonical-form-factor limit.

## Fixed-map moment estimate for arbitrary smooth directions

Use the actual fixed map $F$, its area equilibrium, and the ordinary torus Egorov assumptions checked for all odd $N$ in the native source `native_polynomial_commutant_gap.md`, (Q2), and S. Nonnenmacher, [*Entropy of chaotic eigenstates*](https://arxiv.org/pdf/1004.4964), §5.2(3). Logarithmic quantum variance for perturbed cat maps is classical: R. Schubert, [*On the rate of quantum ergodicity for quantised maps*](https://doi.org/10.1007/s00023-008-0395-3). The following fixed-moment argument is the standard pressure mechanism already used in TRACE416 for its physical observable, now used at **one fixed classical map** with any fixed smooth test $b$. It is included to justify the Sobolev exponent greater than $d$, which a second-moment bound by itself would not give with this radius in high dimension.

Choose an even integer $q>\max(d,p,2)$, put $R=\lfloor c_q\log N\rfloor$ with sufficiently small $c_q>0$, $h=b-\int b\,dm$, $H=\operatorname{Op}_N(h)$ and $T_R=\sum_{u=0}^{R-1}U_N^{-u}H U_N^u$. The fixed smooth Anosov map has a mixing Markov code for area as the equilibrium for its geometric potential $\varphi$. For any fixed real smooth $h$ of zero area mean, its Hölder lift may be added as a real potential perturbation $z h$. The Gibbs cylinder bound and bounded sum variation give
$$
 \int e^{z\sum_{u<R} h\circ F^u}dm\le C\exp\{R(P(\varphi+zh)-P(\varphi))\}\le Ce^{CRz^2},\quad |z|\le z_0 .
$$
Indeed use the upper Gibbs weights for $\varphi$, the lower weights for $\varphi+zh$, bounded distortion and sum the latter probabilities; the Ruelle simple leading eigenvalue is analytic in $z$, with first pressure derivative $\int h\,dm=0$. Constants are uniform on the small compact real $z$-interval for this fixed $F,h$. This is precisely the regular Gibbs input in TRACE416, §“Uniform trace pressure”, not the Parry law of another symbolic factor. Taking $z=\pm R^{-1/2}$ bounds uniformly $\int\exp(|\sum h\circ F^u|/\sqrt R)dm$ and hence gives the classical $q$-moment $O_{b,q}(R^{q/2})$. The inverse orientation yields exactly the same bound by area invariance.

Native Egorov to $R$ gives $T_R=\operatorname{Op}_N(\sum h\circ F^u)+O_b(N^{-1}e^{C_bR})$ in operator norm. For the fixed integer $q$, apply the finite-order ordinary Weyl product estimate $q-1$ times and the normalized trace formula; symbol derivatives grow only exponentially in $R$ at every fixed order. With smaller $c_q$ if necessary, $N^{-1}\operatorname{Tr} T_R^q=\int(\sum h\circ F^u)^q dm+O(N^{-\eta_q})$. Thus $N^{-1}\operatorname{Tr}|T_R/R|^q\le C_{b,q}R^{-q/2}$. These finite products do not require uniformity in moment order.

Every normalized eigenvector $v$ of every $W_N(s)$ has some own phase at which its error as a quasimode of the *one* $U_N$ is at most $\|W_N(s)-U_N\|\le C_b S_N/N$. Telescoping powers to $R$ gives $|\langle v,Hv\rangle-\langle v,T_Rv\rangle/R|\le C_b R S_N/N$. For any orthonormal basis of eigenvectors of $W_N(s)$, scalar Jensen on their spectral measures for $T_R$ and the trace bound therefore give
$$
 N^{-1}\sum_j |\langle v_j,Hv_j\rangle|^q\le C_{b,q}(R^{-q/2}+(R S_N/N)^q)\le C'_{b,q}R^{-q/2}.          \tag{4}
$$
The same bound works if $H$ is replaced in the left side by an $s$-dependent Hermitian differing by $O_b(S_N/N)$ in norm, keeping the right input computed only from $H,F$ at the pin. Apply (4) separately for each of the finitely many specified $b_\ell$.

## A global ordered lift, not a multiparameter eigenvector chart

In unscaled radians prescribe the total lift $A(s)=A(0)+N^{-1}\sum s_\ell\operatorname{Tr}B_{\ell,N}$, where $A(0)$ is the sum of the initial chosen angle lifts. The determinant of $W_N(s)$ is exactly $e^{iA(s)}$. For each eigenvalue multiset there is exactly one cyclically ordered $N$-tuple of real lifts with span $\le2\pi$ and this prescribed sum. To see it, extend any sorted list periodically by $2\pi$; changing the contiguous cut forward by one changes its sum by exactly $2\pi$, including coincident endpoints (at coinciding angles equivalent orderings give the same numbers). Conversely every sorted lift of span at most $2\pi$ is such a consecutive block; the prescribed sum fixes the cut uniquely. On a neighborhood of each point choose a cut missing its spectrum, take a smooth local Hermitian logarithm, and order its real eigenvalues. The ordered eigenvalues are locally Lipschitz by Hermitian eigenvalue perturbation. Adjust by the locally constant cyclic cut prescribed by $A$, which gives the same ordered tuple wherever neighborhoods meet. In particular these scalar lift functions are globally locally Lipschitz, including crossings; independent multiparameter eigenphase germs or smoothly varying eigenvectors are not needed. Scale by $N/(2\pi)$ to obtain $y_j(s)$.

Along any fixed coordinate line, one-parameter Hermitian analytic diagonalization of a local logarithm supplies differentiable branches; sorting merely permutes their derivatives almost everywhere. Fubini, or Lipschitz differentiability, suffices on the full cube. Differentiating the exponential by Duhamel gives
$$
 \partial_{s_\ell} W_N(s)\,W_N(s)^*=(i/N)C_\ell(s),\qquad
 C_\ell(s)=\int_0^1 e^{itH_s/N} B_{\ell,N}e^{-itH_s/N}\,dt,\qquad H_s=\sum s_v B_{v,N}.
$$
The true effective generator is not simply $B_{\ell,N}$ if the perturbations do not commute. Its difference in norm is at most $2\|B_{\ell,N}\|\|H_s\|/N=O_b(S_N/N)$, uniformly on the cube. For each partial derivative, at almost every parameter the ordered angular speeds equal the expectations of $C_\ell(s)/(2\pi)$ in some orthonormal eigenbasis of $W_N(s)$ (in a repeated block the compressed directional derivative is diagonalized). This basis may depend on $\ell$; no common diagonalization is required. Equation (4) then gives the uniform a.e. bound
$$
 N^{-1}\sum_j|\partial_{s_\ell} y_j(s)-m_\ell/(2\pi)|^q\le C_{b,d,q}R^{-q/2}.                            \tag{5}
$$

## Morrey step and genuine spectral tests

On the fixed cube $[-1,1]^d$ let $f_j(t)=y_j(S_Nt)-y_j(0)-S_Nt\cdot m/(2\pi)$, so $f_j(0)=0$. Morrey's inequality for $q>d$ (or Sobolev--Poincaré controlling oscillation on the cube) gives $\sup|f_j|^q\le C_{d,q}\int|\nabla f_j|^q$. Sum in $j$, change variables, and use (5) coordinatewise. This yields $N^{-1}\sum_jD_j^q\le C_{b,d,q}S_N^q R^{-q/2}$; Hölder reduces to $p$, proving (1). The parameter integration enters only the upper bound; the left side retains the supremum for **each** ordered level over every possible parameter. Sorting at crossings was essential for the single matching.

Equation (2) follows by bounding each gap change by $D_{j+h}+D_j$ and using periodic reindexing. For (3), if $\operatorname{supp}f\subset[-T,T]$, a particular label and period translate can affect the test only when initially within $T+D_j$, with variation at most $\operatorname{Lip}(f)D_j$. Integrating the one uniform origin and summing all translates gives the bound $2\operatorname{Lip}(f)N^{-1}\sum_jD_j(T+D_j)$, including initially remote labels sweeping into the observation window. Now use (1) at $p=2$. A countable compactly supported Lipschitz determining family yields the claimed uniform-in-parameter convergence in probability for a metric inducing the vague topology. This extends the prior scalar visitor reasoning from paths to an entire noncommuting smooth parameter cube. It does not evaluate the unchanged full pinned Heisenberg complement.
