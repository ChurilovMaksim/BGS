# Complete interior–boundary law for deterministic mixtures of correlated CUE reciprocal poles

This companion sharpens the mean-one boundary-escape theorem to an equivalence and to the full weak limit of the *random measures themselves*. It allows any fixed number \(L\ge1\) of distinct, repeated or colliding reciprocal poles with arbitrary prescribed joint mixing. All eigenangles here are Haar \(U(N)\), not the prescribed native map; the mixture is deterministic and is not chosen after seeing \(U_N\).

Let \(\mathbb D=\{|z|<1\}\), \(K=\overline{\mathbb D}^{\,L}\), \(O=\mathbb D^{\,L}\), \(F_N(z)=\det(I-zU_N)^{-1}\). For \(w=(w_1,\ldots,w_L)\in O\) define the real positive factor
\[
 D(w)=\prod_{a,b=1}^L (1-w_a\bar w_b)
   =\prod_a(1-|w_a|^2)\prod_{a<b}|1-w_a\bar w_b|^2,\qquad
 J_N(w)=D(w)\prod_{a=1}^L|F_N(w_a)|^2 .
\]
For arbitrary deterministic probabilities \(\mu_N\) on \(O\), regard \(J_N\,d\mu_N\) as random finite measures on the compact set \(K\), assigning zero mass outside \(O\). Let \(G_k\) be independent centered proper complex normals of variance \(k\) and define on \(\mathbb D\)
\[
 \Phi(z)=\exp\!\left(\sum_{k\ge1}G_k z^k/k\right).
\]
If \(\mu_N\Rightarrow\mu\) on \(K\), with no continuity/atom restrictions, then
\[
 \boxed{\quad J_N\,d\mu_N\ \Longrightarrow\
 {\bf1}_{O}(w)\,D(w)\prod_{a=1}^L|\Phi(w_a)|^2\,d\mu(w)\quad}        \tag{I}
\]
in the weak topology of finite measures. The expression on the right is defined only inside \(O\), and is assigned **zero** on \(K\setminus O\); no product \(0\cdot\infty\) at a boundary root is intended. Joint convergence with the analytic field \(F_N\) on compact subdiscs (to \(\Phi\)) also holds. In particular every \(N\ge L\) has expected total mass one, but the expected limiting mass is exactly \(\mu(O)\). It is almost surely strictly positive if and only if \(\mu(O)>0\). For general sequences, without assuming convergence of \(\mu_N\), this gives the exact equivalence
\[
 \int J_N\,d\mu_N\ \longrightarrow0\text{ in probability}
 \quad\Longleftrightarrow\quad
 \mu_N\{\max_a|w_a|\le r_0\}\longrightarrow0\quad(0\le r_0<1).      \tag{II}
\]
For a repeated pole \(w_1=\cdots=w_L=z\), \(D(w)=(1-|z|^2)^{L^2}\), recovering the single-power theorem and also classifying mixtures that retain a nonzero interior part. No rate or angular separation is required.

## Exact correlated-pole trace tilt

Write \(P_k=\operatorname{Tr}U_N^k\). The companion's fixed-\(z\) proof applies with the \(L\) factors evaluated at *different* \(w_a\). Specifically for holomorphic trace polynomials \(f,g\) of weighted degrees at most \(d\), at every \(N\ge L+d\),
\[
 \mathbb E[J_N(w)f(P)\overline{g(P)}]
 =\mathbb E\!\left[f\!\left(G_k+\sum_{a=1}^L\bar w_a^k\right)
          \overline{g\!\left(G_k+\sum_{a=1}^L\bar w_a^k\right)}\right].           \tag{III}
\]
Indeed each coefficient before evaluation is a product of \(L\) one-row characters times the polynomial. Its Schur length is at most \(L+d\), regardless of the vector of powers chosen, by Pieri; stable character inner products equal Gaussian power-sum inner products. More generally \(d\) can be replaced in the dimension condition by the maximum Schur *length* of the two test polynomials, with no bound on their weights. Taylor expansions converge in \(L^2\) by comparison on strictly larger compact polydiscs; equivalently the product of the finitely many Gaussian analytic exponentials has bounded second moment on each larger compact polydisc. Gaussian completion of squares yields the mean shift shown and the factor \(\exp(-\sum_{k\ge1}|\sum_a w_a^k|^2/k)=D(w)\). This proves (III), including \(\mathbb E J_N(w)=1\) for \(N\ge L\). Likewise for \(N\ge 2L\), duplicating the poles gives
\[
 \mathbb E J_N(w)^2=D(w)^{-2};
\]
this is uniformly bounded on \(\{\max_a|w_a|\le r_0\}\). Thus an elementary direct proof of necessity in (II) is available: if the compact mass is at least \(c>0\) on a subsequence, its restricted \(J_N\)-mass has expectation at least \(c\) and bounded second moment; Cauchy–Schwarz gives a positive lower bound for its probability of exceeding \(c/2\).

