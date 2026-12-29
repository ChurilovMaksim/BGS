# Unconditional microscopic anti-crowding for the true prepared open spectrum

**Registry:** BGS-TRACE-2038. The analytic proof and finite constituent verification are distinct.

**Theorem.** On $N=41^m$ take the literal pinned fixed-kick $U_N$, or any prescribed deterministic sequence of $N$-dimensional unitaries. Prepare an isometric frame $E=Y_N V_N^0$ of any fixed rank $d\ge1$ by the single exact closed native short pulse of TRACE-2011/2025 from any prescribed frame. Freeze the pulse once per dimension; independence across dimensions is not required. Let $A=Q U_N Q|_{\operatorname{ran}Q}$, $Q=I-EE^*$. With a common origin $X$ uniform on the unfolded circle of original circumference $N$, count the eigenvalues of this **genuine compression**, with algebraic multiplicity, whose unfolded angle relative to $X$ lies in a fixed bounded interval $J$ and whose width satisfies
$$
                     0<a\le -N\log|\lambda|\le b<\infty .
$$
Denote this count by $M_N(X)$. With probability one over the frozen pulse, simultaneously for every such compact box and every integer $p\ge1$,
$$
 \limsup_{N\to\infty}\mathbb E_X[M_N(X)^p\,{\bf1}_{M_N(X)>R}]
                  \le C_{a,b,J,d,p}\exp[-c_{a,b,J,d,p}R\log(2+R)]
                  \quad(R\ge1).                                     \tag{1}
$$
In particular all powers are uniformly integrable. **There is no closed spectral hypothesis at all**: no sine law, scalar bound, unweighted close-pair bound, higher factorial estimate, or simple-spectrum/cyclicity assumption. This rules out polynomial-moment mass escaping on bounded positive-width microscopic boxes of the prepared *open* map. If in addition the original closed unweighted weak Sine$_2$ law holds, TRACE-2025 supplies the prepared marked closed law, TRACE-2036 part 1 supplies its forward weak resonance law for every fixed rank, and (1) upgrades that law to convergence of **all fixed-order factorial moment measures** on the open half-plane to those of the explicit truncated-unitary DPP $\mathcal D_d$. No assertion is made for resonances of width tending to zero, arbitrary bare ports, growing $d$, or for the full closed spectral factorial hierarchy. The iterated bound (1) does not by itself state a dimension-uniform finite-$N$ exponential moment.

## 1. Deterministic flux and the low-weight certificate

Use the Herglotz and Schur matrices $G=E^*(I-zU_N^*)^{-1}E$, $H=2G-I$, $S=I-G^{-1}$. On the open unit disk $\|S\|<1$. Cofactor complementation gives the normalized analytic logarithm
$$
 L(z)=\operatorname{tr}\log(I-S(z))
    =\log\det(I-zU_N^*)-\log\det(I-zA^*),\qquad L(0)=0.
                                                                    \tag{2}
$$
Indeed $\det G=\det(I-zA^*)/\det(I-zU_N^*)$. Each eigenvalue of $I-S$ has positive real part; its principal argument lies in $[-\pi/2,\pi/2]$. Thus $|\Im L|\le d\pi/2$, with no determinant branch ambiguity because the matrix log is the analytic disk branch and equals the sum of those principal logs.

Write $P_\lambda(\theta)=(1-|\lambda|^2)/|e^{i\theta}-\lambda|^2$ for an interior root (so $P_0=1$). The distributional boundary derivative of the angular argument of $1-\bar\lambda z$ for $|\lambda|<1$ is $(1-P_\lambda)d\theta/2$; at a unit root $u$ it is $d\theta/2-\pi\delta_{\arg u}$, by taking the radial limit. For any arc $I$, with a consistently chosen half-open convention, (2) therefore gives
$$
 \left|\frac{1}{2\pi}\int_I\Big(d+\sum_{|\lambda|<1}P_\lambda(\theta)\Big)d\theta
                 -\big(n(I)-n_{\rm dark}(I)\big)\right|\le d.        \tag{3}
