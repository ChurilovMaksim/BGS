# Exact rational interpolation of the native horizon crossover and its logarithmic saturation edge

Let $D$ be the actual monitored operator and let $\Delta_N(h,k)$ denote the full normalized block Toeplitz moment body's Hausdorff distance from the spatial joint range of the first $h$ true powers, in maximum operator norm. Use the fixed coupling, retained sector (optionally with its reducing two-dimensional block removed), $d=N^4$, and $t=c^{-1}\log(d/k)$ in the same strict corridor $t_0\le t\le a'\log N$ as the all-horizon source SHA-256 `5c5d91a7556812c2fd618eeff74125c80ada7297a42f1d61d9310fefdd8a17ee`. Its estimate is the sole dynamical input: for every finite $h\ge1$, the distance lies between $d_{n_+,h}-C N^{-\eta}$ and $d_{n_-,h}+C N^{-\eta}$, where $n_\pm=t+O(1)$ have the indicated larger/smaller orders and the constants are independent of $h,k,N$. Here $d_{n,h}$ is the classical, finite scalar error for normalized nonnegative trigonometric polynomials of degree $<n$, as defined and reduced to a density-matrix extremal problem there.

**Whole profile.** There is one nondecreasing continuous function $\mathcal D:[0,\infty)\to[0,1]$, independent of the native map and matrix target, for which
\[
  \sup_{h\ge1}\left|\Delta_N(h,k)-\mathcal D(h/t)\right|
       \le \omega(C/t)+C N^{-\eta}=o(1)                               \tag{1}
\]
as $t\to\infty$ in that corridor. Here $h$ ranges over all finite positive integers. The modulus $\omega$ is a uniform modulus of the fixed scalar profile, not an asserted power-law convergence rate. At every rational point the profile is **exactly** its finite model, without a mesh limit:
\[
  \mathcal D(a/b)=d_{b,a},\qquad d_{mb,ma}=d_{b,a}\quad(m\ge1).       \tag{2}
\]
For $0<a\le b$ the integers need not be relatively prime. Also $\mathcal D(0)=0$, $\mathcal D(u)=1$ for $u\ge1$, $\mathcal D(1/b)=1-\cos(\pi/(b+1))$, and $\mathcal D(2/3)=5/9$. Equations (1)–(2) determine even the intermediate ratio limits, not just their order. A scalar semidefinite problem at one denominator gives every rational value and monotonic neighboring rational values give certified bounds at irrational points.

**Saturation edge.** At the previously unresolved approach from below,
\[
  1-\mathcal D(1-q)\ \sim\ {\pi\over2\log(1/q)}\qquad(q\downarrow0).
                                                                         \tag{3}
\]
In particular there is a fixed buffer $K_0$ such that, if $G=t-h\ge K_0$ and $G/t\to0$ with $t\to\infty$, the genuine native distance obeys
\[
      1-\Delta_N(h,k)\ \sim\ {\pi\over2\log(t/G)}.                 \tag{4}
\]
This permits fixed $G$ above the unknown bounded clock ambiguity. The statement says nothing sharper about the central strip $|h-t|<K_0$; for $h\ge t+K_0$ the earlier $1+O(N^{-\eta})$ saturation still applies. These are errors in maximal prescribed correlations, not spectral decay, eigenvalue counts or form factors.

## 1. Scalar formula and exact lattice transfer

For real nonnegative $f\in L^2[0,1]$ of norm one, extend $f$ by zero to the line and set
\[
 R_f(s)=\int_{\mathbb R} f(x)f(x+s)\,dx,\quad
 A(u)=\sup_f\min_{0\le s\le u}R_f(s),\qquad \mathcal D(u)=1-A(u).
                                                                         \tag{5}
\]
The correlation is continuous for each fixed $f$ by strong continuity of translations (approximate $f$ by continuous functions on the line). It is nonnegative, at most one, and zero for $s\ge1$. Thus the minimum exists and adjoining lag zero does not change it. The constant function on the interval gives $A(u)\ge1-u$ for $0\le u\le1$.

