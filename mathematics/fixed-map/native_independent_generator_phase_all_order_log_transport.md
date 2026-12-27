# All fixed transport moments in the actual independent generator-phase logarithmic window

**Registry:** BGS-TRACE-1987. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Theorem and scope.** Retain the literal native map \(N=41^n\), \(\tau=10^{-80}\), \(U_N=e^{iN\tau A_N}M_N\), and any fixed orthonormal eigenbasis \((\psi_i)\) of the exact native generator \(A_N\). Let \(D_N=\operatorname{diag}(d_i)\) in this basis, with independent real mean-zero entries, not necessarily identically distributed, \(|d_i|\le\epsilon_N=b_N/N\). Put \(V_N=e^{iD_N}U_N\). There is a lifted matching of the eigenphases of \(V_N\) and \(U_N\), after subtracting the common scalar shift \(\bar d=N^{-1}\sum_i d_i\), for which the unfolded displacement moments satisfy, for every fixed real \(s\ge1\),
\[
 \boxed{\quad \mathbb E\frac1N\sum_{a=1}^N |\delta_a|^s
 \le C_s\left[\left(\frac{b_N}{\sqrt{L_N}}\right)^s+
                   \left(\frac{b_N^2L_N}{N}\right)^s\right],\qquad
 L_N=\lfloor c\log N\rfloor .\quad}                                    \tag{1}
\]
Here \(\delta_a=N(\theta_a(V_N)-\theta_a(U_N)-\bar d)/(2\pi)\) for continuous real lifted eigenangle branches on the phase path, and \(c>0\) is the literal-map logarithmic time constant of TRACE1380 (independent of \(s\)). The same path matching can be used for every moment. Constants depend on fixed \(s\) and the literal dynamics, not N or the independent entry laws. In particular **every fixed unfolded transport moment tends to zero on the full common window \(b_N=o(\sqrt{\log N})\)**. This improves the earlier RMS-only iid generator-phase result: interpolating just its RMS estimate with the deterministic maximum \(O(b_N)\) would instead allow only \(b_N=o((\log N)^{1/s})\) for \(s>2\). TRACE1477 already has all fixed moments in its smooth physical finite-dimensional parameter family; the arbitrary independent generator-diagonal phases here are not assumed smooth or finite-dimensional.

As a consequence, for each fixed factorial order \(k\ge2\), **any one original-endpoint microscopic count moment of fixed order \(p>k\)** suffices to transfer all fixed compact kth common-origin local factorial tests to the other endpoint in annealed expectation. The known endpoint can be the deterministic literal spectrum, or the random phase-perturbed spectrum with only an averaged source count moment bound. A fixed uniformly bounded source-bin cap also suffices. Under either hypothesis, the same-window canonical pair stability follows for \(k=2,p>2\) by a compact pair cutoff and the summable Fourier tail using bounded quadratic count moments, as proved below. No such native microscopic occupancy moment, no original signed canonical value, and no DLR evaluation are established here.

## 1. The stronger averaged Gram moments are already encoded in native short returns

Write \(Q=\operatorname{Ad} U_N\), \(E_i=|\psi_i\rangle\langle\psi_i|\), and choose \(L=L_N\ge2\) from TRACE1380, theorem `eq:quantitative-short-energy-diagonal-return` in [native quantitative all clock energy diagonal arc escape logarithmic marker rate](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/native_quantitative_all_clock_energy_diagonal_arc_escape_logarithmic_marker_rate.md). It gives exactly
\[
 \phi_i(h)=\langle\psi_i,U_N^h\psi_i\rangle,\qquad
 \frac1N\sum_i|\phi_i(h)|^2\le C(e^{-ch}+N^{-\eta}),\quad 1\le h<L,     \tag{2}
\]
with fixed positive constants; \(|\phi_i(h)|\le1\). Its aggregate first-moment arc cap was used in the earlier quantitative weak-transfer theorem. Instead define the following positive operator time averages and row sum majorants:
\[
 B_i=\mathcal A_L(E_i),\quad
 \mathcal A_L(X)=\frac1L\sum_{t=0}^{L-1}Q^t X,\qquad
 v_i=\frac{1+2\sum_{h=1}^{L-1}|\phi_i(h)|}{L} .                       \tag{3}
\]
For every fixed \(r\ge1\), the \(L^r\) norm on the normalized counting measure over i obeys
\[
                    \left(N^{-1}\sum_i v_i^r\right)^{1/r}
                                \le C_r/L.                         \tag{4}
\]
Indeed for \(r\le2\) use the \(L^2\) return bound. For \(r>2\), boundedness by one gives \(\|\phi(h)\|_{L^r}^r\le\|\phi(h)\|_{L^2}^2\). In either case the resulting geometric exponential series in h is summable for every fixed r and \(L N^{-\eta/\max(r,2)}=o(1)\). Minkowski in (3) proves (4), with L unchanged for all fixed r.

