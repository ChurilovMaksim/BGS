# The true unit void forces low-degree prediction at every integer Heisenberg carrier and recovers its complex Bragg profile at the critical scale

Take the actual literal zero-characteristic $U_N$, $N=41^n$, at fixed $\tau=10^{-80}$. Write $p_m=\mathrm {Tr}\,U_N^m$, with negative powers taken by adjoint, and $t_m=p_m/N$. Its phase circle in unfolded length is $N$, with sorted points $u_i$ and gaps $d_i=u_{i+1}-u_i$ under the cyclic lift. The only sampling for $H_N=\Pr\{C_1=0\}$ is the original common uniform origin. The following finite inequalities also apply to any circular comparison spectrum, and use no control of a maximal local count, no pair uniform integrability, and no smallness assumption on an operator Hamiltonian. For simple points the true void formula is
$$
                   H_N=N^{-1}\sum_i(d_i-1)_+=\frac1{2N}\sum_i|d_i-1|.                 \tag{1}
$$
A zero gap contributes consistently if multiplicities occur. Exact count and transport quantile identities are established earlier; (1) is not new.

**1. Bounded predictions and a necessary mass on every carrier.** For integers $q\ne0$, $k\ge2$ put $K=2k-2$ and
$$
 D_{q,k}=H_N(2+4\pi |q|+3\pi |q|N/k).
$$
There exists a Laurent polynomial $B$ of degree at most $K$ on the unit circle with $\sup|B|\le1$ such that
$$
 \frac1N\|U_N^{qN}-B(U_N)\|_{\rm HS}^2\le2D_{q,k},\qquad
 \left(\sum_{|j|\le K}|t_{qN+j}|^2\right)^{1/2}\ge(1-D_{q,k})_+.                     \tag{2}
$$
In particular, on any sequence with $H_N\to0$, a window of width $o(N)$ about each fixed nonzero integer carrier $qN$ must retain normalized power at least $1-o(1)$. Choose $k=o(N)$ with $NH_N/k\to0$ and $k\to\infty$; this also works simultaneously for $|q|\le Q_N$ if $Q_NH_N\to0$ and $Q_NNH_N/k\to0$. A measured amplitude norm at most $1-\delta$ with $\delta>0$ yields the actual bound $H_N\ge\delta/(2+4\pi |q|+3\pi |q|N/k)$. In particular such a **strict upper estimate** on a fixed narrow but macroscopic band implies a positive dimension-independent unit void. No such upper estimate has been assumed or proved for the given fixed map. The assertion is about the entire signed physical trace at each clock, squared before summation; no auxiliary orbit markers enter.

Here is an explicit construction. Set $s_i=\exp(2\pi i q u_i)$ and define $s(x)=s_i$ for $u_i\le x<u_{i+1}$ periodically, using any choice at the finitely many endpoints. Then
$$
 {\rm TV}(s)=\sum_i|s_{i+1}-s_i|\le2\pi |q|\sum_i|d_i-1|=4\pi |q|NH_N.                \tag{3}
$$
On a circle of circumference one, take the normalized Jackson kernel $J_k=F_k^2/\int F_k^2$ with $F_k=k^{-1}|\sum_{j=0}^{k-1}e^{2\pi ijt}|^2$. Its degree is $K$, it is nonnegative, and
$$
 \int F_k^2=(2k^2+1)/(3k),\qquad
 \int_{-1/2}^{1/2}|t|J_k(t)\,dt\le 3/(4k).
$$
Indeed $F_k(t)\le\min(k,1/(4kt^2))$; split the first moment of its square at $1/(2k)$. The two parts cost at most $1/4$ each before normalization. Let $B(e^{2\pi ix/N})$ be the convolution with $s$ on the normalized circle. Then $\sup|B|\le1$, $\mathrm{TV}(B)\le\mathrm{TV}(s)$, and $\|B-s\|_{L^1(dx/N)}\le3\,{\rm TV}(s)/(4k)$. The translation estimate follows by integrating the BV derivative measure over the translated arcs, a bound valid for the complex step function without a continuous argument.

It is essential to return from Lebesgue measure to the actual spectral points. Put $b_i=\min(d_i,1)$, so $\sum_i(1-b_i)=NH_N$. The intervals $[u_i,u_i+b_i)$ are disjoint, $s=s_i$ there, and their lengths are at most one. Integrating between $u_i$ and $u_i+b_i$ bounds the discrete mean of $|s_i-B(e^{2\pi iu_i/N})|$ by
$$
 2H_N+\|s-B\|_{L^1(dx/N)}+{\rm TV}(B)/N\le D_{q,k}.                                  \tag{4}
