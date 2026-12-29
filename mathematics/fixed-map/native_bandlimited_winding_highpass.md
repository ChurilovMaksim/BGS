# High-pass spectral winding transport against a positive bandlimited baseline

**Registry:** BGS-TRACE-1866. Recovered source; exact prior local integration was not available. Mandatory integrated-head checks remain required.


Let $N\ge5$. Take $N$ labelled points $x_j$ on the unfolded circle $\mathbb R/(N\mathbb Z)$, counting multiplicity. Set $p_m=\sum_j e^{2\pi i m x_j/N}$ and $P=\sum_{1\le m<N/4}|p_m|^2/m$. Denote the unfolded Abel energy by $E_\theta=\sum_{m\ge1}e^{-\theta m/N}|p_m|^2/m$ ($\theta>0$). Let $f$ be any real $N$-periodic density, with $\int_0^N f=N$, and uniform constants $0<c\le f\le C<\infty$. Write $q_m=\int_0^N e^{2\pi i m t/N} f(t)dt$ and
\[
 T_f=\sum_{m\ge1}|p_m-q_m|^2/m^2,\qquad \Psi(v)=\min\{v,\sqrt v(1+\log(2+\sqrt v))\}.
\]
We prove, with constants dependent only on $c,C$ (and $\theta$ for the second bound),
\[
 \begin{split}
 \left|\sqrt{P/N}-\sqrt{N^{-1}\sum_{1\le m<N/4}|q_m|^2/m}\right| &\le C_{c,C}\,[1+\sqrt{\Psi(T_f)}],\\
 \left|\sqrt{E_\theta/N}-\sqrt{N^{-1}\sum_{m\ge1}e^{-\theta m/N}|q_m|^2/m}\right| &\le C_{c,C,\theta}\,[1+\sqrt{\Psi(T_f)}].
 \end{split}                                                    \tag{1}
\]
In particular when $f$ is the exact low-frequency projection of the native empirical measure,
\[
 f(t)=1+{2\over N}\operatorname{Re}\sum_{m=1}^K p_m e^{-2\pi i m t/N},\quad 2\sum_{m\le K}|p_m|\le (1-c)N,\quad 0<c<1,
\]
then $q_m=p_m$ for $1\le m\le K$, $q_m=0$ for $m>K$, and the winding energy on the right becomes only the tail $T_K=\sum_{m>K}|p_m|^2/m^2$. If $\sum_{m\le K}|p_m|^2/m=o(N\log N)$ and $T_K=o((\log N/\log\log N)^2)$, the actual weak prefix follows. The known genuine $|p_m|\le C_0\rho^m$ (TRACE113) ensures the positivity/density condition and $\sum_{m\le K}|p_m|^2/m=o(N\log N)$ for $K=\lfloor b\log N\rfloor$ with small fixed $b>0$. No required upper bound on the actual native tail is proved here. The theorem permits arbitrary growing cutoffs on any actual spectral sequence satisfying the displayed low-mode cap, and not only such logarithmic cutoffs. The original full winding-variance criterion follows by $f=1$, but need not hold when large low-frequency smooth drift is harmless. No hypothesis about an averaged coupling, random input, or bare spectrum occurs.

## Exact positive-density change of clock and quantile pairing

Put $F(t)=\int_0^t f(s)ds$, extended by $F(t+N)=F(t)+N$. The map and its inverse are Lipschitz with constants $C$ and $1/c$ respectively and are orientation-preserving. This only uses the almost-everywhere positive bounds on $f$; differentiability of $f$ is not required. Write $h(t)=\#\{j:x_j\le t\}-F(t)$ periodically, taking a seam away from the finite set of points; a jump at the seam can equivalently be split as in the circular staircase formula. The Fourier coefficients (using $N^{-1}\int_0^N$) of $h$ at nonzero index $m$ have absolute values $|p_m-q_m|/(2\pi|m|)$ by distributional integration by parts. Hence
\[
 {1\over N}\int |h-\bar h|^2={T_f\over 2\pi^2}.
\]
Map $x_j$ to $z_j=F(x_j)$ on the circle. Their usual staircase in the new clock is exactly $h(F^{-1}(z))$. If $\mu$ is its mean in the new clock, then
\[
 {1\over N}\int_0^N |h(F^{-1}(z))-\mu|^2 dz
 \le {C T_f\over2\pi^2}.
\]
This follows by minimizing over additive constants before inserting $\bar h$ and using $dz=f(t)dt$. The exact winding law of the companion `winding_variance_critical_harmonic_interpolation.md` now yields a rotated regular $N$-clock $z_j^0=j-1/2-\mu$ (mod $N$) paired in cyclic order, with shortest distances bounded by $|d_j|$ satisfying mean square at most $CT_f/(2\pi^2)$ (the exact subtraction of $1/12$ can be retained). For the reference $y_j=F^{-1}(z_j^0)$, use the inverse lifted to the real line before reduction modulo $N$. The same pairing has shortest physical distances $s_j\le |d_j|/c$ and therefore $N^{-1}\sum s_j^2\le CT_f/(2\pi^2 c^2)$. Every circular interval $I$ has at most $C|I|+1$ reference labels, since its image under the orientation-preserving $F$ has length at most $C|I|$ and the comparison clock has unit spacing. This is a true bijective matching, not nearest-neighbor distance.