The maximum of the minimum of the first $a$ real correlations over density matrices on $b$ registers is $1-d_{b,a}$. To recall why one can use real coefficients, reflect the circle and average the two polynomials: $|1-\Re z|\le |1-z|$; every normalized real coefficient is at most one. For a density matrix $X$, put $v_i=\sqrt{X_{ii}}$ for $0\le i<b$. Positivity of each $2$-by-$2$ principal minor bounds the real part of $X_{ij}$ by $v_i v_j$, and $\sum v_i^2=1$. The nonnegative unit vector $v$ therefore dominates *simultaneously* all real lag correlations of $X$. Conversely $vv^*$ is an eligible density; hence this discrete optimum is attained by a nonnegative vector.

For any $f$ in (5), the matrix $X_{ij}=\int_0^{1/b} f(i/b+y) f(j/b+y)\,dy$ is positive with trace one. At lag $s=j/b$, $0\le j\le b$, its $j$-th diagonal sum is exactly $R_f(j/b)$, taking zero at $j=b$. Testing only these lags proves $A(a/b)\le1-d_{b,a}$. Conversely choose a nonnegative maximizing discrete $v$ and set $f(x)=\sqrt b\,v_i$ on cell $i$. For $s=(j+\lambda)/b$, $0\le\lambda\le1$, overlap lengths of the cells give the linear interpolation of the $j$-th and $(j+1)$-st correlations with weights $1-\lambda,\lambda$. Thus the minimum through $a/b$ is attained at one of the tested grid lags. This proves (2). The common value at $1/b$ follows from the numerical radius of the length-$b$ nilpotent shift, or by diagonalizing its real part with the sine basis. For $(b,a)=(3,2)$ the vector $(2,1,2)/3$ gives both correlations $4/9$. The convex combination of the real parts of the first and second shifts with weights $(2/9,7/9)$ has largest eigenvalue $4/9$: after clearing a denominator $18$, its slack has diagonal $8$, neighboring entries $-2$, far entries $-7$, positive one-/two-dimensional principal minors and determinant zero. This supplies the matching upper bound on the minimum.

## 2. Continuity even from the less constrained side

The function $A$ is nonincreasing. At zero its continuity follows from the interval-constant lower bound; it vanishes on $[1,\infty)$. For right continuity at $u<1$, use one nearly maximizing $f$ at $u$: its continuous correlation cannot jump down at that endpoint. Take the approximation error to zero. To show left continuity at any $0<u\le1$, let $u_j\uparrow u$ and take $f_j$ with minima approaching the limiting supremum $v=\lim A(u_j)$. Pass to a weakly convergent subsequence in the real Hilbert space, with $f_j\rightharpoonup f$, $f\ge0$, $\|f\|_2\le1$. If $v=0$ there is nothing to prove. Given a smooth nonnegative test function $\psi$ supported inside $(0,u)$, the integral of $R_{f_j}$ against it is a quadratic form in a compact operator: the zero-extended kernel $\psi(y-x)$ is square integrable on the unit square. Its value converges to the same quadratic form of $f$. Consequently $\int\psi R_f\ge v\int\psi$ for every such test. Continuity in the lag gives $R_f(s)\ge v$ up to both endpoints. In particular $f$ is not zero, and normalizing it can only increase all these nonnegative correlations. This proves $A(u)\ge v$; for $u=1$ it precludes $v>0$ since $R_f(1)=0$. The same weak-limit argument at any fixed $0<u<1$ proves attainment: $A(u)>0$ and any weakly convergent maximizing sequence must retain norm one, since normalizing a limit of strictly smaller norm would strictly improve its value. This does not identify a unique extremizer.