$$
Indeed the third term sums window integrals of the variation from a left endpoint; no derivative pointwise bound or grid quadrature hypothesis is needed. With multiplicities, labels of zero gaps are charged to the missing lengths, and neighboring $s_i$ agree at repeated positions. Since the error per label is at most two, (4) gives the first assertion of (2). The scalar empirical inner product of the vector $(s_i)$ with $(B(\lambda_i))$ has real part at least $1-D_{q,k}$ by (4). Expand $B=\sum b_j z^j$ (now $b_j$ denotes its coefficients). Their squared sum is at most one by the **Lebesgue** norm and the supremum bound. Finite-dimensional Cauchy--Schwarz gives (2) with the actual traces $t_{qN-j}$; it makes no independence or approximate orthogonality assumption on powers of $U_N$.

**2. Away from the carriers, with optimal void scale.** For $m\ge1$ reindex the sum of $\exp(2\pi imu_i/N)$ by one label and compare to its rotation through one unfolded unit. The per-label mismatch is at most $(2\pi m/N)|d_i-1|$. Thus
$$
             |p_m|\ |\sin(\pi m/N)|\le 2\pi m H_N .                                    \tag{5}
$$
This is also the unit case of the earlier stop-loss clock inequality. Summing **all** its squared bounds on the literal nonnegative canonical band gives
$$
 V_N\le C_{w,N} N H_N^2,\qquad
 C_{w,N}=\frac{4\pi^2}N\sum_{m:\,w(m/N)>0}
               \frac{w(m/N)(m/N)^2}{\sin^2(\pi m/N)}
 \longrightarrow 4\pi^2\int_{5/4}^{7/4}\frac{w(t)t^2}{\sin^2(\pi t)}dt<\infty.       \tag{6}
$$
Similarly for every fixed compactly supported nonnegative continuous weight disjoint from the integer frequencies. In particular $H_N=o(N^{-1/2})$ precludes the desired $8/3$ plateau. A positive $\liminf V_N$ forces the actual unit void $\gg N^{-1/2}$, but this lower bound still tends to zero. Equation (6) is distinct from the previously proved $V_N\le49\pi^2M_1H_N$ with $M_1=\mathop{\rm ess\,sup}C_1$. Neither implies positive $\liminf H_N$ from a bounded nonzero canonical target.

Two boundaries are sharp already on simple comparison arrays. First start with an $N$-clock, remove $a=a_N\to\infty$ consecutive sites away from the zero site with $a=o(N)$, and insert $a$ distinct points in $(0,\epsilon_N)$, $\epsilon_N\downarrow0$, retaining the zero site. The single long hole has excess $a$, so $H_N=a/N$. At every active canonical $m$ the old clock trace is zero, the removed geometric run is $O(1)$ since $m/N$ is bounded away from integers, and each inserted phase is $1+O(\epsilon_N)$. Uniformly the trace is $a(1+o(1))$. Therefore $V_N=(8/3+o(1))NH_N^2$, even with $H_N\to0$. Second take odd $N=2M+1$ and choose $M$ consecutive gaps $1+\epsilon_N$, then $M$ consecutive gaps $1-\epsilon_N$, then one gap $1$. This gives $H_N=M\epsilon_N/N$. Fix $q\ne0$ and let $\epsilon_N\to0$, $|q|N\epsilon_N\to\infty$. For $m=qN+j$, $|j|\le K=o(|q|NH_N)$, each of the two consecutive geometric progressions of points has ratio with distance $\gg |q|\epsilon_N$ from one (with an $O(1)$ endpoint remainder). Hence $|p_m|\le C/(|q|\epsilon_N)$ and $\sum_{|j|\le K}|t_m|^2=O((1+K)/(q^2N^2\epsilon_N^2))\to0$. Thus the $|q|NH_N$ bandwidth in (2) cannot generally be replaced by a little-oh fraction of itself. Neither example claims to be the native operator.

