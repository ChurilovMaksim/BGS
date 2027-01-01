# Full microscopic Lévy retrospection by the no-large-jump atom

**Theorem.** Let $U_N$ be arbitrary (deterministic or random) $N\times N$ unitary arrays, with their unfolded point measures observed from a common independent uniform circle origin. Let $P^N_t$ denote the independent central cot-level rank-one Lévy flow, with rate measure $dh$ on the real cotangent level and Haar direction per jump, as fixed below. If $0\le t_N\le T<\infty$ and the actual rooted full outputs at $t_N$ converge weakly vaguely to a spatially stationary **ergodic** point law $Q$, then the original rooted arrays converge weakly vaguely to the same $Q$. No count uniform integrability, prescribed component density, control of the uncentered Hilbert field, simplicity, or positivity of the times is required.

In particular, at one fixed $t>0$, an ergodic output is necessarily Sine₂ at some deterministic density $\lambda\in[0,1]$ (empty at $\lambda=0$); the input is that same law. More generally the latter assertion holds if $t_N\to t>0$ bounded. If additionally this output has density one (or one of the previously verified density detectors pins it), both are Sine₂. The statement concerns weak point laws and does not assert pair-count uniform integrability. This is a general retrospective theorem, not a proof of ergodicity or microscopic Sine₂ for the actual native BGS output.

## 1. Exact finite flow split and control of the remaining small jumps

Use the previously established finite flow construction and uniform physical cot-level truncation bound, exact sources:
* `uniform_levy_gradient_decay_and_joint_time_full_sine_relaxation.md`, SHA256 `f926f59d19139faef172a30e0a80ef40c2c6d1beceef74d72b84bd2d28793776`, Eq. (1);
* `full_fixed_time_levy_weak_semigroup_with_density_tag.md`, SHA256 `099475534f580cc4bc38dc8f2bd7b0ed458406ac981ba5f6c32c2cc7bc2c81f6`, §§1,4,5.

For $L\ge2$ let $J_N^L=\int_{-L}^L (T_{N,h}-I)\,dh$, where $T_{N,h}$ is the independent Haar-direction multiplicative reflection at phase $2\operatorname{arccot}h$. Each kernel is central under conjugation on the compact group $U(N)$, hence the convolution operators at different levels commute. For $Z>L$, the annular generator
$$
B_N^{L,Z}=J_N^Z-J_N^L
$$
is the bounded compound-Poisson generator with levels in $[-Z,-L)\cup(L,Z]$, rate $2(Z-L)$. Write $A_t^{N,L,Z}=\exp(t B_N^{L,Z})$, $P_t^{N,L}=\exp(tJ_N^L)$. The central commuting factorization is exact:
$$
P_t^{N,Z}=P_t^{N,L}A_t^{N,L,Z}=A_t^{N,L,Z}P_t^{N,L}.
\tag{1}
$$
For each positive product-ratio root observable $f_N$ (averaged over the common origin, fixed admissible positive probe heights and centers), the dimension-uniform bound in the pinned source gives
$$
\|(J_N-J_N^L)f_N\|_\infty\le C_f\,\epsilon(L),\qquad
\epsilon(L)=\log(2+L)/\sqrt L.
$$
Thus
$$
\|B_N^{L,Z}f_N\|_\infty\le C_f(\epsilon(L)+\epsilon(Z)),\qquad
\|(A_t^{N,L,Z}-I)f_N\|_\infty\le t C_f(\epsilon(L)+\epsilon(Z)).
\tag{2}
$$
The second inequality is bounded-generator Duhamel and Markov contractivity; no operator-norm control of $B_N^{L,Z}$ on all functions and no positivity of a signed spectral sum are inferred. All the named observables here are bounded by one; their weak limits determine stationary point laws and their expectations pass under weak rooted convergence using the uniform exact finite first intensity and integrable inverse-square spatial tails.

For each **fixed** $N,L,t_N$, compactness of $U(N)$ gives a weak limit of the annular increment distributions along some $Z\to\infty$. Call its convolution operator $A_{t_N}^{N,L}$. Compactness suffices; uniqueness of a separate annular infinite-tail stochastic flow is unnecessary. The finite full flow $P_{t_N}^{N,Z}\to P_{t_N}^N$ is the established finite construction. Continuity of convolution on the compact group passes (1) to
$$
P_{t_N}^N=A_{t_N}^{N,L}P_{t_N}^{N,L},
qquad
\|(A_{t_N}^{N,L}-I)f_N\|_\infty\le T C_f\,\epsilon(L).
\tag{3}
$$
For the bound, $f_N$ is continuous at fixed $N$ (fixed nonzero complex heights), so the weak increment limit passes pointwise in $U_N$, preserving its uniform right-hand bound. This holds also after averaging arbitrary input random matrices independent of the increments. We use a center-independent increment law; the original uniform root is kept independent of all increments.

## 2. Extremality extracts the no-large-jump component

