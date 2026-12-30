# Exact finite high-clock two-particle-hole heat compensation and cross-clock covariance

**Scope.** This is an exact finite identity evaluated at every unitary, including the native frozen $U_N$, and a finite Haar benchmark. It extends the heat compensation route in FLOW-021 (heisenberg_pair_heat_formula.md), whose Wick representation was in the stable range $2m\le N$, to the genuinely plateau-side clocks $m\ge N$. The finite proof is direct Slater determinant algebra and the circular unitary heat generator, not a random replacement of the initial physical matrix. In this range the entire centered pair statistic is supported on two-particle-hole modes with a strictly positive microscopic heat gap; no hidden low-frequency contraction terms remain. It does not show that native $U_N$ is stationary under this heat or determine native $J_2$.

Let $p_m(U)=\operatorname{Tr}U^m$, $Q_m(U)=|p_m(U)|^2-N$ for $m\ge N$, and normalized unitary Brownian heat $P_t$ with generator $\mathcal L_N$ in the convention $E B_t=e^{-t/2}I$. For eigenvalues $z_a=e^{i\theta_a}$ write
$$
 \Delta(z)=\det(z_a^j)_{\substack{1\le a\le N\\0\le j<N}}.
$$
For each ordered $0\le j,k<N$, $j\ne k$, let $\Delta^m_{j,k}$ be this determinant with the exponent in column $j$ replaced by $j+m$ and the exponent in column $k$ replaced by $k-m$, all columns left in their original positions. Let $\chi^m_{j,k}=\Delta^m_{j,k}/\Delta$ as the exact symmetric Laurent polynomial (removable at coincident eigenvalues). Then
$$
 \boxed{Q_m=\sum_{j\ne k}\chi^m_{j,k},\qquad
 P_t Q_m=\sum_{j\ne k} e^{-t m(m+j-k)/N}\chi^m_{j,k}.}
 \tag{1}
$$
For fixed $m\ge N$, these $N(N-1)$ signed characters are orthonormal in Haar $L^2$. Their exact rates are
$$
 \lambda^m_{j,k}=\frac{m(m+j-k)}{N},\qquad
 \frac{m(m-N+1)}{N}\le\lambda^m_{j,k}\le \frac{m(m+N-1)}{N}.
 \tag{2}
$$
In particular on the whole canonical support $m/N\in[5/4,7/4]$ the slowest rate is $\ge cN$ uniformly. For $D_{m,N}=N(|p_m|^2-m)+\Re(\bar p_m\sum_{a=1}^{m-1}p_a p_{m-a})$, the exact physical unmarked Ward loop from the preceding source is
$$
 D_{m,N}=-\frac{N}{m}\mathcal L_N Q_m
        =\sum_{j\ne k}(m+j-k)\chi^m_{j,k}.
 \tag{3}
$$
Thus the complete joint pair/split–join correction is the first heat derivative of exactly the finite plateau-side two-particle-hole field, not a formally continued stable Wick expression.

For different plateau-side integer clocks $m,n\ge N$,
$$
 \langle P_t Q_m,Q_n\rangle_{\rm Haar}=
 \begin{cases}
 e^{-tm^2/N}\left[\left(\dfrac{\sinh(mt/2)}{\sinh(mt/(2N))}\right)^2-N\right],
       &m=n,\\
 -(N-|m-n|)e^{-tmn/N},&0<|m-n|<N,\\
 0,&|m-n|\ge N ,
 \end{cases}                                                     \tag{4}
$$
where the first line at $t=0$ is its continuous value $N(N-1)$. In particular
$$
 \|P_tQ_m\|_2^2=e^{-2tm^2/N}
     \left[\left(\frac{\sinh(mt)}{\sinh(mt/N)}\right)^2-N\right].    \tag{5}
$$
For a sequence $m/N\to\sigma>1$ and microscopic heat time $t=b/N$ with fixed $b\ge0$, divide (5) by $N^2$ to obtain the exact limit
$$
 e^{-2b\sigma^2}\left(\frac{\sinh(b\sigma)}{b\sigma}\right)^2.       \tag{6}
$$
It tends to zero as $b\to\infty$ at rate $e^{-2b\sigma(\sigma-1)}/(4b^2\sigma^2)$. This is an exact Haar norm statement and finite pointwise heat identity, not an estimate of the initial native trace.

## 1. Complete fermionic expansion above the dimension

Multiplication of a determinant with exponent columns $q_j$ by $\sum_a z_a^m$ is exactly the sum of determinants obtained by adding $m$ to one exponent column. This follows by the permutation expansion: in each summand, the row selected by $z_a^m$ corresponds to precisely one column. Apply to $\Delta$ with $p_m$, then to each resulting determinant with $p_{-m}$. For $m\ge N$, each initial positive move replaces $j$ by $j+m\ge N$, so no column duplication arises. The negative move in that same column returns the ground determinant, giving precisely $N\Delta$. In any other column $k\ne j$ it replaces $k$ by $k-m\le-1$, outside the retained ground interval and distinct from the upper excitation. Every ordered pair therefore gives one $\Delta^m_{j,k}$; no other terms occur. Divide by $\Delta$ and use the exact symmetric Laurent extension. This proves the first equation of (1). In contrast below the dimension some movements land inside the filled interval and vanish by alternating columns, and the resulting modes require a different compensated analysis.

