# Sparse conditional native design under exact arbitrary affine constraints

**Registry:** BGS-TRACE-1941. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


Inputs: the uniform affine total-hop triple gap (TRACE1939) and variable minorized sparse phase design (TRACE1940). Their original archival snapshots have SHA-256 `a2eca0ca3462e5f00306853f370435ec3b8d19b6ed386ed2fb3dbc43b58f91aa` and `2b4f781f16761ff02a969a004b605d7cf949430e5615ff1265b97efaf713a353`, respectively; these historical receipts do not denote the subsequently integrated primary-source bytes. Keep the literal native odd-dimensional U_N, τ=10^-80, actual elementary phase Weyl Z. We combine arbitrarily sparse independent phase randomization with exact conditioning, without assuming independent marks after conditioning or uniform conditional fiber probabilities. A weighted dual-distance criterion gives asymptotically uniform fibers even for the sparse law. The original deterministic no-mark trace remains outside these bounds.

## 1. Uniform affine soft loss at every character

Fix nonnegative degrees a,b with a+b≥1, independent of N, and write R(Y)=Y^{⊗a}⊗bar Y^{⊗b}, W=R(U_N), D=R(Z) of order dividing N. Let \(e_N(u)=e^{2\pi i u/N}\), \(P_c=N^{-1}\sum_m e_N(-cm)D^m\) the orthogonal spectral projector onto D phase e_N(c). For a=b=r let Π be the exact Haar permutation-span projector of rank r!, and for a≠b set Π=0. Write E=ran(I−Π), reducing every W, D and P_c. The actual affine gap theorem supplies for all triples of residues c_1,c_2,c_3
\[
        \|P_{c_3}W P_{c_2}W P_{c_1}|_E\|\le1-g_{a,b,N},\qquad
        g_{a,b,N}=\begin{cases}c_{a,b}/(\log N)^2,&a=b,\\c_{a,b},&a\ne b.\end{cases}      \tag{1}
\]
All constants are uniform in the residues. For a balanced all-zero triple this is on permutation complement; if any residue is nonzero the affine theorem actually bounds the full space. The additional rightmost W in a chronological triple is unitary and preserves E, so does not weaken (1).

Independently at t=1,...,d draw m_t with law μ_t=(1−ε_t)ν_t+ε_t Unif(Z/N), arbitrary deterministic probability laws ν_t and 0≤ε_t≤1. Define Fourier-weighted operators and scalar transforms
\[
 \begin{aligned}M_{t,c}&=\sum_m\mu_t(m)e_N(-cm)D^m,\\
 C_{t,c}&=\sum_m\nu_t(m)e_N(-cm)D^m,\\
 \widehat\mu_t(c)&=\sum_m\mu_t(m)e_N(-cm).\end{aligned}
\]
Each phased D^m factor acts exactly as identity on ran P_c and preserves its orthogonal complement. Thus C_{t,c} is a contraction, commutes with P_c, and
\[
         M_{t,c}=P_c+(1-\epsilon_t)C_{t,c}(I-P_c).             \tag{2}
\]
This is the affine analogue of the sparse monitor, including arbitrary residues c_t individually at every date. It does not conflate spectral projections with a broad coarse union of residues.

For arbitrary unit x∈E and three consecutive dates set z_0=y_0=x, z_j=M_{j,c_j}Wz_{j−1}, y_j=P_{c_j}Wy_{j−1}, d_j=||(I−P_{c_j})Wz_{j−1}|| and h_j analogously for y. Orthogonal loss from (2) is at least ε_j(2−ε_j)d_j². The same telescope as in the sparse theorem remains valid with changing projections:
\[
 z_j-y_j=P_{c_j}W(z_{j-1}-y_{j-1})+(1-\epsilon_j)C_{j,c_j}(I-P_{c_j})W z_{j-1}.
\]
Hence h_j≤Σ_{i≤j}d_i, Σ h_j²≤6Σ d_j². The exact hard loss telescope and (1) imply Σ h_j²≥g_{a,b,N}. Let ε_* = min_j ε_j. Combining proves soft squared loss ≥ε_*(2−ε_*)g/6, in particular
\[
          \|M_{3,c_3}W M_{2,c_2}W M_{1,c_1}W|_E\|
                      \le1-\epsilon_*g_{a,b,N}/12.            \tag{3}
\]
This bound is linear in ε_* and works uniformly over arbitrary chronological character calendars c. The scalar term C_{t,c} need not itself be positive; its norm and exact identity on P_c suffice.