Let $\mu_N$ be the original rooted law, $\omega_N$ its full output at $t_N$, and $\nu_{N,L}$ the rooted law after only $A_{t_N}^{N,L}$. By the zero-count atom of the bounded inner compound-Poisson factor, the exact finite law identity is
$$
\omega_N=p_{N,L}\nu_{N,L}+(1-p_{N,L})\eta_{N,L},\quad
p_{N,L}=e^{-2Lt_N}\ge e^{-2LT}>0.
\tag{4}
$$
Here $\eta_{N,L}$ is the rooted law conditional on at least one jump in the inner factor, chosen arbitrarily as any rooted $N$-point array if that event has probability zero. Every law in (4) is spatially stationary on the unfolded periodic extension, since its uniform root is independent of every matrix increment and conditioning event. Every one has exact first intensity one for every finite $N$. For any compact interval the expected count is consequently its length; Markov and a countable nested compact exhaustion give tightness in the vague topology of locally finite counting measures, permitting multiplicities. Weak limits are stationary by continuity of translations, and have mean intensity at most one by Fatou for compact positive count tests. Lost intensity is not ruled out or needed at this step.

Fix $L$. From any subsequence extract a further subsequence on which $p_{N,L}\to p\in[e^{-2LT},1]$ and the two component laws converge weakly to stationary laws $\nu_L,\eta_L$. Since $\omega_N\Rightarrow Q$, bounded continuous local tests in (4) give $Q=p\nu_L+(1-p)\eta_L$. Spatial ergodicity means precisely extremality of $Q$ among spatially stationary probability laws (equivalently, any absolutely continuous stationary probability relative to $Q$ equals $Q$, by the invariant Radon–Nikodym derivative). If $p<1$, this forces $\nu_L=\eta_L=Q$; if $p=1$, directly $\nu_L=Q$. Thus every subsequence of $\nu_{N,L}$ has a further subsequence converging to $Q$, and
$$
\nu_{N,L}\Rightarrow Q\qquad\text{for every fixed }L\ge2.
\tag{5}
$$
The no-large-jump probability need only be positive at each fixed $L$; we have not sent $L$ to infinity inside a subsequence extraction. There is no assumption that the auxiliary phase process or the input law is ergodic.

## 3. Remove the small-jump flow

For any positive product-ratio root observable and its line limit $f$, (3) and (5) imply
$$
\limsup_N\left|\mu_N(f_N)-Q(f)\right|\le T C_f\epsilon(L).
$$
Send $L\to\infty$. The original arrays are tight by their exact finite first intensities. Weak convergence of the probe expectations (fixed compact interior heights and inverse-square tails) and the determining property of the positive product-ratio algebra identify every stationary weak limit of $\mu_N$ as $Q$. This proves the claimed full backward statement for arbitrary bounded times, even varying those times with the dimension. The same proof, with $A=I$, gives the elementary retrospective statement for **any** independent finite-rate random central compound-Poisson perturbation (indeed any perturbation retaining a fixed positive no-change atom), whenever the rooted output limit is spatially ergodic and both conditioned laws are stationary/tight.

## 4. A single positive-time ergodic output must itself be an equilibrium

If $t_N=t>0$, the first part identifies $\mu_N\Rightarrow Q$. The exact realization-independent full weak semigroup theorem (second pinned source, §§4–5) identifies the actual output limit as $\mathcal L_t Q$. Thus $\mathcal L_t Q=Q$, and $\mathcal L_{kt}Q=Q$ for each positive integer $k$. That theorem's large-time limit is the Sine₂ mixture at the original invariant component-density law of $Q$, including vacuum. Ergodicity of a finite-intensity stationary point law makes its component density a deterministic $\lambda$, equal to its mean intensity, at most one. Taking $k\to\infty$ therefore gives $Q=\mathrm{Sine}_{2,\lambda}$, with $\lambda=0$ the empty process.

The same applies when $t_N\to t>0$. For completeness, the full finite Markov time difference on each positive ratio observable at fixed $L$ is controlled by the bounded compound-Poisson probability $1-e^{-2L|t_N-t|}$, plus at most $(T+t)C_f\epsilon(L)$ from replacing each full flow with its inner truncation (the pinned source, Eq. (3)); first $N\to\infty$, then $L\to\infty$, yields the same weak full output at $t$. No result claims this equilibrium consequence when the limiting time is zero, nor retrospection when $t_N\to\infty$.

**Mathematical scope:** This exploits a uniformly negligible large-$|h|$ generator tail on a weak-law determining algebra, rather than inverting Fourier characters or proving a generator core. The finite Lévy flow can have infinitely many small jumps, but the positive atom of its separately removable finite-rate inner factor survives the dimension limit. Generic stationary non-equilibrium laws need not have an ergodic positive-time output because the common global jump levels leave a mixture of stationary conditional laws. The native ergodicity premise still requires new work; there is no assertion of the actual native unmarked BGS or canonical $J_2$ conclusion here.