For each excitation the exponent multiset is the ground set minus the holes $\{j,k\}$ plus the distinct exterior integers $j+m,k-m$. For a fixed $m\ge N$ the two exterior values uniquely recover the ordered pair $j,k$. Haar eigenangle joint measure has density $|\Delta|^2/[N!(2\pi)^N]$ on labelled angles. Under this measure inner products of determinant ratios reduce to elementary Fourier orthogonality of the alternants: integrate their permutation expansions, and an integral is nonzero only when the exponent multisets agree. For equal ordered multisets the norm is one; changing column order multiplies the ratio by the permutation sign. For fixed $m$ all the new multisets are distinct and none is ground, proving orthonormality and zero mean. This checks $E|p_m|^2=N$ as well, without any extrapolation of low-clock stable moments.

## 2. Heat generator and mixed Ward derivative

The standard radial class generator of normalized unitary heat, in the angular variables (away from collisions and then by smooth extension on symmetric Laurent polynomials), is
$$
 \mathcal L_N f=\frac{1}{2N}\sum_a\partial_{\theta_a}^2 f+
   \frac{1}{2N}\sum_{a<b}\cot((\theta_a-\theta_b)/2)
                         (\partial_{\theta_a}-\partial_{\theta_b})f .
$$
This is the same normalized generator recorded in FLOW-021's FLOW-020 D5 input; no new external theorem about the native dynamics is used. Conjugate by the centered real Weyl denominator, proportional by a constant unit factor to
$h(\theta)=e^{-i(N-1)\sum_a\theta_a/2}\Delta(e^{i\theta})$. Its logarithmic derivative is $\frac12\sum_{b\ne a}\cot((\theta_a-\theta_b)/2)$ and its flat Laplacian eigenvalue is $-\sum_{j=0}^{N-1}(j-(N-1)/2)^2$. Leibniz gives exactly the Doob transform
$$
 h\,\mathcal L_N f=\frac1{2N}
     \left(\sum_a\partial_{\theta_a}^2+\sum_{j=0}^{N-1}(j-(N-1)/2)^2\right)(hf).
$$
For $N$ even $h$ has antiperiodic centered exponents, which does not change this local differential identity on the smooth class functions; the quotient is periodic. Each signed ratio $\chi^m_{j,k}$ has Laplacian numerator obtained by replacing centered exponents $j-c,k-c$ with $j+m-c,k-m-c$, $c=(N-1)/2$. The increase in sum of their squares is $2m(m+j-k)$; divide by $2N$ to obtain (2). The bound on rates follows since $|j-k|\le N-1$. Exponentiation on eigenfunctions gives the second part of (1) at every unitary.

For verification of (3) directly from the actual trace polynomials, $|\nabla p_m|^2$ in the angular variables has $\sum_a|\partial_a p_m|^2=m^2N$. The finite cotangent split-join computation gives
$$
 \mathcal L_N p_m
 =-\frac{m}{2N}\left(Np_m+\sum_{a=1}^{m-1}p_a p_{m-a}\right).
$$
Indeed the cotangent difference identity sums to $i[(N-m)p_m+\sum_a p_a p_{m-a}]$ and the flat Laplacian contributes $-m^2p_m$, leaving the displayed $N$; repetitions and coincident labels are covered as polynomial identities. Applying the product rule to $|p_m|^2$ gives $\mathcal L_NQ_m=m^2-m|p_m|^2-(m/N)\Re(\bar p_m\sum p_a p_{m-a})=-(m/N)D_{m,N}$. Combining with the eigenvalue formula proves (3). All equalities are at the actual spectrum for any $t$ used in the heat semigroup; no auxiliary time average is identified with it.

## 3. Exact cross-clock overlaps and heat norms

If exterior exponent multisets of $\Delta^m_{j,k}$ and $\Delta^n_{u,v}$ coincide, the unordered hole sets must coincide: either $u=j,v=k$, forcing $n=m$, or $u=k,v=j$, forcing
$$
 j+m=k+n,\qquad k-m=j-n,\qquad n-m=j-k.
$$
Conversely this latter equality gives the identical exponent multiset with columns $j,k$ interchanged, so the two signed alternants have inner product $-1$. This can occur for different clocks precisely when $0<|m-n|<N$. The number of ordered pairs with $j-k=n-m$ is $N-|m-n|$. Their common heat rate is $m(m+j-k)/N=mn/N$, agreeing with the other clock's rate. This proves the off-diagonal lines of (4), with no asymptotic approximation. On the diagonal, orthonormality gives $\sum_{j\ne k} e^{-tm(m+j-k)/N}$. Summing first over all $j,k$ and subtracting the $N$ diagonal terms evaluates the finite geometric double sum as the diagonal line of (4). Replace $t$ by $2t$ to obtain (5), and then use $\sinh x/x\to1$ and $t=b/N$ to obtain (6).

## 4. Canonical and native interpretation

For any compact bounded clock weight on the plateau side, the centered normalized linear combination of $Q_m$ is an exact known signed sum of these two-particle-hole characters, and its finite Haar covariance is (4), including the negative overlapping-clock correlations. In particular with the canonical weight $w$ supported on $[5/4,7/4]$,
$$
 \operatorname{Var}_{\rm Haar}\left(N^{-2}\sum_m w(m/N)|p_m|^2\right)=O(N^{-1})
$$
from (4) (even the diagonal positive contribution is only $O(N^3)$ before $N^{-4}$ normalization, and off-diagonal terms are nonpositive for $w\ge0$). This is an exact finite Haar control rather than an independence model for different clocks.

At the literal native spectrum these modes supply an exact finite heat representation whose derivative gives the currently unknown signed Ward current. They identify the fast subspace in which this observable lies above Heisenberg; controlling the actual overlap of the physical matrix with those modes (or proving true spectral weak-transport stability to an appropriate microscopic heat evolution) remains necessary. The Haar norm calculation cannot be used as a pointwise upper bound on the deterministic native matrix. No heat stationarity, physical phase noise, or replacement of the unmarked native spectrum is assumed.
