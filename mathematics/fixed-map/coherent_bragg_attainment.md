# Exact attainment of coherent trace heights in abstract finite spectra

**BGS-TRACE-391 (scoped).**

Use the uniform-origin periodization and the Fourier convention \(e(t)=\exp(2\pi i t)\) of the [Bragg-capacity theorem](coherent_bragg_capacity.md). This note concerns which trace spectra can be **constructed** with a prescribed stationary local limit; it does not assert that any such frequency is realized by a given quantum map. The target \(\Xi\) is a stationary random locally finite point measure of intensity one, possibly with multiplicities. Unless explicitly stated, it need not have finite local second moments.

## First-order Fourier–Bohr amplitudes

For \(\kappa\ne0\) the random variables
\[
  A_{\kappa,R}=R^{-1}\int_{[0,R)} e(\kappa y)\,d\Xi(y)
\]
converge in \(L^1\) to \(A_\kappa\), which satisfies \(A_\kappa(\tau_h\Xi)=e(-\kappa h)A_\kappa(\Xi)\) in \(L^1\) for each \(h\) (\(\tau_h\) moves points by \(-h\)). Also \(D_R=R^{-1}\Xi([0,R))\to D\) in \(L^1\), where \(D\) is invariant with \(\mathbb E D=1\). If the target is ergodic, \(D=1\) and \(|A_\kappa|\) is the constant \(b_\kappa:=\mathbb E|A_\kappa|\le1\) almost surely. With finite local second moments the convergence of these averages is also in \(L^2\), and
\[
       \mathbb E|A_\kappa|^2=\mu(\{\kappa\})
       \qquad(\kappa\ne0),                                      \tag{1}
\]
where \(\mu\) is the centered covariance spectral measure, with frequency measured in turns.

Indeed, choose \(f_0\in C_c^\infty\) with \(\widehat f_0(\kappa)=1\). Consider
\[
  \frac1R\int_0^R e(\kappa x)\,\Xi(f_0(\,\cdot-x))\,dx.
\]
It converges in \(L^1\) by the mean ergodic theorem on the product of the process with a circle rotation (or first on \(L^2\) by the Hilbert-space mean ergodic theorem, then on \(L^1\) by approximation by bounded functions and the \(L^1\)-contraction of the averages). The limit has the stated eigencharacter by shifting the averaging interval by \(h\); the \(L^1\) boundary loss is \(O_h(1/R)\). If \(f_0\) has support in \([-H,H]\), Fubini shows the average differs from \(A_{\kappa,R}\) by at most
\[
  \frac{2\|f_0\|_1}{R}\big(\Xi([-H,H])+\Xi([R-H,R+H])\big).
\]
In the interior the integral exactly equals \(e(\kappa y)\widehat f_0(\kappa)\); outside those boundary strips there is no error. The displayed error tends to zero in \(L^1\) by stationarity; with a local second moment it also tends to zero in \(L^2\). Taking \(\kappa=0,\int f_0=1\) proves the density assertion. In \(L^2\), center \(\Xi(f_0)\), which changes a nonzero-frequency average by \(O(1/R)\), and use
\[
  \mathbb E\left|\frac1R\int_0^R e(\kappa x)
   [\Xi(f_0(\,\cdot-x))-\textstyle\int f_0]\,dx\right|^2
  =\int |\widehat f_0(s)|^2
       \left|\frac1R\int_0^R e((\kappa-s)x)\,dx\right|^2\,d\mu(s).
\]
Dominated convergence gives (1). Notice that for an ergodic target, nonzero \(A_\kappa\) is already a bounded \(L^2\) eigenfunction even if individual local counts have infinite variance. Its modulus is an invariant \(L^1\) variable. Hence the set of visible nonzero \(\kappa\) (those with \(b_\kappa>0\)) is countable: distinct eigencharacters are orthogonal in the separable \(L^2\) space on the point-measure law.

## Exact single-frequency envelope for any stationary target

For every fixed \(\kappa\ne0\),
\[
 \boxed{\quad
   \sup_{\substack{\Xi_N\Rightarrow\Xi\\ k_N\ne0,\ k_N/N\to\kappa}}
       \limsup_N |T_N(k_N)|
     = b_\kappa:=\mathbb E|A_\kappa|.
  \quad}                                                        \tag{2}
\]
The supremum is over deterministic \(N\)-point circle configurations with the indicated limit; the right hand side is attained as a limit on **all integer dimensions**. No second-moment, independence, ergodicity or sample-path genericity assumption on the target is hidden here.

