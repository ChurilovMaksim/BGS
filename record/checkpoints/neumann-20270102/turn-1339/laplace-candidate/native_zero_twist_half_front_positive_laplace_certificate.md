# One sign-restored, original-pin observation detects the entire logarithmic critical flight front

This is about the **actual two trivial Bloch pins**, not a Bloch operator norm or any twist average. Use the genuine once-counted unmarked flight subtotal $U(m,l)$ on distinctly orbiting primitive W6 pairs, literal $N=41^n,\tau=10^{-80}$, original half-open maximal flags and canonical clock band. Do not separately prune radicals. On each integer $n$ in a small fixed strip $|n|\le\eta N$, choose a band clock $m_n$ of the same parity and set
$$u_N(n)=U(m_n,(m_n+n)/2)/m_n^2.$$
One fixed even and one fixed odd clock suffice. The original critical pin is included as $n=0$ or $1$; this does not assert a sign for either individual coefficient. The uniform exponential travelling-front estimate in `native_macroscopic_two_seam_gram_and_lower_half_travelling_front.md` §4 and 45f85dec are the precise inputs.

There are fixed $0<A<B$, a possibly smaller fixed $\eta>0$ and $c>0$ such that for every $t\in I=[A,B]$ the following genuine unheated weighted threshold measurement has a sign, up to exponential error:
$$ L_N(t)=-(1-e^{-t})^2\sum_{|n|\le\eta N} e^{tn}\,\Re u_N(n)
        =\sum_{d=1}^{\lfloor bN\rfloor} e^{-dt}
           \left|\sum_{|r|\le\lfloor bN\rfloor} a_{N,d}(r)e^{tr}\right|^2
              +O(e^{-cN}).                                                  \tag{1}$$
In particular $L_N(t)\ge-O(e^{-cN})$. The weight on every threshold in $-L_N$ is positive; its two parities are both essential. These are raw signed values of the original orbit phases, not a reconstruction from a modulus-only measurement or a presumption that the pointwise reflected wedge was already a square. The profiles are those of the native seam theorem at the same fixed kick.

