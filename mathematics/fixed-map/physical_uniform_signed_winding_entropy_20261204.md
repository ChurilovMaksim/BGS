# Uniform signed displacement decay from packet packing and entropy

Analytic fixed-map result, 4 December 2026. At literal fixed \(\tau=10^{-80}\), every odd \(N\) and fixed compact Heisenberg band \(aN\le m\le bN\), uniformly for all nonzero \(v\in F_m=\mathrm{Fix}(L^m)\):
\[
 |A(v)|=\left|\sum_x\beta_{N,m}(x+v)\overline{\beta_{N,m}(x)}\right|
 \ll_{\tau,a,b}\frac{\log(2N)}{\sqrt N}.
\]
The bound also applies to distinct primitive orbit roots after removing repeats and same-cycle roots, with exponentially small error per direction. No endpoint hypothesis, exceptional-dimension deletion or shrinking \(\tau\) is used. It is only pointwise uniform and cannot be summed over the exponentially many displacement labels. It does NOT prove the \(O(N^{-1-\eta})\) target or the full pair law.

## 1. Uniform inputs and entropy inequality
The exact fixed-map Bloch identity and diagonal comparison give \(T_\xi=\sum_x\beta(x)\overline{\xi(x)}\) with \(|T_\xi|\le N\) on the entire dual group and \(H_2=\sum|\beta|^2\asymp1\) on the band. See [physical dense winding proof](physical_dense_winding_mass_and_sign_20261202.md), §§1 and final Fourier-cap derivation. Then \(d\mu=|T_\xi|^2/H_2\,d\lambda_{\rm Haar}\) is a probability with density \(\le CN^2\) by finite Plancherel, and \(A(v)/H_2=\mathbb E_\mu\xi(v)\) in our convention. Also the independently audited fixed-pin separated-time estimate gives \(W(v)=\sum|\beta(x+v)\beta(x)|\le Ce^{-c_\tau\sigma(v)}\) where \(\sigma\) counts the nonzero centered winding digits; see [arithmetic radical suppression, §1](physical_arithmetic_radical_suppression_20261204.md).

For a dissociated set \(\{v_1,\ldots,v_n\}\) (no nontrivial \(\{-1,0,1\}\) relation), put \(a_i=\mathbb E_\mu\xi(v_i)\) and \(R(\xi)=\prod_i(1+X_i)\), \(X_i=\frac12\operatorname{Re}(\overline{a_i}\xi(v_i))\). Expansion and dissociation show that \(\mathbb E_{\lambda_{\rm Haar}}R=1\). Relative entropy bounds \(\mathbb E_\mu\log R\le D(\mu\|\lambda_{\rm Haar})\) by Jensen under \(\mu\) (restrict to its support); the latter is \(\le\log(CN^2)\). Since \(|X_i|\le1/2\), \(\log(1+X_i)\ge X_i-X_i^2\), and \(\mathbb E_\mu(X_i-X_i^2)\ge |a_i|^2/4\). Therefore \(\sum_i|A(v_i)|^2\ll\log(2N)\). This elementary level-one inequality does not need the higher-order hypercontractive argument.