## Escape of any pole and all mixed boundary configurations

Let \(\nu_N\) be deterministic probabilities on \(O\) all of whose weak subsequential limits on \(K\) live on \(K\setminus O\). Along any convergent subsequence write \(\nu\) for its limit. By (III), the finite trace vectors under the weighting \(\int J_N\,d\nu_N\) converge to \(G_k+\sum_a\bar w_a^k\), for \(w\sim\nu\) independent of \(G\). This follows by the same moment method as for a repeated pole, since all means are bounded by \(L\). Under Haar the limiting vector is \(G\). These laws are separated by the identical bounded continuous finite-cylinder argument of the preceding companion: given any fixed boundary tuple, choose the first coordinate \(w_b=e^{it_*}\) on the unit circle. Its contribution to the mean of \(X_M(t_*)=\sum_{k\le M}\Re(e^{ikt_*}P_k)/k\) is \(H_M=\sum_{k\le M}1/k\). Every further coordinate equal to \(w_b\) contributes another \(H_M\). All others contribute a convergent real series (absolute convergence when interior; Dirichlet's geometric-sum test for a different boundary angle). The drift at that angle is therefore \(m H_M+O_w(1)\), \(m\ge1\). No uniformity of the constant over close but distinct tuples is needed: the separating event has conditional probability one for *each* boundary tuple, hence also for the mixture by Fubini. The null unweighted event is a statement on \(\sup_t X_M(t)\), so it need not know which \(t_*\) was chosen. The cutoff argument using finitely many modes then proves \(\int J_N\,d\nu_N\to0\) in probability. For deterministic subprobabilities of uniformly bounded mass the same holds whenever their normalized masses approach the boundary, or their total masses vanish (use Markov and the exact mean).

## Interior compactness and splitting of arbitrary mixtures

On \(\mathbb D\), \(F_N\Rightarrow\Phi\) as analytic functions with the topology of convergence uniformly on compact sets. Here is a direct proof. Cauchy's circle integral on a larger radius \(R<1\) bounds \(\sup_{|z|\le r}|F_N(z)|\) by \(C_{r,R}\int |F_N(Re^{it})|\,dt/(2\pi)\) for every \(r<R\). Its expectation is uniformly bounded by the \(q=1\) normalization \(\mathbb E|F_N(Re^{it})|^2=(1-R^2)^{-1}\). Cauchy and a diagonal compact-exhaustion argument give normal-family tightness in law. Each finite Taylor prefix is a fixed polynomial of finitely many \(P_k\), whose joint limits are the \(G_k\). The analytic identity for the coefficients of the exponential and uniqueness from all Taylor coefficients identify the only subsequential law as \(\Phi\).

Put \(v(w)=\max_a|w_a|\) and \(c=\mu\{v=1\}\). Choose increasing \(r_j\uparrow1\) at continuity levels of the pushforward of \(\mu\) by \(v\). Then \(\mu_N\{v>r_j\}\to\mu\{v>r_j\}\) for each fixed \(j\) and \(\mu\{v>r_j\}\to c\). By taking \(j=j(N)\to\infty\) sufficiently slowly we get \(r_N^*=r_{j(N)}\to1\) with \(\mu_N\{v>r_N^*\}\to c\). The part of \(J_N\,d\mu_N\) beyond \(r_N^*\) has total mass tending to zero in probability by the preceding boundary result if \(c>0\) (normalize by its deterministic mass), and by Markov if \(c=0\). This part can be discarded jointly from every bounded test.

The remaining deterministic subprobabilities \(\mu_N|_{\{v\le r_N^*\}}\) converge weakly on \(K\) to \(\mu|_O\): compactly supported continuous tests inside \(O\) give the prescribed limits; the total masses converge to \(\mu(O)\), ruling out any additional mass on the boundary. They are thus uniformly tight away from \(K\setminus O\) asymptotically. On every fixed compact subdisc product, the map \(F\mapsto D(w)\prod_a|F(w_a)|^2\) is continuous into the uniform topology on that product. Multiplication against a continuous interior cutoff and integration against these deterministic measures therefore converge jointly in law with \(F_N\) to the same integrals with \(\Phi\) and \(\mu|_O\). The removed interior tails cost in expectation at most their deterministic masses, by \(\mathbb E J_N=1\). The limiting field has the same pointwise mean normalization, so the same tail bound holds for its target integral and gives finiteness almost surely. Taking cutoffs tending to the whole interior proves joint convergence for every finite collection of continuous bounded test integrals. Finite positive measures on compact \(K\) are tight in law from the mean bound on their mass; a countable dense family of continuous test functions identifies the limiting random measure. This proves (I). The positive conditional integrand on the interior gives the exact zero/nonzero alternative there; the preceding direct necessity and boundary sufficiency prove (II) without any assumption of a unique weak mixing limit.

These statements describe correlated pole mixtures of CUE, not sample averaging over the literal native map. In particular an unweighted Sine pair law alone does not determine the measure on either side of (I).