Every \(B_i\) is positive, \(\operatorname{Tr}B_i=1\), and \(\sum_i B_i=I\). To bound its operator norm, view it as the column matrix of \(L^{-1/2}U_N^t\psi_i\), \(0\le t<L\), times its adjoint. The adjoint column Gram matrix has entries \(\phi_i(t-u)/L\), up to exchange of the row and column depending on the inner-product convention. Its absolute row sums are at most \(v_i\) since \(\phi_i(-h)=\overline{\phi_i(h)}\). This Hermitian Gram has norm at most its maximum absolute row sum. Its nonzero eigenvalues agree with those of \(B_i\), so \(\|B_i\|\le v_i\) and \(B_i^2\le v_i B_i\) as positive operators. Put
\[
                          S=\sum_i B_i^2 .
\]
Then the crucial fixed-operator variance proxy satisfies
\[
 S\le \sum_i v_i B_i=\mathcal A_L(\operatorname{diag}(v_i)),\qquad
              \boxed{\ \operatorname{tr}_N S^r\le C_r/L^r\ }           \tag{5}
\]
for every fixed \(r\ge1\), where \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\). The last assertion uses eigenvalue monotonicity for positive operators and convexity of the Schatten-r norm under the average of unitary conjugations in (3): \(\|\mathcal A_L(\operatorname{diag}v)\|_{r,N}\le\|\operatorname{diag}v\|_{r,N}\). In particular this is a higher normalized moment of the variance proxy, not a claim that its operator norm itself is O(1/L) or that every individual generator state is delocalized.

## 2. Self-contained noncommutative independent-phase moment estimate

For fixed Hermitian matrices \(B_i\) and independent real mean-zero \(|d_i|\le\epsilon\), and any positive integer r, the following inequality holds with only a fixed r-dependent constant:
\[
 \mathbb E\operatorname{tr}_N\left|\sum_i d_iB_i\right|^{2r}
                \le C_r\epsilon^{2r}\operatorname{tr}_N
                                          \left(\sum_i B_i^2\right)^r .\tag{6}
\]
Here is a direct proof. Independent copies \(d'_i\) and convexity of the \(2r\)-th power of a norm give a bound by the same moment of \(\sum_i(d_i-d'_i)B_i\) (Jensen in the copies). This independent symmetric coefficient vector has the same law as its coordinatewise product with independent Rademacher signs. Conditional on the original symmetric coefficients their absolute magnitudes are at most \(2\epsilon\). For a real convex function \(F\) on matrices, \(\frac12(F(X+tB)+F(X-tB))\) is even convex in t and hence nondecreasing in \(|t|\). Apply this in each sign coordinate to \(F(X)=\operatorname{tr}_N|X|^{2r}\); the resulting bound is \((2\epsilon)^{2r}\) times the Rademacher matrix moment with unit sign coefficients. Write independent standard Gaussians as \(g_i=\sigma_i|g_i|\), with independent signs and magnitudes of mean \(a=\sqrt{2/\pi}\). Jensen in the magnitudes bounds the Rademacher moment by \(a^{-2r}\) times the Gaussian matrix moment. Thus it suffices to prove
\[
 \mathbb E\operatorname{tr}_N|X|^{2r}\le (2r-1)^r\operatorname{tr}_N S^r,
 \qquad X=\sum_i g_iB_i,\quad S=\sum_i B_i^2.                         \tag{7}
\]
For r=1 this is equality by Gaussian covariance. For r>1, Gaussian integration by parts of the polynomial yields
\[
 \mathbb E\operatorname{tr}_N X^{2r}
   =\sum_i\sum_{j=0}^{2r-2}\mathbb E\operatorname{tr}_N
                          (B_i X^j B_i X^{2r-2-j}).                 \tag{8}
\]
In an eigenbasis of the Hermitian X, the summand before expectation is \(N^{-1}\sum_{a,b}|(B_i)_{ab}|^2\lambda_b^j\lambda_a^{2r-2-j}\). Its absolute value is at most \(\operatorname{tr}_N B_i^2|X|^{2r-2}\) by the weighted arithmetic-geometric mean inequality on the absolute powers of the two eigenvalues, then symmetry in a,b. The trace Hölder inequality with exponents r,r/(r−1), then scalar Jensen for the expectation, gives
\[
 \mathbb E\operatorname{tr}_N X^{2r}
 \le (2r-1)(\operatorname{tr}_N S^r)^{1/r}
                (\mathbb E\operatorname{tr}_N X^{2r})^{(r-1)/r} .   \tag{9}
\]
If the left side vanishes the result is immediate, otherwise divide. This proves (7) and (6) without any assumption of commuting \(B_i\) or an operator-norm variance bound. Gaussian moments and integration by parts here are just finite real polynomial identities; all quantities are integrable.

