# Deterministic all-order deletion of sparse physical Husimi incidence from the actual microscopic spectrum

Let $N$ run over all odd dimensions for the literal $U_N=e^{iN10^{-80}A_N}M_N$. Take any eigenbasis $v_j$ with eigenangles $t_j\in\mathbb R/\mathbb Z$ in turns. Use the actual normalized periodized Gaussian $G_z$, $z\in X_N=(N^{-1}\mathbb Z/\mathbb Z)^2$, of TRACE2218-2232, and put
$$ p_j(z)=|\langle G_z,v_j\rangle|^2,\qquad \mu_j=N^{-1}\sum_{z\in X_N} p_j(z)\delta_z,\qquad \sigma_z=\sum_j p_j(z)\delta_{t_j} . $$
Both measures are probabilities by orthonormality and the **exact** $N^{-1}\sum_z|G_z\rangle\langle G_z|=I$; also $\sum_jp_j(z)=1$ at every center. Conjugate tensor legs use conjugated coherent vectors, so their physical tags are precisely the corresponding $\mu_j$. No mark averaging, equilibrium hypothesis, permutation of the literal spectrum, or assumption on its spacings is introduced.

## Uniform physical sparse-incidence removal

For fixed $k\ge2$ let $D_N:X_N^k\to[0,1]$ be any mask, potentially chosen after inspecting the entire spectrum, eigenbasis and physical maps. Define its $i$-th incidence budget by
$$ B_{i,N}=N^{-(k-1)} \sup_{z_i}\sum_{z_j\in X_N:j\ne i} D_N(z_1,\ldots,z_k),\qquad h_{\boldsymbol j}=\int D_N\,d(\mu_{j_1}\otimes\cdots\otimes\mu_{j_k}). $$
If $D_N$ has an incidence bound $B_{i,N}\le B_N$ in **one** coordinate then the following absolute weighted sums are $O(B_N/\log N)$. If **each** incidence bound is $\le B_N$, the fixed-$k$ factorial weighted sum below is $O_k(B_N/(\log N)^{k-1})$. All constants may depend on the fixed profiles, $k$, and the system only. No relation between $D_N$ and the eigenangles is required.

First take $k=2$. With the actual canonical $w(t)=16(1-4|t-3/2|)_+^2$, put
$$ a_{jl}=N^{-2}\sum_{m\ge1} w(m/N)e^{2\pi i m(t_j-t_l)}. $$
Then
$$ \boxed{\quad \sum_{j,l}|a_{jl}|\,h_{jl}\le C B_N/\log N . \quad} \tag{1}$$
In particular one may replace each *actual* coefficient $a_{jl}$ in the literal $V_N$ by $(1-h_{jl})a_{jl}$ with an error at most this bound, even after absolute values before summation. The coefficients include equal labels and arbitrary eigenvalue multiplicities. This is an exact removal of the product-Husimi graph share, not the coherent operator joining for $U_N^m$ (whose columns are not these product eigenstates).

For fixed Schwartz profiles in the $k$-th factorial common-origin test (identical profiles or different coordinate profiles; absolute values taken where necessary), use their periodizations $P_{b,N}(s)=\sum_{a\in\mathbb Z}|b(s+Na)|$. For notational simplicity write the same $b$ in each coordinate and set
$$ c_{\boldsymbol j}=\frac1N\int_0^N\prod_{i=1}^k P_{b,N}(Nt_{j_i}-y)\,dy . $$
The positive $c_{\boldsymbol j}$ majorizes the absolute coefficient in the original admissible profile test. Then
$$ \boxed{\quad \sum_{\boldsymbol j\text{ distinct}}c_{\boldsymbol j} h_{\boldsymbol j}
 \le\begin{cases} C_{b,k} B_N/\log N,&\text{one bounded incidence coordinate},\\
 C_{b,k} B_N/(\log N)^{k-1},&\text{all incidence coordinates bounded.}\end{cases}\quad} \tag{2}$$
The proof actually bounds the positive full tuple sum, repeated labels included. Thus it also bounds any chosen subset of true tuples. For the factorial convention with multiple distinct period-translates of a common label, the extra alias terms have arbitrarily fast decay, by Schwartz separation and the usual fixed-$k$ repeated-label estimate; a mask $0\le h\le1$ cannot increase this error.

