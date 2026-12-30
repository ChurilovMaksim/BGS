# Infinite coherent rephasing with the full numerical marked W17 repeat cap

This strengthens the companion infinite-tower theorem (native_infinite_tower_continuous_action_exact_unitary_obstructions.md) by preserving the numerical W17 upper inequality in its **entire** exponent range, at every tower dimension simultaneously, with constants uniform over the infinite tower. The original signed-repeat conclusion (3) for $2\le k\le39$ and the exponentially small unmarked proper repeats still hold. The arbitrary zero/large energy pattern, exact finite unitary Euler polynomials, literal determinants, all matched coefficients, sharp short pressure bound, and arbitrarily long common finite pointwise protected prefix are all unchanged. The actual *exact* auxiliary-integer-dimension comb identity behind W17, and the exact native **growing** complex prefix, are still not reproduced. No claim concerns native BGS's unknown value.

For the literal library and the one dimension-independent artificial family $\Delta S_\gamma$, at every $N=41^n,n\ge n_0$, every positive integer $d$, every integer $k\ge2$, and every bare character $J$ on $G_d$,
$$
 \left|\sum_{X:\operatorname{leastperiod}X=d}
 e^{2\pi iNk\Delta S_{\gamma(X)}}
 \operatorname{Tr}(T_{\gamma(X),N}^{k})J(X)\right|
 \le C kN\,e^{-(\ell_0-.0008)(k-1)d}.
 \tag{A}
$$
In particular for the full bare group $G_D$, every integer $m>D$ divisible by $D$, and every Wiener function $J$ on it, the full marked reassigned repeat sum obeys
$$
 \left|\sum_{X\in G_D}
    e^{2\pi iN(m/\operatorname{leastperiod}X)\Delta S_{\gamma(X)}}
    \beta_{N,m}(H_{\rm conj}X)J(X)\right|
 \le C\, (m/D)N e^{-(\ell_0-.001)(m-D)}
                    \|J\|_{\mathcal A(G_D)} .
 \tag{B}
$$
Here the actual common unit phase in identifying the rooted coefficient with its geometric monodromy trace is retained (its modulus is immaterial to the bound); equivalently write the rooted trace in the convention of TRACE1223 section 5. This recovers the full W17 **type of numerical upper bound** at once over all $m,D,N$ (hence its genuine clock range), even when $k$ is unbounded, rather than a fixed-block version or a bounded-repeat claim. TRACE1235 section 6 obtained this upper inequality on a fixed finite block via a linear trigonometric density and large reserve. The present extension requires a different mean estimate because lacunary Riesz densities have additional Fourier resonances, and must retain uniform constants as the number of active dimensions grows linearly in the period.

## 1. Strong absolute accuracy of the exact joint phase disk

Use the notation of sections 1--3 of the infinite-tower companion: at each period $d$, active levels $j=0,\ldots,r-1$ with $r=O(d)$, $N_j=41^{n_0+j}$, $K_j=41^j$, actual first coefficients $a_{\gamma,j}$, side sums $S_j$, and independent seeds for the continuous quantile map $\theta_\gamma(z)$ on $|z_j|\le1/4$. We will choose seeds with substantially more accurate first-sum approximation than the constant relative error in (11). The inherited actual ground bound and positive stability sum give
$$
 \sum_\gamma|a_{\gamma,j}|^2\le C d\,e^{Cd/N_j^2},\qquad
 S_j\le C e^{(P+C/N_j^2)d}.
 \tag{1}
$$
The second upper bound is the very same half-pressure partition bound in TRACE1233 section 1 and TRACE632 (C4), now retaining $e^{Cd/N_j^2}$ for arbitrary $d$. It does not use a bounded-clock shortcut.

