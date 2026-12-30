# Actual Gaussian-seed CMV depth Gram budgets and adaptive backward endpoint criterion

**Scope.** For a deterministic simple spectrum, an auxiliary normalized complex Gaussian cyclic vector is used only to select and freeze one set of spectral weights. It leaves eigenangles exactly unchanged. This source proves an actual linear-depth two-sided positive Gram/reflection-energy bound, a growing logarithmic-prefix coefficient estimate for the literal fixed BGS map, and a quantitative obstruction to deriving sharp linear-depth CMV radial profile from exact native short complex traces. It does not prove that the literal map satisfies the finite-depth CMV small-coefficient cap, sharp radial profile, path tightness or general marked phase terms needed for the deterministic block-area and terminal floor criterion. No independent eigenphase ensemble is introduced. Part II strengthens the earlier deterministic terminal-floor mechanism: a single integrated Gram curve replaces the separate coefficient cap and radial clock, and backward current-state signed tests replace actual path tightness and past-history conditions. The actual mean integrated curve and general backward marked tests remain open.

## 1. Deterministic all-depth Gram identity and Gaussian selection

Let $N\ge2$ and let $z_1,\ldots,z_N$ be distinct fixed circle points, the actual eigenvalues when applying this to a unitary. Let $E_i$ be independent rate-one exponentials, $S=\sum_i E_i$, $w_i=E_i/S$. These are exactly the Haar complex vector's squared coordinates in the actual eigenbasis (normalize independent circular complex Gaussians). All weights are positive almost surely, and no spectral point moves. For $1\le j\le N$ write
\[
 G_j(w)=(\sum_i w_i z_i^{s-r})_{0\le r,s<j},\qquad
 D_j(w)=\det G_j(w)>0,
\]
and $D_j^0=D_j(1/N,\ldots,1/N)$. In the fixed BGS setting $G_j^0$ is the actual normalized Hilbert--Schmidt time-Krylov Gram, with coefficients $p_{s-r}/N$ for $p_m=\operatorname{Tr}U_N^m$. Both matrices have unit diagonal, hence $D_j^0\le1$ by Hadamard. The Cauchy--Binet formula in the finite Vandermonde matrix gives
\[
 D_j(w)=\sum_{|I|=j}|\Delta(z_I)|^2\prod_{i\in I}w_i,\qquad
 D_j^0=N^{-j}\sum_{|I|=j}|\Delta(z_I)|^2 .
\tag{1}
\]
For every such subset $I$,
\[
 E_w\prod_{i\in I}w_i=\frac{(N-1)!}{(N+j-1)!} .
\]
Indeed the density of $w$ is constant $(N-1)!$ on its simplex by the elementary transformation $(E_i)\mapsto(S,w)$ with Jacobian $S^{N-1}$; integrating the monomial, or comparing $E\prod_{i\in I}E_i=1$ against $E S^j=(N+j-1)!/(N-1)!$, proves the formula. Thus the exact expected determinant is
\[
 \boxed{\ E_w D_j(w)=D_j^0\prod_{r=0}^{j-1}(1+r/N)^{-1}.\ }
\tag{2}
\]
In particular this controls the whole linear-depth profile, not only a fixed-size Gram. Let
$L_j=-\log D_j(w),\ L_j^0=-\log D_j^0,\ h_{N,j}=\sum_{r=0}^{j-1}\log(1+r/N).$
For any $t>0$, Markov and (2) give
\[
 \Pr_w\{L_j<L_j^0+h_{N,j}-t\}\le e^{-t}.
\tag{3}
\]
Taking $t=4\log N$ and a union bound, this lower estimate holds simultaneously for all $1\le j\le N$ with failure probability at most $N^{-3}$. Thus it is available for a single frozen seed, with no residual randomization of the eigenphases.