Examples: for $k=2$, $D_N$ can be the entire tube of physical radius $R_N/\sqrt N$ of any function $z\mapsto f_N(z)$, not necessarily continuous, invertible or dynamically invariant, with $1\le R_N=o(\sqrt{\log N})$. The row budget is $B_N\le C R_N^2$, by counting ordinary $N^{-1}$ mesh points in a disc, including torus seams. At any fixed $k$, the graph tube where all other coordinates are within that radius of arbitrary functions of one distinguished coordinate has one bounded incidence $B_N\le C_k R_N^{2(k-1)}$, so it is removed for $R_N=o((\log N)^{1/[2(k-1)]})$. If the functions are uniformly bi-Lipschitz torus bijections, fixing any one coordinate confines the original distinguished coordinate to a disc of radius $O(R_N/\sqrt N)$ and then each remaining coordinate to a disc of the same order. All budgets then satisfy $B_N\le C_kR_N^{2(k-1)}$, and the full removal holds for $R_N=o(\sqrt{\log N})$ for **every fixed $k$**. Bounded-size unions are allowed, and growing unions are controlled additively by their row budgets. This is a geometric deletion of arbitrary spectral-eigenstate product incidences at the actual Planck scale, uniformly including adaptive masks; it does not license deleting arbitrary macroscopic tubes.

## 1. Quantitative average and high-density microscopic spectral mass of physical packets

Use the actual native cubic Gaussian response and return-cover estimates in TRACE2218, `native_deterministic_forward_word_weyl_delocalization_and_period_register.md` §§2–3 (source SHA 6eadee879a6d8694e857eea1db533ce7abba89076bed6e5730225c1f2dd83a88). There, before summing the complex trace, the **absolute** averages over all packet centers satisfy
$$ N^{-2}\sum_z |\langle G_z,U_N^mG_z\rangle|\le Ce^{Cm}/N, \qquad1\le m\le c\log N. \tag{3}$$
Specifically, (8) bounds each packet by $\min(1,Ce^{Cm}N^{-3/2}d(F^mz,z)^{-3})$, and (9) plus grid enlargement bounds the fraction of centers of distance at most $R$ by $Ce^{Cm}R^2$ for $R\ge N^{-1/2}$. The core and dyadic shells then sum absolutely to (3). This uses the literal one-step derivatives and the actual Weyl convention, not a surrogate tracial Fourier bound. A small proportional logarithmic cutoff $L=\lfloor a\log N\rfloor$ with $a>0$ system-only may be chosen so
$$ N^{-2}\sum_z H_z\le C N^{-\eta},\qquad H_z=\sum_{1\le m<L}|\langle G_z,U_N^m G_z\rangle|,  \qquad \eta>0 \tag{4}$$
(e.g. reduce $a$ until the exponential in (3) is $\le N^{1/4}$, then the extra factor $L$ costs less than $N^{1/4}$). Equation (4) is uniform for all odd large $N$.

Let $M_z=\sup_{I:\,|I|\le1/N}\sigma_z(I)$, with arbitrary center on the turn circle, endpoint atoms allowed. The positive Fejér kernel $F_L(t)=L^{-1}|\sum_{m=0}^{L-1}e^{2\pi i mt}|^2$ satisfies $F_L(t)\ge c_0 L$ on $|t|\le1/(2L)$; use the trigonometric formula and $2|u|/\pi\le|\sin u|$ for $|u|\le\pi/2$. Every arc of length $1/N$ lies in such a centered peak for large $N$. With $\widehat\sigma_z(m)=\langle G_z,U_N^mG_z\rangle$ up to the Fourier sign,
$$ M_z\le C L^{-1}\|F_L*\sigma_z\|_\infty\le C(1+2H_z)/L. \tag{5}$$
Thus the average of $M_z$ is $O(1/L)$; moreover except on a set $E_N=\{z:H_z>1\}$ with **grid fraction** $\le C N^{-\eta}$, one has $M_z\le C/L$ uniformly in arc center. This already supplies the selected actual coherent-state local concentration without a random initial vector or a density-one claim about eigenangles.

## 2. Spectral kernels at the true microscopic scale

