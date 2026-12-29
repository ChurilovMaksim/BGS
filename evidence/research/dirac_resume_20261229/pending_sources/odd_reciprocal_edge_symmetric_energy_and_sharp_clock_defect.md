# Complete reciprocal symmetric-power energy of simple odd circular spectra

**Candidate BGS-TRACE-2243 (recovery of the unfinished Dirac reciprocal-contour wave; original provisional IDs 2073–2074 are occupied by other results in the current repository).** The theorem concerns every simple circular spectrum of odd size, and in particular the literal zero-characteristic native spectrum on the 41 tower by FM-008. It is not a two-point law, nor an upper bound on the unnormalized reciprocal energy at the fixed pin. The comparison CUE quantities below are reference calculations only.

Let $N=2d+1\ge3$, $t_1<\cdots<t_N<t_1+2\pi$, $z_j=e^{it_j}$, $P(z)=\prod_j(z-z_j)$, $a_j=|P'(z_j)|^{-1}$ and $Z=\sum_j a_j^2$. By TRACE-2071 there are unique strictly positive cyclic edge amplitudes $b_j$ such that $a_j=b_{j-1}+b_j$. Let $g_j=t_{j+1}-t_j$ cyclically, using $t_{N+1}=t_1+2\pi$, and set $E=\sum_jg_j b_j^2$. Put $h_m=h_m(z_1,\ldots,z_N)=\operatorname{Tr}\operatorname{Sym}^m U$ for any unitary with this spectrum; in particular $h_0=1$.

The full weighted symmetric-power energy, including all arbitrarily large degrees, is exactly
\[
 \boxed{\quad E=\frac1\pi\sum_{m\ge0}\frac{|h_m|^2}{(m+N/2)^2}.\quad}       \tag{1}
\]
For every real $R\ge N/2$,
\[
 \boxed{\quad \sum_{m+N/2\ge R}\frac{|h_m|^2}{(m+N/2)^2}\le\frac{2\pi Z}{R}.\quad} \tag{2}
\]
In particular $E\le4Z/N$; the finite positive measures $(N/Z)\sum_{m\ge0}|h_m|^2(m+N/2)^{-2}\delta_{(m+N/2)/N}$ are uniformly bounded and tight at infinity. No assumption on entropy, spacing, or large-degree characters is used. The lower bound is sharp **before** normalization:
\[
                       E\ge\frac{\pi}{2N^2},                         \tag{3}
\]
with equality precisely for an equally spaced circular spectrum. As in TRACE-2071, normalized derivative weights give a reversible coupling supported on the diagonal and neighboring edges. Here two useful quantitative strengthenings are unconditional: a coupling with off-diagonal mass at least $1/2$ has mean unfolded arc length at most $8$, and the sharp $2/3$-jump coupling of TRACE-2071 has mean square root of the unfolded arc length at most $4$, hence tail at most $4/\sqrt L$ for length $>L$. These statements weight sites by $p_j=a_j^2/Z$; they do not prove an unweighted local law.

## 1. Exact reciprocal Fourier identity, also as a vertical contour

Define $F(t)=\prod_j 2\sin((t-t_j)/2)$, an entire real-on-real antiperiodic function, $F(t+2\pi)=-F(t)$. On a lifted gap $(t_j,t_{j+1})$ set $B(t)=(-1)^{j+1}b_j$ and extend antiperiodically. The real distributional jump at $t_j$ is $(-1)^{j+1}a_j=1/F'(t_j)$: the product of the other sine factors has sign $(-1)^{N-j}=(-1)^{j+1}$ and absolute value $|P'(z_j)|$. On the half-integer Fourier lattice $\ell\in\mathbb Z+1/2$, coefficients use the normalized integral over any length-$2\pi$ interval; the product with the exponential test is periodic.