There is a complementary upper bound with an explicit deterministic Gram input. Normalize the positive Vandermonde subset weights
\[
 \pi_{j,I}=\frac{|\Delta(z_I)|^2}{\sum_{|R|=j}|\Delta(z_R)|^2},\qquad
 \pi_{j,i}=\sum_{I\ni i}\pi_{j,I}.
\]
Then $0\le\pi_{j,i}\le1$ and $\sum_i\pi_{j,i}=j$. The exact identity (1) and the elementary log-sum Jensen inequality give
\[
 \log(D_j(w)/D_j^0)\ge\sum_i\pi_{j,i}\log(Nw_i),
 \quad
 L_j\le L_j^0+\sum_i\pi_{j,i}(-\log E_i)+j\log(S/N).
\tag{4}
\]
Let $\gamma=-\int_0^\infty e^{-u}\log u\,du$ be Euler's constant. The centered variable $Y=-\log E-\gamma$ has a finite exponential absolute moment in a neighborhood of zero: for $0<a<1$, $Ee^{a|\log E|}\le\int_0^1u^{-a}du+\int_1^\infty u^ae^{-u}du<\infty$. Consequently for absolute fixed $a_0,C>0$, $\log E e^{vY}\le C v^2$ for $|v|\le a_0$ (expand at zero, using the bounded exponential second-derivative moment). Since $\sum_i\pi_{j,i}^2\le j$, independence and the exponential Markov bound give
\[
 \Pr\{ |\sum_i\pi_{j,i}Y_i|> t\}\le 2\exp[-c\min(t^2/j,t)] .
\]
All $\pi_{j,i}$ are deterministic, conditioned on the fixed spectrum. Similarly $E_i-1$ have log-moment generating function $-v-\log(1-v)$, bounded by $Cv^2$ for $|v|\le1/2$, so $|\log(S/N)|\le C\sqrt{\log N/N}$ except on probability $O(N^{-4})$ for a sufficiently large $C$ (large $N$; bounded cases absorb in constants). Taking sufficiently large absolute constants and a union bound over $j$, the upper bound in (4) simultaneously becomes
\[
 \boxed{\begin{split}
 L_j^0+h_{N,j}-4\log N\ \le\ L_j\ \le\ L_j^0+\gamma j
  +C\{\sqrt{j\log N}+\log N+j\sqrt{\log N/N}\},\qquad 1\le j\le N,
 \end{split}}\tag{5}
\]
with failure probability $O(N^{-3})$, uniformly over the deterministic supports. All variables in this statement are finite and positive where logarithms are taken. Thus each spectrum admits a particular positive normalized Gaussian-vector realization satisfying (5), which may be frozen; on an exponential tower one can also choose independent vectors and obtain eventual almost sure validity by Borel--Cantelli. Nothing here assumes a microscopic spectral law or estimates $D_j^0$ with an artificial spectrum.

## 2. Positive actual finite-depth reflection consequences

Let $\alpha_l$ be the Verblunsky parameters of the selected weighted measure and $\ell_l=-\log(1-|\alpha_l|^2)$ for $0\le l\le N-2$. Triangular Gram--Schmidt gives $D_j=\prod_{r=0}^{j-1}\|\Phi_r\|_w^2$. The Szegő norm recurrence $\|\Phi_{r+1}\|_w^2=(1-|\alpha_r|^2)\|\Phi_r\|_w^2$ follows directly from finite orthogonality and the monic Szegő recurrence; $\|\Phi_0\|^2=1$. Hence
\[
 L_j=\sum_{l=0}^{j-2}(j-1-l)\ell_l,
\tag{6}
\]
with empty sum for $j=1$. The same identity applies to unweighted support. In particular at $j=\lfloor cN\rfloor$, $0<c\le1$, equation (5) yields
\[
 \frac{L_j}{N}\ge \frac{L_j^0}{N}+h(c)-o(1),\qquad
 \frac{L_j}{N}\le\frac{L_j^0}{N}+\gamma c+o(1),\quad
 h(c)=(1+c)\log(1+c)-c .
\tag{7}
\]
The error bounds are deterministic on the selected set; $h_{N,\lfloor cN\rfloor}/N\to h(c)$ by Riemann sum. In particular $L_j^0\ge0$ and $h(c)>0$ for every $c>0$, so at **every fixed positive fraction of the full actual CMV depth** there is a positive reflection-energy lower bound, even with no native estimate of the deep unweighted Gram. Moreover
\[
 \sum_{l=0}^{j-2}|\alpha_l|^2\ \ge\ 1-\exp[-L_j/(j-1)]
 \ \ge\ 1-\exp[-h(c)/c]-o(1).
\tag{8}
\]
Indeed (6) implies $\sum\ell_l\ge L_j/(j-1)$; for numbers $a_l=|\alpha_l|^2\in[0,1)$, induction gives $\prod(1-a_l)\ge1-\sum a_l$. Exponentiation proves (8), without any small-coefficient cap. This genuinely concerns the selected actual native coefficients at linear indices. It is only a positive lower bound, not the desired sharp $-\log(1-c)$ radial profile or individual upper bound. In particular if a large coefficient dominates, the inequality remains valid.

The proposed finite-depth radial profile in the block-area criterion is $\sum_{l<\lfloor uN\rfloor}|\alpha_l|^2\to -\log(1-u)$ uniformly on each fixed $[0,c]$, $c<1$, with $a_N=\max_{l<cN}|\alpha_l|\le N^{-1/2+o(1)}$. If the sharp uniform radial profile holds for a frozen seed satisfying (5), its uniform continuous limit already implies vanishing maximal coefficient as proved in Part II. Then $\ell_l=|\alpha_l|^2+O(|\alpha_l|^4)$ uniformly up to $cN$; the cumulative fourth-power error tends to zero since it is at most $C a_N^2\sum_{l<cN}|\alpha_l|^2$. Summation by parts in (6) thus gives the precise implication
\[
 L_{\lfloor cN\rfloor}/N\longrightarrow F(c)=\int_0^c(c-u)\frac{du}{1-u}=c+(1-c)\log(1-c).
\tag{9}
\]
Accordingly the actual unweighted spectral Gram must satisfy the following two-sided necessary finite-depth diagnostic:
\[
 \max(0,F(c)-\gamma c)\ 
 \le\liminf_N L_{\lfloor cN\rfloor}^0/N
 \le\limsup_N L_{\lfloor cN\rfloor}^0/N\le F(c)-h(c).
\tag{10}
\]
The sharp radial profile in this implication is **not proved** here. Equation (10) isolates a concrete positive spectral geometry target that is already expressible solely in literal trace data through $\lfloor cN\rfloor$.