For any predetermined set of disjoint consecutive triples \(\mathcal B\) let \(S=\sum_{B\in\mathcal B}\min_{t\in B}\epsilon_t\). Define Y=Z^{m_d}U_N⋯Z^{m_1}U_N and
\[
       F(c)=\mathbb E[e_N(-\sum_t c_t m_t)R(Y)]
                  =M_{d,c_d}W\cdots M_{1,c_1}W,
                  \qquad c∈(\mathbb Z/N)^d.                  \tag{4}
\]
This product identity uses independence *before* conditioning, in exact chronological order. By (3), all character calendars satisfy
\[
 \boxed{\left\|F(c)-\Big(\prod_t\widehat\mu_t(c_t)\Big)\Pi\right\|
               \le e^{-g_{a,b,N} S/12}.}                     \tag{5}
\]
Indeed on E the product norm is bounded by the triple factors and arbitrary intervening contractions. On the balanced invariant span every D,W acts exactly as identity, so its exact scalar is the displayed product; in the unbalanced case Π=0. No summation factor in the number of characters is paid until a specific conditioning test is inserted.

## 2. Arbitrary linear fibers with their true probability penalty

Let Λ:(Z/N)^d→(Z/N)^k be an arbitrary integer matrix map, t a requested target, and \(p_t=\Pr_{\boldsymbol\mu}(\Lambda m=t)>0\). For this result even surjectivity is not required (the next criterion uses it). Composite odd N causes no issue: exact finite character orthogonality gives
\[
  1_{\{\Lambda m=t\}}=N^{-k}\sum_{\xi∈(\mathbb Z/N)^k}
                                   e_N(\xi\cdot t)e_N(- (\Lambda^T\xi)\cdot m),
 \quad p_t=N^{-k}\sum_\xi e_N(\xi\cdot t)\prod_j\widehat\mu_j((\Lambda^T\xi)_j).     \tag{6}
\]
By inserting (4),(5) into the same expansion for the numerator, the balanced invariant scalar is exactly p_tΠ, not N^-kΠ. Triangle over N^k terms cancels the 1/N^k normalization. We obtain
\[
 \boxed{\left\|\mathbb E[R(Y)\mid\Lambda m=t]-\Pi\right\|
                 \le p_t^{-1}e^{-g_{a,b,N} S/12}.}             \tag{7}
\]
If repeated characters arise because Λ is not surjective they are simply repeated terms in (6); the uniform bound still holds. In particular it is invalid to insert N^k in place of p_t^-1 unless the sparse-law fiber probability has separately been bounded below. For trace moments of fixed degrees,
\[
 \left|\mathbb E[(\operatorname{Tr}Y)^a\overline{(\operatorname{Tr}Y)}^b\mid\Lambda m=t]
                       -1_{a=b}a!\right|
           \le N^{a+b}p_t^{-1}e^{-g_{a,b,N}S/12}.              \tag{8}
\]
The full representation dimension is used because sparse operators need not have range in a single affine projector. For sufficiently large N in the fixed-order regime rank Π=r! when balanced, zero otherwise. The sufficient conditions for all fixed trace moments and weak circular complex Gaussian law of the conditional trace are
\[
             S/(\log N)^3\longrightarrow\infty,
         \qquad -\log p_t=o(S/(\log N)^2).                   \tag{9}
\]
For any fixed degrees (8) tends to zero, since the finite-dimensional prefactor logarithm is (a+b)log N. The mixed-moment/tightness/normal characteristic-function argument is precisely the one in the preceding sparse theorem; no conditional independence is needed for weak convergence. The comparison also holds for any event A on the mark vector with positive true probability if its exact indicator has bounded finite Fourier coefficient ℓ1 norm: replace the right of (7) by ||1_A||_A/Pr(A) times the same exponential. Indeed the Fourier coefficients expand A as the tests in (4), and the invariant scalar subtraction is its true mean. An affine fiber indicator in (6) has coefficient ℓ1 norm one whenever the fiber is nonempty: if two target characters induce the same pullback character, their factors coincide at any point of that fiber, so their repeated Fourier coefficients add with the same phase; no claim for arbitrary high-complexity event masks or the singleton fully fixed pin.

## 3. Weighted dual distance gives uniform sparse fibers

Suppose Λ is surjective, so its transpose is injective over the finite module (annihilating the entire image annihilates each coordinate). Define weighted dual distance
\[
       h_\Lambda=\min_{0\ne\xi∈(\mathbb Z/N)^k}
                        \sum_{j:(\Lambda^T\xi)_j\ne0}\epsilon_j .         \tag{10}
\]
For k=0 the fiber probability is one and no distance condition is needed. When c≠0 the uniform component has Fourier coefficient zero, so |hat μ_j(c)|≤1−ε_j; for c=0 the coefficient is one. Thus (6), without any restriction on ν_j, proves the exact estimate
\[
 \boxed{\left|N^k p_t-1\right|
          \le(N^k-1)e^{-h_\Lambda}.}                          \tag{11}
\]
If ε_j=1 at some charged position the corresponding transform is zero, which only strengthens the exponential bound. The condition h_Λ−k log N→∞ implies p_t=N^-k(1+o(1)) uniformly in all targets and backgrounds. Together with (7),(8), if additionally k=o(S/log³N) and S/log³N→∞, all fixed mixed moments converge to Gaussian, with uniformity along every sequence satisfying these conditions. This is a genuine weighted dual code criterion; no generic random rank or field assumption is used, and it applies to composite N as stated.