## Uniform transport and discretization

The octave proof (4)--(7) of `matched_wasserstein_critical_prefix_transport.md` applies with the upper discrepancy $C|I|+1$ rather than $|I|+B$. Explicitly a short-arc origin bin has count at most $3Ct/2+1$; for long arcs order the origins by displacement $s_{(i)}$, and $i\le Ct+1+2Cs_{(i)}$. Summing gives $q^2\le2(Ct+1)q+4C\sum s_a$. The same Fejér large sieve and triangle inequalities apply at every integer $K\ge1$ (including $t<1$), consequently giving each octave cost at most $C'_C(1+t^{-1})\sum_j\min(4s_j^2/t,s_j)$ with $t=N/K$ for dyadic octave start $K$. Sum the prefix dyadic scales with $t>4$: for $s\le1$ the result is $O(s^2)$, and for $s>1$ it is $O(s(1+\log(2+s)))$. With exponential octave weighting the high Abel scales add $O_\theta(\min(s^2,s))$. The tangent/second-moment step from (6) in the winding-variance proof gives, for either norm, the squared difference divided by $N$ at most $C_{c,C,\theta}\Psi(T_f)$. Here scaling the argument by a fixed positive constant changes $\Psi$ by at most a fixed factor. This is a deterministic application of the already verified critical transport, requiring neither arithmetic independence nor a small gap in the input spectrum.

Finally $y_j$ are the quantile grid of $f$. Let $r_m=\sum_j e^{2\pi i m y_j/N}$ and $b(t)=\#\{j:y_j\le t\}-F(t)$. On the transformed clock this is the staircase of a regular clock and, after subtracting its own constant, $|b|\le1$ everywhere away from its finite jumps. Parseval as above gives $\sum_{m\ge1}|r_m-q_m|^2/m^2\le 2\pi^2$. Thus
\[
 \sum_{1\le m<N/4}|r_m-q_m|^2/m\le (N/4)2\pi^2,\qquad
 \sum_{m\ge1}e^{-\theta m/N}|r_m-q_m|^2/m\le {N\over e\theta}2\pi^2.
\]
Apply the triangle inequality in the two weighted Hilbert norms to prove (1). The additive constant is necessary for the Abel norm: even a uniform smooth density has zero nonconstant Fourier coefficients while a discrete $N$-clock has $E_\theta/N=-\log(1-e^{-\theta})$.

## A strict improvement over the absolute winding criterion

On any $N=41^n$ take the smooth density $f(t)=1+N^{-1/2}\cos(2\pi t/N)$ and its equally spaced quantiles $y_j=F^{-1}(j-1/2)$. All eigenangles are simple; the density is uniformly bounded above and below. Exactly $q_1=\sqrt N/2$ and $q_m=0$ for $m>1$. The preceding discretization yields $T_f=O(1)$ and $P(y)=O(N)$. Moreover $|r_1-q_1|\le\sqrt{2\pi^2}=O(1)$, so $\sum |r_m|^2/m^2\gtrsim N$. The absolute winding-variance criterion is incapable of detecting this case, whereas the new tail-only criterion with $K=1$ holds (even if the baseline is taken from the exact observed $r_1$, its tail is unchanged and $2|r_1|/N=o(1)$). This is a general spectral comparator only; does not assert such a drift or tail estimate for the actual kicked cat. Large-$T_f$ growth of the prefix upper order cannot be improved without further restrictions, by the repeated-cluster comparison for $f=1$ in the earlier winding-variance proof. The improvement is elimination of admissible low-frequency drift from the sufficient high-pass statistic, not an unconditional universality or form-factor statement. The independently enclosed finite native tails for $1\le n\le16$ are documented separately in the claim evidence; they do not establish the growing native premise.
