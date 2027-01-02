# Raw interval-count tests can have a logarithmically divergent Poisson reflection generator

**General nonnative counterexample; not an obstruction for smooth positive determinant ratios.** For the equally spaced circular clock with \(N\) levels (all odd dimensions, including \(N=41^n\)), use one independent uniform common origin and the actual Haar rank-one reflection. Let \(G_N\) be the bounded test that the count in an interval of exactly one unfolded spacing differs from one. The original common-origin clock has \(G_N=0\) almost surely. For the Poisson phase mixture with parameter \(q=1-2\epsilon\) there exist absolute positive constants \(c,C,\epsilon_0\) such that, uniformly for all \(N\ge16\) and \(0<\epsilon<\epsilon_0\),
\[
 c\,\epsilon\log(1/\epsilon)\ \le\
       \mathbb E G_N(R_\psi(h)U_N)\ \le\
 C\,\epsilon\log(1/\epsilon),\qquad \psi\sim P_{1-2\epsilon}/(2\pi).           \tag{1}
\]
In particular the first-order difference divided by \(\epsilon\) diverges even with EXACT macro uniform spacing, unit component density, and uniformly bounded initial local counts. This shows why the uniform finite count coupling of 83b521e9 cannot by itself justify a finite Lévy generator on every bounded raw-count test. It does NOT contradict the uniform smooth positive determinant-ratio generator of 77f805ca or any smooth generator core, and says nothing about native BGS stationarity or \(J_2\).

## 1. Exact two-shift expression for the raw count

Let \(\theta_j=2\pi j/N\) and \(w_j=|\langle e_j,h\rangle|^2\) for full complex Haar \(h\). For any phase \(0<\phi<2\pi\), the reflected eigenangles are interlaced, one in each gap \((\theta_j,\theta_{j+1})\), since all \(w_j>0\) almost surely. Write each reflected root as \(\theta_j+2\pi t_j/N\) with \(0<t_j<1\). The exact secular equation is
\[
 \sum_l w_l \cot\left(\frac{\pi(j-l+t_j)}{N}\right)=\cot(\phi/2).             \tag{2}
\]
This sign convention corresponds to \(R_\phi(h)=I+(e^{i\phi}-1)hh^*\), with increasing eigenangle flow as \(\phi\) increases.

If the uniform origin lies at offset \(2\pi x/N\), \(0<x<1\), in the \(j\)-th clock gap, the two endpoints of an interval of one spacing have the same offset in gaps \(j\) and \(j+1\). Original count is one. The reflected count differs precisely when \(x\) lies strictly between \(t_j\) and \(t_{j+1}\); endpoint equalities are null. Hence the conditional expectation over the origin is \(N^{-1}\sum_j|t_j-t_{j+1}|\), and cyclic exchangeability of Haar weights gives
\[
                 \mathbb E G_N(R_\phi(h)U_N)=\mathbb E|t_0-t_1|.            \tag{3}
\]
For the upper bound, the sum of positive angular displacements is exactly \(\phi\): its exponential is the determinant ratio \(e^{i\phi}\), and it is continuous in \(\phi\) from zero by (2). Therefore \(\sum_j t_j=N\phi/(2\pi)\), so (3) is at most \(\min(\phi,2\pi-\phi)/\pi\), using \(|t_0-t_1|\le t_0+t_1\) and also \(|t_0-t_1|\le(1-t_0)+(1-t_1)\). This upper bound is exact up to the displayed constant, independent of \(N\).

## 2. A positive-probability two-weight event, uniformly in N

Put \(\eta_j=Nw_j\) and, for \(0\le t\le1/2\), define the far cot field
\[
 R_j(t)=\sum_{l\ne j} w_l \cot\left(\frac{\pi(j-l+t)}{N}\right).
\]
The two-coordinate joint density of \((\eta_0,\eta_1)\) on \(x,y>0,\ x+y<N\) is
\[
 \frac{(N-1)(N-2)}{N^2}\left(1-\frac{x+y}{N}\right)^{N-3}.
\]
It follows from independent standard complex Gaussian magnitudes normalized by their sum. For \(N\ge16\) it gives an absolute lower bound \(p_0>0\) on the box \(\eta_0\in[1,2],\ \eta_1\in[4,5]\): throughout this box \(x+y\le7\), \(\log(1-7/N)\ge-14/N\), and the prefactor is bounded below. Thus a constant \(p_0\) works even on every permitted odd tower.

