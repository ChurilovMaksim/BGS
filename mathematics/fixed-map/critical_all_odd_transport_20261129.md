# The critical \(N^{-5/3}\) scale excludes weak Sine₂ along every odd dimension sequence

For the original BGS map, on **any** odd sequence \(N\to\infty\) and for any fixed finite \(K\), the random-origin local laws at \(|\tau_N|\le K N^{-5/3}\) cannot converge weakly to Sine₂. The new case is several fixed distinct prime bases whose powers grow. In that branch the bare mean absolute discrepancy averaged over window lengths up to \(R\) grows at least as \((\log R)^{m/2}\) for \(m\ge2\) effective bases. The fourth-moment estimate controls the bare first absolute moment. Exact intensity then expresses it through bounded tests that weak convergence controls. This is a varying-coupling statement. The original fixed nonzero coupling remains open. [Fejér estimate and initial branches](fejer_all_odd_void_20261129.md) [One-base resonant proof](critical_prime_power_transport_20261129.md)

## Reduction to a signed mixture of aligned grids

Take any proposed weak Sine₂ subsequence. If the bare period \(r/N\to0\), take \(B=\lfloor N^{1/3}\rfloor\) and \(t=N\tau_N\) in the Fejér estimate. For \(r\ge2B\), multiplying its bound by \(r\) gives \(O_K(\sqrt{r/N}+(r/N)^{3/2})\). For \(r<2B\), direct telescoping costs \(O(r|t|)=O_K(N^{-1/3})\). Both make \(|\operatorname{Tr}U_N^r|/N\to1\). The modulus of the corresponding Fourier coefficient of the one-spacing count is \((|\operatorname{Tr}U_N^r|/N)|\operatorname{sinc}(\pi r/N)|\to1\). It is bounded by \(\mathbb E|C_1-1|=2\Pr(C_1=0)\); the resulting void lower limit of \(1/2\) contradicts Sine₂. Otherwise extract \(r/N\ge\beta>0\). Then Fejér gives a bounded mean physical-to-bare displacement. The number of distinct prime factors is bounded by the even CRT period bound. Extract again so each prime factor is either fixed with fixed exponent, fixed with exponent tending to infinity, or has prime base tending to infinity. The growing-base factors can be replaced by uniform local grid measures with absolute probability variation \(o(1)\). This costs \(o(1)\) in expected absolute count at each fixed unfolded length. Combine the fixed factors of bounded size into one factor, whose spectrum after rotation is a probability measure on roots of fixed order \(s_0\). Let \(s_N\) be the lcm of the return orders of the other factors (take an empty lcm as 1), so \(r/s_N\le s_0\). Write \(h_N=N/s_N\) and extract \(h_N\to h>0\). [CRT Weyl factorization](https://arxiv.org/abs/2411.05997)

For the growing-base comparison, at \(q=p^a\) let \(r_b\) be the local order at level \(b\) and \(s=r_a\). At nonzero time residues \(n\bmod s\), the Weyl fixed-label identity is
\[
|\operatorname{Tr}M_q^n|^2=1+\sum_{b<a}(p^{2b}-p^{2b-2})\mathbf1_{r_b\mid n},
\]
where the sum starts at \(b=1\). Indeed, the kernel of \(S^n-I\) has size \(p^{2b}\) at valuation \(b\), in both the inert and split cases. If \(m_j\) are multiplicities on the \(s\)-grid, Parseval and Cauchy–Schwarz give
\[
\sum_{j=0}^{s-1}|m_j/q-1/s|
\le\left[\frac{s}{q^2}\left(1+\sum_{b<a}\frac{p^{2b}}{r_b}\right)\right]^{1/2}
\le\left[\frac{1+1/p}{q}+\frac1{p-1}\right]^{1/2}.
\]
Here \(s/r_b\le p^{a-b}\) and \(s/q\le1+1/p\). The local Weil factors may use primitive additive characters scaled by CRT units: both their kernel formula and the bare grid hierarchy are unchanged. Explicitly, CRT identifies the position space with the tensor product of local position spaces and factors each Weyl operator with those local characters. The tensor product of exact local lifts is thus an implementer of the global Weyl action, so agrees with the global lift up to scalar by irreducibility. Spectral probability measures convolve and their variation errors add.

At each fixed base \(p_i\) with increasing exponent, the local normalized spectral measure is, up to a rotation, a sum of uniform grid measures on orders \(r_i/p_i^d\) with signed mass \(u_i\sigma_i^d p_i^{-d}\). Here \(\sigma_i=1\) for split bases, \(\sigma_i=-1\) for inert bases, and \(u_i=1-\sigma_i/p_i\). The formula holds through \(a_i-\kappa_i\) apart from a residual of absolute probability \(O_{p_i}(p_i^{-a_i})\). The split formula comes from permutation cycles, and the inert formula from restricting the full alternating nest of holes. Both include exceptional lifts. Scalar grid rotations add under convolution and can be absorbed into the uniform origin. [Prime-power signed grid formulas](critical_prime_power_transport_20261129.md)

When reducing the \(i\)-th local order by \(p_i^d\), the global grid order \(s_N\) drops only by \(p_i^{\min(d,b_{i,N})}\). Here \(b_{i,N}\) is the positive difference between the \(p_i\) valuation of its own order and the highest \(p_i\) valuation supplied by other factors. Reductions for distinct fixed bases affect different prime divisors. Thus the combined unshifted grids have periods \(h_N q_{\mathbf d,N}\) in unfolded units, with
\[
q_{\mathbf d,N}=\prod_i p_i^{\min(d_i,b_{i,N})},\qquad
a_{\mathbf d}=\prod_i u_i\sigma_i^{d_i}p_i^{-d_i}.
\]
We may sum all nonnegative \(\mathbf d\), freezing the periods at \(d_i=b_{i,N}\). The added geometric weights beyond the actual finite local description have total absolute probability \(o(1)\). The signed coefficient mass is bounded and sums to one. The bounded factor produces a fixed finite mixture of shifts by angles \(l/s_0\), equivalently shifts of \(x=\) unfolded origin divided by \(h_N\) by \(s_N l/s_0\). For each fixed length, every approximation error above is \(o(1)\) in expected absolute count under the common uniform origin, by the triangle inequality and exact mean hit probability for each phase.

Extract a subsequence so each \(b_{i,N}\) either tends to infinity or is fixed. Call the number of bases of the former type \(m\). Finite \(b_i\)'s may occur because a growing factor has supplied most of the corresponding local prime order. The proof below treats all cases including this absorption. If no fixed bases were present, only a uniformly weighted grid and finite shifts remain.

## Projection onto a common window of arithmetic lengths

For a fixed integer \(D\ge1\), let
\[
 M_D=\prod_{\rm unbounded\ }p_i^D\prod_{\rm bounded\ }p_i^{b_i}.
\]
For large \(N\), \(M_D\mid s_N\). Average the local count over \(L\) uniform in \([0,h_NM_D]\), independently of \(x\) uniform mod \(s_N\). For a grid of period \(q\) in grid units, the centered count is a difference of the sawtooth \(D_q(x)=\{x/q\}-1/2\) at its endpoints. Given \(x\bmod M_D\), the exact identity
\[
 \mathbb E[D_q(x-\delta)\mid x\bmod M_D]
 =\frac{g}{q}D_g(x-\delta),\quad g=\gcd(q,M_D),
\]
holds for every real shift \(\delta\), by averaging the equally spaced lifts mod \(q\). It also holds at the endpoint \(x+L/h_N\), conditional on \(L\). A probability mass \(a\) on a grid of order \(s_N/q\) has per-site point weight \(h_N q a\), so projection gives coefficient \(h_N g a\) for \(D_g\). Summing the weights is justified by first taking finite sums of **centered counts**. The expected absolute error in omitting weights of total absolute mass \(\eta\) is at most \(2\eta L\). This goes to zero at any fixed \(D\).

The conditional expected discrepancy is \(H_D(x)-H_D(x+L/h_N)\), up to choice of orientation, where \(H_D\) has period \(M_D\). It is a convex mixture over the bounded-factor shifts of a finite sum of sawteeth \(D_{q_{\mathbf e}}\) indexed by \(0\le e_i\le D\) for unbounded depths and \(0\le e_i\le b_i\) for fixed depths. Each coefficient is bounded uniformly in \(D,N\). Indeed grouping the weights by \(\min(d_i,D,b_i)\), a nonterminal coordinate gives \(u_i \sigma_i^{e_i}p_i^{-e_i}\), and a terminal coordinate gives the convergent signed geometric tail of that value. The multiplication by \(g=\prod p_i^{e_i}\) cancels the denominators. Because \(x\bmod M_D\) is uniform and \(L/h_N\) is independent uniform modulo \(M_D\), the two projected endpoints are independent uniform. By Jensen the mean absolute bare discrepancy is at least the expected absolute difference of these two independent \(H_D\) values, up to the already noted \(o(1)\) error.

## A lower second moment and a matching fourth-moment upper bound

Assume \(m\ge2\). Let \(k_*\) be the part of \(s_0\) prime to all the unbounded-depth bases. For each \(\mathbf i\) in the box \(1\le i_j\le D\) of those bases, set \(q_{\mathbf i}=\prod p_j^{i_j}\). The normalized circle Fourier mode \(n=(s_N/q_{\mathbf i})k_*\) is integral and divisible by \(s_0\) for sufficiently large \(N\) at fixed \(D\), since the valuations of \(s_N\) at these fixed bases tend to infinity. Therefore bounded-factor shifts contribute the multiplier one. The sawtooth coefficient at grid frequency \(k_*/q_{\mathbf i}\) sums over exactly the layers where \(q_{\mathbf i}\) divides their grid period. The coefficient before projection is, up to a common sign,
\[
 \frac{h_N q_{\mathbf i}}{2\pi i k_*}
 \sum_{\mathbf d:\ q_{\mathbf i}\mid q_{\mathbf d,N}} a_{\mathbf d}
 =\frac{h_N}{2\pi i k_*}\prod_{j\ {\rm unbounded}}\sigma_j^{i_j}.
\]
The equality is a geometric sum in each coordinate, using \(u_j=1-\sigma_j/p_j\); all fixed-depth coordinates sum to one. The conditioning does not change this coefficient because the frequency has denominator dividing \(M_D\). The \(D^m\) frequencies are distinct, so Parseval gives \(\|H_D\|_2^2\ge cD^m\). Each \(H_D\) has mean zero.

For the upper fourth moment, condition on the fractional part of \(x\), and write its integer part mod \(M_D\) in CRT prime digits. Use independent digit filtrations for the primes. For each prime the level-zero projection averages all its digits. Keeping the first \(i_j\) low digits in every coordinate, with fractional part fixed, is the same conditioning as reduction of \(x\) modulo \(\prod_j p_j^{i_j}\). Thus the preceding projection identity applies separately to every term in the expansion of a mixed difference. Let \(\Delta_{\mathbf i}\) be the product of differences of consecutive conditional expectations in each coordinate, including level zero. It vanishes on \(D_{q_{\mathbf e}}(x-\delta)\) unless \(\mathbf e\ge\mathbf i\). In the surviving case its sup norm is at most \(2^{m_{\rm total}}\prod_j p_j^{i_j-e_j}\), by the same averaging identity. Thus every mixed block of \(H_D\) is uniformly bounded since its input coefficients are bounded and these attenuations sum geometrically. This bound is independent of the shift and of the fractional part.

For a scalar martingale difference sum, \(\|\sum_j d_j\|_4\le 4(\sum_j\|d_j\|_4^2)^{1/2}\), also with an initial measurable term. To see this, expand the fourth moment of each partial increment, using the vanishing conditional first moment. Conditional Jensen bounds the \(L^4\) norm of each partial sum by \(A\), that of the final sum. With \(B^2=\sum\|d_j\|_4^2\) including the initial term, the resulting upper bound for \(A^4\) is \(6A^2B^2+4AB^3+B^4\), which gives \(A\le4B\). Apply this inequality one coordinate at a time, viewing the other coordinates and the fractional part as initially exposed. The CRT independence verifies the martingale difference condition in that filtration. Iteration gives
\[
 \|H_D\|_4\le C(D+1)^{m/2}.
\]
The bounded-depth coordinate factors only change \(C\). The same estimates hold for \(Z=H_D(X)-H_D(Y)\) with independent uniform endpoints, since \(\|Z\|_2^2=2\|H_D\|_2^2\) and \(\|Z\|_4\le2\|H_D\|_4\). Hölder gives \(\mathbb E|Z|\ge\|Z\|_2^3/\|Z\|_4^2\ge c'D^{m/2}\). 

## Weak-limit comparison and the remaining base counts

The physical-to-bare matching changes expected absolute centered count by a bounded constant uniform in the chosen length. For each fixed \(D\), let dimension increase first. Replacing \(h_N\) by \(h\) in the uniform length draw costs \(o(1)\) in expected centered discrepancy, by exact intensity and the symmetric difference of nested windows. Under weak Sine₂ at the proposed dimensions, the identity \(\mathbb E|C_L-L|=2\mathbb E(L-C_L)_+\) and a bounded length average pass the physical mean discrepancy to Sine₂. Its averaged value is \(O(\sqrt{\log(2+hM_D)})=O(\sqrt D)\) by the sine-kernel variance formula and Cauchy–Schwarz. This contradicts the \(c'D^{m/2}\) bare lower bound as \(D\to\infty\) for \(m\ge2\). The identity with the bounded negative part prevents rare crowded windows from distorting the argument. [Determinantal Bernoulli count theorem](https://arxiv.org/abs/math/0503110)

If \(m=1\), use the resonant length \(h_N M_D\) instead of averaging. Every layer whose depth at the unbounded base is at most \(D\) counts exactly its mean, at any shift. The remaining total probability variation is \(O(p^{-D})\), and the length grows like \(p^D\), so the bare mean discrepancy is uniformly bounded. The Sine₂ mean discrepancy along those fixed lengths diverges. If \(m=0\), the approximating spectrum is a fixed finite signed mixture of weighted grids with bounded spacings and total coefficients. Its count discrepancy is uniformly bounded in length. These cases exhaust the subsequence classification. A sufficiently large fixed \(D\) and the bounded negative-part average furnish an actual weak-law obstruction in each branch.

## Good-prime exact-Weyl class

The same all-dimension argument extends from the literal Pell matrix to any fixed hyperbolic \(S\in\mathrm{SL}_2(\mathbb Z)\) at odd sizes coprime to its discriminant, with exact periodic Weyl covariance. Let \(c_v\) be fixed Fourier coefficients of the Hermitian kick, and suppose \(\sum_{v\ne0}|c_v|\max(1,\gcd(v_1,v_2))<\infty\). Over each good prime the two eigenvalues are reciprocal in a split or unramified algebra. Hence both eigenline divisibilities of \(S^n-I\) agree, or \(S^n-I\) is multiplication by a scalar \(p\)-power times a unit in the nonsplit algebra. The fixed-label trace and orbit length conclusions are identical. Good split powers give the position permutation, and inert powers give the simple full torus and nested hole recursion. [Fixed-base argument](critical_prime_power_transport_20261129.md)

For the uniform Fejér estimate at arbitrary odd good \(N\), a literal nonzero label with content \(g\) can lose at most \(g\prod_{p\mid g}(1+1/p)\le g^2\) in its global order relative to the matrix order. At each prime only the valuation to which the label is divisible can be lost, except a completely vanished label may also lose the residual factor \(1+1/p\). Thus the sum of the local losses' square-root penalties is bounded by the stated weighted Fourier mass. Triangle over labels gives the same \(O(r^{-1/2})\) normalized Hilbert–Schmidt bound for each conjugation character projection, and unweighted absolute summability gives the operator-norm bound. This works for aliases and absolutely convergent expansions. The scalar coefficient can be dropped. Each local order divides \((p-1)p^{a-1}\) in the split case and \((p+1)p^{a-1}\) in the inert case. Their even upper multiples imply \(r/N\le 2\prod_{p\mid N}(1+1/p)/2\), regardless of the parity of an actual local order. This is enough for the bounded-factor-count and short/long order split; all grid projection steps survive without change. Consequently the class also excludes weak Sine₂ at the entire \(|\tau_N|=O(N^{-5/3})\) scale on odd good dimensions. This is a statement about the Sine₂ candidate and does not assert a symmetry class for every map. [Exact factorization background](https://arxiv.org/abs/2411.05997)

In particular, for each fixed multiplier \(K\), a weak neighborhood of Sine₂ is avoided uniformly over sufficiently large odd dimensions and all \(\tau_N\) in this envelope. Otherwise a diagonal selection of dimensions and couplings in successively shrinking neighborhoods would converge to Sine₂, contradicting the theorem. This neighborhood consequence does not supply a single explicit numerical finite test uniform in \(K\).

The analytic proof above is not a Lean formalization. Neither the exact critical exponent nor the positive crossover scale is asserted to be optimal.

