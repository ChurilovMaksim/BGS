# An unconditional DPP law for genuine interior resonances at the native pressure radius

**Registry:** BGS-TRACE-2042. Scoped mathematical and finite verification; integrated exact-head checks remain required.

**TRACE-2042 candidate.** Fix the literal zero-twist propagator $U_N=e^{iN\tau A_N}M_N$, $\tau=10^{-80}$, on $N=41^n$. Put $P=P_F(-\phi/2)>0$ for the half pressure of the actual classical map as in TRACE-632. Work first with a fixed number $d\ge1$ of ports from one native closed short preparation $E=Y_NV_N^0$ of TRACE-2011, and its true exterior $A=QU_NQ|_{\operatorname{ran}Q}$, $Q=I-EE^*$. Eigenvalues are counted algebraically, with no angular change and no radial projection. Define $R_P=e^{-P/2}$.

**Unconditional interior law.** On the open disk $|z|<R_P$, the spectrum of the actual $A$ converges in law **over the preparation** to the restriction of the determinantal process on the unit disk with area kernel
$$
 {\cal K}_d(z,w)=\frac{d}{\pi}\,
    \frac{(1-|z|^2)^{(d-1)/2}(1-|w|^2)^{(d-1)/2}}
         {(1-z\bar w)^{d+1}}.                                           \tag{1}
$$
This is its true spectrum at the actual pinned coupling, not a surrogate model with randomly changed closed eigenangles. The native scalar $V_N$, weak closed Sine$_2$, and the Planck-scale resonance law are *not* assumed.

There is also a quenched version. Prepare a whole prescribed orthonormal basis once per dimension by the **same one** native short pulse $Y_N$, and partition it deterministically into disjoint $d$-frames, dropping fewer than $d$ final columns. For each frame form its actual $d$-port compression of the same $U_N$. With probability one over the frozen pulse sequence, the empirical law of these true point measures (uniformly choosing one of the prepared disjoint frames) converges weakly in the vague point-measure space on $|z|<R_P$ to (1). No independence of the prepared columns, or of the pulse sequence over dimensions, is needed. This is not a quenched convergence assertion for a singled-out one of finitely many fixed ports, whose number of deep poles remains a random finite count.

**Quantitative boundary.** Let $r<R_P$ be fixed. The deterministic coherent part in the normalized port return field has uniform norm on $|z|\le r$ bounded by
$$
                    O_{P,r}\!\big((1+\log N)N^{-\delta(r)}\big),
 \qquad
 \delta(r)=\min\{1/2,\,-1/2-(\log r)/P\}>0 .                           \tag{2}
$$
At every $R_P<r<1$, this radius cannot be improved just with the native exponential short trace envelope and the same preparation moment comparison: simple deterministic passive spectra obeying that envelope, even every positive clock, can have a number of true compression poles inside $|z|<r$ tending to infinity in probability (rank one). This is an actual pole-count obstruction, not just a failure of a sufficient estimate. No assertion here evaluates the literal near-unit-circle law $\mathcal D_d$ of TRACE-2036 at radii $e^{-y/N}$.

## 1. Analytic return field and actual pressure estimate

The native preparation distribution is exactly TRACE-2011, §1 (2): choose $1/2<\gamma<1$, $K=41^{\lceil(\log N)^\gamma/\log 41\rceil}$, and the length $\lceil K^{10}(\log N)^2\rceil=N^{o(1)}$ literal translated-kick product with uniform high marks $b_t=(N/K)u_t$ conditioned on exact native closure. This is the single draw $Y_N$, reused for every port in the frozen basis. Its fixed balanced-degree $j$ moment differs from the Haar projector in norm by $O_{j,A}(N^{-A})$ for each fixed $j,A$. All calculations concern $U_N$ as the unchanged passive unitary, not the spectrum of the drive used to prepare the ports.

Write $q_m=N^{-1}\operatorname{Tr}U_N^m$. TRACE-632 §2, (C4), gives for $j_*=\lfloor(\log N)/P\rfloor$ the actual native estimate
$$
            |q_m|\le C e^{Pm}/N,\qquad 1\le m<j_*,
                                                                    \tag{3}
