# A log-free dephasing bound for every rectangular marked window

The [literal long-window covariance proof](marked_long_window_plateau.md)
can pay \(O(1/(T\Delta_N))\) for off-diagonal spectral dephasing, rather
than \(O((1+\log N)/(T\Delta_N))\), uniformly in window start, lag, and
any fixed finite family of charges. Consequently the theorem with
\(O(1/\log N)\) lag errors on logarithmically many lags holds throughout
the wider explicit windows \(T\ge(1+\log N)/\Delta_N^*\); these are still
super-Heisenberg on the known gap floor and not a result at \(T\asymp N\).
The underlying separated Hilbert kernel estimate is classical; compare
[Montgomery and Vaughan, *Hilbert's inequality* (1974), Theorem 1 and Corollary 1](https://personal.science.psu.edu/rcv4/personal/Publications/s2-8-1-73.pdf).
A short argument with a non-sharp constant is given below.

Let \(\theta_r\in[0,1)\), \(1\le r\le N\), have positive circular
minimum spacing \(\Delta\). The real skew-symmetric, zero-diagonal
matrix with entries \(\cot \pi(\theta_r-\theta_s)\) off the diagonal
has operator norm \(O(\Delta^{-1})\). To see it, take the
length-\(\delta\) circular intervals centered at the labels,
where \(\delta=\Delta/4\), and map the coordinate basis isometrically
into \(L^2(\mathbb R/\mathbb Z)\) by the normalized interval
indicators. The circular Hilbert transform has kernel
\(\operatorname{pv}\cot(\pi(x-y))\) and multiplier
\(-i\operatorname{sgn}(k)\) (zero at \(k=0\)); the latter follows
by integrating the kernel against the Fourier modes, or by Abel
regularization. Thus the compression to these indicators has
operator norm at most one. For distinct intervals its scaled entries
are the pairwise averages of the kernel, and the diagonal is zero by
antisymmetry. For each off-diagonal entry the mean-value theorem bounds
the difference between the kernel average and the kernel at the two
centers by \(O(\delta/d(\theta_r,\theta_s)^2)\), since the averaging
displaces their difference by at most \(\delta\). In each row,
the \(j\)-th closest point in either arc has distance at least
\(j\Delta\); the inverse-square sum gives error norm
\(O(\delta/\Delta^2)\) by the row and column sum bounds. Dividing the
compression by \(\delta\) proves the assertion.

The corresponding csc matrix has the same order of operator norm:
\(\csc x=\cot(x/2)-\cot x\), and the half-angles \(\theta_r/2\)
are circularly separated by at least \(\Delta/2\). For \(r\ne s\),
the averaged geometric kernel is
\[
 \frac1T\sum_{m=M+1}^{M+T} e(m(\theta_r-\theta_s))=
 \frac{ e((M+T+1/2)(\theta_r-\theta_s))
       -e((M+1/2)(\theta_r-\theta_s))}
      {2iT\sin(\pi(\theta_r-\theta_s))},
 \qquad e(x)=e^{2\pi i x}.
\]
Each term on the right is a unitary diagonal conjugation of the
csc matrix scaled by \((2T)^{-1}\), so the whole off-diagonal
average has operator norm \(O((T\Delta)^{-1})\).
Using the extra lag as a diagonal unitary phase on one vector does
not change that bound. The two diagonal amplitude vectors in the
marked covariance proof have Euclidean norms at most \(\sqrt N\),
and the normalization divides their bilinear expression by \(N\).
The off-diagonal contribution is therefore \(O((T\Delta)^{-1})\).
All diagonal fluctuation, finite-edge replacement, and phase-normalization
steps in the original proof are unchanged.

Nothing here improves the spectral gap floor of the literal matrix.
The improvement only removes the logarithmic loss from estimating the
signed sum by entrywise absolute values.