For the sampled scalar coefficient set $u_m=w(m/N)$ on the whole integer line, extended by zero. The sequence is finitely supported. As $w$ is continuous, compactly supported, and its piecewise derivative has bounded variation, the discrete second difference obeys
$$ \sum_m |u_m-2u_{m-1}+u_{m-2}|\le N^{-1}\operatorname{Var}_{\mathbb R}(w'). $$
Indeed use $\int_0^{1/N}[w'((m-1)/N+s)-w'((m-2)/N+s)]ds$ and sum over adjacent intervals at each fixed $s$, then integrate. The unweighted coefficient is $O(N^{-1})$ in modulus; multiplying the Fourier sum by $(1-e^{2\pi i t})^2$ gives the faster bound $O(N^{-3}|1-e^{2\pi it}|^{-2})$. Together and using $|1-e^{2\pi it}|\ge4|t|_{\mathbb T}$,
$$ |a_{jl}|\le \frac{C}{N}(1+N|t_j-t_l|_{\mathbb T})^{-2}. \tag{6}$$
For each circle center $t$, an arc shell of turn-distance between $r/N,(r+1)/N$ has at most two arcs of length $1/N$, so
$$ \int (1+N|u-t|_{\mathbb T})^{-2}\,d\sigma_z(u)\le C M_z. \tag{7}$$
The absolute sum in (1), by positivity and the exact frame, is $N^{-2}\sum_{z,y}D_N(z,y)\sum_{j,l}|a_{jl}|p_j(z)p_l(y)$. By (6), (7) and $\sum_lp_l(y)=1$ its inner sum is $\le C M_z/N$ (or $C M_y/N$ by symmetry). The single incidence bound gives
$$ C N^{-3}\sum_z M_z\sum_y D_N(z,y)\le C B_N N^{-2}\sum_z M_z\le C B_N/L. $$
This establishes (1), including weighted/probabilistic physical masks and all actual phases, rather than a replacement of $a_{jl}$ by independent phases.

## 3. Fixed-order factorial kernel and the effect of balanced incidences

For each real $y$ put $B_z(y)=\sum_j p_j(z)P_{b,N}(Nt_j-y)$. The Schwartz tail on intervals of length one and circle occupation at the $1/N$ scale give
$$ \sup_y B_z(y)\le C_b M_z,\qquad \int_0^N B_z(y)dy=\|b\|_1 . \tag{8}$$
For the first inequality directly lift $u=Nt_j-y$ to one centered length-$N$ interval, partition its period and all translates into unit intervals (splitting at the seams if needed), and use $\sum_{r\in\mathbb Z}\sup_{s\in[r,r+1]}|b(s)|<\infty$. Each interval pulls back to a turn arc of length at most $1/N$, with any endpoint convention majorized by the closed arc. The second follows by Tonelli and $\sum_jp_j(z)=1$. This bound is valid for different profiles as well; their constants enter separately.

After expanding the Husimi marks, summing over all underlying tuples and dropping the distinctness restriction by positivity, the integrand at a center tuple is
$$ T(z_1,\ldots,z_k)=N^{-1}\int_0^N\prod_{i=1}^k B_{z_i}(y)dy
 \le (C_{b,k}/N)\prod_{i\ne i_0}M_{z_i} \tag{9}$$
for **any** coordinate $i_0$ omitted from the product. Since each $M_z\le1$, when only one incidence bound is available choose $i_0$ different from that bounded coordinate, retaining just its factor $M_{z_i}$. Multiplication by $N^{-k}\sum_{\vec z}D_N(\vec z)$, the incidence budget, and (5) now give $C B_N/L$.

If all incidence budgets hold, on the good center tuples (none in $E_N$) inequality (9) is $\le C_{b,k}/(N L^{k-1})$. Their total mask mass is at most $N^2B_N N^{k-1}=B_N N^{k+1}$ using any one incidence; hence their contribution is $\le C B_N/L^{k-1}$. On the bad center tuples use (9) with $M_z\le1$ and the union of the $k$ possible bad coordinates. In each such coordinate the incidence budget bounds the total bad mask mass by $|E_N| B_N N^{k-1}\le C B_N N^{k+1-\eta}$. Multiplying by $C N^{-k-1}$ gives $C_{b,k}B_NN^{-\eta}$, which is dominated by the asserted logarithmic rate for fixed $k$. This proves (2). The role of *all* incidence bounds in the stronger estimate is essential to this proof: an arbitrary one-sided graph may deliberately land entirely on exceptional coherent centers. No factorization of the mask itself or independence of the phases is required.

**Scope.** These bounds concern the actual product of spectral eigenstate Husimi probabilities and thus remove a genuine tagged share of the literal pinned scalar and full common-origin factorial sum uniformly under adversarially chosen thin incidences. The sole origin remains common, no auxiliary random spectral law is invoked. They are qualitatively different from TRACE950 operator/coherent return joinings and from signed W6 path masks: neither identifies this deleted share with the unresolved off-rotation primitive closure. A pair mask $D_N\equiv1$ has budget $B_N=N$, for which (1) is insufficient. Neither the unmarked $V_N\to8/3$ nor Sine-two follows from these estimates alone. No historical priority beyond the stated particular application is asserted.