$$
Here $n(I)$ counts closed eigenvalues and $n_{\rm dark}(I)$ counts unit-modulus compression eigenvalues, both with multiplicity. For endpoints away from the finite spectrum this is the difference of the endpoint values of $\Im L$ divided by $\pi$. The half-open version follows by shifting both endpoints through points of continuity from the same side. Equivalently a unit-modulus eigenvector of the contraction is a reducing unitary direction, also a closed eigenvector; such common boundary factors cancel. Formula (3) does not require independent Schur eigenphases, smooth matrix eigenphase branches, or a matrix-valued inverse theorem.

Divide the unfolded circle into $N$ half-open bins $I_j=[j,j+1)$, $0\le j<N$. Write $n_j=n(I_j)$, let $\Pi_j$ be the true closed spectral projector for that bin, and put $Z_j=NE^*\Pi_jE$. The projectors are deterministic, orthogonal and sum to $I$. If $M_j$ denotes the open count in this bin within the stated width layer, then for constants depending only on $a,b$ and all sufficiently large $N$,
$$
        M_j\le C_{a,b}(n_j+d),\qquad
        M_j>0\ \Longrightarrow\ \lambda_{\min}(Z_j)\le C_{a,b}.   \tag{4}
$$
In fact, for a root in that layer and any point in its own angular bin, $N^{-1}P_\lambda$ is bounded below by a positive constant depending only on $a,b$. This follows directly by using $1-e^{-2y/N}\ge c_a/N$ and $|1-e^{-y/N}e^{2\pi is/N}|^2\le C_b/N^2$ for $a\le y\le b$, $|s|\le1$. Integrate each such root's contribution over its bin in (3) to prove the first bound. At the root $z=\lambda$, TRACE-2036 (2) gives $\det S(z)=0$, so $Hv=v$ for some unit vector $v$: $Sv=0$ implies $G^{-1}v=v$ and then $Gv=v$. The real part $v^*(\Re H)v=1$ is the positive Poisson sum of the closed spectral weights $\| \Pi_u E v\|^2$. The same lower bound for each closed point in the bin gives $v^*Z_jv\le C_{a,b}$ and the second bound. The direction is allowed to depend on the resonance.

## 2. A quenched high-rank bound for each predetermined deterministic orthogonal partition

Fix integers $p\ge1$, $k\ge p+2$ and $D\ge1$. The required tail argument must work on bins with large $n_j$, not only on every fixed rank separately. Introduce the real, nonnegative polynomial observable
$$
 F_D(E)=\frac1N\sum_{n_j>D} n_j^p
        \operatorname{tr}\big((Z_j/n_j-I_d)^{2k}\big).
$$
For the native frames, almost surely simultaneously for all these integer choices,
$$
                  \limsup_N F_D(E)\le C_{p,k,d}\,D^{p-k}.           \tag{5}
$$
This is an absolute control of the aggregate over all high-dimensional blocks, without an assumed deterministic distribution of their ranks.

To prove (5), first take independent standard complex Gaussian rows in any spectral basis adapted to the bins. Let $W_j$ be the sum of their $d$-column outer products in bin $j$, let $T=N^{-1}\sum_j W_j$, and set $B_j=W_j/n_j-I$ for nonempty bins. For each fixed finite $s\ge1$,
$$
 \|\,\|B_j\|\,\|_{L^s}\le C_{s,d}n_j^{-1/2},
 \qquad \|\,\|T-I\|\,\|_{L^s}\le C_{s,d}N^{-1/2}.                 \tag{6}
