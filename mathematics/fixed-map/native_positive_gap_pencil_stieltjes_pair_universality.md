# Complete positive Stieltjes criterion for the microscopic two-point law from the literal physical no-contact pencil

**Scope.** The object is the unchanged native fixed map $U_N$, $N=41^n$, with the physical coincidence exterior $C=Q(U_N\otimes\overline U_N)Q$. The exact full native intensity theorem (2fb0924f) and exact physical Cayley pencil (00a3952d) make the Hermitian matrix $G=S^{-1/2}KS^{-1/2}$ have all nonstationary ordered gaps $-\cot(\theta_{ij}/2)$, where $S=\operatorname{Re}(I-C)>0$, $K=\operatorname{Im}(I-C)$, $\theta_{ij}\in(-\pi,\pi]$ is the signed eigenangle difference. The result below gives a complete positive, conditioning-free, **second factorial** criterion, with no a priori pair-crowding or uniform integrability hypothesis, plus all smooth/tent macroscopic-clock signed weights. It does not evaluate these positive responses at scale $N$ for the native map and is not a full higher factorial Sine₂ theorem.

## 1. Exact compactification and positive trace probes

For $i\ne j$ put $r_{ij}=\frac{N}{\pi}|\tan(\theta_{ij}/2)|\in[0,\infty]$. This is an exact folded tangent displacement, asymptotic to the absolute unfolded gap $\frac{N}{2\pi}|\theta_{ij}|$ on fixed bounded gaps. Define the finite positive measures on the one-point compactification $[0,\infty]$

$$\rho_N=\frac1N\sum_{i\ne j}\frac{\delta_{r_{ij}}}{1+\pi^2r_{ij}^2},\qquad
R_N(a)=\frac1N\operatorname{Tr}\frac{G^2}{a^2N^2+G^2}\quad(a>0).$$

Even an antipodal gap (cotangent zero) has the prescribed zero weight in both formulas. With $x=(1+\pi^2r^2)^{-1}\in[0,1]$ one has exactly

$$R_N(a)=\int\frac{1+\pi^2r^2}{1+\pi^2a^2r^2}\,d\rho_N(r)
=\int_{[0,1]}\frac{d\widetilde\rho_N(x)}{a^2+(1-a^2)x} . \tag{1}$$

The response is positive and depends only on the physical pencil, without forming its inverse square root: 

$$R_N(a)=-N^{-1}\operatorname{Im}\operatorname{Tr}[K(aNS+iK)^{-1}].$$

Indeed simultaneous congruence by $S^{1/2}$ reduces the cyclic trace to $\operatorname{Tr}[G(aNI+iG)^{-1}]$, whose imaginary part is minus the displayed positive spectral response. This direct expression has no large subtractive baseline. It is rank-stable to error $O(r/N)$ under any $r$-codimensional pencil restriction, by the bounded variation minmax estimate (00a3952d). Indeed $g^2/(a^2N^2+g^2)$ lies in $[0,1]$, has variation 2 on the real line, and hence the uniform error bound $3r/N$ holds for every $a>0$, not merely on compact parameter intervals.

**Completeness.** Let $A\subset(0,\infty)$ contain a sequence of distinct values with accumulation in $(0,\infty)$. If $R_N(a)$ converges to the response of any prescribed finite positive measure $\rho$ on $[0,\infty]$ for every $a\in A$, then $\rho_N\Rightarrow\rho$ on this compactification. Conversely such weak convergence implies convergence of all $R_N(a)$, locally uniformly in $a>0$.

Proof: one response at $a_0\in A$ bounds $\rho_N([0,\infty])$ since the reciprocal denominator in (1) is bounded below by $1/\max(1,a_0^2)>0$. Every subsequence then has a weakly convergent further subsequence. For two limits with the same responses on $A$, transform using $u=1-a^{-2}\in(-\infty,1)$, divide by the positive factor $a^{-2}$, and apply uniqueness for the analytic function $F(u)=\int (1-ux)^{-1}\,d\widetilde\rho(x)$ on $\mathbb C\setminus[1,\infty)$. The measures have finite mass, so differentiation on compact subsets is uniformly dominated. The identity theorem gives equality for $|u|<1$ and all power moments, hence equality of the measures by polynomial approximation on $[0,1]$. This also detects atoms at $r=0$ and at $r=\infty$: no weighted escaping mass is invisible. The converse follows by bounded continuous kernels and joint continuity uniformly on each compact interval of positive $a$.

## 2. Sharp sine target and exact local Abel bridge

Let $\rho_*$ be the weighted absolute-displacement two-point Sine₂ density

$$d\rho_*(r)=\frac{2\big[1-(\sin(\pi r)/(\pi r))^2\big]}{1+\pi^2r^2}\,dr \quad(r\ge0),$$

with no atoms at either endpoint. Then its response is explicitly

$$R_*(a)=\frac1a-1+\frac a2(1-e^{-2/a}). \tag{2}$$

Indeed the full signed integral of $(1+\pi^2 a^2 r^2)^{-1}$ is $1/a$, its Fourier transform in the $e^{-2\pi i\xi r}$ convention is $a^{-1}e^{-2|\xi|/a}$, and the sinc-square transform is $(1-|\xi|)_+$. The subtracted integral is $(2/a)\int_0^1(1-s)e^{-2s/a}\,ds=1-(a/2)(1-e^{-2/a})$. Thus convergence of the single positive trace family (1) to (2) on *any* interior-accumulating set of test heights proves the full weighted second factorial gap law with no additional pair moment assumption. This implies ordinary vague two-point convergence against all continuous compactly supported displacement tests, by division by the strictly positive weight on bounded intervals and the tangent-to-angle convergence there.