Apply (6) with the actual fixed \(B_i\) in (3). Since \(\mathcal A_L(D)=\sum_i d_iB_i\), (5) gives
\[
        \mathbb E\|\mathcal A_L(D)\|_{2r,N}^{2r}
                          \le C_r\epsilon^{2r}/L^r .              \tag{10}
\]
The scalar-centered version \(D^0=D-\bar d I\) has the same bound up to the factor \(2^{2r}\). Indeed \(\mathcal A_L\) preserves trace and identity, and \(|\bar d|\le\|\mathcal A_L(D)\|_{2r,N}\) by normalized trace Hölder, so centering costs at most a factor two. No independence of centered coordinates is needed or asserted; (6) was applied before centering.

## 3. Moving stationary commutant: every Schatten exponent at once

On the exact phase path \(U(u)=e^{iuD}U_N\), \(u\in[0,1]\), set \(Q_u=\operatorname{Ad} U(u)\) and \(\mathcal A_{L,u}=L^{-1}\sum_{t<L}Q_u^t\). Let \(\mathcal C_u\) denote the full stationary commutant orthogonal compression on matrices, i.e. block diagonal compression onto the distinct eigenspaces of \(U(u)\). It preserves trace and identity. In every Schatten norm p≥1 it is contractive, because it is the limit of finite Cesàro averages of unitary conjugations (equivalently the average of the block phases). In particular \(\mathcal C_u\mathcal A_{L,u}=\mathcal C_u\). The elementary unitary telescope gives uniformly in u
\[
 \|U(u)^t-U_N^t\|\le t\epsilon,\qquad
 \|(Q_u^t-Q^t) D^0\|_{\mathrm{op}}\le2t\epsilon\|D^0\|_{\mathrm{op}}
                                                   \le4t\epsilon^2.
\]
Thus
\[
 \|\mathcal C_uD^0\|_{2r,N}
 =\|\mathcal C_u\mathcal A_{L,u}(D^0)\|_{2r,N}
 \le \|\mathcal A_L(D^0)\|_{2r,N}+2 L\epsilon^2 .                   \tag{11}
\]
The last term follows from the operator error of the finite average and bounds every normalized Schatten norm. This is deterministic for each D and all u. Unlike a perturbation analysis of the current eigenvectors, all independence in (10) is used only in the *fixed old* time average and cannot be spoiled by path dependence.