$$
For an even moment of a centered entry, expand its sum over independent rows. Each label occurring only once has zero contribution, leaving at most half as many distinct labels as factors; Gaussian single-row moments are finite. A finite matrix norm comparison and enlargement to an even moment prove (6). The unnormalized comparator $F_D^0=N^{-1}\sum_{n_j>D}n_j^p\operatorname{tr}(B_j^{2k})$ has mean $\le C D^{p-k}$ by (6). Its variance is $O(1/N)$: the bins are independent, their summands before division by $N$ have bounded second moment by $n_j^{2p-2k}\le1$, and there are at most $N$ bins.

For the Haar isometry the same Gaussian realization gives $Z_j=T^{-1/2}W_jT^{-1/2}$. We claim $\|F_D^{\rm Haar}-F_D^0\|_{L^2}=O(N^{-1/2})$, uniformly in the chosen ranks and cutoff. Put $v=\|T-I\|$. On $v\le1/2$ the difference between $\operatorname{tr}((Z_j/n_j-I)^{2k})$ and $\operatorname{tr}(B_j^{2k})$ has absolute value at most
$$
 C_{d,k}\left(v\|B_j\|^{2k}+
           \sum_{h=1}^{2k}v^h\|B_j\|^{2k-h}\right).
$$
Indeed $Z_j/n_j-I=T^{-1/2}(B_j-(T-I))T^{-1/2}$ has norm at most $C(\|B_j\|+v)$ and differs from $B_j$ by at most $Cv(\|B_j\|+1)$. Telescope the two matrix powers, keeping the order of factors, and expand this norm bound. For the $h$-term, Hölder, Minkowski and (6) bound the $L^2$ norm after summing and normalizing by
$$
 C N^{-h/2}\max(1,N^{p-k+h/2-1})=O(N^{-1/2}),\qquad h\ge1;
$$
indeed $\sum n_j=N$. The first term is also $O(N^{-1/2})$. On $v>1/2$ the probability is $O_A(N^{-A})$ for each fixed $A$ by (6). The Haar observable is polynomially bounded deterministically because $0\preceq Z_j\preceq NI$; $F_D^0$ has bounded fourth moment by (6). This proves the claim without any independence between the Gram normalization and the individual rows.

Finally the mean and second moment of $F_D(E)$ for the native pulse differ superpolynomially little from Haar. Indeed $F_D$ is a polynomial of fixed balanced degree at most $2k$ and $F_D^2$ at most $4k$. Expanding in a basis adapted to the spectral bins involves only polynomially many terms in $N$ at those fixed degrees, with polynomially bounded coefficients. Each term is an entry of a balanced moment tensor, to which the uniform $O_A(N^{-A})$ native bound of TRACE-2011 applies (choose $A$ after the degree). This gives native variance $O(1/N)$ and mean $\le C D^{p-k}+o(1)$. Chebyshev and $\sum_m41^{-m}<\infty$ give (5) for each fixed $D,p,k$ simultaneously by countable intersection. If $n_j>2C_{a,b}$ but $\lambda_{\min}(Z_j)\le C_{a,b}$, the summand trace in $F_D$ is at least $2^{-2k}$. Thus (5) controls the actual weighted number of such bad large-rank bins. No design estimate of order increasing with $N$ has been used.

## 3. Fixed-rank calibration, small balls, and true count tails

For a fixed $s\ge1$, set $t_{N,s}=N^{-1}\#\{j:n_j=s\}$. In the frozen pulse, any subsequence with $t_{N,s}\to t$ satisfies
$$
        \frac1N\sum_{n_j=s}\delta_{Z_j}\ \Rightarrow\
                          t\,\mathcal L(W_s),                        \tag{7}