**3. At the sharp one-clock scale all high profiles are determined by the low complex traces.** Consider any subsequence with $NH_N\le A<\infty$, bound independent of dimension. Further extract so that $\det U_N$ and every fixed integer $p_j$, $j\ne0$, converge, writing $d$ and $P_j$ for their limits. Such extraction exists by (5) for each fixed $j$. For odd $N$ there exists a real periodic BV function $a$ such that
$$
 P_j=2\pi i j\int_0^1 a(t)e^{2\pi ijt}dt,\qquad
 e^{2\pi i\int_0^1 a(t)dt}=d,\qquad {\rm TV}(a)\le 2\liminf NH_N,                    \tag{7}
$$
where the liminf refers to this extracted sequence. The first two conditions determine $a$ uniquely modulo an additive integer almost everywhere. For every fixed $q\in\mathbb Z\setminus\{0\}$ extend $j\mapsto t_{qN+j}$ by zero outside $|j|\le (N-1)/2$. As sequences on all integer offsets,
$$
 (t_{qN+j})_j\ \longrightarrow\
 \left(\int_0^1 e^{2\pi i(q a(t)+jt)}dt\right)_j
          \quad\text{strongly in }\ell^2(\mathbb Z).                                \tag{8}
$$
In particular the entire true normalized cell carries limiting mass one and all its complex offsets are prescribed simultaneously by the same real function, not by freely chosen phases. Its $q$-profiles are the Fourier transforms of the $q$-powers of a single unimodular field. Equivalently any convergent diagonal array of low-clocks not representable by (7) excludes bounded $NH_N$ on that array. This identifies the precise additional information beyond a single fixed lower trace at the scale $N^{-1}$.

To see this, choose increasing lifts in $[0,N)$ indexed by $0,\ldots,N-1$ and set $a_N(t)=u_i-i$ on $[i/N,(i+1)/N)$. These functions have TV exactly $2NH_N$ by (1), including the wrap; $u_0$ is at most the wrap gap, itself at most $1+NH_N$. Thus they are uniformly bounded in $L^\infty$ and in BV. Compactness supplies a subsequential $L^1$ limit; for the variation bound one may first extract along the liminf. For fixed $j$ the true trace expansion around the equally spaced clock is
$$
 p_j=\frac{2\pi ij}{N}\sum_i a_N(i/N)e^{2\pi iji/N}+O_{j,A}(N^{-1});
$$
the zero order term vanishes eventually. The determinant for odd $N$ is exactly $e^{2\pi i\int a_N}$ because the bare term $(N-1)/2$ is integral. Piecewise-cell Riemann replacement at a fixed frequency costs $O_{j,A}(1/N)$; this proves (7). Only the mean modulo one is needed, and all the nonzero Fourier coefficients of $a$ are determined. Even if the mean itself has different integer lifts before extraction the profiles below are therefore identical, so their convergence holds along the whole low-clock-convergent subsequence. Indeed for any fixed $j,q$, write
$$
 t_{qN+j}=\frac1N\sum_i
 e^{2\pi i(q a_N(i/N)+ji/N)}e^{2\pi i j a_N(i/N)/N}.
$$
The final factor tends uniformly to one; bounded-amplitude $L^1$ convergence of the other factors gives the coefficient in (8). Finally for $1\le |j|\le(N-1)/2$, (5) with $m=|qN+j|$ shows $|t_{qN+j}|\le C_{A,q}/|j|$ by the elementary chord bound; the center coefficient is bounded by one. This is a fixed square-summable envelope. Dominated convergence proves (8), and Parseval gives total cell mass one since the limiting field has modulus one. In particular all these near-grid cases have $V_N=O_A(1/N)$ by (6). None of the formulas specifies the unknown $P_j$ or asserts that the actual tower lies in this regime.

**Prior and physical boundary.** TRACE1474/2217 give genuine projective arithmetic nonresonance; the actual one-clock estimate TRACE1784 and optional sharpened principal amplitudes give a strict lower on $NH_N$ but no reason it stays bounded or diverges. TRACE632 supplies a pressure-prefix Gram and positive $O(N/\log N)$ ceiling on complete raw macroscopic normalized power, not the strict subunit near-integer bound required after (2). The earlier exact self-translation/void identity, Nyquist extremal crystal theorem, Abel--Blaschke rigidity and isolated packet lower bounds concern different hypotheses. Here the sole finite real input for the prediction (2) is the original unit void; hidden pairs/clusters are allowed. The sharp true-prefix completions with tiny void in the rational-window companion forbid promotion of low-clock or algebraic nonvanishing data alone to a positive physical $\liminf H_N$. No actual integer-band subunit upper, fixed-unit limiting probability, Sine law or canonical interaction $-4/3$ has been obtained.