## 3. Actual growing logarithmic-prefix radial law and cap

For the actual fixed map $U_N=e^{iN10^{-80}A_N}M_N$, use the established native exponential trace bound of TRACE-113/FM-013 (also stated in `record/remaining_breakthrough_task_20261021.md`): $|p_m|\le C a^m$ for all positive integers $m$ and all sufficiently large odd $N$, with fixed $a>1,C$. Choose fixed $0<\delta<1/2$ and sufficiently small $c_0>0$ such that $2c_0\log a<\delta$, and let $K=\lfloor c_0\log N\rfloor$. Then $\max_{1\le |m|\le 2K}|p_m|\le C N^\delta$, using $p_{-m}=\bar p_m$. This section applies at simple-spectrum dimensions (e.g. all $N=41^n$ of the native map). With the Gaussian seed before freezing put
\[
 X_m=N^{-1/2}\sum_i(E_i-1)z_i^m,\qquad 1\le m\le K .
\]
These variables satisfy exact second moments $E|X_m|^2=1$ and
\[
 E X_m\bar X_n=p_{m-n}/N,\qquad E X_m X_n=p_{m+n}/N.
\]
For centered rate-one exponential $Y=E-1$, the fourth cumulant is $EY^4-3(EY^2)^2=9-3=6$. Expanding four independent centered factors and retaining the three index pairings plus the one-index cumulant gives the exact covariance
\[
 \operatorname{Cov}(|X_m|^2,|X_n|^2)=|p_{m-n}/N|^2+|p_{m+n}/N|^2+6/N.
\tag{11}
\]
This remains true with repeated labels for the raw auxiliary moment calculation, though the simple-support CMV alignment here assumes positive distinct weights. The trace bound and (11) imply
\[
 \operatorname{Var}\left(\frac1K\sum_{m=1}^K|X_m|^2\right)
 \le 1/K+O(N^{2\delta-2}+N^{-1})=o(1).
\tag{12}
\]
Thus this growing collection has mean-square radial energy tending to one per coordinate, without joint Gaussian independence at growing length.

Also the centered exponential moment bound from §1, applied to real/imaginary parts of each $X_m$ with coefficients of absolute value at most one, gives $\max_{m\le K}|X_m|\le C\sqrt{\log N}$ with failure probability $O(N^{-3})$ for sufficiently large $C$. Together with normalization $S/N=1+O(\sqrt{\log N/N})$ and $p_m/\sqrt N=o(1)$ uniformly, the actual weighted moments $\mu_m=\sum_iw_i z_i^m$ satisfy
\[
 s:=\max_{m\le K}|\mu_m|\le C\sqrt{\log N/N},\quad
 \frac{N}{K}\sum_{m\le K}|\mu_m|^2\xrightarrow{\Pr}1 .
\tag{13}
\]
For the energy statement use $\sqrt N\mu_m=(X_m+p_m/\sqrt N)/(S/N)$ and (12), with Cauchy for the mean cross term.

Finally $G_m(w)=I+E_m$ with $\|E_m\|_{op}\le K s=o(1)$ simultaneously for $m\le K$. Write the monic polynomial $\Phi_m(z)=z^m+\sum_{l<m}c_l z^l$, and $b=(\mu_m,\ldots,\mu_1)^T$. Orthogonality gives $c=-G_m^{-1}b$, hence $\alpha_{m-1}=\overline{(G_m^{-1}b)_0}$. Its difference from $\bar\mu_m$ is bounded more tightly than a whole-vector error: since $G_m^{-1}-I=-E_mG_m^{-1}$ and $G_m$ is Hermitian,
\[
 |\alpha_{m-1}-\bar\mu_m|\le\|e_0^*E_m\|_2\|G_m^{-1}\|\|b\|_2
 \le \frac{K s^2}{1-Ks}=O(K\log N/N).
\tag{14}
\]
Therefore the selected actual seed obeys the simultaneous growing logarithmic-depth estimates
\[
 \boxed{\quad \max_{j<K}|\alpha_j|\le C\sqrt{\log N/N},\qquad
 \frac{N}{K}\sum_{j<K}|\alpha_j|^2\xrightarrow{\Pr}1 .\quad}
\tag{15}
\]
The same energy statement holds for $\ell_j$ because the cap makes the fourth-power correction negligible relative to $K/N$. Equations (5) and (15) are compatible selections: the high probability event (5) and the (15) events with suitable deterministic vanishing tolerances have simultaneous probability tending to one, so one can pick and freeze one cyclic seed at each sufficiently large simple dimension, obtaining these bounds with a deterministic convergent radial law along that selected sequence. In particular the actual log-depth energy does not follow merely from the earlier fixed-dimensional Gaussian limit. It does not supply estimates at $j=\lfloor cN\rfloor$ other than the weaker positive budget in (7)-(8).