$$
where $W_s$ is a Gram matrix of $s$ independent standard complex Gaussian $d$-columns. To see this, test any real entry polynomial of fixed degree. In the independent Gaussian model its normalized sum has variance $O(1/N)$ since blocks of size $s$ are disjoint and all required moments are finite. Haar normalization changes that observable by $O_{s,d}(N^{-1/2})$ in $L^2$ (with constants depending also on the polynomial): on $v\le1/2$ telescope each fixed-degree monomial using (6) and Hölder; on the complement use the same arbitrary-power probability and polynomial bound as in §2. The native first and second moments again match Haar to superpolynomial accuracy. Along $41^m$ all these empirical polynomial moments therefore differ from $t_{N,s}$ times the Wishart moments by $o(1)$ almost surely, simultaneously for countably many monomials and all $s$. Tightness and uniform integrability of each fixed monomial follow from the positive higher trace moments. The matrix law is moment-determinate since $\operatorname{tr}W_s$ has a moment-generating function near zero and dominates its entries. This proves (7), also for $t=0$.

For $s\ge d$ and any $C>0$ the elementary small-ball estimate is
$$
 \Pr\{\lambda_{\min}(W_s)\le C\}\le
            d\,\frac{(dC)^{s-d+1}}{(s-d+1)!}.                      \tag{8}
$$
Write $W_s=B^*B$ with $d$ independent Gaussian columns in $\mathbb C^s$. If $\|B q\|^2\le C$ for a unit vector $q$, one coordinate satisfies $|q_j|\ge1/\sqrt d$, so the squared distance of column $j$ to the span of the other $d-1$ is at most $dC$. Conditionally on the others that distance is a sum of $s-d+1$ independent unit-mean exponentials: the other columns have full rank almost surely. Integrating the joint exponential density bounded by one over the positive simplex of that radius and summing over $j$ gives (8). This does not assume the resonance-dependent direction in (4) is independent of the frame.

On the unit bins, $M_j>R$ forces $n_j\ge c_{a,b}R-d$ by (4). Split these bins at a further rank cutoff $D>2C_{a,b}$. By (4)--(5), their contribution from $n_j>D$ to $N^{-1}\sum M_j^p{\bf1}_{M_j>R}$ has upper limit at most $C_{p,k,a,b,d}D^{p-k}$. On $cR-d\le n_j\le D$ there are only finitely many fixed ranks. Apply (7), upper semicontinuity of the closed event $\lambda_{\min}\le C_{a,b}$, and $t_{N,s}\le1$; (8) bounds the result by a constant times the sum over those $s$ of $(s+d)^p d(dC_{a,b})^{s-d+1}/(s-d+1)!$ for $s\ge d$ (small $s$ cost at most one times the polynomial). One may take a further subsequence where all of the finitely many $t_{N,s}$ converge. Send $D\to\infty$ **after** the $N$ limit. The resulting factorial tail is at most $C\exp[-cR\log(2+R)]$, enlarging $C$ for bounded $R$. This proves (1) for the normalized tile sum. The window at a continuous common origin of length $|J|$ meets at most $\lceil|J|\rceil+2$ neighboring unit bins. Bound its count by that number times the maximum; if it exceeds $R$, that maximum exceeds $R/(\lceil|J|\rceil+2)$. Averaging over the origin and summing over the finitely many neighbors proves (1) as stated. Rational enlargements of windows and layers yield a single probability-one event for all fixed compact boxes. Taking $R\to\infty$ and handling any finite initial segment proves uniform integrability for each power.

With the additional closed weak sine law, the actual resonance point measures converge weakly vaguely to $\mathcal D_d$ by TRACE-2025 and the forward direction in TRACE-2036 part 1 (the inverse direction there is rank one only). Each compactly supported continuous test of a fixed factorial measure is continuous on the point-measure space with multiplicities: for tensor tests this follows by partition subtraction from ordinary products, and general continuous compact tests follow by compact approximation with the local count raised to a fixed power. Equation (1) makes these unbounded test values uniformly integrable, so their expectations converge to the corresponding determinantal integrals. This upgrade concerns the true fixed opening on positive-width compact sets; it does not estimate an unweighted count square or the canonical $V_N$ at the closed boundary.