$$
with $|q_m|\le1$ at every clock. In particular $q_m\to0$ at every fixed nonzero integer $m$; no random-phase statement is used.

Use the actual matrix compressed resolvent and its holomorphic normalization
$$
 \begin{split}
 G_E(z)&=E^*(I-zU_N^*)^{-1}E,\\
 F_E(z)&=\sqrt N\,(G_E(z)-I_d)/z\\
       &= C_N(z) I_d + \sum_{m\ge1}X_{E,m}z^{m-1},\\
 C_N(z)&=\sqrt N\sum_{m\ge1}q_{-m}z^{m-1},\qquad
 X_{E,m}=\sqrt N\,E^*(U_N^{-m}-q_{-m}I)E .
 \end{split}                                                        \tag{4}
$$
The expressions extend at $z=0$. By (3) and unitarity, the supremum of $|C_N|$ on $|z|\le r$ is bounded by
$$
 \frac C{\sqrt N}\sum_{m<j_*}e^{Pm}r^{m-1}
       +\sqrt N\,\frac{r^{j_*-1}}{1-r}.
$$
If $e^P r\le1$ the first sum is at most $C j_*/\sqrt N$ (bounded without $j_*$ away from equality). If $e^Pr>1$ it is at most $C_{P,r}N^{-1/2}(e^Pr)^{j_*}$, bounded by a constant times $\sqrt N\,r^{j_*-1}$. These give (2) exactly including the rounding of $j_*$.

The useful distinction is that the **centered** series in (4) has a universal stochastic analytic limit on every fixed compact subdisk of the unit disk, while the actual compression sees the uncentered series. In particular the entire new radius comes from the true deterministic pressure estimate, not from suppressing mean terms by choosing a comparison phase.

## 2. Centered fluctuations at every finite set of clocks, and an all-clock L2 tail

For any centered normal matrix $B=U_N^{-m}-q_{-m}I$, its norm is at most two and its normalized trace zero. In a common eigenbasis write the Haar isometry of $s$ columns ($s$ fixed) as $E=N^{-1/2}Z T^{-1/2}$ with $Z$ an $N$ by $s$ iid standard circular complex Gaussian array, $T=N^{-1}Z^*Z$. Then
$$
 \sqrt N E^* B E=T^{-1/2} X^0_m T^{-1/2},
 \qquad X^0_m=N^{-1/2}Z^*B Z .                                      \tag{5}
$$
All fixed moments of $\|X^0_m\|$ are bounded uniformly in every $m,N$. Indeed its entries are sums of independent centered terms in the eigenbasis, with coefficients bounded by two; for an even moment only repeated labels contribute, bounding it by a constant after the $N^{-1/2}$ normalization. Likewise $\|\,\|T-I\|\,\|_{L^p}=O_{s,p}(N^{-1/2})$ for each fixed $p$. On $\|T-I\|\le1/2$, the $L^p$ discrepancy between the two sides of (5) with and without the Gram factors is $O_{s,p}(N^{-1/2})$, by $\|T^{-1/2}-I\|\le C\|T-I\|$ and Hölder. The bad probability is $O_{s,L}(N^{-L})$ for every fixed $L$ by higher moments; for the normalized Haar quantity one may use the deterministic bound $2\sqrt N$ there. Thus the same $L^p$ discrepancy holds on the whole space, uniformly over all clocks. The argument works simultaneously at any fixed number of clocks by the sum of those bounds.

For fixed positive distinct $m,n$ the raw covariances of entries in one $d$-frame are, using indices $a,b,c,e$,
$$
 \begin{split}
 \mathbb E (X^0_m)_{ab}\overline{(X^0_n)_{ce}}
     &=\delta_{ac}\delta_{be}(q_{n-m}-q_{-m}q_n),\\
 \mathbb E (X^0_m)_{ab}(X^0_n)_{ce}
     &=\delta_{ae}\delta_{bc}(q_{-(m+n)}-q_{-m}q_{-n}).
 \end{split}                                                        \tag{6}