Lagrange partial fractions give
\[
 \prod_j(1-z_j w)^{-1}=\sum_j\frac{z_j^{N-1}}{P'(z_j)}\frac1{1-z_j w},\qquad
 \sum_j z_j^k/P'(z_j)=0\quad (0\le k\le N-2).                        \tag{4}
\]
The first equality follows from the residues at the distinct poles and the value at infinity; the second is comparison of leading interpolation coefficients for the polynomial $z^k$. Factoring the circular chords gives
\[
 P'(z_j)=i^{N-1}e^{i((N-2)t_j+\sum_l t_l)/2}F'(t_j).
\]
Consequently all half-frequency jump moments between $-(N-2)/2$ and $(N-2)/2$ vanish (each is one of the moments in (4)); for $\ell=m+N/2$, the jump moment has modulus $|h_m|$. Distributional integration by parts on the antiperiodic interval therefore gives
\[
 \widehat B(\ell)=0\quad(|\ell|<N/2),\qquad
 |\widehat B(m+N/2)|=|h_m|/(2\pi(m+N/2)),                              \tag{5}
\]
and the negative frequencies are conjugate. Parseval for this complete orthonormal half-integer basis proves (1); the factor is $2\pi\cdot2/(4\pi^2)=1/\pi$. In particular the infinite sum is always finite for each fixed simple spectrum. This derivation needs no interchange of an infinite series at a zero of $P$.

The same $B$ has an exact complex analytic interpretation:
\[
                     B(x)=\frac1{2\pi}\int_{-\infty}^{\infty}\frac{dy}{F(x+iy)}\quad (x\not\equiv t_j).       \tag{6}
\]
For fixed spectrum the integrals converge absolutely on each off-root line. On a vertical rectangle with sides at two off-root real parts, the horizontal contributions vanish as the height grows: $|F(x+iy)|\asymp e^{N|y|/2}$ uniformly in $x$ for sufficiently large $|y|$. The positive orientation has the right side traversed upward; the difference of the right and left integrals divided by $2\pi$ is exactly the sum of the residues $1/F'(t_j)$ between them. The integral is real by conjugation and antiperiodic. Its jumps equal those of $B$ and their difference is a constant antiperiodic function, hence zero. This proves (6) on every actual gap. If one uses the positive-height expansion instead, the integrand is $i^{-N}e^{iN(x+iy)/2-i\sum t_j/2}\sum_{m\ge0}\overline h_m e^{im(x+iy)}$. For fixed $N$ the two-dimensional singularities at the real simple roots are locally bounded by a constant times inverse distance and hence integrable in $dx\,dy$; Fourier extraction at positive height followed by Fubini gives exactly (5), with the negative coefficients obtained by conjugation. No normalized-det lower bound is implicit in this contour representation.

## 2. A universal hard high-frequency tail and weighted microscopic tightness

Put $S=\sum b_j^2$. Positivity gives $Z=2S+2\sum b_{j-1}b_j\ge2S$. For $s\ge0$ up to $2\pi$,
\[
 \int_{t_1}^{t_1+2\pi}|B(t+s)-B(t)|^2dt\le4s S.                       \tag{7}
\]
Indeed a difference vanishes unless $[t,t+s]$ crosses at least one lifted endpoint. On that set use $|u-v|^2\le2(|u|^2+|v|^2)$. In each gap the left endpoint term $b_j^2$ is integrated over at most the terminal $\min(s,g_j)$ of that gap; changing variables in the shifted term gives at most the initial $\min(s,g_j)$, including a cut crossing by the periodicity of $|B|^2$. This gives the two factors two and no factor for the number of crossed nodes. For fixed $R\ge N/2$ average (7) over $0\le s\le2/R$, which is within $2\pi$ for $N\ge3$. At frequency $|\ell|\ge R$ the averaged multiplier is
\[
             2\left(1-\frac{\sin(2\ell/R)}{2\ell/R}\right)\ge1,
\]
since the argument has magnitude at least two. Parseval and nonnegativity bound the high-frequency squared energy by $4S/R\le2Z/R$. Equation (5) gives (2). For $R=N/2$ this is the full Fourier support, giving $\sum_j N g_j b_j^2/Z\le4$. Tightness follows from $2\pi N/R$ for the tail; these are finite measures, not probabilities, with no claimed nonzero limiting mass. The same bound on dyadic blocks is $\sum_{R\le m+N/2\le 2R}|h_m|^2\le8\pi Z R$.

For transport normalize $a,b$ by $\sqrt Z$ for the rest of this paragraph, so $\sum a_j^2=1$ and $\sum N g_j b_j^2\le4$. On edge $j$ give each orientation mass $b_j^2$ and the remaining diagonal mass $2b_{j-1}b_j$ at node $j$. The row sum is $(b_{j-1}+b_j)^2=p_j$. The off-diagonal mass is $2S\ge1/2$, because $1=2S+2\sum b_jb_{j-1}\le4S$. The expected value of the directed edge's (positive arc) length $Ng_j$ is at most $8$. For the sharp existing TRACE-2071 coupling with each orientation mass $w_j=b_j\min(a_j,a_{j+1})$, diagonal mass nonnegative and total jump probability at least $2/3$, Cauchy gives
\[
 2\sum_j\sqrt{Ng_j}\,w_j\le 2(\sum Ng_j b_j^2)^{1/2}(\sum\min(a_j,a_{j+1})^2)^{1/2}\le4.
\]
Markov gives the tail bound; actual circular distance is no larger than the indicated arc length. Thus the previous conditional entropy-dependent transport tail is not needed for tightness of this **reciprocal-weighted** coupling. Because its marginals are not the counting measure, this cannot bound the full physical pair count even though the support is actual adjacent native levels.

## 3. Sharp positive clock minimum and an exact nonnegative all-degree defect

For $0<r<1$, put $q_r(w)=\prod_j(1-r\bar z_j w)$, $q_r^*(w)=w^N\overline{q_r(1/\bar w)}$, and $\beta=q_r^*/q_r$. This is an inner finite Blaschke product and $|\beta(0)|=r^N$. In the Hardy space $H^2$ with normalized circle measure set $f=1/q_r$ and $k=1-\overline{\beta(0)}\beta$. The boundary product $f\overline\beta=1/q_r^*$ has uniformly convergent Laurent expansion outside the circle with zero constant term (its poles are inside and it vanishes at infinity). Hence $\langle f,\beta\rangle=0$, $\langle f,k\rangle=1$, and $\|k\|^2=1-r^{2N}$, with the inner product linear in its first argument. Orthogonal projection onto the line of $k$ gives the exact identity
\[
 \sum_{m\ge0}|h_m|^2r^{2m}=\frac1{1-r^{2N}}
       +\left\|\frac1{q_r}-\frac{1-\overline{\beta(0)}\beta}{1-r^{2N}}\right\|_{H^2}^2.                       \tag{8}
\]
This is not a probabilistic bound. Equality for any fixed $r\in(0,1)$ requires the analytic identity $q_r-\overline{\beta(0)}q_r^*=1-r^{2N}$. The unit-circle elementary symmetric relation $e_{N-j}(z)=e_N(z)\overline{e_j(z)}$ shows that its coefficient at $1\le j<N$ is $(1-r^{2(N-j)})(q_r)_j$. Hence equality occurs iff all intermediate coefficients vanish, which characterizes a rotated equally spaced spectrum. The highest coefficient vanishes identically; the constant is as stated. Conversely the clock has $h_m=0$ unless $N\mid m$, in which case $|h_m|=1$.

Since $\int_0^1 r^{N+2m-1}(-\log r)dr=(N+2m)^{-2}$, Tonelli in (8) and then (1) give the full identity
\[
 E-\frac{\pi}{2N^2}=\frac4\pi\int_0^1 r^{N-1}(-\log r)
    \left\|\frac1{q_r}-\frac{1-\overline{\beta(0)}\beta}{1-r^{2N}}\right\|_{H^2}^2dr\ge0.               \tag{9}
\]
The clock sum is $N^{-2}\sum_{k\ge0}(k+1/2)^{-2}=\pi^2/(2N^2)$, using the elementary odd reciprocal-square sum. The integral is strictly positive for nonclock spectra by (8). This proves (3) and expresses the complete excess, without making the fixed-map excess small.

## 4. Positive exact pointwise divided-difference representation in each gap

Place the cut at any $x$ in a gap and lift the nodes to $x<t_1<\dots<t_N<x+2\pi$ (relabel cyclically for this calculation). Put $X_j=\tan((t_j-x-\pi)/2)$, $f_0(X)=(1+X^2)^{(N-2)/2}$. The chord identities
\[
 |z_j-z_k|=\frac{2|X_j-X_k|}{\sqrt{1+X_j^2}\sqrt{1+X_k^2}},\qquad
 |P(e^{ix})|=\frac{2^N}{\prod_j\sqrt{1+X_j^2}}
\]
and the full odd-block alternating sum $2b$ of the edge at the cut (TRACE-2071) give exactly $b|P(e^{ix})|=[X_1,\ldots,X_N]f_0$. The circumstantial sign is fixed because the extreme nodes have positive divided-difference denominator sign for odd $N$. The derivative identity from TRACE-2071 with zero exponential parameter gives $f_0^{(N-1)}(X)=((N-2)!!)^2(1+X^2)^{-N/2}$. By the standard Genocchi–Hermite formula (de Boor, *Divided Differences*, SAT 1 (2005), arXiv:math/0502036v1, §9 pp.63–65, formula (52) printed p.64; simplex form p.65), for $(\Lambda_1,\ldots,\Lambda_N)$ uniform on the unit simplex, $T=\sum_j\Lambda_jX_j$,
\[
 b|P(e^{ix})|=c_N\mathbb E(1+T^2)^{-N/2},\qquad
 c_N=\frac{((N-2)!!)^2}{(N-1)!}=\frac{\Gamma(N/2)}{\sqrt\pi\,\Gamma((N+1)/2)}.               \tag{10}
\]
For a self-contained verification of the divided-difference integral, its order-zero case is immediate. At order $n$, use the divided-difference recurrence with the first and last nodes and the common $n-1$ interior weights $u_i\ge0$, with $s=1-\sum_i u_i\ge0$. The difference of the two order-$(n-1)$ integrands is
\[
 f^{(n-1)}(\textstyle\sum_i u_iX_i+sX_n)-f^{(n-1)}(\textstyle\sum_i u_iX_i+sX_0)
 =(X_n-X_0)\int_0^s f^{(n)}(\textstyle\sum_i u_iX_i+(s-v)X_0+vX_n)\,dv .
\]
After dividing by $X_n-X_0$, the additional coordinate $v$ fills precisely the unit simplex; this proves the formula by induction. The simplex expectation is normalized: the simplex's coordinate volume is $1/(N-1)!$. In particular (10) is positive and at most $c_N$, sharp as all nodes approach the cut's antipode while remaining distinct. Independent of $N$, if $D=X_N-X_1>0$, condition on the total Dirichlet weight $S_*=\Lambda_1+\Lambda_N$ at the extreme pair and on the interior weights. The division of $S_*$ is uniform, so $T$ has conditional density at most $1/(D S_*)$. The aggregate $S_*$ is Beta$(2,N-2)$ by direct simplex volume; $\mathbb E(1/S_*)=N-1$. Thus its unconditional density is at most $(N-1)/D$. The elementary beta integral $\int_{\mathbb R}(1+t^2)^{-N/2}dt=\sqrt\pi\Gamma((N-1)/2)/\Gamma(N/2)$ and (10) imply
\[
                   b|P(e^{ix})|\le\min(c_N,2/D).                     \tag{11}
\]
At the midpoint of the gap of width $g$, the lifted extremal nodes are at relative positions $g/2$ and $2\pi-g/2$, so $D=2\cot(g/4)$. Therefore $b|P(e^{ix})|\le\tan(g/4)$ exactly. This is a true positive edge identity for the actual spectrum, not a local law or an asymptotic approximation to its complex determinant. No division by a vanishing determinant occurs because the cut is inside a gap.

## 5. Exact CUE reference moments (not a fixed-map estimate)

For Haar $U(N)$, $N\ge3$ odd, the symmetric characters have $\mathbb E|h_m|^2=1$. More generally $\operatorname{Cov}(|h_m|^2,|h_k|^2)=\min(m,k)$. Here is the full short derivation: the two-row Schur identity $s_{(r,s)}=h_r h_s-h_{r+1}h_{s-1}$ (with $h_{-1}=0$) telescopes to $h_mh_k=\sum_{j=0}^{\min(m,k)}s_{(m+k-j,j)}$. The Schur characters of these distinct partitions with at most two rows are orthonormal by unitary Schur orthogonality (also directly from their alternant determinant formula, the CUE squared-Vandermonde density and orthogonality of distinct integer Fourier modes). Thus the squared norm is $\min(m,k)+1$. The mean norm one follows from the same argument for one-row characters. These are exact finite identities, not a use of CUE as a model for the native pin.

Using monotone partial sums in (1), and nonnegative covariance for the second moment (the sums converge by the bound below), one obtains
\[
 \mathbb E_{\rm CUE}E=\frac1\pi\sum_{m\ge0}\frac1{(N/2+m)^2}\sim\frac2{\pi N},\qquad
 \operatorname{Var}_{\rm CUE}(E)=\frac1{\pi^2}\sum_{j\ge1}\left(\sum_{m\ge j}\frac1{(N/2+m)^2}\right)^2\sim\frac2{\pi^2 N}.              \tag{12}
\]
For variance rewrite $\min(m,k)=\sum_{j\ge1}1_{j\le m}1_{j\le k}$, and use the integral bound $(A+j)^{-1}\le\sum_{m\ge j}(A+m)^{-2}\le(A+j)^{-1}+(A+j)^{-2}$ with $A=N/2$. This also proves finite second moments of the complete energy. In contrast its relative variance diverges as $N/2$, so the reference energy does not concentrate in relative mean square; this variance alone makes no assertion about concentration in probability. This highlights why ordinary local weak statistics do not by themselves determine the reciprocal determinant moments. No CUE inference is made for native $Z$, $E$, $h_m$ or for the canonical diagnostic.

## Scope and next obstruction

On the actual 41-power tower the nonzero algebraic pin is simple by FM-008, so (1)–(11) apply to the unchanged spectrum, for all symmetric degrees without a clock cutoff or a marked ensemble. The missing input is a quantitative native law of the *unnormalized* reciprocal norm $Z$ and/or edge positions/weights; the $Z$-normalized tightness in (2) and the positive weighted transport do not control the uniform counting measure. The exact character nonvanishing from TRACE-2209/2217 or the full spectral spark from TRACE-2236/2238 gives no such quantitative native estimate. The full actual short-pulse covariance and TRACE-2241 Gaussian path limit remain open. No new priority claim is made for the classical identities used in the proof.
