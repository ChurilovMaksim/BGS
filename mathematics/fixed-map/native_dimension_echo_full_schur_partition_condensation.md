# Complete Schur partition condensation at a physical dimension echo: the pole-induced critical window

**Literal and general scope.** Inherit the actual odd-dimensional $U_N=e^{iN10^{-80}A_N}M_N$, the dimension-return set $\mathcal E_{D,\beta}$, $H_N=2\lfloor\beta\log\log N/(2\log\lambda)\rfloor$, $0<\beta<1$, $8\mid D$, from the source *The dimension-rotation spectral dynamical system and its forbidden fixed-radius secular continuation* (SHA-256 `65817544e4ec8616f3ab4db4da5979e6e446535432fdfd407845a6d040ab2f08`, independently reviewed). Write $p_m=\operatorname{Tr}U_N^m$. On this one actual dimension set the short trace sequence is approximated by
\[
 q_m=L^m+b_m,\qquad R=|L|>1+38\tau,\quad R<5/4,\qquad |b_m|\le C\kappa^m,\quad\kappa=.54,
 \qquad \max_{1\le m\le H_N}|p_m-q_m|\le\varepsilon_N,quad 2^{H_N}\varepsilon_N\to0.     \tag{1}
\]
All statements below also apply to any family of finite unitaries satisfying (1) with $H_N\to\infty$, $H_N\le N$, $1<R<2$, $0<\kappa<1$. The physical source supplies (1) without altering the map or any eigenvalue. The thermal parameter $r_N\in[0,1]$ is only an observational weight on representations, **not** a perturbation of $U_N$ or the original common-origin spectrum.

For partitions $\eta$ write $|\eta|$ for total boxes and $s_\eta$ for a Schur function. A power specialization $s_\eta(c)$ means evaluate the symmetric function in the power sums $p_m=c_m$; for any diagram only the first $|\eta|$ powers are needed. Let $s_\eta(U_N)=s_\eta(p)$ be the actual irreducible polynomial $U(N)$ character. Since $|\eta|\le H_N<N$ eventually, every such diagram is allowed by its length. Define the **complete truncated positive partition law**
\[
 \mathbb P_N^{(r_N)}(\eta)=Z_N(r_N)^{-1}r_N^{2|\eta|}|s_\eta(U_N)|^2\mathbf1_{|\eta|\le H_N},
 \qquad Z_N(r_N)=\sum_{|\eta|\le H_N}r_N^{2|\eta|}|s_\eta(U_N)|^2 .               \tag{2}
\]
The empty diagram has weight 1 even when $r_N=0$. No further selection of diagrams is made. The measure (2) is an auxiliary positive law formed from this deterministic spectrum, not a randomization of the physical map. Define $n=|\eta|$, $\nu=(\eta_2,\eta_3,\ldots)$, the entire tail below the largest row, and $\xi_N=r_N^2R^2$. The empty diagram has empty tail. Set
\[
 c_*=\exp\left(\sum_{m\ge1}b_m L^{-m}/m\right),\quad
 Z_b=\exp\left(\sum_{m\ge1}|b_m|^2 R^{-2m}/m\right),\quad
 C_*=|c_*|^2 Z_b>0,\qquad
 \Pi(\nu)=Z_b^{-1}R^{-2|\nu|}|s_\nu(b)|^2 .                                  \tag{3}
\]
In particular $\Pi$ is a genuine probability on all finite partitions, and includes every row of the residual diagram, not just its number of boxes.

**Theorem (exact limiting phase diagram and complete tail law).**