$$
The same identities for $m=n$ give variance tending to one and pseudocovariance zero. For any finite list of fixed positive clocks, every real linear combination of these entries is a sum of independent centered variables, with sum of third absolute moments $O(N^{-1/2})$ for the normalized summands. The usual real triangular-array characteristic function expansion (Taylor to second order and telescoping) gives a joint centered Gaussian limit. By (3) and (6) the entries at all these clocks are independent standard circular Gaussians. The moment bounds above give convergence of all their fixed joint moments as well. The Gram discrepancy (5) transfers both statements to Haar.

For a native prepared frame, every fixed real polynomial in the $X_{E,m}$ is a polynomial of fixed balanced degree in the entries of $Y_N$ (deterministic coefficients may involve $U_N^m$). Its coefficient sums are polynomially bounded in $N$ uniformly over all clock choices, since powers of the unitary have operator norm one, and the factor $\sqrt N$ is only polynomial per entry. The all-fixed-degree superpolynomial balanced design estimate of TRACE-2011 therefore matches its expectation with Haar by $O_A(N^{-A})$ for every fixed $A$. This applies simultaneously to every fixed-degree moment in the preceding estimates. The Gaussian law is moment-determinate, so moments and tightness give the same finite-clock joint weak convergence for the native pulse. In particular there is a uniform second moment bound $\mathbb E\|X_{E,m}\|_{\rm HS}^2\le C_d$ for all positive $m$, including those of order $N$ and larger.

For radii $0<r<\rho<1$, Cauchy--Schwarz gives the uniform analytic bound
$$
 \sup_{|z|\le r}\Big\|\sum_{m\ge1}X_{E,m}z^{m-1}\Big\|_{\rm HS}^2
  \le \frac{1}{1-(r/\rho)^2}
             \sum_{m\ge1}\rho^{2(m-1)}\|X_{E,m}\|_{\rm HS}^2 .       \tag{7}
$$
The sum on the right has bounded expectation. Exhausting the disk with $r,\rho$ and using Cauchy estimates, this gives compact-open tightness of the centered random holomorphic matrix field. Coefficient readout at zero identifies every limit with the matrix Gaussian analytic function
$$
                 {\cal F}_d(z)=\sum_{m\ge1}{\cal G}_m z^{m-1},
                                                                    \tag{8}
$$
where all entries and all clocks of $\mathcal G_m$ are independent standard circular Gaussians. This centered field convergence holds for native ports on the whole unit disk *as an auxiliary centered field*. Using (2), the field of the true uncentered return $F_E$ converges to the same limit on $|z|<R_P$.

## 3. One frozen physical basis: empirical law of all disjoint port groups

Let $E_1,\ldots,E_L$, $L=\lfloor N/d\rfloor$, denote the disjoint prepared $d$-frames. The centered coefficient fields are not independent. For a fixed real polynomial test $h$ in finitely many centered coefficient entries (and their real/imaginary parts), however, there is the uniform covariance estimate
$$
             |\mathrm{Cov}(h(X_{E_i}),h(X_{E_j}))|
                          \le C_{h,d}N^{-1/2},\quad i\ne j.         \tag{9}
$$
For Haar, construct jointly the $2d$ columns in (5) by one Gaussian $2d$-frame. Before joint Gram normalization the two specified diagonal $d$ blocks are independent, since they are functions of disjoint independent Gaussian columns. The $L^p$ estimate after (5), telescoping fixed-degree polynomials and applying Hölder, changes both single and paired expectations by $O(N^{-1/2})$ compared to these independent raw blocks. The bounds hold uniformly in the chosen clocks because all centered powers have operator norm at most two. This proves (9) for Haar. For the native pulse both moments of the two tests are fixed-degree balanced polynomials, so the superpolynomial design transfers (9). The same holds for any chosen clock pair for the tests $\|X_{E_i,m}\|_{\rm HS}^2$ and $\|X_{E_j,n}\|_{\rm HS}^2$; on a single group their covariance is bounded uniformly by Cauchy--Schwarz and the fourth moments.

