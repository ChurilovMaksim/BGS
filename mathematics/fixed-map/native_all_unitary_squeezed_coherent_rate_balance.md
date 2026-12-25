# Native all-unitary squeezed coherent rate balance and moderate aspect budget

**Registry:** BGS-TRACE-1434.

## Rate balance of the actual all-unitary coherent kernels {#subsec:native-all-unitary-squeezed-rate-balance}

The linearly rate-separated FUP excludes a genuine sector of general hard-aperture near-vectors. For the special doubled vectors of unitary matrices, however, this sector has quantitatively small frame mass, by the exact marginal constraints. We also obtain a subpower upper budget on the aspect ratios over the full actual squeezed stops.

Use the preceding actual variable squeezed frames in either signed direction. Take the coarse product cells to be products of the fixed-type one-body coarse cells, with bounded overlap also on their enlargements. Each leg in a product cell uses one of two prescribed squeeze exponents and the tangent chart of its corresponding one-body cell. For a fixed squeeze type the one-body version of the positive coarse frame upper bound gives $$\left\|N^{-1}\sum_{(I,x)\ \text{in that one-body frame}}
       |p_{I,x}\rangle\langle p_{I,x}|\right\|\le C.$$ This is exactly the earlier Gaussian packet-tail and positive anti-Wick upper proof in dimension two, using the full Weyl mesh tight frame in each cell; it holds for subfamilies and the union of the two squeeze types, with a fixed constant.

For a physical unitary $V$, put $v_V=N^{-1/2}\operatorname{vec}(V)$ in Euclidean Hilbert--Schmidt convention. Then with the consistent second-shore conjugate packet, $$|\langle v_V,p_{I,x}\otimes\overline{p_{J,y}}\rangle|^2
                    =N^{-1}|\langle p_{I,x},V p_{J,y}\rangle|^2.$$ The product frame weight is $N^{-2}$. Fix a first-leg cell, mesh center and squeeze type; the admitted second-leg packets for the actual product-cell assignments form a subfamily of the union of the two one-body squeeze frames. Hence their total weighted coefficient mass is at most $$N^{-3}\sum_{(J,y,\mathrm{type})}|\langle V^*p_{I,x},p_{J,y}\rangle|^2
                        \le C N^{-2}$$ by unitarity and the one-body Bessel bound. The other shore is identical. Every physical mesh center belongs to only a bounded number of enlarged cells and the two types. Thus each marginal on mesh centers is dominated by a fixed multiple of the uniform mesh, for every unitary $V$ and every assignment of the designated legs. Total product-frame mass is bounded above and below by the previous frame theorem.

::: theorem
[]{#thm:native-all-unitary-linear-rate-balance label="thm:native-all-unitary-linear-rate-balance"} For a fixed strict positive separation rate $c$, the frame mass of same-fast directional rate-good indices through their stopped intervals in the earlier fixed-rate FUP theorem is $O(N^{-\gamma})$ for some fixed $\gamma>0$, uniformly over all unitary $V$ and all coarse-cell assignments. In particular the same holds at every actual clock $V=U_N^m$.
:::

::: proof
*Proof.* Choose a fixed small $a>0$ so $n=\lfloor a\log N\rfloor$ is below every primary stop and above the fixed minimum date for large $N$. Rate-good entails $\log b_n-\log a_n\ge cn$. Both one-body log expansion sums in a given signed direction have the same physical area Lyapunov average $n\chi$; use the established Gibbs large deviation for the Hölder log multiplier (a fixed bounded endpoint normalization coboundary does not affect it). Each probability of deviation by at least $cn/3$ from its common mean is at most $Ce^{-c_1n}$. The mesh version follows by equal-area nearest-cell coupling: with Hölder exponent $b>0$ and uniform derivative rate $\Lambda$, choose also $a\log\Lambda<1/2$; the difference of the sums under the coupling is then $O(nN^{-b/2})$. Apply the continuum large deviation at half the threshold. If both sums lie within $cn/3$ of their mean, neither possible choice of fast leg has the required difference. Thus the rate-good frame indices belong to a union of two marginal exceptional sets, bounded by the exact marginal domination above. Restricting further to surviving indices only decreases the mass. ◻
:::

::: theorem
[]{#thm:native-all-unitary-moderate-aspect label="thm:native-all-unitary-moderate-aspect"} Fix $p>0$. For the actual squeezed primary stops with exponents $\sigma_\pm<2/3$, or the subpower-modified stops subsequently used, there is a constant $C_p$ such that outside total frame mass $O_p((\log N)^{-p})$ every signed product center satisfies, for its full actual stop interval, $$\exp[-C_p\sqrt{\log N\log\log(3N)}]
      \ \le\ a_n^\pm/b_n^\pm\ \le\
 \exp[C_p\sqrt{\log N\log\log(3N)}].$$ The bound is uniform for every unitary $V$ and all admitted frame assignments. Fixed additional endpoint horizons are allowed.
:::

::: proof
*Proof.* The chart multipliers satisfy $5<\lambda_x<7$, with uniform frame changes. Therefore the signed primary stop with exponent $\sigma$, plus the fixed horizon, is at most $L\le(\sigma/\log5)\log N+O(1)$, and physical Lipschitz constants through that interval are at most $C7^L$. Since $(2/3)\log7/\log5<1$, the mesh-area log-multiplier sum error is uniformly $o(1)$ through the entire interval. For a subpower-modified threshold, use the same bound with any fixed slightly increased $\sigma<2/3$ for all sufficiently large $N$. Take a common $L=O(\log N)$ for both directions.

For the fixed centered Hölder log multiplier $f$, the usual bounded-distortion Gibbs Bowen-ball summation for the tilted potential and analytic pressure give uniformly for $|t|\le t_0$ $$\int e^{t S_nf}\,d\mathrm{area}
 \le C\exp(n[P(\psi+t f)-P(\psi)])
 \le C\exp(C_1nt^2).$$ Use the respective signed observable; centering makes the pressure derivative zero. The first bound is the same Gibbs partition-sum estimate used in the Lyapunov large-deviation proof, with constants uniform on a fixed compact tilt interval. Chernoff with both signs and $t$ of size $\min(t_0/2,u/(2C_1n))$ yields $\Pr(|S_nf|>u)\le C\exp[-c\min(u^2/n,u)]$. Take $u=C_p'\sqrt{L\log(2+L)}$, sum over $1\le n\le L$, and choose $C_p'$ sufficiently large. The probability is $O_p(L^{-p})$. The mesh coupling error $o(1)$ preserves the estimate at a fixed increased threshold. Apply the bounded frame marginal domination for the two legs and two signed directions, and subtract their log expansions, obtaining the stated ratio bounds. ◻
:::

These statements explain why fixed positive linear rate separation has negligible mass on actual vectorized unitary powers, despite being useful for general near-vectors of hard compressions. The fixed-translation source-area Lyapunov contrast concerns a different law with a translated second marginal, and hence does not conflict with this result. The moderate bound supplies an actual subpower aspect budget, not a fixed aspect bound or a lower bound on the fluctuations. It does not settle the reference product-aspect cancellation sector or the scalar diagonal return, and neither statement bounds the full positive Planck Abel mass.
