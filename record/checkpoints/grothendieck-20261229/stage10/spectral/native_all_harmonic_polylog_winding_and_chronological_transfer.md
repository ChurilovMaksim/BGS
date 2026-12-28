# All harmonics at once: polylogarithmic loss in tensor degree for native unitary windings and the chronological predecessor

Fix the literal coupling, $N=41^n$ sufficiently large, and $\kappa=1+10^{-62}$. The all-base, two-frame uniform winding law of e579cbc0 has the exact $k=(2R+1)^2$ equally weighted matrices $g_l$ (up to phase), with $R=\lfloor B_0 N^\kappa\rfloor$. Use the actual whole-tuple escape theorem native_whole_winding_tuple_double_exponential_compatible_sine2, SHA256 e03ef005c4f02ea38a7272a7267de6f6835eff58e902ab466bd52788500fa26e, abbreviated T. Write $Q=1+s$ for the degree parameter of $\rho_s=g^{\otimes s}\otimes\bar g^{\otimes s}$ and let $W_s$ be the full outside-Haar subspace. There is a native dimension-dependent constant that can be chosen
$$
             T_N=\exp\exp(C_\tau N^{\,7+4\kappa}\log^2(2N)),            \tag{1}
$$
where increasing $C_\tau$ below is allowed once for all $N,s$. Uniformly for *every* $s\ge1$, without a rank cutoff, every base and pair of actual endpoint frames, every unit $x\in W_s$ and every common unit target $y$,
$$
  \frac1k\sum_l\|\rho_s(g_l)x-y\|^2
             \ \ge\ [T_N(1+\log Q)^8]^{-1}.                            \tag{2}
$$
For the **true** degree-$s$ normalized chronological predecessor $\mathcal L_s$ on the symbolic future, there is a fixed positive exponent $\beta$ as in 69a199ce and a common norm
$$
     \|f\|_{s,\beta}=\|f\|_\infty+Q^{-1}[f]_\beta
$$
in which, on fibrewise outside-Haar vector functions, all powers are bounded by an absolute map constant and there exists a positive integer block
$$
  M_{N,s}\le T_N(1+\log Q)^{10},\qquad
                  \|\mathcal L_s^{M_{N,s}}\|_{s,\beta\to s,\beta}\le1/2. \tag{3}
$$
The conclusions are inherited by every balanced subrepresentation using the genuine induced Hilbert metric. At fixed $N$ this is a simultaneous bound over all high-dimensional harmonics, considerably stronger as $s\to\infty$ than simply applying one coarse double-exponential estimate separately at each $s$. It does not assert an $s$-independent or practical Heisenberg-time gap.