## 4. Explicit exact-prefix obstruction at linear depth

At $j=N$, the Vandermonde identity gives $D_N^0=N^{-N}|\Delta(z)|^2$, hence $L_N^0$ is the usual circular discriminant deficit $\mathcal D_N=N\log N-\log|\Delta(z)|^2$. Equality (1) at full dimension gives the exact weighted budget
\[
 L_N=\mathcal D_N-N\log N-\sum_i\log w_i,
 \qquad \frac{-N\log N-\sum_i\log w_i}{N}\xrightarrow{\Pr}\gamma.
\tag{16}
\]
The limit is the elementary law of large numbers for $-\log E_i$ and $\log(S/N)$, both already controlled in §1. If a sequence of positive Gaussian seeds with this entropy limit satisfied the sharp radial condition (15) of the terminal block criterion up to a fixed fraction $c$, positivity and $\ell_j\ge|\alpha_j|^2$ give, even without the coefficient cap,
\[
 \liminf_N \mathcal D_N/N\ge c-\gamma.
\tag{17}
\]
Indeed the relevant partial sum in (16), divided by $N$, is bounded below by the Riemann--Stieltjes integral $\int_0^c(1-u)d[-\log(1-u)]=c$; the positive remaining coefficients can only increase the budget. This is a necessary positive-density obstruction to sharp CMV radial energy, not by itself a weak-sine test. Letting all fixed $c<1$ tend to one gives the known sharp necessary discriminant density $1-\gamma$ by this stronger CMV route, not a proof of the underlying weak law.

There exist **nonnative** comparison families with precisely the actual complex short prefix of §3, exact native determinant, eigenbasis chosen equal to the true one, and $\mathcal D_N/N\to0$. Use the exact low-clock spectral surgery theorem `exact_low_trace_surgery_and_sharp_discriminant_energy_indistinguishability.md`, displayed (1)-(2), from the regular $N$-clock with target $p_m$ up to $K$ (after first rotating the clock to match determinant). Choose $c_0$ even smaller if necessary, so the exact inverse-smallness condition and $K^6 W^3/N=o(N)$ hold, where $W=1+A+B$, $A=1$ for the starting clock through $2K<N$ and $B\le C N^\delta$ from the target short traces. The theorem preserves determinant, simple spectrum and changes discriminant by
\[
 \sum_{m\le K}|p_m|^2/m+O(K^6W^3/N)=o(N)
\]
because $2\delta<1$ and $3\delta<2$ (both follow from the chosen $\delta<1/2$). Realize this comparison spectrum in the actual eigenbasis if desired; the physical operator itself is unchanged in the native results of §§1--3. The comparison has all the exact short-trace inputs used in (15) and hence the same frozen-seed logarithmic coefficient law, while by (16) its full weighted reflection budget is $\gamma N+o(N)$ on the typical Gaussian-entropy set. At any fixed depth $c>\gamma$ this strictly contradicts the sharp radial profile, with positive integrated deficit at least $c-\gamma$ in (17). Thus one cannot prove that profile from these actual short trace inputs, determinant and eigenvector information alone. This is a specific obstruction to the proposed CMV finite-depth profile, not a native counterexample to the original weak-sine law.

## 5. Boundaries and usable native tests

The all-depth estimate (5) works directly with the literal actual trace Gram and gives positive linear-depth information (7)-(8) even if all long trace information is missing. To evaluate the sharp clock profile one still has to control the actual deep unweighted determinant and more finely the individual weighted Schur steps, and the general marked block residuals involve the same common-origin relative phase. The Gaussian vector is unitarily invariant, so purely eigenvector-dependent delocalization at the physical position coordinates cannot by itself determine these random-weight CMV statistics of fixed spectral support. The exact native short-time trace envelope proves (15), but the support-preserving comparison in §4 rules out inferring a finite-depth sharp profile from that envelope and the other short data alone. No new native trace form-factor estimate, sharp $J_2$ value, or BGS weak limit is asserted.

## Part II. Adaptive block and backward current-state criterion

### II.1. Integrated Gram curve supplies radial profile and the needed smallness

