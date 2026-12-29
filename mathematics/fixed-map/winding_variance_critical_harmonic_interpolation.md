# Sharp critical harmonic interpolation from the centered spectral winding variance

**Registry:** BGS-TRACE-1865. Recovered source; exact prior local integration was not available. Mandatory integrated-head checks remain required.


Let $N\ge5$ and $U$ be any $N$-dimensional unitary, multiplicities allowed. Set $p_m=\operatorname{Tr}U^m$, $P=\sum_{1\le m<N/4}|p_m|^2/m$, $E_\theta=\sum_{m\ge1}e^{-\theta m/N}|p_m|^2/m$ for fixed $\theta>0$, and
\[
        S_2=\sum_{m\ge1}|p_m|^2/m^2,\qquad V={S_2\over2\pi^2}-{1\over12}\ge0,
        \qquad \Psi(V)=\min\{V,\sqrt V[1+\log(2+\sqrt V)]\}.
\]
All series here converge absolutely for every finite $N$. The following universal bounds hold with constants independent of $N$ and the angles:
\[
 {P\over N}\le C\Psi(V),\qquad
 0\le \sqrt{E_\theta/N}-\sqrt{-\log(1-e^{-\theta})}\le C_\theta\sqrt{\Psi(V)}.                       \tag{1}
\]
In particular $E_\theta/N\le C_\theta(1+\Psi(V))$. The positive sign on the second estimate follows from the known universal clock floor (TRACE1847, inequality (1), with $r=e^{-\theta/N}$ and ordinary integer multiplicities), not a new lower-energy theorem. The large-$V$ order $\sqrt V\log(2+\sqrt V)$ for $P/N$ and $E_\theta/N$ cannot generally be decreased; the small-$V$ linear upper order for $P/N$ is sharp as well. A sufficient condition for the actual weak prefix is now just
\[
          S_2=o\!\left((\log N/\log\log N)^2\right)\quad\Longrightarrow\quad P=o(N\log N).                \tag{2}
\]
For example $S_2=O(\log N)$ suffices with room to spare. Neither necessity nor any such upper bound for the actual fixed-coupling tower is asserted.

## Exact finite winding law, including a seam and repeated atoms

Place unfolded ordered eigenangles $0\le x_1\le\cdots\le x_N<N$ on a circle of circumference $N$ using any seam; $e^{2\pi i x_j/N}$ are the eigenvalues. On $[0,N)$ set $g(t)=\#\{j:x_j\le t\}-t$ and extend periodically. Its area mean is $\bar g=N/2-N^{-1}\sum_j x_j$. Put
\[
 d_j=j-\tfrac12-x_j-\bar g,\quad \sum_j d_j=0.
\]
The comparison points $j-1/2-\bar g$ modulo $N$ form a rotated regular $N$-clock. Their shortest matching distances to $x_j$ are at most $|d_j|$; no claim that a general transport between two arbitrary arrays equals this prescription is needed. A new seam cyclically relabels the $d_j$ up to the lift and mean normalization, so the resulting law is also intrinsically determined by the formulas below.

If $t$ is uniform around the circle, $I$ is uniform on the $N$ labels and $H$ is independent uniform on $[-1/2,1/2]$, then the **exact equality in distribution** is
\[
                   g(t)-\bar g\ \stackrel{\rm law}=\ d_I+H.                                      \tag{3}
\]
Indeed on each interpoint interval $g$ decreases at unit speed. For any continuous test $h$, integrate its primitive around one period along this sawtooth: the decreasing contributions sum to $-\int_0^Nh(g(t)-\bar g)dt$, and the unit jumps give $\sum_{j=1}^N\int_{d_j-1/2}^{d_j+1/2}h(v)dv$. A multiple jump splits into consecutive unit jumps; a jump at the seam is counted once using periodic left and right limits. There is no assumption of independent actual eigenphases in this scalar identity.