**Attribution and difference.** The word-refinement mechanism is classical Solovay–Kitaev; see [Dawson–Nielsen, The Solovay–Kitaev algorithm, Theorem 1 and §5.2](https://arxiv.org/abs/quant-ph/0505030). The better pure-group restricted-gap inequality at fixed semisimple $G$ is [P. P. Varjú, Random walks in compact groups, Theorem 6](https://arxiv.org/abs/1209.1745), which allows power at most two with group-dependent finite-frequency cutoff and constants. Neither the word mechanism nor a polylogarithmic gap for an abstract compact-group random walk is claimed as new. We give dimension accounting for a particular simultaneously controlled *physical* family and recover the actual Markov predecessor (3); independent generator products introduced below are **not** substitutions for the native evolution. We include the elementary commutator argument to avoid invoking any unestimated dimension-dependent initial net constants.

## 1. Uniform initial projective net from a single polynomial degree

Use the bi-invariant projective operator distance $d(U,V)=\min_{z\in U(1)}\|U-zV\|_{\rm op}$. With fixed base and frames form the auxiliary probability $\mu=\tfrac12\delta_I+(4k)^{-1}\sum_l(\delta_{g_l}+\delta_{g_l^{-1}})$ in $PU(N)$. For any balanced tensor, $\rho_s(\mu)$ is self-adjoint positive semidefinite, bounded by one, and its gap on $W_s$ is at least one quarter of the self-energy bound in T(6), by expanding the squares. Let $t$ be a positive integer. Put
$$
  f_t(U)=|\operatorname{tr}_N U|^{2t},\qquad I_t=\int f_t\,d{\rm Haar}.
$$
If $d(U,I)\ge\delta$, then $\delta^2\le\min_z\|U-zI\|_{\rm F}^2=2N(1-|\operatorname{tr}_N U|)$ and $f_t(U)\le\exp(-t\delta^2/N)$. Also
$$
                   I_t\ge c\,(C\sqrt t)^{-2N^2}.                       \tag{4}
$$
Indeed in an ordinary operator ball of radius $t^{-1/2}$ at I, $\operatorname{Re}\operatorname{tr}_N U\ge1-1/(2t)$ by the normalized squared column distances, hence $f_t\ge1/4$. The $U(N)$ operator packing/covering number at radius $r\le1$ is at most $(1+2/r)^{2N^2}$: use disjoint ambient real matrix operator-balls of radius $r/2$ with centers in the ambient unit ball, then a maximal separated set. Translating this cover in the group bounds the Haar mass of each ball from below by the inverse cardinality. Projectivization does not change $I_t$.

Now fix a sufficiently small **absolute** $\delta_0>0$ (chosen in §2) and $t_0=\lceil C_{\delta_0}N^3\log(2N)\rceil$. With $C_{\delta_0}$ fixed sufficiently large, $\exp(-t_0\delta_0^2/N)<I_{t_0}/4$. For each projective target $u$ the translate $f_{t_0}(u^{-1}g)$ is exactly the normalized trace of $\rho_{t_0}(u)^*\rho_{t_0}(g)$ on the full tensor. Thus its integral under $\mu^{*L}$ differs from $I_{t_0}$ by at most $\|\rho_{t_0}(\mu)^L-P_{\rm Haar}\|$, with **no dimension factor**. The self gap (T(6)) supplies uniformly across all frames a positive integer $L_0$ with this error $<I_{t_0}/4$, e.g. a constant times $\gamma_{N,t_0}^{-1}(1+N^2\log(2+t_0))$ rounded up, where $\gamma_{N,t_0}$ is T's self-energy lower bound. In particular
$$
  L_0\le \exp\exp(C_\tau N^{7+4\kappa}\log^2(2N)).
$$
The auxiliary measure has a word of length $\le L_0$ inside distance $\delta_0$ of *each* $u$, or the upper bound outside the ball would contradict its expected test value. Permitted letters are precisely these $g_l$ and their inverses (identities may be dropped). The conclusion is a deterministic word-net property of the original finite tuple, not iid mixing of physical time or a procedure to run such sequences.

## 2. Classical word refinement with an absolute projective starting precision

For $0<\epsilon<\delta_0$, every projective element $v$ within $\epsilon$ of I has a representative $e^{iH}$ with $H$ Hermitian traceless and $\|H\|_{\rm op}\le C\epsilon$: choose the scalar-minimized near-identity representative, take its principal logarithm, and subtract its mean eigenangle. The last subtraction is **projectively** free; it is not assumed the sum of small angles was initially zero. Any such $H$ has a Lie commutator $[X,Y]=iH$ with $\|X\|,\|Y\|\le C\sqrt{\|H\|}$ for anti-Hermitian traceless $X,Y$, with absolute $C$. Here is an explicit verification of the known dimension-free self-commutator bound. Order the eigenvalues of $H$ so that partial sums remain in $[-\|H\|,\|H\|]$ by always taking a nonpositive unused number when the current sum is positive, and conversely. This is possible by the zero total; zero steps cause no problem. Cyclically rotate the order just after a minimum partial sum to obtain $0\le t_j\le 2\|H\|$, $t_0=t_N=0$. In this diagonal basis let $D_{j,j+1}=\sqrt{t_j}$ and other entries zero. The diagonal of $[D,D^*]$ consists of $t_j-t_{j-1}$, the ordered eigenvalues. Now $X=D-D^*$, $Y=i(D+D^*)/2$ have the desired Lie commutator and bounds since $\|D\|\le\sqrt{2\|H\|}$. Conjugate back to the original basis.

For $A=e^X,B=e^Y$ the group commutator $[A,B]=ABA^{-1}B^{-1}$ lies within $C\epsilon^{3/2}$ of $e^{[X,Y]}$. This follows by expanding the four absolutely convergent exponential series through total order two: constant I, zero linear term and quadratic $[X,Y]$, with the omitted norm bounded by $C(\|X\|+\|Y\|)^3$ for norm sum at most one; also $\|e^{[X,Y]}-I-[X,Y]\|\le C\epsilon^2$. If $A',B'$ projectively approximate $A,B$ to $\epsilon$, remove their scalar phases. Replacing $A$ by $A'$ changes the group commutator in op norm by at most $2\epsilon\|B-I\|$ since $ABA^{-1}-A'BA'^{-1}$ is the difference of conjugations of $B-I$. Replacing $B$ by $B'$ costs at most $2\epsilon\|A'-I\|$ by applying the same estimate to the inverse commutator. Both bounds are $O(\epsilon^{3/2})$. All constants are absolute and independent of matrix dimension in this operator norm.

Given an $\epsilon$-net of words of length $L$, approximate each target by one such word. The residual is projectively within $\epsilon$ of I; correct it by the commutator above using two net words of length $L$ and their inverses. This gives a $C_*\epsilon^{3/2}$-net at length $5L$. Choose the fixed $\delta_0$ with $C_*^2\delta_0\le e^{-1}$ and small enough for all expansions. After $j$ refinements the accuracy is at most $C_*^{-2}\exp(-(3/2)^j)$ and length at most $5^jL_0$. Thus for precision $(16s)^{-1}$ it suffices to take length
$$
       L_s\le C L_0(1+\log(2+s))^{\log5/\log(3/2)}
            \le C L_0(1+\log Q)^4.
$$
This is an existence estimate for uniform group covering, not a spectral-radius inequality inferred from a single word.

For each unit $x\in W_s$, Haar averaging $\|\rho_s(u)x-x\|^2$ gives 2; choose a target with defect at least $\sqrt2$. A word approximating it to $1/(16s)$ has defect $>1$ by the projective $2s$-Lipschitz tensor estimate. If the true mean squared self-defect is $a$, every actual letter and its inverse has defect on $x$ at most $\sqrt{ka}$; telescoping a product of length $L_s$ bounds its defect by $L_s\sqrt{ka}$, with no transfer of the estimate to a different unknown vector. Thus $a\ge1/(k L_s^2)$. For a common target $y$ choose $g_{l_0}$ of at most the root-mean-square target defect and apply the same self argument afresh to the actual two-frame tuple $g_{l_0}^{-1}g_l$. Its mean self-defect is at most four times the original common-target energy. Enlarging $C_\tau$ in (1) absorbs $4k C^2L_0^2$, proving (2). The statement concerns every finite degree, not a degree-independent $L^2(PU(N))$ spectral gap.

## 3. Weighted true symbolic transfer and finite chronological character output

Use the central-window proof d8951978, (1)–(9), as specialized with degree growth in 69a199ce §2. All estimates are in the genuine fibre metric. The modifications required to avoid the previous factor $Q^4$ are as follows. In $\|\cdot\|_{s,\beta}$, each actual iterate of input norm at most one has sup norm at most one and Hölder seminorm $\le C Q$ by the same Lasota–Yorke estimate $[\mathcal L f]_\beta\le\theta[f]_\beta+CQ\|f\|_\infty$. The undoing of the true one-body future gauge, amplified by the balanced tensor, still costs only $CQ$ in the physical small-translation argument. The same Jensen loss sum, bounded by one for sup-normalized data, therefore gives for a central two-direction window of half-length $h$ in $m_1\ge10h$
$$
 \|\mathcal L^{m_1}f\|_2\le C\gamma^{-1/2}
 \{h/\sqrt{m_1}+Q[(1+R)\lambda^{-h}]^{\delta'}\},
$$
where $\gamma$ is the common-target lower (2). Choose $h=C(1+\log(2+R)+\log Q+\log(2/\gamma))$ rounded up and $m_1=\lceil C_\eta h^2/\gamma\rceil$. For the fixed small $\eta>0$ needed below, this gives $\|\mathcal L^{m_1}f\|_2\le\eta$, **not** $\eta/Q$. Scalar Parry smoothing over $J=C_\eta(1+\log Q)$ further steps turns this into sup norm $\le2\eta$, since the initial scalar norm function has Hölder seminorm $\le C Q$ and invariant mean bounded by $\eta$. This sup bound holds at all later steps by contraction. After the next $J$ steps Lasota–Yorke gives the scaled seminorm $\le C\theta^J+C'\eta$. Choose $\eta$ and the constant in $J$ so the full weighted norm is at most $1/2$. This works for every starting vector function in the fibrewise Haar complement, and the same genuine coordinate gauge as the one-body proof, not a re-splitting depending on the test. Absorb the factors involving $\log R$ and $\log T_N$ into a single enlargement of $C_\tau$ from the energy estimate, and use $(1+\log Q)^2$ for the $h^2$ growth. This proves (3). All steps preserve the full invariant/complement bundle decomposition as before.

We record the degree-dependent finite trace control needed for normalized class tests. Let $\rho$ be any invariant subrepresentation of $\rho_s$, of complex dimension $d_\rho$, and use the exact finite locally constant approximants in 69a199ce §2. Sup error of each cocycle $\le C Qe^{-bv}$ and weaker Hölder error $\le C Qe^{-b'v}$ are unchanged; in weighted operator norm the difference of transfers is $\le C Qe^{-b'v}$ by the product rule and $[f]\le Q\|f\|_{s,\beta}$. All approximate powers have weighted operator norm $\le C$ by the same Lasota–Yorke bound. Thus $C M_{N,s}Qe^{-b'v}\le1/4$ makes the approximate operator contract by $3/4$ per block, uniformly. For a rectangle $I$ in the physical twist base use the centered $[-p,p]$ cylinder test, reroot, and finite trace of 5176d703 §§1–2. Its arbitrary noncommuting multiplier has weighted norm $\le Ce^{Cp}$, and the finite complementary trace dimension divided by $d_\rho$ is at most $K^v$. The normalized result, writing $P_m(I)$ for the true geometric counting probability, is
$$
 \left|\mathbb E[\mathbf1_I\,\chi_\rho(V_{\theta,m})/d_\rho]
       -P_m(I)\int\chi_\rho/d_\rho\right|
 \le C\left[e^{Cp}K^v(3/4)^{\lfloor m/M_{N,s}\rfloor}
     +m Q e^{-bv}+\vartheta^p+\rho_0^{m-2p}+e^{-b''m}\right],          \tag{5}
$$
for $m\ge2p+1$, $v\ge2p+2$, $v\ge C(1+\log Q+\log(2+M_{N,s}))$, with fixed $\beta,b,b'',\vartheta,\rho_0,K$ independent of $N,s$. The first term estimates the actual finite trace of the product, not the spectral radius of an unweighted transfer against a noncommuting mark. The bound holds with the same RHS for **every** subrepresentation, independent of its dimension, because the character was normalized before the trace estimate. For trivial representations the left side is zero. No normalized matrix coefficient of the *untwirled physical return* is inferred from this conjugacy-invariant comparison.