Keep the fixed simple $N$-point spectrum and any selected positive cyclic weights of the companion, and let $D_j(w)>0$ be its monomial Gram determinants, $D_0=D_1=1$. Put $L_j=-\log D_j$, $\ell_j=-\log(1-|\alpha_j|^2)$ for $0\le j\le N-2$. The exact Szegő norm recurrence gives
\[
 L_j=\sum_{l=0}^{j-2}(j-1-l)\ell_l,\qquad
 L_{j+1}-L_j=\sum_{l=0}^{j-1}\ell_l.
\tag{A1}
\]
All $\ell_j\ge0$, so the linear interpolation $f_N$ of points $(j/N,L_j/N)$ is convex and nondecreasing. Suppose simply that at every fixed $0\le u<1$,
\[
 f_N(u)\longrightarrow F(u):=u+(1-u)\log(1-u).
\tag{A2}
\]
We show that this condition implies exactly the needed radial clock, without any individual $N^{-1/2+o(1)}$ cap. For any fixed $0<u<1$, by convexity the slopes of $f_N$ at mesh points tending to $u$ are bounded above and below by secants using fixed points $u\pm\eta$ and $u\pm2\eta$ for sufficiently small $\eta>0$. Pointwise (A2), followed by $\eta\downarrow0$, bounds both by $F'(u)=-\log(1-u)$. The slopes are nonnegative and monotone, so their convergence to this continuous target is uniform on every fixed $[0,c]$, $c<1$: a finite subdivision on an interior compact interval and monotonicity give uniform squeezing; near zero, bound between zero and the slope at a fixed small positive point and use $F'(A0)=0$. To handle the last mesh point just beyond $c$, run the same argument on a larger fixed $c'<1$.

By (A1), this gives uniform cumulative logarithmic reflection profile, and successive differences show $\max_{j<cN}\ell_j\to0$. Since $0\le \ell-(1-e^{-\ell})\le \ell^2/2$ for $\ell\ge0$,
\[
 \sup_{0\le u\le c}\left|Q_N(u)+\log(1-u)\right|\to0,\qquad
 Q_N(u)=\sum_{0\le j<\lfloor uN\rfloor}|\alpha_j|^2,
 \quad a_N(c):=\max_{j<cN}|\alpha_j|\to0.
\tag{A3}
\]
Indeed the cumulative difference between $\ell_j$ and $|\alpha_j|^2=1-e^{-\ell_j}$ is bounded by half the maximum $\ell_j$ times the bounded cumulative logarithmic profile. Conversely if (A3) holds, the quadratic-to-log difference is $o(1)$ on each fixed $c<1$, and (A1) with a Riemann--Stieltjes sum yields (A2). Thus (A2) is equivalent to the uniform sharp radial clock on each fixed depth; importantly, it implies only $a_N(c)\to0$, which will suffice below. It does not assert that the native mean profile equals $F$.

#### Frozen Gaussian vectors: the actual integrated curve is asymptotically deterministic

Use the notation of the Part I above. Let the independent weight variables be $E_i$ of rate-one exponential law, $y_i=\log E_i$, $S=\sum E_i$, $w_i=E_i/S$. The exact weighted Vandermonde expansion gives, for fixed support and each $j$,
\[
 L_j=L_j^0-F_j(y)+j\log(S/N),\qquad
 F_j(y)=\log\sum_{|I|=j}\pi_{j,I}\exp\Big(\sum_{i\in I}y_i\Big).
\tag{A4}
\]
Here the positive subset probabilities $\pi_{j,I}$ depend only on the fixed spectrum, not on the vector. The derivative of $F_j$ in any one coordinate is its tilted inclusion probability between zero and one (finite positive sum, differentiate directly). Thus it is coordinatewise 1-Lipschitz uniformly over supports and all $j$.

For completeness, expose $y_1,\ldots,y_N$ in order. The Doob martingale increments of $F_j$ are, conditional on the exposed past, centered functions of the next $y_i$ that are 1-Lipschitz: conditional averages over independent future variables preserve the coordinate Lipschitz bound. If $H$ is any 1-Lipschitz real function then $|H(y)-H(0)|\le|y|$, so the centered $H(y)-EH(y)$ has an absolute exponential moment uniformly over such $H$ for some fixed positive exponent, since $E e^{a|y_i|}<\infty$ for $0<a<1$. Expanding the conditional log moment-generating function at zero gives a uniform bound $C\lambda^2$ for $|\lambda|\le a_0$ sufficiently small. Iterating conditional expectations and optimizing the exponential Markov bound yields
\[
 \Pr\{|F_j-EF_j|>t\}\le2\exp[-c_1\min(t^2/N,t)].
\tag{A5}
\]
The constants do not depend on support or $j$. Taking $t=C\sqrt{N\log N}$ with sufficiently large $C$ and a union bound over the $N$ depths gives simultaneous concentration.

The common normalization obeys $\Pr(|\log(S/N)|>C\sqrt{\log N/N})=O(N^{-4})$ by the elementary exponential Chernoff estimate. Also $E|\log(S/N)|=O(N^{-1/2})$: on $S/N\ge1/2$, use $ |\log t|\le2|t-1|$ and variance $1/N$. On $S/N<1/2$, Chernoff gives $\Pr(S/N< e^{-s})\le\exp[N(1-s-e^{-s})]$ for $s\ge\log 2$. The exponent is negative at $\log2$ and has derivative at most $-N/2$ thereafter, so its integrated tail (and the threshold boundary term) is exponentially small. Consequently (A4)-(A5) prove on a simultaneous high-probability set
\[
 \boxed{\max_{1\le j\le N}|L_j-E_w L_j|\le C\sqrt{N\log N}.}\tag{A6}
\]
In particular the weighted free-energy curve divided by $N$ is uniformly concentrated around its deterministic mean function of the actual support. If that mean curve converges pointwise to $F$ of (A2), one frozen vector can be chosen from the simultaneous high-probability event to satisfy (A2). The further backward marked conditions below must also hold for those selected arrays; (A6) does not establish them or the deterministic mean curve.