## 2. Weighted placement of a whole displacement packet
For \(v\ne0\) let \(u_j\) be its unique centered periodic lift, \(d_j=u_{j+1}-Lu_j\) its digits, \(k=\sigma(v)\ge1\). Some anchor \(j_*\) has torus distance \(\|L^{j_*}v\|_{\mathbb T^2,\infty}\ge1/8\): any nonzero digit forces at least one endpoint to have that distance, since \(\|L\|_\infty=7\). The stable/unstable Green kernel gives a nonnegative envelope of the form
\[
 b(j)=C_L\sum_{\ell:d_\ell\ne0}
       \sum_{h\in\mathbb Z}\lambda^{-|j-\ell+hm|}
\]
with \(\|u_j\|_\infty\le b(j)\), and \(\sum_{j=0}^{m-1}b(j)\le C'_L k\). Indices shifted by one are covered by the fixed constant. This is obtained by the two convergent geometric sums for the unique real periodic solution and the uniform digit bound; it uses actual centered lifts. This estimate does not depend on the location of support sites.

Select a random subset of shifts \(r\in\mathbb Z/m\mathbb Z\) with independent probability \(\eta=\epsilon_0/(k+1)\), choosing \(\epsilon_0>0\) an absolute sufficiently small constant. For a selected shift \(r\), its anchor is the time \(j_*-r\) on the orbit of \(L^r v\). The expected incoming sum, conditional on \(r\) being selected, is
\[
 \mathbb{E}\sum_{s\ne r,\ s\ {\rm selected}} b(j_*+s-r)
 \le \eta C'_L k \le 1/64.
\]
Delete any selected shift whose incoming sum exceeds \(1/32\). Markov's inequality and expectation give a choice retaining at least \(\eta m/2\) shifts; if this bound is below 1 a singleton is available. The retained set keeps the incoming bound because weights are nonnegative. Any nontrivial signed combination of the corresponding cyclic translates is nonzero: take an anchor of a term with coefficient \(+1\) or \(-1\), where its torus distance is at least \(1/8\); the simultaneous lift sum of all other terms has norm at most \(1/32\). In particular all these translates are distinct, even if v originally has a shorter period. They are a dissociated set of size \(\gg m/(k+1)\). Exact cyclic invariance of the \(\beta\) makes their \(A\)'s equal, so the entropy result yields \(|A(v)|\ll\sqrt{(k+1)\log(2N)/m}\). Combining it with \(|A(v)|\le Ce^{-c_\tau k}\), split at \(k=C_\tau\log(2N)\), and obtain the asserted \(O_\tau(\log(2N)/\sqrt N)\).

For primitive/off-same-cycle use the public exact modulus bound and map close to \(L\) to get \(|\beta|\ll e^{-(\log\lambda-\epsilon)m/2}\) with fixed \(\epsilon<\log\lambda/2\). The roots on proper periods number \(O(m\lambda^{m/2})\), as do same-orbit roots for each \(v\ne0\): solve \((L^j-I)x=v\) for \(0<j<m\), whose solution cosets have cardinal \(|F_{\gcd(j,m)}|\), then sum over \(j\). Their removed product modulus is \(O(m e^{-c m})\). Same reasoning applies to a fixed polynomial count of one-impulse graph witnessing root alignments, except when the direction belongs to the cyclically shifted marked mask itself.

## 3. Absolute mass and the graph complement

The periodic Green kernel also gives, for \(0<\alpha\le1\),
\[
 \sum_{j\,\bmod m}\|u_j\|_\infty^\alpha\le C_\alpha\sigma(v)
\]
by subadditivity of the power \(\alpha\) and summing the kernel to that power.
For the fixed Hölder half-unstable potential \(g\) in the physical modulus comparison, this bounds
\(|S_mg(x+v)-S_mg(x)|\) by \(C_g\sigma(v)\). Therefore the distinct-primitive absolute overlap is at least \(c e^{-C_g\sigma(v)}\), since the allowed base roots retain \(H_2-O(m e^{-cm})\) squared mass. Together with the upper affinity bound, absolute overlap tends to zero if and only if the support tends to infinity, along any sequence of nonzero displacements in the stated bands. This lower estimate does not apply to the signed overlap.

For the [full geometric one-impulse graph](physical_one_impulse_interblock_balance_20261203.md), take a displacement \(v\) outside the cyclic shifts of its two oriented marked impulses. A witness at marks \(a,b\) and marked displacement \(w\) requires
\((L^a-L^b)x=w-L^b v\). If \(a=b\), the choice of \(v\) rules it out. Otherwise solutions in \(F_m\) lie in a coset of \(F_{\gcd(a-b,m)}\), hence number \(O(\lambda^{m/2})\). The polynomial count of witnesses and the uniform physical modulus bound make the removal exponentially small for each remaining displacement. This does not assign a value to the full one-impulse graph or to the external signed remainder.

## 4. Explicit separated impulses with sharper signed bounds

Set \(e=(0,1)^{\mathsf T}\), and write \(t_i=L^{-i}(I-L^m)^{-1}e\)
in the label torus. This convention agrees with the graph's marked
displacement modulo an integer vector, since
\((I-L^m)^{-1}e=(S^m-I)^{-1}e+e\).
A signed pulse at output time \(i\) produces the lift
\(\sum_{\ell\in\mathbb Z}G(j-i-\ell m)e\) at time \(j\), with
\(G(n)=L^nP_s\) for \(n\ge0\), \(G(n)=-L^nP_u\) for \(n<0\);
the minus pulse reverses the sign. Sum these lifts for a set of
pulses with cyclic spacing at least 8. For the two projections,
\(P_s e=(1/\sqrt2,1/2)^{\mathsf T}\) and
\(P_u e=(-1/\sqrt2,1/2)^{\mathsf T}\).
The other pulses and periods at an active center contribute at
most \(2\lambda^{-8}/(1-\lambda^{-8})\) in supremum norm. The
centered torus norm is consequently \(>0.49\), and the sign of
the centered first coordinate is opposite to the pulse sign.
At an idle time the raw lift norm is at most
\(\sqrt2\lambda^{-1}/(1-\lambda^{-8})<0.25\), summing geometric
tails from the first pulse on each side. Thus the threshold
\(0.3\) determines the signed pulse configuration without
restricting the support to a prescribed grid. In particular any
fixed list of spaced impulse labels is dissociated, and distinct
signed subsets of it have distinct sums.

For \(k\) occupied sites the largest cyclic gap \(d\) is at least
\(m/k\). At its midpoint the lift norm is at most
\(3\lambda^{-\lfloor d/2\rfloor}\) by the same two geometric
tails. Its nonzero torus point has norm at least \(1/H\) if its
order is \(H\), so \(H\ge\lambda^{\lfloor d/2\rfloor}/3\).
For \(k\) fixed these directions have exponential order. Green
subadditivity for their pulse forcing gives
\(\sum_j\|L^jv\|_{\mathbb T^2,\infty}^{\alpha}\le Ck\).
The resulting absolute overlap is bounded below by \(c_k>0\)
even after the primitive and graph excisions of §3, for \(k\ge2\):
pulse recovery rules out the excluded marked directions.
For fixed \(k\), the number of these signed directions is
\(\asymp_k m^k\).

### Boolean Riesz transfer, all k
On any dissociated list t_i, for each α∈T^n define a density on uniform Boolean coordinates s_i∈{−1,1}:
\[
 f_\alpha(s)=\int\prod_i [1+s_i\Re(e^{i\alpha_i}\chi(t_i))]\,d\mu(\chi).
\]
Its mean is 1, positivity is pointwise, and its supremum is ≤M since the corresponding product has Haar integral 1 by dissociation. By the Boolean noise hypercontractive inequality \(\|T_\rho f\|_2\le\|f\|_{1+\rho^2}\), \(0<\rho\le1\) (e.g. R. O'Donnell, CMU, Lecture 16, https://www.cs.cmu.edu/~odonnell/boolean-analysis/lecture16.pdf), Parseval gives
\[
 \sum_{|J|=k}|\widehat f_\alpha(J)|^2
 \le \rho^{-2k} M^{2\rho^2/(1+\rho^2)}
 \le (2e\log M/k)^k,\quad 1\le k\le2\log M,
\]
taking \(\rho^2=k/(2\log M)\). The coefficient at J equals the μ-mean of the product of those real parts. Integration of its squared modulus in the independent phases α extracts \(4^{-k}\sum_{\epsilon\in\{\pm1\}^J}|\widehat\mu(\sum_{i\in J}\epsilon_i t_i)|^2\) by ordinary circle orthogonality. Consequently the sum of \(|A|^2\) over all these signed k-fold distinct subsets is ≤H₂²(8e log M/k)^k. This is a fixed physical model inequality, not a random-phase hypothesis.

It holds with a constant C_R^k times this bound on the ENTIRE family of cyclically R-spaced k-subsets of the m possible times: take independent Bernoulli selectors of probability p (e.g. 1/(2R)) and keep only those selected sites with no other selected sites at distance <R. Every fixed R-spaced k-set survives with probability ≥[p(1−p)^{2(R−1)}]^k. Each resulting selected list is dissociated. Average the previous inequality over selectors. Therefore for fixed k and all actual odd N the RMS over these individually identifiable, high-denominator directions is \(O_k((\log(2N)/m)^{k/2})\); this rate persists after the exponentially small per-v graph/primitive removals. Their finite-variable relative signed retention is at most that rate up to constants since each unsigned W_pr(v)≥c_k. For k≥3, all but \(O_{k,\eta}((\log N)^k N^{2+2\eta-k})\) FRACTION of directions have critical individual bound \(|A_{\rm pr}(v)|\le N^{-1-\eta}\), for any fixed \(0<\eta<k/2-1\). The bound does not cover every lag pattern, and does not estimate the full signed sum over all directions.

## Finite exact replay and scope

Run the [BigInt replay](../../computations/verification/replay_physical_uniform_signed_winding_20261204.js) with Node.js. It separately checks 480 forced winding packets and 1,681,038 signed subset nonrelations in finite anchor packs; 4,354 integer signed pulse words and 222,624 time/label presence tests; and 26 Boolean coefficient-decoding identities and 1,580 Haar normalizations on finite groups. These check arithmetic interfaces only, not the physical Gibbs inputs, hypercontractivity, or the limit. No Lean certificate is claimed. TRACE-005 and the full pair law are open.