Put $L_j=d^2e^{C_2d/N_j^2}$, with fixed sufficiently large $C_2$. At each fixed $z$ the centered first sum $S_j(G_j(z)-z_j)$ has tail at threshold $L_j/2$ at most $4e^{-c d^3}$ by the directly proved bounded-summand estimate (12) in the companion and (1). Its absolute Lipschitz constant is bounded by $S_j(1+Cr123^r)\le e^{C'd}$, the same deterministic bound established there. Therefore a mesh of spacing $e^{-Cd}$ for one sufficiently large fixed $C$, with $\exp(O(d^2))$ parameter points, suffices to obtain
$$
  |S_jG_j(z)-S_j z_j|\le L_j
  \quad\text{for all }z,j.
 \tag{2}
$$
Its failure probability tends to zero by the union bound because $d^3$ dominates $O(d^2)$. The ratio $L_j/S_j=o(1)$ uniformly in $j$, including $d\gg N_j^2$, by the lower half-pressure estimate (4) and sufficiently large base exponent $n_0$. Thus this stronger selection still implies the fixed-point self-map of the radius-$1/4$ polydisk for every desired vector $|t_j|\le S_j/8$. At its exact solution $z_*$,
$$
 |z_{*,j}|\le\frac{|t_j|+L_j}{S_j}.
 \tag{3}
$$
It is precisely (3), rather than a constant approximation to the normalized target, that makes the resonant mean bound below uniform across the entire tower.

## 2. Uniform centered repeat concentration for all repeat exponents

For each active dimension, $k\ge2$, and bare character $J$, retain the continuous marked repeat function $Z_{j,k,J}(z)$ of section 3 in the companion. Its centering is its actual expectation under the independent auxiliary seed choices at this parameter $z$. This expectation need not vanish for general $k$.

The squared modulus budget remains the inherited (6):
$$
 \sum_\gamma d^2|\operatorname{Tr}T_{\gamma,N_j}^k|^2
       \le C d e^{Cd/N_j^2}e^{-2(\ell_0-.0002)(k-1)d}.
$$
Set
$$
 U_{j,k}=d^2e^{C_3d/N_j^2}e^{-(\ell_0-.0005)(k-1)d}
$$
for fixed large $C_3$. At any fixed $z$, (12) bounds the probability of centered deviation exceeding $U_{j,k}/2$ by
$$
 4\exp[-c d^3 e^{.0006(k-1)d}].
 \tag{4}
$$
Here $2C_3-C>0$ absorbs the explicit $d/N_j^2$ term without restricting $d$.

One common mesh covering **all** $k$ exists. Indeed the normalized Lipschitz constant of $U_{j,k}^{-1}(Z_{j,k,J}-\mathbb E Z_{j,k,J})$ is at most
$$
 C\, \frac{S_j}{d^2e^{C_3d/N_j^2}}\,
            kK_j r3^r\,e^{-.0003(k-1)d},
 \tag{5}
$$
since the absolute repeat coefficient sum is $\le C S_j e^{-(\ell_0-.0002)(k-1)d}$ from the actual ground bound, trace lower bound for large $d$, and transverse power estimate in TRACE1223 section 5. Apply the deterministic quantile Lipschitz bound to every seed realization, then take expectation for the centering term; this multiplies the constant by at most two. The factor $k e^{-.0003(k-1)d}$ is bounded uniformly over integers $k\ge2$ and $d\ge1$ (elementary maximum of $x e^{-a(x-1)}$ for fixed $a>0$). All other factors are at most $e^{C'd}$ by (1), $r=O(d)$, $K_j\le41^{r-1}$. Refine the previous mesh to spacing $e^{-Cd}$ for an enlarged fixed $C$, so its normalized Lipschitz error is at most $1/2$; its logarithmic count remains $O(d^2)$, independent of $k$.

Sum (4) over the entire infinite range of $k$, using $e^{a(k-1)}\ge e^a(1+a(k-2))$ for $a=.0006d$. This is bounded by the first superexponentially small term times a geometric series bounded by 2 for large $d$. There are at most $C r\lambda^d$ choices of level and character and $\exp(O(d^2))$ mesh points. The resulting union probability tends to zero. Combine also the first-sum tests of section 1 and the companion's pure-square tests and mean-zero bounded-repeat tests. A **single** deterministic seed choice therefore satisfies all those estimates plus
$$
 |Z_{j,k,J}(z)-\mathbb E Z_{j,k,J}(z)|\le U_{j,k}
 \quad\text{for every }z,j,k,J.
 \tag{6}
$$
Apply the same Brouwer exact first-sum solution $z_*$ after this choice. There is no independent reselection of seeds by repeat exponent, target clock or later level.

## 3. Every resonant mean has the correct uniform dimension budget

By the uniquely represented signed-digit Fourier expansion of (9), the expectation of the phase factor $e^{ikK_j\theta_\gamma(z_*)}$ is zero unless
$$
 k\,41^j=\sum_{l=0}^{r-1}\varepsilon_l41^l,
 \qquad \varepsilon_l\in\{-1,0,1\}.
 \tag{7}
$$
When there is a representation it is unique, and the absolute value of that Fourier coefficient is a product of the magnitudes $|z_{*,l}|$, over its nonzero digits (or zero if a coefficient coordinate happened to vanish). Consequently it is bounded by $|z_{*,h}|$, where $h$ is the highest nonzero digit. The lower block below $j$ is necessarily zero by divisibility and geometric summation as in the missing-repeat proof, so $h\ge j$. Moreover the lower terms below $h$ have absolute sum at most $(41^h-1)/40$, which proves that its highest digit is positive and
$$
 \frac{39}{40}41^h< k41^j<\frac{41}{40}41^h,
 \qquad
 N_h\le \frac{40}{39} kN_j .
 \tag{8}
$$
Thus the highest resonant level may be arbitrarily far, but its actual dimension is no more than a fixed factor times the repeat exponent times the anchor dimension.

The actual side magnitudes at different levels obey the uniform ratio
$$
 \frac{S_j}{S_h}\le C e^{Cd/N_j^2},
 \qquad h\ge j,
 \tag{9}
$$
by the same genuine orbit-by-orbit lower and upper ground modulus estimates in TRACE1233 section 1: the unstable multiplier of each geometric primitive is independent of dimension and the two trace moduli differ at most by $C e^{Cd/N_j^2+Cd/N_h^2}$. Summing this pointwise bound gives (9), including $d\gg N_j^2$; no finite-block constant or near-Heisenberg approximation is hidden here.

Use (3) at level $h$; in transition stages the target is just minus the known proper repeat subtotal, and in later stages the desired unitary trace has modulus at most $N_h$. In both cases $|t_h|\le N_h+C e^{Cd/N_h^2}$. By (8),(9),
$$
\begin{split}
 |\mathbb E Z_{j,k,J}(z_*)|
 &\le C |z_{*,h}| S_j\,e^{-(\ell_0-.0002)(k-1)d}\\
 &\le C(kN_j+d^2)e^{C'd/N_j^2}
                      e^{-(\ell_0-.0002)(k-1)d}.
\end{split}
 \tag{10}
$$
This bounds every resonant expectation, including $k=41^a$ and all the additional signed-digit resonances of the Riesz product (not just individual frequency coincidences). There is no cancellation claimed for those means.

For sufficiently large $n_0$, the explicit $e^{C'd/N_j^2}$ factors in (10) and $U_{j,k}$ are at most $e^{.0001(k-1)d}$, uniformly in $j,k,d$. The polynomial $d^2$ is bounded by $C e^{.0001(k-1)d}$ with an absolute constant because $k\ge2$. Hence combining (6),(10), with the weaker common exponent $\ell_0-.0008$, gives (A) at every active level, including transition periods. At $2\le k\le39$ the mean is exactly zero and the sharper original (3) is also retained by the optional simultaneous tests. In particular unmarked exponentially small two-lap and pure-square cancellations remain as in the companion theorem.

## 4. Inactive levels and the entire repeated-root group

For a period $d<q_N$ at a level not yet active in the induction, all primitive phase choices may already have been made at earlier levels; nevertheless the absolute rooted **ground** half-pressure partition sum is $\le C e^{Pd+Cd/N^2}\le CN$, uniformly in those periods. Small bounded periods are covered by enlarging the fixed constant. By the actual ground norm bound and transverse relative power bound,
$$
 \sum_{\gamma:d}d|\operatorname{Tr}T_{\gamma,N}^k|
     \le CN\,e^{-(\ell_0-.0002)(k-1)d}
$$
for all $k\ge2$. This gives (A) there without any probabilistic constraint and regardless of the shifted phases. Thus (A) holds at **every** $d$ and $N=41^n,n\ge n_0$.

For a character on $G_D$, decompose the entire sum of (B) into primitive periods $e\mid D$, use (A) at exponent $k=m/e$, and restrict the character to $G_e$ (it remains a character). Writing $c_*=\ell_0-.0008>0$, the resulting bound is
$$
 \sum_{e\mid D} C (m/e)N\,e^{-c_*(m-e)}
 \le C'(m/D)N\,e^{-c_*(m-D)} ,
$$
since $D/e\le1+(D-e)$ and $\sum_{u\ge0}(1+u)e^{-c_*u}<\infty$. Expand a general Wiener mark in characters and sum their absolute Fourier weights; restriction cannot increase that norm. Weakening $c_*$ to $\ell_0-.001$ proves (B) with constants independent of $N,m,D$.

At each period the stronger selection in sections 1--3 is available with the same uniform phase disk and preserves all previously used targets. Nothing in section 4 alters any earlier phase. It can therefore replace the original seed choice throughout the infinite induction, exactly fitting the newly chosen alternative finite spectra, with every stated property retained. Inactive-level prefix data remain actual already-assigned traces satisfying the upper envelope; they are not set to the original native short values. This is a fixed-action, infinite-tower, exact-polynomial obstruction retaining the full **numerical** W17 inequality; it does not retain the physical arithmetic equality that originally proves that bound.