**Upper bound.** For any fixed \(f\in C_c\), the exact positive local envelope and retained intensity imply uniform integrability of \(\Xi_N(f)-\int f\) in absolute value. Thus weak convergence and the exact nonzero Fourier coefficient identity give
\[
   \limsup_N |T_N(k_N)|\,|\widehat f(\kappa)|
     \le\mathbb E|\Xi(f)-\textstyle\int f|.
\]
For \(f(t)=R^{-1}\int_0^R e(\kappa x)f_0(t-x)\,dx\) we have \(\widehat f(\kappa)=1\). The right side tends to \(b_\kappa\) by the preceding \(L^1\) argument; the centering term is \(O_\kappa(1/R)\). Here \(R\to\infty\) after the weak limit, not together with \(N\).

**Attainment, including nonergodic targets.** Choose integers \(p=p_N\) so \(M=p/|\kappa|\asymp\sqrt N\), set \(n=\lfloor N/M\rfloor\), and take \(n\) independent copies of the target restricted to \([0,M)\). Let \(C_i=M^{-1}\int_{[0,M)}e(\kappa y)\,d\Xi_i(y)\). Regard each block as a circle of circumference \(M\), and rotate it by \(s_i\) so \(e(\kappa s_i)C_i=|C_i|\) (any shift if zero). This is an exact phase rotation on that circle since \(\kappa M=\pm p\) is an integer. Concatenate the blocks on a circle of length \(nM\). On that circle the unnormalized Fourier sum at the integer \(k_N=n\kappa M\) is exactly \(M\sum_i |C_i|\), since moving from one block start to the next contributes no phase.

The block masses per unit length are independent copies of \(D_M\), and \(|C_i|\le D_M\). The family \(D_M\) is uniformly integrable as \(M\to\infty\) by its \(L^1\) convergence. Hence the averages of each of these two triangular arrays converge in probability to their respective means up to \(o(1)\): truncate at a fixed cap, apply the independent bounded-variable variance bound, then use the uniform \(L^1\) tail and remove the cap. The means tend to \(1\) and \(b_\kappa\), respectively. Thus the total number of labels equals \(nM(1+o_{\mathbb P}(1))\).

The periodization of a single unrotated block, tested by a bounded continuous local observable depending on a window of radius \(H\), agrees with the infinite sample except for an \(O(H/M)\) proportion of uniformly chosen origins. By stationarity the expected block average tends to the target expectation. Rotating a block, even by a shift *depending on that sample*, leaves its entire periodized origin average unchanged. Concatenation creates only \(O(H/M)\) seam probability. The periodized block averages are bounded and independent before rotation, so their averages converge in probability to the target expectation. Using any countable convergence-determining family of bounded local observables on point measures gives convergence of the random empirical local law to the target in probability.

Finally scale all coordinates by \(\lambda_N=N/(nM)\to1\), putting them on the required circumference \(N\). The local weak law is unaffected, by continuity of dilation at 1 on locally finite measures and tightness; the integer Fourier coefficient is unchanged before normalization. The total count differs from \(N\) by \(o_{\mathbb P}(N)\). Add or remove that many labels. A modification of \(v\) labels changes each normalized trace by at most \(v/N\), and under a common uniform origin it changes a bounded-window configuration with probability at most \(2Hv/N\). Thus the repaired spectra have the target limit in probability and \(|T_N(k_N)|\to b_\kappa\) in probability, with \(k_N/N\to\kappa\). A deterministic realization for every \(N\) follows by diagonal selection: for each fixed finite set of tests and accuracy the required event has probability tending to one; use a slowly increasing number of tests and slowly decreasing tolerances and choose a realization in the resulting nonempty event.

The overall Bragg mass from (1) can strictly exceed the square of this sharp single-peak height. For example mix with equal probabilities a uniformly shifted integer lattice and a uniformly shifted period-two configuration \(\{2n,2n+1/2:n\in\mathbb Z\}\). Both components have intensity one. At \(\kappa=1\) their Fourier–Bohr magnitudes are 1 and 0, respectively, so \(b_1=1/2\), whereas \(\sqrt{\mu(\{1\})}=1/\sqrt2\). No contradiction with the fixed-family Bragg-capacity bound follows.

## Simultaneous realization and controllable splitting for ergodic targets

Suppose now that the target is ergodic. Fix any real periodic \(a\in C^1(\mathbb R/\mathbb Z)\). There is **one** sequence of deterministic \(N\)-point spectra (all \(N\), so also the odd subsequence) with \(\Xi_N\Rightarrow\Xi\) such that at **every** visible nonzero \(\kappa\) and **every** fixed \(j\in\mathbb Z\) there are integer modes \(k_{\kappa,j,N}=k_{\kappa,0,N}+j\) with \(k_{\kappa,j,N}/N\to\kappa\) and
\[
  \lim_N |T_N(k_{\kappa,j,N})|
     = b_\kappa\left|\int_0^1 e(\kappa a(t)+jt)\,dt\right|.           \tag{3}
\]
Consequently the sum of the **squared fixed-offset limits** at each \(\kappa\) equals \(b_\kappa^2\), simultaneously, by Parseval. If local second moments exist, this exhausts \(\mu(\{\kappa\})\) at every nonzero Bragg atom. Taking \(a=0\) concentrates each capacity in one trace. It does not assert that arbitrary prescribed phase profiles at different \(\kappa\) can be realized independently; the common displacement imposes the visible compatibility \(e(\kappa a(t))\).