For homogeneous ε_N, use disjoint triples so S=ε_N floor(d/3). A surjective family with each nonzero transpose vector having at least δd nonzero entries (fixed δ>0) has h_Λ≥δdε_N, and the fiber condition automatically holds if dε_N/log³N→∞ and k=o(dε_N/log³N). Such code-like maps exist even for composite odd N in this regime: choose all k×d entries independently uniform modulo N. For any fixed nonzero ξ the map from a uniformly sampled column to its dot product with ξ has uniform law on a nontrivial subgroup of Z/N, of order ≥3 for odd N. Thus each independent column is nonzero with probability ≥2/3. Exponential Markov on independent Bernoulli zero indicators gives probability ≤exp(−c d) that fewer than d/3 columns are nonzero: for example Pr(number zeros>2d/3) ≤e^{−2d/3}(1+(e−1)/3)^d≤e^{−c d}. Here 2/3−log((e+2)/3)>0 follows from log(1+u)<u and (e−1)/3<2/3. Union over N^k−1 characters with k log N=o(d) gives existence with δ=1/3 and injective transpose. This injectivity implies surjectivity even over a finite composite cyclic module: if image were proper, the quotient finite abelian group would have a nontrivial character, inducing a nonzero annihilating character on the target, a contradiction. Alternatively character orthogonality directly implies |{ξ:Λ^Tξ=0}|=N^k/|im Λ|. Therefore these weighted-distance conditions are not vacuous. This probabilistic construction concerns only a choice of deterministic constraint matrix, not the physical map.

Not all useful constraints need large dual distance. A useful separate case, matching the deterministic background exactly at the level of the linear observations, is ν_j=δ_{h_j} and t=Λh. Then hat μ_j(c)=e_N(−c h_j)α_j(c), where α_j(0)=1 and α_j(c)=1−ε_j≥0 for c≠0. In (6) the phase factors cancel exactly against e_N(ξ·Λh), and the ξ=0 term is one with every remaining product nonnegative. Hence p_{Λh}≥N^−k, even without surjectivity or a weighted dual-distance condition. Consequently S/log³N→∞ and k=o(S/log³N) suffice for the same conditional Gaussian law at this exact background fiber. In particular with ε_N=(log N)^4/N and d∼N one can impose k=o(log N) arbitrary linear observations matching the deterministic background while keeping only O(log⁴N) expected fully randomized selectors. This does not condition all d marks.

For example fixing k specified individual marks m_{j_l}=t_l, independent probabilities give p_t≥∏_l(ε_{j_l}/N) when these ε are positive. Thus even when (11) is uninformative, (9) holds if Σ_l log(N/ε_{j_l})=o(S/log²N). For homogeneous ε_N=(log N)^3 log log N/N, d∼N, this allows k=o(log log N) arbitrary specified mark values (with a growing number possible) simultaneously with only Θ(log³N loglogN) expected fully randomized selectors. Code-like constraints at the same k satisfy (11). The conditioning law may strongly bias the random selector positions; our bound already includes its true probability. By the Bernoulli tail argument of the preceding sparse source, if M=Σε_j and K_sel counts the selected uniform draws, then Pr(K_sel>ceil(3M))≤e^{−(4−e)M}. After conditioning on a fiber, this tail is ≤e^{−(4−e)M}/p_t. Under (9), M≥3S and −log p_t=o(S/log²N), so imposing the additional deterministic count bound preserves all fixed conditional trace moments (the discarded mixed absolute moments are at most N^{a+b} times that tail). No unproved independence after either conditioning is used.

**Scope.** The theorem combines actual sparse marking and exact affine conditioning for all fixed balanced and unbalanced moment degrees at the literal native map. It proves a conditional complex Gaussian trace law of specified auxiliary experiments, not local eigenvalue statistics, not arbitrary fully prescribed deterministic paths, not the canonical static exterior pin, not uniform growing tensor order, and not unmarked BGS. Both (7) and the probability criterion make explicit why conditioning on extremely rare or fully fixed marks cannot be silently ignored. Dependencies are the two preceding exact affine/sparse gap theorems, elementary projection loss, finite character orthogonality, and the earlier Gaussian moment implication. Finite tests and Lean kernels verify constituent steps only.