It follows that the variance of the empirical average of each fixed polynomial is $O_{h,d}(N^{-1/2})$. Along $41^n$ these variances are summable. Chebyshev and Borel--Cantelli, for the countable collection of rational-coordinate polynomials in all finite lists of positive integer clocks, give almost-sure convergence of their empirical moments to the Gaussian ones proved in §2. No independence across dimensions is invoked.

Tightness of the empirical laws on compact-open field space requires an additional tail argument, since almost-sure finite-dimensional moments by themselves are not sufficient. For every fixed rational $0<\rho<1$ put
$$
 D_{N,\rho}=\frac1L\sum_{i=1}^L\sum_{m\ge1}
                      \rho^{2(m-1)}\|X_{E_i,m}\|_{\rm HS}^2 .
$$
The expectation is bounded by $C_d/(1-\rho^2)$ and the variance is $O_{d,\rho}(N^{-1/2})$: expand the double covariance sum, using the uniform-in-clocks version of (9) for distinct groups and the uniform fourth-moment bound within a group. Absolute convergence and termwise variance calculation follow from the same sums of weights. Borel--Cantelli therefore gives $\sup_N D_{N,\rho}<\infty$ almost surely for each such $\rho$, simultaneously. For one frozen realization, (7) now bounds the empirical mean squared supremum norm on every fixed compact subdisk. Markov's inequality with an exhaustion and summable chosen error probabilities yields empirical compact-open tightness by Cauchy's estimate and diagonal Arzelà--Ascoli. The already established empirical coefficient moments characterize the unique subsequential law (8), using the next polynomial moments to justify coefficient moment convergence along tight subsequences. Adding the same vanishing deterministic $C_N$ proves the corresponding quenched empirical field statement on $|z|<R_P$.

## 4. Zero readout and exact limiting reference law

Cofactor complementation, as in TRACE-2036, gives for $p(z)=\det(zI-U_N)$ and $a(z)=\det(zI-A)$
$$
             \det F_E(z)=(-1)^d N^{d/2}\,a(z)/p(z).                 \tag{10}
$$
In fact $G_E-I=-z E^*(zI-U_N)^{-1}E$ and its complementary determinant is $a/p$. The identity extends to zero by analyticity. Thus *all* zeros of the holomorphic determinant on the disk are genuine compression eigenvalues, with multiplicity, including zero eigenvalues; dark unit-circle eigenvalues are outside. The limiting determinant of (8) is almost surely not identically zero because its value at zero is the determinant of an iid complex Gaussian matrix, nonzero almost surely. Compact-open convergence to a nonidentically-zero analytic function implies vague convergence of its zero divisors by isolation of zeros and Rouché. The continuous mapping theorem therefore gives the stated native single-frame distributional and frozen-basis empirical zero laws.

