# Actual equal-clock primitive reroot displacement entropy threshold and negligible subcritical-library diagonal mass

**Registry:** BGS-TRACE-1950. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


Retain literal unchanged \(U_N\), \(\tau=10^{-80}\), odd N (in particular the intended tower 41^n), and actual W6 sector coefficients \(\beta_{N,m}(x)\) on the structural group \(G_m=\ker(L^m-I:\mathbb T^2\to\mathbb T^2)\), \(L=S^{-1}\), \(\lambda=3+2\sqrt2\), \(H=\log\lambda\). Work uniformly over the actual canonical clock band N<m<2N (or any fixed interior compact band there). Let \(P_m\subset G_m\) be exact least-period-m roots. The original periodic-orbit coefficient is constant under cyclic rerooting of any primitive, including phase; its squared moduli have actual primitive mass
\[
        Z_m=\sum_{x\in P_m}|\beta_{N,m}(x)|^2=1+O(e^{-c m})
\]
by the maintained TRACE1249/1879 primitive diagonal, hence root probability \(\nu_m(x)=|\beta(x)|^2/Z_m\). Using the earlier O(1/N) relative square-modulus comparison alone still proves the entropy and library conclusions. It gives per-clock total diagonal mass m+O(1) rather than m+o(1), an O(1/N) error in the normalized macroscopic clock sum. The sharper primitive normalization above is retained here. Let \(\phi_\tau\) be the actual pulled-back unstable log-multiplier and \(p(t)=P_L(-t\phi_\tau)\), \(p(1)=0\), \(\chi=-p'(1)>0\). This is the actual physical area entropy rate (zero-pressure unstable potential), not an artificial uniform root measure; generally χ<H at the literal nonlinear map. No fresh phase reassignment, noise or approximation to equal-clock off-diagonal interference is made.

For each nonzero cyclic lag \(1\le j<m\), define the exact same-geometric-primitive displacement map \(d_j(x)=(L^j-I)x\). It never takes the value zero on P_m. Define the probability of nonzero diagonal reroot displacements and its unnormalized physical pair mass by
\[
       \mu_m=\frac1{m-1}\sum_{j=1}^{m-1}(d_j)_*\nu_m,
 \qquad \mathcal D_m(a)=(m-1)Z_m\mu_m(a).                                  \tag{1}
\]
Thus \(\mathcal D_m(a)\) is the original equal-clock **opposite-sign** same-primitive reroot subtotal: each term in that subtotal has \(\beta(x)\overline{\beta(L^jx)}=|\beta(x)|^2\), and each ordered distinct-root pair on the same primitive orbit has one unique j∈{1,…,m−1}. The zero displacement contributes separately Z_m. No claim is made about same-sign reroots; their actual phase differs.

**Theorem.** For every fixed \(0<\delta<\chi\) and all sufficiently large N, uniformly for the clocks above:

(a) Every arbitrary displacement library \(B_m\subset G_m\) with \(|B_m|\le e^{(\chi-\delta)m}\), even depending on N,m and arbitrary native action information, has
\[
          \boxed{\quad \sum_{a\in B_m}\mathcal D_m(a)
                       \le C_\delta + C_\delta m e^{-c_\delta m} .\quad}   \tag{2}
\]
No mask weights or smoothness are required since this is the nonnegative genuine diagonal. In particular every subexponential library carries only O(1) nonzero reroot diagonal mass per macroscopic clock; its normalized canonical contribution is O(1/N). For prime m the bound strengthens to exponentially small (up to a polynomial m prefactor), since every nonzero lag has gcd one. This is a geometric primitive diagonal law, not a bound for the full signed autocorrelation C_m(a).

(b) There is an explicit (deterministically defined by the exact modulus) library \(B_m^+\) of size at most \(e^{(\chi+\delta)m}\) carrying all but \(O(m e^{-c_\delta m})\) of the nonzero same-primitive diagonal mass. In particular χ is the exact threshold entropy rate for these displacements. The Shannon entropy \(\operatorname{Ent}(\mu_m)=-\sum_a\mu_m(a)\log\mu_m(a)\) obeys
\[
       \chi m-O(\mathfrak d(m)+1)\le\operatorname{Ent}(\mu_m)
                    \le\chi m+\log(m-1)+O(1),                            \tag{3}
\]
where \(\mathfrak d(m)\) is the number of positive divisors of m (in particular ≤2√m). Hence \(\operatorname{Ent}(\mu_m)/m\to\chi\) uniformly. Both sharply distinguish the actual same-orbit diagonal from artificially uniform displacement and independent marked-phase statistics.

## 1. Actual primitive area Gibbs asymptotic equipartition and entropy

Use the maintained exact physical diagonal modulus comparison and pressure theorem in `physical_primitive_diagonal_phase_modulus_joint_20261208.md`, equations (1),(4),(6): for N<m<2N,
\[
       |\beta_{N,m}(x)|^2=e^{-S_m\phi_\tau(x)}(1+O(1/N))                    \tag{4}
\]
uniformly, and the classical full periodic partition sum satisfies
\[
   \sum_{x\in G_m}e^{-t S_m\phi_\tau(x)}=e^{m p(t)}+O(\rho^m)             \tag{5}
\]
in a fixed small complex neighborhood of t=1, with \(\rho<1\). Its proof uses the actual geometric unstable potential, mixing symbolic code and uniform periodic trace normalization; the pressure jet gives χ and log-modulus CLT under the actual primitive diagonal. For this theorem only the real exponential tail and first moment are needed. The omission of imprimitive roots is exponentially small for all t in a smaller neighborhood: at most \(m e^{H m/2}\) such roots and the actual uniform potential is H+O(τ) with \(\operatorname{Re}t\) close to one, so both omitted sums and their t-derivatives of each fixed order are exponentially small. Thus (5) holds on P_m as well after decreasing the rate. Differentiate its analytic error at t=1 by Cauchy on a smaller fixed disk; the first derivative error remains O(ρ_1^m). The probability 
\(\nu_m^{cl}(x)\propto e^{-S_m\phi_\tau(x)}\) on P_m consequently has \(\mathbb E S_m\phi_\tau=m\chi+O(m\rho_1^m)\). Equation (4) and total mass comparison make \(\nu_m/\nu_m^{cl}=1+O(1/N)\) uniformly, and S_m φ≤C m, so its expectation changes by O(m/N)=O(1). Also \(-\log\nu_m(x)=S_m\phi_\tau(x)+O(1/N+\rho_1^m)\) uniformly by normalization. Thus
\[
                 \operatorname{Ent}(\nu_m)=m\chi+O(1).                   \tag{6}
\]
For any fixed η>0, pressure Taylor expansion \(p(1\pm t)=\mp\chi t+O(t^2)\) for small positive t, together with (5), bounds the exponential centered moments of S_m φ by \(C\exp(Cmt^2)\); using either sign gives two-sided Chernoff tail \(C_\eta e^{-c_\eta m}\) for \(|S_m\phi_\tau/m-\chi|>\eta/2\) by a sufficiently small fixed t. All constants are uniform on the canonical band; (4) preserves the tail up to a bounded factor. Thus
\[
       \nu_m\left\{x:\left|-m^{-1}\log\nu_m(x)-\chi\right|>\eta\right\}
                \le C_\eta e^{-c_\eta m}.                                \tag{7}
\]
This is the actual Gibbs diagonal AEP with exponential tails, not a model based on independent phases. Only classical pressure near t=1 is used, not an extrapolation to half-density or complex Planck phase.

## 2. Exact reroot fiber arithmetic and small exceptional lag family

For each 1≤j<m, d_j is a group homomorphism on G_m. Its kernel is \(G_m\cap G_j=G_g\), g=gcd(j,m), by Bézout: since L is an automorphism, any point fixed by L^m and L^j is fixed by L^{um+vj}=L^g for integers u,v; the reverse immediate. Hence every nonempty fiber on full G_m has cardinal
\[
            |G_g|=\lambda^g+\lambda^{-g}-2\le e^{H g}.                    \tag{8}
\]
Primitive restriction only decreases each fiber. This proof includes nonprime m and arbitrary Chinese-factor structure; no assumption on N-primary divisibility. For any fixed \(0<\epsilon<1\), every j with gcd(j,m)>εm gives an integer k=m/gcd(j,m)<1/ε dividing m. Exactly φ(k) possible such positive nonzero lags for each k>1. Thus their total number is at most
\[
                     \sum_{2\le k<1/\epsilon}\varphi(k)=O(\epsilon^{-2}),\tag{9}
\]
independent of m. Also the exact elementary sum
\[
       \sum_{j=1}^{m-1}\gcd(j,m)
                   =\sum_{k\mid m,\ k>1}\frac{m}{k}\varphi(k)
                   \le m\mathfrak d(m)                                   \tag{10}
\]
follows by the same classification, where φ(k) here is Euler's totient, distinct from physical unstable potential.

## 3. Sharp entropy threshold for actual diagonal displacement libraries

Fix δ>0 as stated. For any \(B_m\) of cardinal ≤e^{(χ−δ)m}, use (7) with η=δ/4 to discard an exponentially small ν_m-mass of roots whose single-root probability exceeds e^{−(χ−δ/4)m}. Choose fixed ε=min(1/4,δ/(4H)). For every lag with gcd≤εm, each displacement fiber has ≤e^{Hεm}≤e^{δ m/4} roots by (8), hence the probability that a good root maps into B_m is at most
\[
       |B_m| e^{\delta m/4} e^{-(\chi-\delta/4)m}\le e^{-\delta m/2}.
\]
Including exceptional roots via (7) gives O(e^{-c_δ m}) for every such lag. The O(δ^-2) exceptional lags (9) each carry at most total probability1, so summing over lags in (1), multiplying by Z_m=O(1), yields (2). For prime m gcd=1 for all 1≤j<m, no exceptional lags for large m. This direct estimate is uniform over the chosen displacement library, even if it is selected using the actual phases. It applies to the diagonal pair weights only, not the signed full interference. In particular when |B_m| is subexponential, for any fixed δ<χ the library condition holds eventually; its contribution to the canonical N^-2 weighted band is O(1/N).

For the converse let \(T_m=\{x\in P_m: -\log\nu_m(x)\le(\chi+\delta/2)m\}\). By (7) its mass is ≥1−C e^{-cm}; each point has probability at least e^{−(χ+δ/2)m}, so |T_m|≤e^{(χ+δ/2)m}. Take
\[
                       B_m^+=\bigcup_{j=1}^{m-1}d_j(T_m).
\]
Then |B_m^+|≤m e^{(χ+δ/2)m}≤e^{(χ+δ)m} eventually, and every pushforward of ν_m gives it mass≥ν_m(T_m), so (1) gives all but O(m e^{-cm}) physical nonzero reroot mass. This is an existence/size characterization, not an efficient enumeration of B_m^+ or a cancellation law for distinct orbits.

For the entropy statement, for each lag use the finite entropy chain rule on X∼ν_m and A=d_j(X). Since A is a deterministic function of X, \(\operatorname{Ent}(\nu_m)=\operatorname{Ent}((d_j)_*\nu_m)+\operatorname{Ent}(X\mid A)\). Every fiber bounded by (8) gives \(0\le\operatorname{Ent}(X\mid A)\le H\gcd(j,m)\); the entropy upper bound for a probability on M points is log M (concavity of log or KL against uniform). Mixing with uniform lag J independent of X gives
\[
  \frac1{m-1}\sum_j\operatorname{Ent}((d_j)_*\nu_m)
          \le \operatorname{Ent}(\mu_m)
          \le \frac1{m-1}\sum_j\operatorname{Ent}((d_j)_*\nu_m)+\log(m-1).
\]
These are again elementary chain rule/conditioning inequalities. Combine (6),(10), noting m/(m−1)≤2, to get (3). The root Gibbs entropy passes to reroot displacement entropy despite possibly highly nonuniform gcd and arbitrary fixed affine arithmetic factors.

**Implication for the actual equal-clock BGS residual.** The same-orbit diagonal part of |Tr U_N^m|² has physical mass \(m Z_m=m+o(1)\) at these clocks; the canonical integral of its m profile is the already known 4+o(1). Its nonzero displacement share is overwhelmingly an entropy-χ sector, and every library strictly below that entropy rate contributes only O(1/N) to the canonical diagonal. Thus a subcritical displacement library deletion, however strong within its marked sector, cannot encompass this diagonal structure. The required remaining signed interference (target −4/3 in the full canonical aggregate after the known diagonal contribution, including any cross terms involving nonprimitive roots unless separately removed) is not determined by the diagonal entropy law. In particular no assertion is made that the location or sign of the distinct-primitive part follows from the same-orbit entropy. The result gives a precise actual W6 barrier to low-entropy diagonal truncation while identifying a typical dense root-image family whose signed distinct-orbit contribution is a natural next target. It is not a robust rounded-spectrum argument: it explicitly uses the exact primitive W6 squared modulus, actual zero-pressure jet, and structural group lag arithmetic.