### II.2. Adaptive blocks: no separate coefficient cap is required

Use the exact relative-phase recursion of the terminal-block companion, 
$\psi_{j+1}=x/N+T_{A_j}(\psi_j)$, $A_j=\alpha_j B_j(e^{i\theta})$, 
where the single uniform common origin is the only randomness after weights have been frozen. Write vector states $v=(\psi(x_i))_{1\le i\le d}$, for fixed $x_i>0$. Fix $c<1$ and $k_c=\lfloor cN\rfloor$. Partition indices $0,\ldots,k_c-1$ into consecutive blocks of length at most $L_N\to\infty$, chosen so
\[
 L_N^2 a_N(c)\to0,\qquad L_N/\sqrt N\to0.
\tag{A7}
\]
Such a choice exists by (A3), e.g. integer part of $\min(a_N(c)^{-1/3},N^{1/4})$ with the first term omitted if $a_N(c)=0$. Choosing a different mesh for each fixed depth is harmless, as no simultaneous shrinking terminal window is required.

For a block $b\le j<b+L_b$, put $q_b=\sum_{j\in b}|\alpha_j|$, $Q_b=\sum_{j\in b}|\alpha_j|^2$, $\Delta u_b=L_b/N$. Let $Z_b,W_b,I_b$ have exactly the definitions (8) of the terminal-block companion. Its second-order recursion is valid with the sharpened deterministic error
\[
 v_{b+L_b}-v_b=\mathbf x\Delta u_b+F(v_b,Z_b)+H_b(v_b)+R_b,
 \qquad |R_b|\le C_{\mathbf x}(q_b^3+q_b\Delta u_b),
\tag{A8}
\]
where coordinatewise $F(v,Z)=2\operatorname{Im}[(e^{iv}-1)Z]$ and $H_b$ is exactly the quadratic expression (9) of that source. To see the sharper remainder, repeat its deterministic Taylor audit with $\sum |F|\le Cq_b$, $\sum |G|\le C\sum |\alpha_j|^2\le Cq_b^2$, logarithm cubic remainder at most $C\sum|\alpha_j|^3\le Cq_b^3$. The true within-block displacement is at most $C_{\mathbf x}(q_b+\Delta u_b)$, and replacing the linear displacement by the frozen first-order sums costs at most $C_{\mathbf x}(\Delta u_b+q_b^2)$ since $q_b\le L_N a_N(c)=o(1)$. These estimates in the same Taylor expansion prove (A8) with an absolute uniform bound independent of pointwise block shape. By Cauchy--Schwarz,
\[
 \sum_b q_b^3\le (L_N a_N(c))\,L_N\sum_{j<k_c}|\alpha_j|^2=o(1),\qquad
 \sum_b q_b\Delta u_b\le \frac{L_N}{N}\sum_{j<k_c}|\alpha_j|=o(1).
\tag{A9}
\]
The last bound is at most $L_N\sqrt{Q_N(c)/N}$. Thus the full deterministic endpoint error tends to zero with no rate for $a_N(c)$ besides its vanishing.

The unmarked and restricted Hardy current-state cancellations of the companion survive these adaptive blocks with summable $O(q_b^3)$ errors. Indeed the exact first-order Möbius difference gives $B_j(z)=z^{j-b}B_b(z)+O(q_b)$ on the circle, so $Z_b=B_bP_b+O(q_b^2)$, $W_b=B_b^2 P_b^{(A2)}+O(q_bQ_b)$, $Z_b^2=B_b^2P_b^2+O(q_b^3)$. In the unmarked covariance/area calculation, $|E B_j\bar B_h|\le C\sum_{r=h}^{j-1}|\alpha_r|$ for $j>h$; multiplying by $|\alpha_j\alpha_h|$ and summing gives $O(q_b^3)$. The analytic current-state marks of total nonnegative degree at most two annihilate the leading $B_b^2$ terms exactly as before. These partial cancellations do not establish the general tests below.

### II.3. Backward comparison: one current-state signed test per endpoint observable

The terminal floor transfer requires only weak convergence of the same-time vector of relative phases at each fixed $c<1$; it does not require the relative-phase path law at preceding depths. A backward-generator comparison therefore removes native history-dependent marks and path tightness completely.

For the fixed finite endpoint parameters $x_i>0$, define smooth bounded vector fields $V_1(v)_i=2\sin v_i$ and $V_2(v)_i=2(\cos v_i-1)$. Write
\[
 \mathcal A g=\tfrac14(V_1V_1^{\mathsf T}+V_2V_2^{\mathsf T}):D^2g.
\tag{A10}
\]
For every actual deterministic block, let $P_b$ be the one-step transition operator of a **reference** diffusion of time one with generator $\Delta u_b\,\mathbf x\cdot\nabla+Q_b\mathcal A$. Equivalently its Itô noise coefficients over this unit interval are $\sqrt{Q_b/2}V_1,\sqrt{Q_b/2}V_2$. This diffusion is just a reference test-function construction; it does not randomize the original angle or the actual coefficients. For a terminal $f\in C_c^\infty(\mathbb R^d)$, define deterministic smooth backward tests $g_{b+L_b}=P_{b+L_b}\cdots P_{\text{last}} f$ (empty product $f$ at $k_c$), and $g_b=P_b g_{b+L_b}$. No unknown native joint law occurs in these tests beyond the positive scalar sequence $Q_b$.

