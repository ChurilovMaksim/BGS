# The level-one amplifier in the untouched unmarked spectrum: quantitative common-origin escape on almost-power-full dimension sets

**Literal model and scope.** Let $U_N=e^{iN10^{-80}A_N}M_N$ be the original fixed-coupling odd-dimensional matrices of FM-001, $p_m(N)=\operatorname{Tr}U_N^m$ (unnormalized), $e(t)=e^{2\pi it}$, $\lambda=3+2\sqrt2$. The only observable randomness is one uniform origin $X\in\mathbb R/\mathbb Z$. Let $D$ be any fixed multiple of eight, $0<\beta<1$, and prescribe
\[
M_N=\left\lfloor\frac{\beta\log\log N}{2\log\lambda}\right\rfloor,\qquad
f(x)=\left(\frac{\sin(\pi x/2)}{\pi x/2}\right)^2\cos(3\pi x),\qquad
L_N(X)=\sum_j\sum_{k\in\mathbb Z} f(M_N(\theta_{j,N}-X+k)).
\]
Use the continuous value $f(0)=1$, and normalized Lebesgue measure on the origin circle. There is an **explicit dimension-only set** $\mathcal E=\mathcal E_{D,\beta}\subset\{N\equiv1\pmod D\}$, in the sense defined in §2 by finitely many exact native action tests, and constants $C<\infty$, $R>1+38\cdot10^{-80}$, determined by the unchanged map, such that for every sufficiently large real $B$
\[
\#\big(\mathcal E\cap[\sqrt B,B]\big)\ \ge\ B\exp[-C(\log B)^\beta].                 \tag{1}
\]
For $N\to\infty$ in this set put $b_N=M_N^2R^{-2M_N}$, $q=R^{-2}$. Then
\[
 b_N L_N\ \Longrightarrow\ W_R=4\Re\left[e(-Y)\frac{e(Z)/R}{(1-e(Z)/R)^2}\right],
 \qquad b_N^2\operatorname{Var}_X L_N\longrightarrow \frac{8q(1+q)}{(1-q)^3}.        \tag{2}
\]
Here $Y,Z$ are independent Haar circles **only in the proved limiting law**, not independent prelimit choices. $W_R$ is the explicit nondegenerate mixture of centered arcsines with amplitude $4/[R|1-e(Z)/R|^2]$; it has no atom at zero and takes either sign with probability $1/2$. More strongly, for each fixed $A>0$, on this set for all sufficiently large $N$,
\[
 \Pr_X(|L_N|\le A)\ \le C_R(A+1)M_N^2R^{-2M_N},
 \qquad \Pr_X(L_N>A),\ \Pr_X(L_N<-A)\longrightarrow \tfrac12.                      \tag{3}
\]
Thus the unmarked original spectral statistic **escapes on both sides** in probability, with variance growing at a definite power of $\log N$ divided by $(\log\log N)^4$: its ratio to $(\log N)^{2\beta\log R/\log\lambda}/(\log\log N)^4$ is bounded above and below by fixed positive constants. The identical CUE statistic converges to the standard normal with variance (1), as proved by finite-degree Schur orthogonality in the preceding dimension-echo theorem. Unlike that theorem's arbitrary-congruence two-case statement, the present set is in a specified progression containing one and the alternative here is **unconditionally the explosive branch**. The set has power-count exponent one, not claimed positive density. It is not asserted to intersect the $41^n$ tower infinitely, and the asymptotic onset may be extraordinarily large. This is a fixed-coupling unmarked mesoscopic theorem, at unfolded scale $N/M_N\to\infty$, emphatically not a disproof/proof of fixed-window weak Sine₂, nor a Heisenberg-clock evaluation. No priority claim.

## 1. Identification of the existing level-one resonance with a native reference action sequence

For a fixed point of $F^m$ let $a_{m,x}=|\det(I-DF_x^m)|^{-1/2}$ and let $A_{m,x}$ be its real critical action **including the winding half-sign**, as in TRACE-827 (1) and the TRACE-625 W3–W6 odd-sector trace. This is a number modulo one, independent of $N$; odd powers retain exactly the original winding signs, which are not discarded. It is invariant modulo one under cyclic rerooting at the given clock. Let $K_s$ have the Planck convention in TRACE-827 (1), with $s=N^{-1/2}$, and use the exact calibrated common plane-to-comb phase $\zeta_N^m=e(m(3N-1)/8)$. A convention differing from this by a fixed unit scalar per clock gives only an irrelevant fixed rotation in the law below.

The exact trace and the uniform trace-norm Gaussian comparison of the preceding dimension-echo theorem, using TRACE-113, TRACE-625 and GC §7, give for large odd $N$
\[
 \left|p_m(N)-\zeta_N^m\sum_{F^m x=x}e(NA_{m,x})a_{m,x}\right|
 \le C m C_1^m N^{-1/2}.                                                         \tag{4}
\]
Indeed $\lambda^{-m/2}\operatorname{Tr}_c K_0^{(m)}(x)=a_{m,x}$, with the full Gaussian trace from GC, not only its vacuum term, and telescoping the operator product costs $C m C_2^m N^{-1/2}$ per orbit before the normalization. There are fewer than $\lambda^m$ roots. Eq. (4) is used only at double-logarithmic clocks.