Continuity on the compact interval and constancy after one give uniform continuity. In the native bracket substitute (2) exactly. If $h\le t+C$ then $|h/n_\pm-h/t|\le C'/t$. For $h>t+C$ with $C$ large both model arguments are already in the constant range. This proves (1), including matrix sizes approaching the moving near-extensive boundary. It also recovers the small-ratio coefficient independently by squeezing the monotone profile between neighboring reciprocal-integer nodes: $\mathcal D(u)=(\pi^2/2)u^2+O(u^3)$ as $u\downarrow0$. This last argument concerns the profile itself; the uniform fixed-h native correction still uses the sharper finite-clock bound in the previous source.

## 3. Sharp constant at the opposite edge without an imported extremal theorem

Set $q=1-u\in(0,1/2)$ and write $v_f=\min_{0\le s\le1-q}R_f(s)$. Nonnegativity and the substitution $x+z=y$ give
\[
 v_f\log(1/(2q))
 \le\int_q^{1/2} R_f(1-y)\,{dy\over y}
 \le\int_0^{1/2}\!\int_0^{1/2}
           {f(x)f(1-z)\over x+z}\,dx\,dz
 \le {\pi\over2}.                                                     \tag{6}
\]
Indeed, the kernel $1/(x+z)$ on the positive half-line has bilinear norm at most $\pi$. A weighted Cauchy–Schwarz proof uses $w(x)=x^{-1/2}$ and $\int_0^\infty w(z)/(x+z)\,dz=\pi w(x)$ by $z=xv^2$. Apply Cauchy–Schwarz to the two factors with weights $w(z)/w(x)$ and its reciprocal, use this integral, and approximate by compactly truncated nonnegative functions if necessary. Only disjoint halves of $f$ are used in (6); their norm product is at most $1/2$. This gives the sharp upper constant.

For the converse let $0<\rho<q$, $g_\rho(x)=[(x+\rho)(1-x+\rho)]^{-1/2}$ on the unit interval. Direct integration yields
\[
 Q_\rho=\|g_\rho\|_2^2={2\over1+2\rho}\log{1+\rho\over\rho}.
\]
For every $q\le y\le1$, the two factors $1-x+\rho$ and $1-y+x+\rho$ are at most $1+\rho$ when $0\le x\le y$. The unnormalized correlation at lag $1-y$ is therefore at least
\[
 {1\over1+\rho}\int_0^y {dx\over\sqrt{(x+\rho)(y-x+\rho)}}
   ={2\over1+\rho}\arcsin{y\over y+2\rho}.
\]
Take $\rho=q/[\log(1/q)]^2$ for all sufficiently small $q$. The right-hand side is at least $\pi-o(1)$ uniformly in $y$, while $Q_\rho\sim2\log(1/q)$. Together with (6) this proves (3). For (4), set $q_\pm=(n_\pm-h)/n_\pm$. Taking $K_0$ larger than twice the bounded clock error ensures $q_\pm>0$ and $q_\pm\asymp G/t$; hence $\log(1/q_\pm)=\log(t/G)+O(1)$. Applying (3) at both clocks and using $N^{-\eta}\log t\to0$ proves the assertion. This argument requires $G$ above that buffer, not necessarily growing.

## Attribution and scope

The discrete all-coefficient extreme occurring at $u=1-1/b$ was solved exactly by A. S. Belov: [1994 original extremal theorem](https://doi.org/10.1070/IM1994v043n03ABEH001582), and [2003 paper, §1, formula (1) and Theorem 1](https://doi.org/10.1070/IM2003v067n04ABEH000440). The latter also records its sharp logarithmic asymptotic. Thus the abstract leading constant along that subsequence is not a priority claim. Weighted Hilbert-integral bounds, step autocorrelations and single-lag Fejér extremals are classical as well. The statements above derive the uniform scalar profile and leading edge independently and transfer them to a genuinely finite native matrix at its dimension clock. No closed elementary expression for all irrational points, native limiting eigenvalue distribution, or full unmonitored BGS result is asserted.