The unweighted cot coefficients at \(t=0\) have sum zero by the pairing \(l-j\leftrightarrow j-l\). The Haar moments \(\mathbb E w_lw_k=(1+\mathbf1_{l=k})/[N(N+1)]\) therefore give
\[
 \mathbb E R_j(0)^2
    =\frac{\sum_{l\ne j}\cot^2(\pi(j-l)/N)}{N(N+1)}\le C.
\]
The last bound follows already from \(|\cot(\pi(j-l)/N)|\le C N/d_l\), \(d_l=\min(|j-l|,N-|j-l|)\ge1\), and \(\sum_{d\ge1}d^{-2}<\infty\). Moreover the entire interval \(0\le t\le1/2\) has \(\operatorname{dist}(j-l+t,N\mathbb Z)\ge d_l/2\), so
\[
 \sup_{0\le t\le1/2}|R'_j(t)|
   \le C N \sum_{l\ne j} w_l/d_l^2,\qquad
 \mathbb E\sup_{0\le t\le1/2}|R'_j(t)|\le C .
\]
These bounds are uniform without conditioning on the weight box. By Chebyshev and Markov, choose a fixed constant \(M\) sufficiently large that the union over \(j=0,1\) of the events \(|R_j(0)|>M/2\) or \(\sup|R'_j|>M\) has probability at most \(p_0/2\). Thus with probability at least \(p_0/2\), uniformly in \(N\), the box holds and \(\sup_{0\le t\le1/2}|R_j(t)|\le M\) simultaneously for \(j=0,1\).

## 3. Uniform linear cusp already for positive reflection phases

On this event, for \(j=0,1\), the field in (2) at \(t=1/2\) is at most \(10/\pi+M\) since \(w_j=\eta_j/N\le5/N\), and \(\cot u\le1/u\) for \(0<u<\pi/2\). For a sufficiently small fixed \(\phi_0>0\), \(\cot(\phi/2)>10/\pi+M\) and \(|R_j(t)|\le\cot(\phi/2)/20\) for \(0<\phi\le\phi_0\). The field is strictly decreasing on each gap from \(+\infty\) to \(-\infty\), hence \(t_j<1/2\). Now the first term of (2) satisfies
\[
 .95\cot(\phi/2)\le (\eta_j/N)\cot(\pi t_j/N)\le1.05\cot(\phi/2).
\]
For \(N\ge16\) and \(t_j<1/2\), the elementary bound \(.99\le u\cot u\le1\) holds at \(u=\pi t_j/N\) (use \(\cos u\ge .99\) and \(\sin u\le u\)). This yields
\[
 \frac{.99\,\eta_j}{1.05\,\pi\cot(\phi/2)}
      \le t_j
      \le\frac{\eta_j}{.95\,\pi\cot(\phi/2)} .
\]
Using \(\eta_1\ge4,\ \eta_0\le2\), the resulting difference \(t_1-t_0\) is bounded below by \(c_1/\cot(\phi/2)\ge c_2\phi\) with absolute constants. Integrating just this positive-probability event proves
\[
              \mathbb E|t_0-t_1|\ge c_3\phi\quad(0<\phi\le\phi_0),          \tag{4}
\]
uniformly over \(N\). No limiting interchange in the secular equation and no perturbative expansion at a vanishing spectral gap has been used.

## 4. Poisson mixture and precise boundary of the conclusion

The normalized Cauchy-derived phase density is
\[
 \frac{P_{1-2\epsilon}(\phi)}{2\pi}
   =\frac{1-(1-2\epsilon)^2}
      {2\pi((2\epsilon)^2+2(1-2\epsilon)(1-\cos\phi))}.
\]
For \(4\epsilon\le\phi\le\phi_0\) it is bounded below by \(c\epsilon/\phi^2\). Integrate (4) on this positive-phase interval to get \(c\epsilon\log(\phi_0/(4\epsilon))\), hence the lower bound (1) after decreasing the fixed \(\epsilon_0\). The elementary upper bound after (3) and \(P_{1-2\epsilon}(\phi)\le C\epsilon/(\epsilon^2+\operatorname{dist}(\phi,2\pi\mathbb Z)^2)\) give the matching upper bound by one-dimensional integration. This is a true uniform small-phase envelope; it also applies to every sequence \(\epsilon_N\downarrow0\) as \(N\to\infty\).

The unit-spacing count test is discontinuous at interval boundaries, and the rigid clock has synchronized boundary crossings. These cause the cusp; no such lower bound has been asserted for the smooth positive determinant ratio core of existing generator characterizations. The comparator merely excludes a blanket finite first-order generator limit on all bounded counts without further hypotheses.