Now use a genuine **already proved different** trace estimate: the exact geometric level-one amplifier, TRACE-827 §§2–3, (6),(7), at $s=0$. Its marked sum is the principal level-one action sequence itself:
\[
 S_0(m)=\lambda^{-m/2}\sum_{F^m x=x} e(A_{m,x})\operatorname{Tr}_c K_0^{(m)}(x)
        =\sum_{F^m x=x}e(A_{m,x})a_{m,x}=\mathcal L_0^m+O(.54^m).
                                                                                  \tag{5}
\]
The graph comparison has a single simple outer eigenvalue and inner contour radius $1/2$, giving the exponential remainder in (5); TRACE-827 §3 bounds its real first-order response to the literal kick by the rigorous interval $(39.83472672416914698852,39.83472672416914698865)$ with Taylor remainder $3\cdot10^{-90}$. Hence $R=|\mathcal L_0|>1+38\tau$, with $\tau=10^{-80}$. This uses the existing verified positive level-one amplification, not a new sign guess or an assertion about a physical finite-dimensional $U_1$. Its action exponent is exactly one, the full Gaussian amplitude at $s=0$ is the principal amplitude in (4), and the calibrated unit phase can be absorbed into $\omega=\arg(\zeta_1\mathcal L_0)/(2\pi)$. The earlier amplifier's *marked* long-clock physical observable is not itself the unmarked spectrum; the new step is the simultaneous integer return in §2.

## 2. A counting rather than existential simultaneous torus return

For each integer $H\ge1$, form a list of the true $A_{m,x}$ for $1\le m\le H$, one representative per geometric orbit **at that clock**. The number $r_H$ of entries obeys
\[
 r_H\le (\lambda/(\lambda-1)+o(1))\,\lambda^H/H<1.4\lambda^H/H
\]
as previously established: primitive orbit count at $m$ is at most $\lambda^m/m$, all proper divisor periods add only $O(m\lambda^{m/2})$; the geometric sum with denominator $m$ has the displayed constant. No rank or independence assumption is made. Define the set $\mathcal E$ by the exact condition
\[
 N\equiv1\pmod D,\qquad
 \max_{\substack{1\le m\le 2M_N\\x\in\operatorname{Fix}F^m}}
          \|(N-1)A_{m,x}\|_{\mathbb R/\mathbb Z}\le e^{-4M_N}.                    \tag{6}
\]
Omit the finitely many dimensions with $M_N<1$. There is no modification of the kick or any trace by this selection.

Here is a finite elementary counting lemma. For $T+1$ multiples $jv$ ($0\le j\le T$) of $v\in\mathbb T^r$, partition the torus into $K=Q^r$ half-open equal boxes of side $1/Q$. If their counts are $c_1,\ldots,c_K$, then $\sum c_i^2\ge (T+1)^2/K$. Removing the $T+1$ identical-index pairs and bounding the multiplicity of each *positive difference* $h=j-j'$ by $T+1$ gives at least
\[
 \frac{T+1}{2K}-\frac12                                                      \tag{7}
\]
distinct $1\le h\le T$ with $\|hv\|_{\mathbb T^r,\infty}<1/Q$. This remains valid with repeated points and any dependence of coordinates. It does not assert uniform distribution of the rotation in the full torus.

For any large real ceiling $B$, take $H=2\lfloor\beta\log\log B/(2\log\lambda)\rfloor$, $Q=\lceil e^{2H}\rceil$, $T=\lfloor(B-1)/D\rfloor$, and $v=D(A_{m,x})_{m\le H}$. Then
\[
 \log K=r_H\log Q<3\lambda^H\le3(\log B)^\beta.
\]
Select every return $h$ counted in (7), with $N=1+Dh$, discarding those $N<\sqrt B$. There are at most $O_D(\sqrt B)$ discarded values, whereas $T/(2K)\gg_D B e^{-3(\log B)^\beta}$, so (1) follows, e.g. with any fixed $C>3$ for sufficiently large $B$ depending on $D,\beta$. Every surviving $N$ lies in the prescribed progression and $2M_N\le H$, so its return satisfies (6). In particular this counts members of a *single* set defined independently of the running ceiling, not a different set for every report.

There is also an endpoint existence statement with $\beta=1$ (not the same power-count claim): take $H=2M,L=\lceil\exp(2\lambda^H)\rceil$, the Dirichlet pigeonhole for $v=DL(A_{m,x})$ gives $1\le h\le Q^{r_H}$. Then $N=1+DLh$ has $2\lambda^H\le\log N\le6\lambda^H$, hence $M_N=M$ since $6<\lambda^2$. It satisfies (6) exactly; as $M$ grows these ranges are disjoint. Thus (2)–(3) also hold on an infinite selected sequence at the full coefficient $1/(2\log\lambda)$, with no abundance asserted at that endpoint.

## 3. Uniform control of the actual unmarked power traces on these dimensions