For exact finite $N$, write $z=e^{-\alpha/N}$, $y=(1+z)/(1-z)$, and $P_z(\theta)=(1-z^2)/(1-2z\cos\theta+z^2)$. Elementary algebra yields for $g=-\cot(\theta/2)$

$$P_z(\theta)=\frac1y+(y-y^{-1})\frac{g^2}{y^2+g^2}.$$

Consequently the **fully signed** Abel residual, with no removed long-contact terms,

$$D_N(\alpha):=N^{-2}\sum_{m\ge1}e^{-\alpha m/N}(|\operatorname{Tr}U_N^m|^2-N)
=\frac{N^2-N}{2N^2}(y^{-1}-1)+\frac{y-y^{-1}}{2N}R_N(y/N). \tag{3}$$

This uses the exact Fourier expansion $P_z=1+2\sum_{m\ge1}z^m\cos(m\theta)$. Since $y/N\to2/\alpha$, equations (1)–(3) give the target

$$D_*(\alpha)=\frac{1-\alpha-e^{-\alpha}}{\alpha^2}
=\int_0^1e^{-\alpha t}(t-1)\,dt .$$

Conversely convergence of (3) to this target on an interior-accumulating set of $\alpha$ yields (1) on the corresponding heights: the finite heights $y/N$ converge, one bounded response bounds the mass, and the response kernels in (1) are uniformly continuous in height on a compact positive interval. Thus the positive pencil law and the exact signed Abel law are equivalent on such an arbitrarily thin fixed test set. No uniformity in time or a priori bounds on $V_N$ are imposed.

## 3. Every smooth signed clock pulse, including the canonical tent square

Let $h$ be real continuous with compact support in $(0,\infty)$ and $h'$ of bounded variation (piecewise derivatives with jumps allowed), extending $h$ by zero. Define $V_{N,h}=N^{-2}\sum_{m\ge1}h(m/N)|\operatorname{Tr}U_N^m|^2$ and

$$F_{N,h}(r)=\frac1N\sum_{m\ge1}h(m/N)\cos(2m\arctan(\pi r/N)).$$

The exact pair identity is

$$V_{N,h}=\frac1N\sum_{m\ge1}h(m/N)+\int_{[0,\infty)} (1+\pi^2r^2)F_{N,h}(r)\,d\rho_N(r)+\frac{A_N}{N}F_{N,h}(\infty), \tag{4}$$

where $A_N$ is the number of ordered antipodal gaps; they require separate treatment: their zero weight in $\rho_N$ does not imply zero clock response. The individual unweighted $F_{N,h}(\infty)$ is $O_h(N^{-2})$ by the second difference bound below; the total normalized antipodal mass is at most $N$, so their total effect on (4) is $O_h(1/N)$. For all finite $r$, the same second difference bound gives

$$|F_{N,h}(r)|\le C_h\min(1,\,N^{-2}|\sin(\arctan(\pi r/N))|^{-2})
\le C_h[(1+r^2)^{-1}+N^{-2}]. \tag{5}$$

To see (5), the coefficient sum is $O(N)$; the sum of absolute second differences of $h(m/N)$ is $O(1/N)$ by the hat-kernel integral of the distributional second derivative; twice discrete summation by parts divides by $|1-e^{i\theta}|^2$. The extra $N^{-2}$ term in (5), summed over the entire normalized raw gap measure (mass $N-1$), contributes $O(1/N)$. On compact finite $r$, $F_{N,h}(r)\to\int_0^\infty h(t)\cos(2\pi tr)dt$ uniformly by Riemann sums and the tangent-angle expansion.

Use (5) to control the finite-$r$ portion beyond a fixed large cutoff, not the unbounded product $(1+\pi^2r^2) N^{-2}$ by itself: after replacing $d\rho_N$ by its gap definition, its integral over all finite $r$ is at most $C_h/N$. Since $\rho_*\{\infty\}=0$, compactification convergence ensures vanishing weighted tail after cutoff and hence convergence of (4) to

$$\int_0^\infty h(t)dt +\int_{\mathbb R}\left(\int_0^\infty h(t)\cos(2\pi tr)dt\right)\big[1-\operatorname{sinc}^2(\pi r)\big]dr
=\int_0^\infty h(t)\min(t,1)dt .$$

The cosine transform is integrable by the bounded-variation derivative; the constant background integrates to $h(0)/2=0$ in this convention, by Fourier inversion, and sinc-square's transform gives the $(1-t)_+$ subtraction. For the canonical $w(t)=16(1-4|t-3/2|)_+^2$, supported strictly above time 1, the result is $V_N\to\int w=8/3$. Thus the complete positive exterior pencil criterion would imply the original entire signed complement $-4/3$, not merely control a chosen selected family.

**Open native estimate.** At height $aN$ this is genuinely microscopic: $R_N(a)$ remains uncomputed for the original fixed map. The known positive $L=o(\log N)$ cotangent-scale limit is not enough. Exact spectral recovery, rank stability, and the positive compactified Stieltjes criterion do not prove universality by themselves. This result is second factorial; higher point functions require additional observables.