All these $g_b$ have uniformly bounded derivatives through order four on $\mathbb R^d$, with constants depending on $f,\mathbf x,c$ and a bound for $Q_N(c)$, not on the mesh. Here is a justification of the uniformity: concatenate the reference intervals and rescale each by its positive total clock $\Delta u_b+Q_b$, giving a diffusion on a time interval of length $c_N+Q_N(c_N)=O(1)$, with drift coefficient at most $|\mathbf x|$ and the two smooth noise vector fields multiplied by deterministic factors of absolute value at most one. All spatial derivatives of the noise vector fields are uniformly bounded. The stochastic variational equations for the first through fourth spatial derivatives of the flow have bounded linear coefficients and lower-order polynomial forcing; differentiating the Picard integral equations proves these variational equations, and Itô moment estimates/Gronwall inductively bound all their finite moments over this bounded time interval. The chain rule and the bounded smooth terminal $f$ give the asserted derivative norms. This is the elementary smooth-coefficient diffusion semigroup derivative estimate; no spatial ellipticity is needed. It follows by two iterations of Itô's formula (or the generator integral formula) that
\[
 P_b g_{b+L_b}(v)=g_{b+L_b}(v)+\Delta u_b\,\mathbf x\cdot\nabla g_{b+L_b}(v)
 +Q_b\mathcal A g_{b+L_b}(v)+r^{\rm ref}_b(v),
 \quad \sup_v |r^{\rm ref}_b(v)|\le C_f(\Delta u_b+Q_b)^2 .
\tag{A11}
\]
Indeed the generator on each unit interval is a fixed linear combination of a bounded first-order and a smooth bounded second-order differential operator. Its square acting on the uniformly $C^4$-bounded function is bounded by $C_f(\Delta u_b+Q_b)^2$; the transition semigroup is a contraction in supremum norm. The sum of (A11) remainders tends to zero since $\sum_b(\Delta u_b+Q_b)=O(1)$ and the largest of these clocks tends to zero by (A3),(A7).

For the true deterministic update, Taylor (A8) with the same test and (A9) gives
\[
 \begin{split}
 g_{b+L_b}(v_{b+L_b})-g_{b+L_b}(v_b)
 ={}&\Delta u_b\,\mathbf x\cdot\nabla g_{b+L_b}(v_b)+Q_b\mathcal A g_{b+L_b}(v_b)\\
 &+\mathcal R_b(v_b,\theta)+r_b(\theta),\quad
 \sum_b\sup_\theta|r_b(\theta)|=o(1),\\
 \mathcal R_b(v,\theta)={}&\nabla g_{b+L_b}(v)\cdot[F(v,Z_b)+H_b(v)]\\
 &+\tfrac12D^2g_{b+L_b}(v)[F(v,Z_b),F(v,Z_b)]-Q_b\mathcal A g_{b+L_b}(v).
 \end{split}\tag{A12}
\]
The Taylor remainder bound uses the uniform $C^3$ norms, $|F\!|\le C_d q_b$, $|H_b|\le C_d q_b^2$, and (A9), plus $\sum_b(\Delta u_b)^2=o(1)$. The displayed residual is a known bounded-smooth-coefficient linear combination of the same eight real drivers of the earlier block criterion: the two components of $Z_b$, the real and imaginary parts of $Z_b^2,W_b$, $|Z_b|^2-Q_b$, and $I_b$. The last subtraction exactly cancels the isotropic reference covariance, since $F_i=V_{1,i}\operatorname{Re}Z_b+V_{2,i}\operatorname{Im}Z_b$. Every mark in (A12) involves the actual **current block state only** and the explicit deterministic backward functions constructed from the positive clocks $Q_b$.

Here is the sole remaining signed condition in this strengthened criterion, for every fixed $c<1$, every finite positive list $x_i$, and every terminal $f\in C_c^\infty(\mathbb R^d)$:
\[
 \boxed{\qquad \sum_{\text{blocks }b} E_\theta\,\mathcal R_b(v_b,\theta)\longrightarrow0.\qquad}\tag{A13}
\]
One may prove it by vanishing of the separate eight driver sums with their respective explicit derivative marks; (A13) also permits cancellation across drivers. It requires no full path tightness, independent block refreshment, history conditioning, or generic classes of native random test functions. In particular it is strictly less demanding than proving a full functional martingale problem for the actual relative phases. The general current-state (A13) for the actual native map remains open, notwithstanding the restricted Hardy cancellation in §2.