For $N\in\mathcal E$, write $H_N=2M_N$. From (4),(6), and the unchanged $\zeta_N=\zeta_1$, all powers up to $H_N$ satisfy
\[
 |p_m(N)-\zeta_1^m S_0(m)|
 \le C H_N C_1^{H_N}N^{-1/2}+C(\lambda/\sqrt5)^{H_N}e^{-2H_N}=:\varepsilon_N\to0.
                                                                               \tag{8}
\]
Indeed $a_{m,x}\le C5^{-m/2}$, the root count is $<\lambda^m$, and the modular phase discrepancy per orbit is at most $2\pi e^{-2H_N}$. Total error is absolute $o(1)$, uniform even at the upper edge. Combining (5),(8) gives $p_m(N)=R^m e(m\omega)+o(1)$ uniformly for $M_N<m<2M_N$. This is a statement on actual unmarked spectra in a countably selected set of untouched dimensions; no auxiliary mark is inserted into the measured $L_N$. The action condition selects dimensions only.

## 4. Explicit limiting law, variance, and quantitative escape

Abbreviate $M=M_N$, $x=X-\omega$, and $\phi(t)=(1-2|t-3/2|)_+$, so $\widehat f(t)=\phi(t)+\phi(-t)$ in the $e(-tx)$ convention. Its finite Fourier support and absolute convergence of the periodization give, uniformly in $X$,
\[
 L_N(X)=\frac2M\Re\sum_{M<m<2M}\phi(m/M)R^m e(-mx)+o(1).
\]
In particular the error after scaling by $b_N$ is $o(b_N)$. The exact finite kernel is
\[
 H_M(z)=\sum_{k=1}^{M-1}2\min(k,M-k)R^{-k}z^k
 \quad\text{and}\quad
 b_N L_N(X)=2\Re[e(-2Mx)H_M(e(x))]+o(b_N).
                                                                               \tag{9}
\]
This uses $M\phi((2M-k)/M)=2\min(k,M-k)$ at every $1\le k<M$, not just the uppermost frequencies. For fixed $R>1$ it converges in every fixed $C^j$ norm on the circle to
\[
 H(z)=\frac{2z/R}{(1-z/R)^2};
\]
the difference is bounded in $C^j$ by $4\sum_{k\ge M/2} k^{j+1}R^{-k}$ times a fixed derivative normalization. $H$ never vanishes on the circle, and its winding number is exactly one (one zero and no poles inside). Uniform convergence gives the same winding and a positive lower bound for $|H_M|$ at all large $M$.

The law of $(x,2Mx\bmod1)$ for one uniform $x$ converges to independent Haar circles: each fixed nontrivial character $(a,b)$ has integral zero for $a+2Mb\ne0$, which holds eventually. Trigonometric approximation of continuous functions gives the joint convergence, and (9) gives the first assertion of (2). The explicit bound away from zero of $|H|$ ensures the arcsine mixture has no atom at zero. The variance follows directly by orthogonality of the original finite nonzero frequencies, not by unverified uniform integrability: $L_N$ has exact mean zero and
\[
 b_N^2\operatorname{Var}L_N=2\sum_{k=1}^{M-1} 4\min(k,M-k)^2 R^{-2k}+o(1)
 \longrightarrow8\sum_{k=1}^\infty k^2 q^k=\frac{8q(1+q)}{(1-q)^3}.
\]
The sum formula follows by twice differentiating the geometric series on $|q|<1$. Since $M_N$ is the floor of a constant times $log\log N$, expansion of $R^{4M_N}$ gives the stated two-sided variance rate.

For (3), take an argument lift $H_M(e(x))=|H_M(e(x))|e^{i\gamma_M(x)}$ with $\gamma_M(x+1)-\gamma_M(x)=2\pi$; the uniform $C^1$ bound and positive lower modulus give $\sup|\gamma_M'|\le C_R$. The angle $\psi_M(x)=-4\pi M x+\gamma_M(x)$ is strictly decreasing with derivative of magnitude between $4\pi M-C_R$ and $4\pi M+C_R$. It makes exactly $2M-1$ complete turns as $x$ traverses one circle. Change of variable shows its distribution modulo $2\pi$ has uniformly bounded density with respect to normalized Lebesgue (indeed relative density $1+O_R(1/M)$). If $|L_N|\le A$, (9) and the lower modulus imply $|\cos\psi_M|\le C_R(A+1)b_N$ for large $N$; the set of angles with $|\cos|\le u$ has normalized length $O(u)$ for $u\downarrow0$. This proves the numerical rate (3) and, using (2) or the sign proportions of cosine, its two sign limits.

**Trust and novelty boundary.** TRACE-827 already proved the positive level-one *marked* exponential response, and the preceding dimension-echo theorem already proved an arbitrary fixed congruence mesoscopic collapse-or-escape dichotomy. The new conclusions are the transfer of that actual verified positive response into the *original unmarked common-origin* statistic via dimension selection, the explicit stable escape law and small-ball bound, and the dimension abundance (1). The finite replay checks counting multiplicities, recurrence, rational kernel moments and raw phase conventions. Its Lean file formalizes bounded algebra and counting inequalities only, not the trace-class transfer, stationary phase, the analytic limit, or the full native BGS target.