The exact finite-dimensional lifted eigenangle matching of TRACE1953 §2 gives absolutely continuous angle branches along this path, including any repeated eigenvalue. The derivative generator is D. At a differentiability point, the velocities within a degenerate eigenvalue block, counted with multiplicity, are the eigenvalues of the Hermitian block compression of D; this is the local Hermitian logarithm/first-order perturbation argument already established there. Therefore the centered velocity list has exactly normalized \(2r\)-moment \(\|\mathcal C_u D^0\|_{2r,N}^{2r}\) a.e. For completeness even if angle labeling switches at a crossing, the multiset of velocities is what enters this norm, and the same continuous lifted branches integrate the displacements. Apply vector Minkowski over the path to get
\[
 \left(N^{-1}\sum_a|\theta_a(1)-\theta_a(0)-\bar d|^{2r}\right)^{1/(2r)}
       \le\int_0^1\|\mathcal C_u D^0\|_{2r,N}du
       \le\|\mathcal A_L(D^0)\|_{2r,N}+2 L\epsilon^2 .               \tag{12}
\]
Use (10), \((x+y)^{2r}\le2^{2r-1}(x^{2r}+y^{2r})\), unfold by \(N/(2\pi)\), and substitute \(\epsilon=b_N/N\). This proves (1) for every fixed even exponent. For arbitrary fixed s≥1, choose even 2r≥s, apply normalized vector \(L^{2r}\) domination and Jensen in the ensemble to bound the s-th displacement moment by the corresponding even moment raised to \(s/(2r)\). The elementary power bound gives (1) after adjusting C_s. In particular the *same* logarithmic L works for all fixed orders. This requires neither simple spectra nor differentiability of any eigenbasis choice. A measurable matching for a chosen s can be selected by minimizing over finitely many permutations of sorted measurable phase lists with deterministic tie breaking and shortest real circular lifts; its cost is at most that of the lifted path matching (common scalar first removed). Thus applications averaging over the noise and origin have no measurable-selection ambiguity.

## 4. Conditional sharp factorial and canonical transfer

For each candidate source spectrum, use unfolded circle length N, unit half-open bins \(c_j\), and let \(M_p=N^{-1}\sum_j c_j^p\). Assume a fixed \(p>k\) satisfies
\[
                      \mathbb E M_p=O(1).                          \tag{13}
\]
The expectation can be absent (deterministic literal source); when the noisy source is used, it is the averaged count bound, which can equivalently be assumed for unit-window count moments under the uniform origin up to fixed constants. A scalar rotation changes the unit-bin moment by at most a fixed p-dependent factor, as each rotated unit bin meets at most two old bins. Thus the centering required in (12) causes no difficulty. Choose a fixed s≥1 sufficiently large that
\[
                       s\ge \frac{(k-1)(p-1)}{p-k}.               \tag{14}
\]
This is strictly larger than k−1. By rearrangement, (14) is exactly the sufficient threshold \(p\ge [k(s-1)+1]/(s+1-k)\) from the sharp local factorial transport hierarchy. Equation (1) yields \(\mathbb E e_s^s\to0\) for that fixed s on \(b_N=o(\sqrt L)\), where \(e_s^s=N^{-1}\sum |\delta|^s\).