By (A11)-(A12) and the identity $g_b=P_b g_{b+L_b}$, telescoping actual origin expectations gives
\[
 E_\theta f(v_{k_c})-g_0(v_0)=\sum_b E_\theta\mathcal R_b(v_b,\theta)+o(1)\to0,
\tag{A14}
\]
where the actual initial state $v_0=(x_i/N)_i$ tends to zero. The deterministic $g_0(v_0)$ is exactly the expected reference diffusion endpoint test. This is a direct one-time marginal comparison; it asserts no native path-law convergence.

### II.4. Reference diffusion limit and true terminal count transfer

We verify that the deterministic reference chain used above converges to the desired finite-depth coupled sine equation under (A3). Regard its cumulative positive noise clock as continuous piecewise linear $q_N(u)$ on $[0,c_N]$, $c_N=k_c/N$, with increments $Q_b$ on the true blocks. It converges uniformly to $q(u)=-\log(1-u)$ on the fixed depth, by (A3), monotonicity and continuity. Stretch time by $r_N(u)=u+q_N(u)$, let $u_N(r)$ be its inverse and $\widetilde q_N(r)=r-u_N(r)$. Both are nondecreasing 1-Lipschitz on the stretched interval. Extend both constantly past its endpoint to a common bounded stretched horizon $R>c+q(c)+1$. They converge uniformly to the corresponding stretched clocks $u(r),\widetilde q(r)$ with the same constant extensions (uniform convergence of $r_N$, strict monotonicity of the limiting $r$, and inverse continuity).

The reference diffusion in stretched time has drift $\mathbf x u_N'(r)$ and covariance $\widetilde q_N'(r)(V_1V_1^{\mathsf T}+V_2V_2^{\mathsf T})/2$. These time-dependent scalar rates are defined almost everywhere, bounded by one; the extended process is constant after its endpoint. The bounded coefficients imply reference path tightness by fourth-moment increment bounds $C|r-s|^2$ (Itô/BDG and bounded drift). Every reference subsequential limit satisfies the martingale problem with deterministic Stieltjes clocks $du(r),d\widetilde q(r)$: in the martingale formula, bounded continuous spatial test functions and uniform clock convergence give convergence of the Stieltjes integrals on high-probability path-compact sets by fixed coarse Riemann sums. In the limit undo the stretched clock (or use its smooth inverse before stopping at $c$); in $u$-time the equation is
\[
 dV_i=x_i\,du+\sqrt{2/(1-u)}[\sin(V_i)dB_1+(\cos(V_i)-1)dB_2],\quad V_i(0)=0.
\]
Its smooth globally Lipschitz coefficients on $u\le c<1$ make the martingale problem unique by the standard Brownian representation and Lipschitz Itô well-posedness (an explicit argument appears in the original terminal-block companion). This proves convergence of the reference chain endpoint at $c$, with no analogous tightness assumption for the true deterministic phase paths. Combining (A14) with this reference convergence identifies the true same-time phase vector; compact containment at this one endpoint follows already from its exact mean and nonnegativity in the original companion (or from convergence for all compact smooth terminal functions and probability-one reference law).

The original deterministic terminal floor transfer now applies unchanged. At the full CMV depth, writing $M_k(x)=\lfloor\psi_k(x)/(2\pi)\rfloor$ and $C_N(x)$ for the actual count on the angular $x/N$ interval, it gives for every $0<\eta<1$
\[
 \Pr_\theta\{C_N(x)\ne M_{k_c}(x)\}\le \eta+\frac{x/(2\pi)-E M_{k_c}(x)}{\eta}.
\tag{A15}
\]
At beta two the coupled sine equation tends to its integer terminal count from above (Valkó--Virág, arXiv:0712.2000v4, Theorem 7; exact locators and count normalization in the original source). Letting fixed depth $c\uparrow1$ through count-continuity times and finally $\eta\downarrow0$ proves full joint common-origin Sine₂ counts and bounded local Laplace convergence under (A2),(A13). No last $o(N)$ coefficient estimate, no actual history tests or actual path-tightness hypothesis, no separate individual Verblunsky cap, no nonnative eigenphase ensemble, and no count-square uniform integrability are used. The repeated-label density-one corollary of the original source applies with the reduced distinct degree as before.

### II.5. Exact native frontier

On the literal fixed BGS operator these reductions apply at simple dimensions (in particular the $41^n$ tower). For a frozen Gaussian cyclic seed, it is enough to evaluate the deterministic mean Gram curve to (A2), by concentration (A6), and prove (A13) for the selected seed sequence and adaptive blocks. The actual two-sided Gram budget and logarithmic-prefix law of the companion give real linear-depth positivity and short-scale asymptotics, but not this sharp mean curve. The signed backward current-state tests are explicit finite sums of coefficients and Blaschke boundary values of the original weighted spectrum. They retain both ordered area and quadratic covariance deviations, and allow their signed compensation. The partial current-state Hardy cancellations are proved, not the general tests. This criterion is a constructive narrowing of the actual remaining task; it is not asserted that the literal coefficient or Gram data satisfy its hypotheses.