**Synchronizing all dimensions.** The countably many visible \(\kappa\)'s can be enumerated. For the first \(q\), the integer times \(R\) with \(\max_{\ell\le q}\|\kappa_\ell R\|_{\mathbb R/\mathbb Z}<1/q\) have bounded gaps depending on \(q\). In fact their rotation vector generates a compact closed subgroup of the \(q\)-torus, and the forward orbit from every point of that subgroup is dense there. Inverse translates of the open identity-neighborhood cover the subgroup; compactness gives finitely many return offsets. Thus for every large integer \(N\) we can find an integer \(R_N\) in \([N,N+C_q]\) satisfying these \(q\) phase conditions. Choose \(q=q(N)\uparrow\infty\) so slowly that \(C_{q(N)}=o(N)\) (for finitely many atoms keep all and successively shrink tolerance). Then \(R_N/N\to1\) and \(\varepsilon_{\kappa,N}:=\operatorname{round}(\kappa R_N)-\kappa R_N\to0\) for each visible \(\kappa\). If there are no visible atoms, take \(R_N=N\).

**Weighted Fourier–Bohr limits.** For any continuous \(\Phi\) on \([0,1]\),
\[
 R^{-1}\int_{[0,R)}e(\kappa y)\Phi(y/R)\,d\Xi(y)
       \ \longrightarrow\ A_\kappa\int_0^1\Phi(t)\,dt
       \quad\hbox{in }L^1.                                         \tag{4}
\]
For interval steps \(\mathbf1_{[u,v)}\) this is the difference of the partial averages \(v A_{\kappa,vR}-u A_{\kappa,uR}\), omitting the zero endpoint. For continuous \(\Phi\), uniform step approximation costs at most the sup error times \(D_R\), which has first mean one. The same proof gives \(L^2\) convergence with a local second moment.

**Geometry and traces.** Take a single random block of the target on \([0,R_N)\), periodize it, and replace every coordinate \(y\) on this circle by \(y+a(y/R_N)\). For the unperturbed periodized block the origin averages of bounded local observables converge in probability to their target expectations by ergodicity, with \(O_H(1/R_N)\) boundary error. The block density tends to one in \(L^1\). The slow perturbation does not assume uniformly bounded local counts. For a test \(f\) supported in \([-H,H]\), compare the deformed local process at origin \(x\) with the original at \(x-a(x/R_N)\). In the contributing lifted region \(|y-x|\le H+\|a\|_\infty\), the two arguments of \(f\) differ by at most \(\|a'\|_\infty(H+\|a\|_\infty)/R_N\); noncontributors can be omitted. The mean count of that region under the uniform \(x\) equals its length times the actual block density. Uniform continuity of \(f\) therefore bounds the mean absolute difference by that density times a quantity tending to zero. Moreover \(x\mapsto x-a(x/R_N)\) is a circle diffeomorphism with derivative \(1+O_a(1/R_N)\); the pushforward of uniform origin differs from uniform in total variation by \(O_a(1/R_N)\). These statements give the same weak local limit after deformation (use a countable family of compact tests and tightness).

Now scale the circle from \(R_N\) to \(N\). Before correcting the count, \(k_{\kappa,j,N}=\operatorname{round}(\kappa R_N)+j\) produces, up to \(R_N/N\) and an error bounded by the block density times \(o(1)\), the left side of (4) with
\[
                 \Phi(t)=e(\kappa a(t)+jt).
\]
Indeed the exponent difference is \(\varepsilon_{\kappa,N}t+(j+\varepsilon_{\kappa,N})a(t)/R_N\), uniformly \(o(1)\) for fixed \(\kappa,j\). The \(o_{\mathbb P}(N)\) count repairs have negligible effect as above. Since \(|A_\kappa|=b_\kappa\) almost surely, the desired modulus in (3) converges in probability to a deterministic constant, for each fixed pair. Diagonal selection over the countable set of pairs and local tests yields one deterministic sequence satisfying all assertions. A finite initial segment is irrelevant. If simple finite arrays are desired, separating every coincident label by distinct perturbations with maximal unfolded displacement \(o(1)\) preserves the local weak law (by uniform-origin first moments and continuity of compact tests) and all these \(O(N)\)-time traces.

**Boundary.** The exact envelope (2) is for one fixed nonzero \(\kappa\); joint maximization in a nonergodic mixture and \(k_N/N\to0\) are different problems. An ergodic target with retained intensity cannot display a persistent nonzero mode tending to zero frequency, by the parent theorem. Formula (3) describes a constructive family, not the full set of possible splittings. These are inverse results for freely constructed spectral arrays, not for the maintained fixed unitary dynamics.