The hierarchy proof also applies with (13) on the random source and without independence of source and displacement. Indeed all its key estimates are inequalities on the product measure of the noise and normalized counting over bins: write bad arrival counts \(b'_j\), source allocation \(S_j=\sum_l x_{lj}^p\), and arrival energy \(E_j=\sum_{i\,\mathrm{bad\ arrival\ at}\,j}|\delta_i|^s\). The pointwise near/far optimization is unchanged,
\[
 (b'_j)^k\le C S_j^a E_j^b,\quad a=sk/[p(s+1)-1],\quad
 b=k(p-1)/[p(s+1)-1],\quad a+b\le1 .                               \tag{15}
\]
On the normalized product measure, \(\mathbb E N^{-1}\sum_j S_j\le\mathbb E M_p\) and \(\mathbb E N^{-1}\sum_j E_j\le\mathbb E e_s^s\). Generalized Hölder on this measure gives \(\mathbb E N^{-1}\sum_j (b'_j)^k=o(1)\). Similarly the original bad occupancies have kth moment o(1) by interpolating their L1 mass with (13). Good local counts are bounded in kth moment on the product of noise and origin measure, because good shifts are ≤1 and original counts satisfy (13). Hölder there makes all factorial tuples touching a bad label negligible. The good-only Lipschitz/hard-interval integrated difference is bounded by the same source-neighborhood weighted displacement sum from the hierarchy proof; apply Hölder on the noise and label measure with exponents s,s/(s−1). Its partner count power is \((k−1)s/(s−1)\), so the total source count exponent needed there is \(q_0=1+(k−1)s/(s−1)\le p\). The latter inequality follows from (14) (the hierarchy's difference numerator \(s(k−1)(k−2)\ge0\)). Fixed-radius convolution and Hölder on the product of noise and bins give a uniform bound for the partner weight using (13). Therefore the absolute expected difference of fixed compact kth origin-averaged factorial test functionals tends to zero, including interval products, and multiplicities are handled by distinct labels. For a uniform deterministic source cap one takes any s≥k−1 (and s≥1) and uses the hierarchy's cap version. All estimates are unchanged when matching is reversed, so either endpoint may supply the source bound.

For the canonical pair functional with the maintained fixed Heisenberg-band weight \(w\), use \(k=2\) and any \(p>2\) in (13), which gives bounded quadratic count sums at both endpoints as just proved. The maintained Fourier kernel \(K_N(x)=N^{-1}\sum_m w(m/N)e^{2\pi i m x/N}\) converges locally uniformly to its continuous Fourier transform and decays uniformly as \(C(1+|x|)^{-2}\) for shortest circular distance (TRACE1477, full signed canonical transfer). On each fixed compact near-diagonal region, the common-origin pair test is obtained by anchoring one variable with a smooth compact unit-integral test and using a compact Lipschitz difference kernel; the diagonal contributes the same scalar at both endpoints. Approximate the limiting continuous compact kernel uniformly by Lipschitz functions if necessary, with the bounded local square moment. On dyadic shortest-distance shells \(R\le|x_a-x_b|\le2R\), the number of ordered pairs is at most \(C R\sum_j c_j^2\) by summing cyclic bin offsets and using Cauchy–Schwarz for each offset. The uniform quadratic moments at both endpoints and the kernel decay show that the expected normalized tail beyond R is \(O(1/R)\). Then first take N large and afterwards R large. This transfers the signed canonical pair functional in annealed expectation under (13), without presupposing positivity of the Fourier kernel or pointwise count bounds. It gives no canonical value at either endpoint.

## 5. Precise remaining occupancy and ensemble boundary

The new all-fixed-Schatten argument removes the order-dependent noise-size loss from RMS/max interpolation for iid generator phases. It uses actual exponential trace returns (2), not any generic abstract random-wave ansatz, and does not change TRACE1380's logarithmic temporal regime. A single fixed finite source moment p>k now suffices for kth local factorial transfer at the full logarithmic noise window. For arbitrary matched configurations p=k alone cannot be inferred to suffice merely from all fixed displacement moments: the sharp hierarchy's cluster construction can take q→∞ slower than any power of N, r≈N^{1/k}/q, so all fixed displacement costs obey O(N^{1/k−1}q^s)→0 and the source kth moment is bounded, yet the target kth factorial mass has a nonzero extra cluster term. This is only an abstract limitation of moment-based transfer, not an actual random-phase counterexample. No new counterexample family is needed beyond that construction.

Native TRACE1380 gives aggregate arc cap O(N/L), so at a microscopic unit bin its trace count is bounded only by O(N/L). This alone yields the much weaker \(M_p\le C_p(N/L)^{p-1}\), not (13); the present stronger displacement theorem does not improve the old positive weighted overlap Abel cap. Actual phase averaging may still fail to yield a bounded DLR residual or finite kth occupancy moments. The open problem remains a native spectral occupancy estimate or actual sharp phase-family statistical evaluation, rather than a loss of higher transport moments. The generalized matrix moment inequality (6) and variance-proxy Gram bound (5) are reusable independently of this particular map whenever the relevant short-return profile has finite fixed L^r series bounds.