For the analytic branch of $\log\det(I-zU^*)$ on $|z|<1$ that vanishes at zero, define $A(t)=\lim_{r\uparrow1}\operatorname{Im}\log\det(I-r e^{2\pi i t/N}U^*)$ off the eigenangle set. This is the imaginary part of the continuous **logarithm branch**, not the principal argument of the full determinant modulo $2\pi$. Since $\arg(1-e^{2\pi i s})=\pi(\{s\}-1/2)$ off integers, termwise summation gives $A(t)=-\pi(g(t)-\bar g)$. The individual imaginary terms are bounded in magnitude by $\pi/2$ along the radial approach. Their Fourier series at radius $r$ and Parseval give
\[
 \mathbb E_t A(t)^2=\tfrac12 S_2,\qquad N^{-1}\sum d_j^2=V.                         \tag{4}
\]
Indeed (3) adds exactly the independent variance $1/12$. Equivalently, writing $B_2(u)=u^2-u+1/6$ on $[0,1]$ and using its absolutely convergent Fourier series,
\[
 S_2=\pi^2\sum_{j,l}B_2(\{(x_j-x_l)/N\}).                                             \tag{5}
\]
Although this pair kernel is signed pointwise, (4) and the original positive series ensure $S_2\ge\pi^2/6$. Equality holds only for a rotated regular clock, since all $d_j$ are then zero. Centered circular empirical discrepancy and the ordered-statistic variance are classical (notably G. S. Watson, *Goodness-of-fit tests on a circle*, Biometrika 48 (1961), [published article](https://doi.org/10.1093/biomet/48.1-2.109)); none of their basic identifications is claimed as new. Here they allow a one-body winding statistic to control a stronger critical Fourier energy.

## Proof of (1): sum the distance cost per octave rather than maximally over octaves

Use the critical transport octave inequality (7) of TRACE1864, comparing the angles to the rotated regular clock chosen above, which has reference discrepancy $B=1$. At $K=2^j<N/4$, $t=N/K$, the factor $558+396/t$ is uniformly bounded because $t>4$; the contribution of a single matched distance $s$ is bounded by an absolute constant times $\min(4s^2/t,s)$. For $s\le1$, summation over the dyadic $1/t$ gives $O(s^2)$. For $s>1$, the scales with $t\ge4s$ cost $O(s)$ by the geometric sum and there are at most $C\log(2+s)$ additional scales with $4<t<4s$, each costing at most $s$. Thus the total per label is bounded by
\[
 C\min\{s^2,s[1+\log(2+s)]\}.                                                            \tag{6}
\]
The proof of that octave inequality applies for every integer $K\ge1$, including cell lengths $t<1$. For the infinite Abel sum add all dyadic $K\ge N/4$, with the factor $e^{-\theta K/N}(558+396K/N)$. Since $\sum_{K\ge N/4} e^{-\theta K/N}(1+K/N)(K/N)^a=O_\theta(1)$ for $a=0,1$ on this dyadic grid, this adds at most $C_\theta\min(s^2,s)$ per label. This proves the same difference estimate for the weighted full series. The reference clock has zero prefix and $E_\theta(\text{clock})=-N\log(1-e^{-\theta})$ regardless of rotation.

Use now $s_j\le|d_j|$ and (4). The mean of the first function in the minimum in (6) is at most $V$. If $u=\sqrt V>0$, the tangent inequality $\log(2+s)\le\log(2+u)+s/(2+u)$ and $\mathbb E s\le u$ give an upper bound $u[2+\log(2+u)]$ on the mean of the second. If $V=0$ the difference is identically zero. The squared norm of the difference bounds the square of the norm difference, so (1) follows. This argument also yields a finer sufficient condition $\mathbb E_j[|d_j|(1+\log(2+|d_j|))]=o(\log N)$ without any second moment hypothesis.

## Sharpness, a nonconverse and a precise limitation of the current native data

* For $k,q\to\infty$, $qk=N$, collapse each of $q$ translated identical consecutive blocks of $k$ clock sites into a simple cluster of diameter $O(N^{-2})$ in unfolded units at its center, with the same offsets in every block. The entries $d_j$ in each block differ from the centered $k$ consecutive integers by $O(N^{-2})$, giving $V=(k^2-1)/12+O(kN^{-2})$. Only multiples of $q$ contribute to the prefix and at each such multiple their moduli are comparable to $N$. Consequently $P/N\asymp k\log k$, and the full energy has the same order by (1) and $E_\theta\ge e^{-\theta/4}P$. This realizes the growing order in (1). Taking $k$ of order $\log N/\log\log N$ on a dividing subsequence (for $N=41^n$, use the largest power of 41 not exceeding $\log N/\log\log N$) also shows that the little-o order in the sufficient test (2) cannot generally be replaced just by its big-O version.
* For small variance, at a tower multiple of 41 move each unfolded clock point $j$ to $j+h\cos(2\pi j/41)$, $0<h<1/4$. The order remains unchanged around the circle and $V=h^2/2$. At frequency $m=N/41$ the normalized trace is $41^{-1}\sum_{j=0}^{40} e^{2\pi i j/41}e^{i(2\pi h/41)\cos(2\pi j/41)}=i\pi h/41+O(h^2)$, with the constant uniform in $N$. The single term gives $P/N\ge c h^2$ for all sufficiently small $h$. This establishes the small-$V$ order for the prefix, not a claimed small-$V$ lower shift of the Abel energy from its floor.
* Conversely the new test is not necessary even for $P=O(N)$. For every sufficiently large tower level put $\varphi_j=2\pi j/N+N^{-1/2}\cos(2\pi j/N)$, all angles simple. Write $\varepsilon=N^{-1/2}$. The first trace has $p_1/N=i\varepsilon/2+O(\varepsilon^2)$, so $S_2\gtrsim N$. For $1\le m<N/4$, however, the finite sum of $e^{2\pi i m j/N}\cos^h(2\pi j/N)$ vanishes for all integers $0\le h<m$, since its frequencies fall strictly between 0 and $N$. Therefore the exponential Taylor tail gives $|p_m|/N\le e^{m\varepsilon}(m\varepsilon)^m/m!\le(e^{1+\varepsilon}\varepsilon)^m$. This yields $P/N=O(N\varepsilon^2)=O(1)$. Smooth global angular density variations can raise winding variance without feeding the critical prefix proportionately.
* The current true TRACE-113 short-time estimate $|p_m|\le C\rho^m$ gives via a cutoff $K=\lfloor b\log N\rfloor$, $b>0$ small, at most $S_2=O(N^2/(\log N)^2)$ by this route: the low square sum is $O(K\rho^{2K})$, and the order-$K$ Fejér polynomial summed over eigenangles is bounded by $N+2\sum_{1\le m<K}|p_m|=O(N)$ at every centre, since $b$ is chosen small enough that $\rho^K=o(N)$. Its lower bound on an interval of length comparable to $1/K$ therefore gives a count cap $O(N/K)$ in each of the $K$ equal circular cells (subdivide each cell into a fixed number of smaller intervals if necessary). Apply the large-sieve estimate (4) of TRACE1864 to the $K$-block, with the phase factors of the block translation absorbed into unit-modulus coefficients: the sum of the squared cell counts is at most $O(N^2/K)$. Hence $\sum_{jK\le m<(j+1)K}|p_m|^2\le C N^2$ uniformly, $j\ge1$. Dividing by $(jK)^2$ gives the asserted remainder. TRACE-1144 is likewise a logarithmic angular collar or a **relative** transfer to corrected native zeros, not an absolute microscopic count-discrepancy bound. For the required positive fixed-strength tower these tools do not establish (2)'s premise. Moreover TRACE-1829 supplies nonnative comparison arrays matching the exact native short complex traces and determinant, with off-zero sample words unchanged, and with $k\asymp\sqrt N$ eigenangles in a tiny interval when its fixed $b>0$. At least $k/2$ of these occur in one linear chart in an interval of unfolded length $o(1)$; the ordered index spans are at least their rank differences. For any constant shift their sum of squared displacement differences from a regular clock is then $\gtrsim k^3$ (use the variance identity as the sum of squares of pair differences divided by the number of labels). Thus $V\gtrsim k^3/N\gtrsim\sqrt N$ for those comparisons. No inference from these preserved data alone can prove the needed polylogarithmic native upper bound. This is not a counterexample for the literal fixed classical symbol, nor an impossibility conclusion for other methods that exploit it.