For completeness identify this Gaussian determinant zero law independently by taking the Haar $U(N)$ reference with an independent Haar $d$-frame. Its scalar traces have $\mathbb E|q_m|^2=\min(m,N)/N^2$ (TRACE-981, circular Fourier projection). The mean squared version of (7) for the coherent coefficients $\sqrt N q_{-m}$ tends to zero on every fixed compact subdisk, by dominated convergence of the summable bound. For fixed-clock moments the reference $q_m\to0$ in probability at all nonzero $m$, so the conditional Gaussian comparison (5)--(6) gives the same centered field limit (8); moment and tightness estimates are uniform. The Haar compression itself has the classical squared-Vandermonde disk density with radial weight $(1-|z|^2)^{d-1}$, from Życzkowski–Sommers, [arXiv:chao-dyn/9910032v3](https://arxiv.org/abs/chao-dyn/9910032v3), §V, (16)--(17), previously registered in TRACE-981. Its area kernel is
$$
 (1-|z|^2)^{(d-1)/2}(1-|w|^2)^{(d-1)/2}
       \sum_{j=0}^{N-d-1}\frac{(j+d)!}{\pi j!(d-1)!}(z\bar w)^j .
$$
The series converges locally uniformly to (1), by the geometric binomial sum. Local diagonal boundedness and Hadamard's inequality dominate the compact Laplace expansion, giving the weak determinantal process. This identifies the determinant zeros of (8) on the entire disk as that classical reference, and therefore proves the true native restriction. For rank one this reference is the Bergman zero process. The full Gaussian matrix determinant zero identification is prior work: Manjunath Krishnapur, *From random matrices to random analytic functions*, Ann. Probab. 37 (2009), 314--346, [Theorems 4--5](https://arxiv.org/abs/0711.1378). The argument here is an independent calibration from the already registered truncation density, not a novelty claim for that random analytic function or its kernel. Its expected count in $|z|<r$ is finite, explicitly $d r^2/(1-r^2)$ (integrate the diagonal of (1)). We have not proved convergence of the *unbounded* deep-disk counts for the native design: exceptionally tiny normalized determinants would require a distinct uniform small-value estimate.

## 5. Sharp pressure-only obstruction by true poles, not only a large mean

Fix $R_P<r<1$ and let $q=\lceil(\log N)/P\rceil$, $N=Lq+s$, $0\le s<q$. Form a comparison spectrum consisting of $L$ copies of the regular $q$-gon, plus one regular $s$-gon if $s>0$. Rotate nothing, so all corresponding nonzero power traces are positive real before the simple split. If $1\le m<q$, the only possible trace term is $s$ when $s\mid m$. Thus $|p_m|\le C_P e^{Pm}$ on this entire prefix (and, by unitarity and $e^{Pq}\ge N$, at all later clocks). One can split the labels by distinct perturbations of each angle of size at most $N^{-4}$; for every prefix clock this changes the raw trace by at most $mN^{-3}$, preserving the uniform exponential envelope. At all larger clocks the unitary bound still applies. These are simple deterministic spectra, independent of the aperture preparation. They obey the same uniform pressure envelope (3) and all fixed-clock normalized trace conclusions, but do not claim equality with the individual native complex short traces or its underlying classical dynamics.

For the unsplit spectrum the scalar coherent term in (4) is exactly
$$
 C_N(z)= \frac{Lq}{\sqrt N}\frac{z^{q-1}}{1-z^q}
       + {\bf1}_{s>0}\frac{s}{\sqrt N}\frac{z^{s-1}}{1-z^s}.
                                                                    \tag{11}
$$
The second term is $O_r(q/\sqrt N)$ on $|z|=r$. The simple split changes the field there by at most $O_r(N^{-7/2})$, summing the termwise normalized coefficient differences. But the modulus of the first term is uniformly at least $(Lq/\sqrt N)r^{q-1}/(1+r^q)\to\infty$ since $r>R_P$. The centered remainder has bounded expected squared supremum norm on that same circle by (7), independently of the deterministic spectrum; this estimate used only the uniform all-clock moments of centered returns. It holds for a Haar port and for the same native preparation of an arbitrary prescribed input spectral array, via TRACE-2011. For $d=1$, (11) and Rouché show with probability tending to one that the true compression field $F_E$ has exactly $q-1$ zeros inside $r$ (the main term has precisely that order at the origin). By (10) these are true compression roots, not zeros of a centered or surrogate function. The finite reference process (1) on this same compact disk has a finite expected number, so its counts are tight. More strongly choose any radius $r'$ strictly between $R_P$ and $r$ and use the same argument there: the diverging counts are then on a compact subset of $|z|<r$, disproving even vague tightness on the larger disk. This proves the claimed obstruction. Rotating or freezing a passive array does not repair it.

**Scope.** The new law is unconditional in an actual fixed positive radius disk, and the pathwise empirical frame calibration uses one frozen full native basis. It is not the fixed-Planck-width resonance law of TRACE-2036, since $R_P<1$ is fixed while those radii tend to one. TRACE-2038 controls count moments in fixed positive Planck-width windows but supplies no estimate causing the coherent return field in (4) to have its CUE law there. In particular neither theorem nor their conjunction proves pinned Sine$_2$, a value for $V_N$, or equality of the deterministic resonance law with (1) at radii approaching one. They do separate a rigorously evaluable part of the actual resonance spectrum from the still-uncontrolled coherent near-boundary part.