* If $r_N\to r<R^{-1}$, the full actual law (2) converges in total variation on the discrete set of all partitions to $Z_q(r)^{-1}r^{2|\eta|}|s_\eta(q)|^2$, where $Z_q(r)=\exp(\sum_{m\ge1}r^{2m}|q_m|^2/m)<\infty$. The normalizations also converge.
* More generally put $W_N=\sum_{n=0}^{H_N}\xi_N^n$. Whenever $W_N\to\infty$ (including every critical or supercritical choice and moving subcritical approaches to the threshold),
\[
 \boxed{\quad Z_N(r_N)\sim C_* W_N,\qquad
 d_{\rm TV}\left(\operatorname{Law}_N(n,\nu),
       \left[\frac{\xi_N^n\mathbf1_{0\le n\le H_N}}{W_N}\right]\otimes\Pi\right)\longrightarrow0 .\quad}       \tag{4}
\]
Here the comparison product is allowed to give impossible pairs $(n,\nu)$, such as a tail too large for the first row; their total comparison probability necessarily tends to zero by the proof. In particular with probability tending to one the total degree diverges, while the entire tail stays tight and the first row carries $n-O_{\mathbb P}(1)$ boxes. This is a one-row condensation, not a claim that the residual rows are independent of one another.
* For any fixed $r>1/R$ (even $r=1$) or $r_N\to r>1/R$, the exact normalization is $Z_N(r_N)\sim C_*\xi_N^{H_N}/(1-\xi_N^{-1})$. The pair $(H_N-n,\nu)$ converges in total variation to the independent product of the geometric law $(1-\xi^{-1})\xi^{-k}$ for $k\in\mathbb N_0$, $\xi=r^2R^2>1$, and $\Pi$. Thus the condensate loses only a tight number of boxes from the entire available cutoff. At the critical window $H_N\log\xi_N\to s\in\mathbb R$,
\[
 Z_N(r_N)/H_N\to C_*\int_0^1e^{sx}\,dx,
 \qquad (n/H_N,\nu)\Longrightarrow \operatorname{Law}\left(\frac{e^{sx}\,dx}{\int_0^1e^{sy}dy}\Big|_{[0,1]}\right)\otimes\Pi. \tag{5}
\]
At $s=0$ the first coordinate is uniform and independent of the full residual partition. If $\xi_N\to1$ and $H_N|\log\xi_N|\to\infty$, then $n|\log\xi_N|$ on the subcritical side, or $(H_N-n)\log\xi_N$ on the supercritical side, converges to the mean-one exponential law jointly independently of $\Pi$. These cases also follow from (4). The crossover is a genuine $H_N^{-1}$ window in $\log \xi_N$ at the actual nonunit reference radius $R^{-1}$, inside the ordinary unit disk.

One stronger diagramwise formulation: for every fixed tail $\nu$ and every growing $n_N\le H_N$ with $n_N-|\nu|\ge\nu_1$ eventually, the native character obeys
\[
 L^{-n_N}s_{(n_N-|\nu|,\nu)}(U_N)\longrightarrow c_* L^{-|\nu|}s_\nu(b).           \tag{6}
\]
In fact these convergence statements hold as strong $\ell^2$ convergence simultaneously over **all** tails, filling inadmissible tail entries by zero. Formula (6) unifies the one-row amplification and all residual characters, not just symmetric and exterior powers. When $\nu$ grows the assertion is the stated $\ell^2$ convergence, not a uniform relative estimate at zeros.

## 1. Complete Schur transfer from a uniformly approximated complex trace prefix