A **single** nonnegative observable obtainable from these very same raw numbers is
$$ E_N=\max\!\left(0,\ \frac1{B-A}\int_A^B L_N(t)\,dt\right).                  \tag{2}$$
It requires no extra experiment at variable coupling: each coefficient in (2) is the explicit integral of the fixed weight $(1-e^{-t})^2e^{tn}/(B-A)$ over a fixed interval; the positive part changes the signed average by only $O(e^{-cN})$. For every fixed $J$ there are constants $C_J<\infty$, $\gamma>0$ (the latter does not depend on $J$) and $c'>0$ such that
$$ \sup_{|n|\le J\log(2N)}|u_N(n)|
      \le C_J N^{C_J}(E_N+e^{-c'N})^{\gamma}+C_J e^{-c'N}.                 \tag{3}$$
Conversely (2) can, to any inverse-power absolute accuracy $N^{-M}$, be computed using only $|n|\le C_M\log(2N)$ with the same weights, **uniformly** over the choices of physical pin clocks. Those employed weights have polynomial size for each chosen accuracy. In particular
$$ E_N=O(N^{-\infty})
 \quad\Longleftrightarrow\quad
  \text{for every fixed }J,\ 
    \sup_{|n|\le J\log(2N)}|u_N(n)|=O_J(N^{-\infty}).                       \tag{4}$$
Thus the unknown normalization of a logarithmic family of original oscillatory pin responses has one positivity certificate: aggregate cancellation cannot hide a non-negligible coefficient on that front. This does **not** show that the certificate is small, that a single $u_N(0)$ or $u_N(1)$ detects it alone, or that the full signed trace remainder is removed.

## 1. The crucial one-sided tail of the ACTUAL seam coefficients

The macroscopic two-seam theorem cited above gives, with $R=\lfloor bN\rfloor$ and a common box independent of $m_n,n$,
$$ u_N(n)=-h_N(n)+O(e^{-c_0N}),\qquad
 h_N(n)=\sum_{1\le d\le R}\sum_{|r|,|s|\le R}
   (r+s-d-n+1)_+\,a_{N,d}(r)\overline{a_{N,d}(s)}.                           \tag{5}$$
The polynomial $h_N$ in this display means a finite sum of hinges in $n$ and is defined for all integer $n$; it is real by exchanging $r,s$. We require more than the finite-box identity: an exponential test outside a fixed strip could otherwise amplify even a single unavailable coefficient. The retained physical coefficients obey uniform bounds
$$ |a_{N,d}(r)|\le C N^C\exp[-c_1(r)_+],\qquad 1\le d\le R,\quad |r|\le R. \tag{6}$$
Here no decay in $d$ or in negative $r$ is inserted artificially.

For the initial polynomial upper bound, choose any even canonical clock $m$ and the legal diagonal schedule $k=m/2$, lengths $k+r$ and $m-k+r-d$, target starts $0,k+d$. By the choices of $b,\eta$ in the macroscopic proof we may use the common box with $b$ sufficiently small that both lengths are at least $.48m$ and $1+d+2|r|+|k-m/2|\le\kappa m$. Each of its two original maximal flags has polynomial normalized Fourier $\ell^1$ norm uniformly in start, length and lag (31188025, or the pre-alias sampler in 361c76ec §2). The native all-character return cap $|p_\chi|\le CN$ then bounds the entire signed two-flag product coefficient by $C N^C$, at the genuine underlying pin, with no bound on a sum of absolute root contributions being asserted. Its diagonal Gram value is $|a_{N,d}(r)|^2+O(e^{-c m})$ by the macroscopic individual-schedule estimate. This proves the polynomial bound.

If $r\ge K\log(2m)$, the two distinct offsets on this **same diagonal schedule** share a contiguous positive-shore source interval of $r$ edges starting at $k$: the first ends at $k+r$, and the second is longer than $r$ since $m-k-d>0$. Cyclic closure does not shorten that named interval. Therefore this particular pair of named flags is actually reported by the complete long-overlap monitor d224f2b7 / 2292b08a at $D=\lfloor r/2\rfloor$. Selecting the two prescribed labels is a bounded function of the reported data, supported on a reported overlap; it does not assert an estimate for an arbitrary subset of a small signed sum. At fixed lower duration $.48m$ its recall order is bounded since $D\le bN$. Its original signed product is at most $C N^C e^{-c_2 r}$. Use the no-radical version. If the reported estimate is first stated on distinctly primitive pairs, the proper-root correction costs $N^Ce^{-c m}$ via W17 and the two polynomial-Wiener masks, and the same-orbit correction costs $N^Ce^{-c m}$ by the positive square-weight true nontrivial self-flight of length at least $.48m$ forced by one of the distinct lags; these are precisely the individual-product corrections in the macroscopic source §4. Applying the same positive diagonal Gram comparison and taking a square root gives (6) for the asserted large $r$. Below $K\log(2m)$ absorb the missing factor in the polynomial. An estimate only for the signed TOTAL of a whole overbooked class, without this restriction on the two reported labels, would not prove (6).

Consequently for all $n\ge0$, $|h_N(n)|\le C N^C e^{-c_3n}$; for $n<0$, $|h_N(n)|\le C N^C(1+|n|)$. Indeed nonzero positive-side hinges force $r_++s_+\ge n+d$, their weights and the finite box counts are polynomial, and (6) applies to both coefficients. This gives a common nonempty strip $0<\Re z<c_3$ for the bilateral Laplace computation with polynomial bounds. The choice of $I$ stays strictly inside it and is small enough that $B\eta<c_0/2$; choose additional fixed slack on both sides.

## 2. Positive transform at the original hard thresholds

For every integer $w$ and $\Re z>0$ the elementary, absolutely convergent hinge transform is
$$ \sum_{n\in\mathbb Z} e^{zn}(w-n+1)_+
              =e^{zw}/(1-e^{-z})^2 .                                        \tag{7}$$
Summing the finite $(d,r,s)$ box gives
$$ (1-e^{-z})^2\sum_n e^{zn} h_N(n)
       =\sum_{d=1}^R F_d(z)\overline{F_d(\bar z)},\qquad
       F_d(z)=e^{-dz/2}\sum_{|r|\le R}a_{N,d}(r)e^{zr}.                      \tag{8}$$
At **real** $z=t$ this is a sum of nonnegative modulus squares in the genuine seam amplitudes. Replacing the sum of hinges in (8) by the negative of the actual physical threshold sum changes it by $O(e^{-cN})$ uniformly for $t\in I$: sum the two exponential tails just proved and the measured-strip errors from (5), using $B\eta<c_0/2$. This gives (1). Likewise the contribution from $C_M\log(2N)<|n|\le\eta N$ in (1)'s measured sum is $O_M(N^{-M})$ with $C_M$ sufficiently large. This is the reason an exponentially tilted full formula has a polynomial-accuracy implementation requiring no exponentially precise detector values on a long tail.

## 3. Analytic smallness propagates from one scalar integral to both parities

Let $F(z)=(F_d(z))_{d\le R}$ in its Euclidean norm. On every closed substrip inside $0<\Re z<\min(c_1,c_3)$, (6) gives $\|F(z)\|\le M_N=C N^C$ uniformly in $\Im z$: the negative $r$ tail is suppressed by $\Re z>0$, the positive one by (6), and $e^{-d\Re z/2}$ is summable in squared norm. Shrink $I$ above if needed so all of it lies inside such a substrip with slack. By (1)--(2), $\int_I\|F(t)\|^2dt\le C(E_N+e^{-cN})$. We give the quantitative continuation step because the analogous claim for unconstrained reflected profiles is false.

On a fixed inner interval $I'\Subset I$, Cauchy's estimate for this finite Hilbert-space-valued analytic function bounds the norm of its derivative by $C M_N$. At a point where its norm equals $y>0$ an interval inside $I$ of length at least $c y/M_N$ has norm at least $y/2$, by this derivative bound with a fixed interior margin. Thus
$$ \epsilon:=\sup_{I'}\|F\|\le C\{M_N(E_N+e^{-cN})\}^{1/3}.$$
There is a fixed $t_0$ in the interior of $I'$ and $\omega>0$ independent of $N$ such that for $|\theta|\le\pi$,
$$\|F(t_0+i\theta)\|\le C M_N^{1-\omega}\epsilon^\omega.$$
For precision, take a fixed larger rectangle of the bounded substrip reaching imaginary parts $\pm2\pi$ and cut out the real segment $I'$. Its harmonic measure for the slit is strictly positive in this connected domain; on the compact target segment away from the slit it has a positive minimum and tends to one at the interior slit point approached from either side. The two-constants inequality follows by the subharmonic maximum principle on each scalar contraction of $F$, with boundary bounds $M_N,\epsilon$, then taking the supremum over unit dual vectors. For $\epsilon=0$ use the identity theorem, or pass from $\epsilon+\delta$ to zero. This argument has no dimension or polynomial-degree conditioning loss.

Finally invert the scalar bilateral series for $h_N$ on the line $t_0+i\theta$. Individual $F_d$ may pick up a sign after a $2\pi$ shift when $d$ is odd; the product in (8) is properly periodic. Its modulus is bounded by $\|F(t_0+i\theta)\|\|F(t_0-i\theta)\|$ and $|1-e^{-t_0-i\theta}|\ge1-e^{-t_0}>0$. Therefore
$$ |h_N(n)|\le C e^{-t_0 n}N^C(E_N+e^{-cN})^{2\omega/3}.$$
Inside every fixed logarithmic window (5) now yields (3). The converse in (4) follows from the accuracy-dependent logarithmic truncation proved in §2: first request an arbitrary accuracy and fix its window, then use the hypothesis on that fixed window, including the polynomial size of its weights. No quantitative sign conjecture or pointwise noncancellation of a seam rotor enters this implication.

**Scope.** This converts parity-mixed original zero-twist *threshold measurements* to a sign-restored, quantitatively controlling detector, in contrast to the indefinite Hankel wedge at one threshold. It is not a proof of its limiting value, of vanishing of the unweighted critical half, of a regular scalar readout from a single closed matrix, or of $J_2$/Sine₂.