We use the classical power-specialization Cauchy identity
\[
 \sum_\eta t^{|\eta|}s_\eta(c)\overline{s_\eta(d)}
       =\exp\Big(\sum_{m\ge1}t^m c_m\overline{d_m}/m\Big).                     \tag{7}
\]
As a formal identity this follows by taking logarithms of the ordinary Cauchy product for finite variable lists and expressing each coefficient as a polynomial in the finitely many power sums. It then specializes to arbitrary complex power sequences, since those power sums freely generate the characteristic-zero symmetric function algebra. Alternatively for every finite coefficient use lists of at least its degree and the Newton triangular correspondence between elementary and power-sum coordinates. Ordinary Cauchy, Pieri and the one-variable branching rule used below are in D. Bump and A. Gamburd, *On the averages of characteristic polynomials from classical groups*, CMP **265** (2006), 227–274, DOI [10.1007/s00220-006-1503-1](https://doi.org/10.1007/s00220-006-1503-1), [author version arXiv:math-ph/0502043v1](https://arxiv.org/pdf/math-ph/0502043v1), §2.1 Proposition 1 (8), p.4; Pieri (12),(13) and branching (15), p.5 (printed/PDF pages agree, zero-based PDF indices 3 and 4). For equality of character and Schur polynomial use §2.2 Proposition 2, p.6. The prior project's `native_schur_cauchy_blaschke_partition_occupation.md` §1 gives another use of the positive Schur Cauchy measure. No novelty is claimed for any of these identities or their ordinary representation-theoretic meanings.

For sequences $c,d$ with $\sum_{m\ge1}t^m|c_m|^2/m,\sum_{m\ge1}t^m|d_m|^2/m<\infty$ at $t>0$, diagonal nonnegative coefficients prove absolute convergence of the diagonal sums in (7) by the power series identity and monotone convergence (if needed take $t'\uparrow t$). The mixed sum is then absolutely convergent by Cauchy–Schwarz. This is important for the residual specialization $b$, which need not arise from a finite or nonnegative alphabet.

Temporarily put $p_m=q_m=0$ for $m>H=H_N$, changing no Schur value of degree at most $H$. Take $r_0=1/2$, and define $u_m=r_0^m p_m/\sqrt m$, $v_m=r_0^m q_m/\sqrt m$. By (1), $\|u\|_2,\|v\|_2\le C_0$, $\|u-v\|_2\le C_1\varepsilon_N$. Formula (7) with $t=r_0^2$ gives the **exact** Hilbert-space identity
\[
 \begin{split}
 \sum_\eta r_0^{2|\eta|}|s_\eta(p)-s_\eta(q)|^2
  &=e^{\|u\|^2}+e^{\|v\|^2}-2\Re e^{\langle u,v\rangle}\, .               \tag{8}
 \end{split}
\]
Use the convention $\langle u,v\rangle=\sum_m u_m\overline v_m$. Put $w=u-v$, $z=\langle w,v\rangle$, $B=\|w\|^2$, $A=\|v\|^2$. The right side equals, exactly,
\[
                 e^A\big(|e^z-1|^2+e^{2\Re z}(e^B-1)\big).
\]
Since $|z|\le C_0\|w\|$ and $B\to0$, this is $O(\|w\|^2)=O(\varepsilon_N^2)$. Removing the temporary truncation in coefficients of degree at most $H$, for every $0\le r\le1$ it follows that
\[
 \sum_{|\eta|\le H}r^{2|\eta|}|s_\eta(p)-s_\eta(q)|^2
    \le C4^H\varepsilon_N^2=o(1).                                         \tag{9}
\]
Indeed $r^{2|\eta|}/r_0^{2|\eta|}\le4^H$. This is an absolute **all-diagram** bound and loses no partition-cardinality factor. The corresponding complex vectors $a_\eta=r^{|\eta|}s_\eta(p)$ and $d_\eta=r^{|\eta|}s_\eta(q)$ both have norm at least one (empty diagram). Their squared norms are the finite normalization constants. Thus $|\|a\|/\|d\|-1|\le\|a-d\|=o(1)$ and their normalized vectors differ by at most $2\|a-d\|$. Cauchy–Schwarz on the squared moduli shows total variation distance at most this normalized-vector distance. Therefore (9) transfers partition normalizations **relatively** and the complete law in TV, uniformly over every moving $r_N\in[0,1]$. It also transfers any fixed-degree or moving tail coefficient in a degree with weights normalized by $L^{-n}$: set $r=1/R<1$ in (9) and restrict to that degree, using that multiplication by $L^{-n}/R^{-n}$ has modulus one. No approximation in joint degree/tail law is assumed.

## 2. The reference pole and full tail classification

Restore the infinite $q_m=L^m+b_m$. Put $a_n=\sum_{|\eta|=n}|s_\eta(q)|^2$. By (7),
\[
 \sum_{n\ge0}a_n t^n=\frac{\mathcal C(t)}{1-R^2t},\qquad
 \mathcal C(t)=\exp\Big(\sum_{m\ge1}(2\Re(L^m\overline b_m)+|b_m|^2)t^m/m\Big).
                                                                            \tag{10}
\]
This is initially an identity near zero. The exponential factor is holomorphic zero-free for $|t|<1/\max(R\kappa,\kappa^2)$, strictly beyond $R^{-2}$ since $R>1>\kappa$. In particular $C_*=\mathcal C(R^{-2})=|c_*|^2Z_b$ by (3). Subtract $C_* /(1-R^2t)$ from (10); its numerator difference vanishes at the apparent pole, so the resulting function is holomorphic on the larger disk. By Cauchy on any fixed intermediate radius we obtain
\[
                            a_n R^{-2n}\longrightarrow C_*                \tag{11}
\]
with geometric error. The crucial input is the one isolated expanding component of the **actual** trace specialization; the matrix need not itself have expanding eigenvalues.

For a fixed finite tail $\nu$, let $h=n-|\nu|\ge\nu_1$ and $\eta=(h,\nu)$. The one-variable branching rule, extended as a polynomial identity to the specialization $b$ by the same finite-power argument as (7), says
\[
 L^{-h}s_{(h,\nu)}(q)=\sum_{\substack{\mu/\nu\;\mathrm{horizontal}\;\mathrm{strip}\\ \mu_1\le h}}
               L^{-(|\mu|-|\nu|)}s_\mu(b) .                                \tag{12}
\]
To check the direction of the strip, branching deletes a horizontal strip from $(h,\nu)$ to $\mu$. Interlacing means $h\ge\mu_1\ge\nu_1\ge\mu_2\ge\nu_2\ge\cdots$, which is precisely $\mu/\nu$ horizontal with the extra cap on $\mu_1$. The factor before division is $L^{h+|\nu|-|\mu|}$; no conjugation is used in this complex identity.

The infinite sum with the cap dropped converges absolutely: for each extra size $j$ the choices of $\mu_i$ with $i\ge2$ are bounded in number independently of $j$, because all these entries are between fixed neighboring entries of $\nu$ and the remaining $\mu_1$ is fixed by total size. By Cauchy–Schwarz and (7) for $b$ alone, the sum of absolute coefficients at fixed extra size is at most $C_\nu\rho^{-j}$ for some fixed $\rho>1$; indeed $\sum_{|\mu|=k}|s_\mu(b)|^2$ has geometric decay by its analytic generating series with radius $\kappa^{-2}>1$. Multiplication by $R^{-j}$ then gives summability. Thus cap removal is legitimate. Pieri's identity $s_\nu(b)h_j(b)=\sum_{\mu/\nu\;\mathrm{horizontal},\ |\mu|-|\nu|=j}s_\mu(b)$ and $\sum_j h_j(b)L^{-j}=\exp(\sum b_m L^{-m}/m)$ now give the limit $c_* s_\nu(b)$ in (12). This proves the claimed reference tailwise version of (6); it also works for the empty tail, recovering the genuine one-row coefficient. At any $n$ extend the vector $v_n(\nu)=L^{-n}s_{(n-|\nu|,\nu)}(q)$ by zero when the partition condition fails. At $n=0$ only the empty tail is allowed. Then $\|v_n\|_2^2=a_nR^{-2n}$ because each partition of size $n$ is uniquely determined by its tail. Pointwise the vector tends to $v_\infty(\nu)=c_*L^{-|\nu|}s_\nu(b)$. Its squared norm is $C_*$ by (7),(3), the exact limit in (11). Pointwise convergence and convergence of norms in a countable Hilbert space imply strong convergence: approximate the limit vector by a finite support, use boundedness for the tails to show weak convergence, and use the norm identity. This proves full tail $\ell^2$ convergence, with total variation convergence of its normalized squared law to $\Pi$. Equation (9) transfers the same moving-degree strong limit to $U_N$, proving (6) and its stated strengthening.

## 3. Complete degree/tail law, including a moving critical window

Consider first the reference weights $r_N^{2|\eta|}|s_\eta(q)|^2\mathbf1_{|\eta|\le H_N}$. If $\xi_N\to\xi<1$, the degree totals are bounded by $C(\xi')^n$ for $\xi<\xi'<1$ eventually by (11), and each fixed partition weight converges. Dominated tail truncation proves the total variation limit and normalization convergence. The latter is (7) at the subcritical radius. This also covers $r=0$; all nonempty weights vanish. In this case none of the claimed divergent-size or condensation laws is inferred.

Suppose $W_N\to\infty$. Let $B_n=a_n R^{-2n}$, so $B_n\to C_*>0$ and all $B_n$ are bounded. For any fixed bound $M$, $\sum_{n<M}\xi_N^n$ is bounded independently of $N$ since $\xi_N\le R^2$. Hence
\[
 \frac{\sum_{n=0}^{H_N}\xi_N^n|B_n-C_*|}{W_N}\longrightarrow0.                \tag{13}
\]
First discard the finite prefix, then use the uniform convergence of $B_n$ to $C_*$ on tails. This establishes the normalization asymptotic and TV convergence of the entire degree law to the normalized truncated geometric. For each degree with $a_n>0$ the corresponding reference conditional tail law is given by the normalized squared vector in §2. The conditional TV error tends to zero as $n\to\infty$. Degrees with $a_n=0$ have zero actual reference probability and, by (11), can be only finitely many; their comparison mass vanishes by (13). Averaging the conditional TV errors over the degree probabilities, whose finite prefix mass tends to zero, proves (4) for the reference. Equation (9) gives exactly the same result for actual (2), even though at high temperature the normalization may be exponentially large in $H_N$. This is a full joint TV comparison, not separate marginal convergence or a mean argument.

For $\xi_N\to\xi>1$, the explicit sum is $W_N=\xi_N^{H_N}\sum_{k=0}^{H_N}\xi_N^{-k}\sim\xi_N^{H_N}/(1-\xi_N^{-1})$. The reversed-degree law converges in TV by the dominated geometric series. If $H_N\log\xi_N\to s$, the Riemann sum $W_N/H_N\to\int_0^1 e^{sx}dx$ proves (5), and the degree rescaled by $H_N$ converges under bounded continuous tests to the corresponding exponential tilt of the uniform law. The product TV in (4) supplies the simultaneous independence of the whole residual tail. In the moving one-sided regimes where $\alpha_N=|\log\xi_N|\to0$ and $H_N\alpha_N\to\infty$, the truncated law of $n$ (subcritical) or $H_N-n$ (supercritical) has weights proportional to $e^{-\alpha_N k}$, $0\le k\le H_N$. For any fixed $x\ge0$, its tail at $k\ge x/\alpha_N$ tends to $e^{-x}$ by the exact geometric tail; product TV again gives joint independence. These are all uniform consequences of the one full-law statement.

**Microscopic boundary.** The actual phase transition controls all representations up to $H_N=O(\log\log N)$ and the genuine complex trace prefix. The untruncated auxiliary Schur gas at fixed radius $r>1/R$, diagrams with total degree comparable to $N$, and the ordinary common-origin Sine₂ law or signed $J_2$ are outside the theorem. In particular the previously reviewed exact low-trace surgery comparators with and without Sine₂, both preserving the same entire trace prefix and sharp discriminant density, also have precisely this truncated Schur condensation law. Thus it is a fundamental obstruction to extrapolating global-character universality or using **only** the complete low-degree character hierarchy to prove microscopic universality; it is not itself a microscopic disproof. The substantive new result is the complete phase diagram, cutoff-critical scaling and residual diagram description for literal spectra, not a new identity for formal Schur polynomials. Finite and Lean checks certify algebraic sublemmas and bounded examples separately; the physical trace estimate, analytic limits and diagramwise asymptotics are mathematically justified above, not by finite computations.
