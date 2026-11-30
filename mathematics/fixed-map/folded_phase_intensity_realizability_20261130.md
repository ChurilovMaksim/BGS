# Folded phase, local intensity loss and sharp realizability

This maintained proof selects independently reconstructed results from the supplied Pell handoff, §§25 and 32. The [finite rational replay](../../computations/verification/folded_phase_occupancy_replay.py) tests convolution and rounded feasibility on specified finite cells, not the asymptotic statements.

A slow spectral return records the spectrum folded by an integer
\(r_N=o(N)\). This note determines which local behavior can coexist with
a prescribed folded law. In particular, a nonvanishing mean square of
normalized traces along a long progression of step \(r_N\) forces
loss of intensity from every corresponding weak local limit. The
converse realization results concern arbitrary deterministic spectra,
not the specific kicked map.

This is separate from the [uniform linear-time necessary trace bound for
weak Sine₂](weak_sine2_linear_trace_necessary_20261129.md), which is not
changed. No finite Pell certificate is used here.

## Setup and the intensity comparison

Let \(\theta_{j,N}\in\mathbb T=\mathbb R/\mathbb Z\), \(1\le j\le N\),
be any deterministic spectrum with multiplicities, and let \(u\) be
uniform. Use \(e(t)=e^{2\pi it}\), and put
\[
 t_{m,N}=N^{-1}\sum_j e(m\theta_{j,N}),\qquad
 \Xi_{N,u}=\sum_{j=1}^{N}\sum_{k\in\mathbb Z}\delta_{N(\theta_{j,N}-u+k)},
\]
and fix integers \(1\le r_N=o(N)\).
The folded phase of the origin is \(W_N=r_Nu\bmod1\), with law
Haar probability \(dw\), and the folded empirical spectral law is
\(\nu_N=N^{-1}\sum_j\delta_{r_N\theta_{j,N}\bmod1}\).

The key identity, for continuous \(F\) on \(\mathbb T\) and
\(\varphi\in C_c(\mathbb R)\), is
\[
 \mathbb E\!\left[F(W_N)\Xi_{N,u}(\varphi)\right]
 =\int_{\mathbb T}\int_{\mathbb R}
       F(w-r_N y/N)\varphi(y)\,dy\,d\nu_N(w).
 \tag{1}
\]
Indeed for each marked point make the change
\(y=N(\theta_{j,N}-u+k)\). The sum in \(k\) tiles \(\mathbb R\);
\(r_N k\) is an integer and drops out of \(F\).

The joint laws of \((W_N,\Xi_{N,u},\nu_N)\) are tight, in the
circle, vague point-measure and weak probability topologies. For the
point process this follows from the exact unit intensity in (1) and
Markov's inequality on compact intervals. Along a converging
subsequence write \(\nu_N\Rightarrow\nu\) and
\((W_N,\Xi_{N,u})\Rightarrow dw\,Q_w\). The conditional laws \(Q_w\)
are stationary for almost every \(w\). To see this, shift \(u\) by
\(y/N\) for fixed \(y\): the point process translates by \(-y\),
while \(W_N\) changes by \(r_N y/N=o(1)\). Pass to the joint limit
against bounded continuous tests, first for rational shifts and a
countable determining family, then for all shifts by continuity.

Write \(m(w)\) for the intensity of \(Q_w\) and
\(\rho=\int m(w)\,dw\) for the marginal intensity. For \(F,\varphi\ge0\)
with \(\int\varphi=1\), first truncate \(\Xi_{N,u}(\varphi)\) above
by a fixed number and use joint convergence in (1). Monotone
convergence on the limit side then gives
\[
 m(w)\,dw\ \le\ \nu,\qquad
 \rho\le 1-\nu_{\rm sing}(\mathbb T).
 \tag{2}
\]
Stationarity identifies the conditional expectation of
\(\Xi(\varphi)\) with \(m(w)\); the preceding bound gives its finiteness
almost everywhere. If the marginal local limit is ergodic, its
stationary disintegrands \(Q_w\) coincide with it almost everywhere,
by extremality among stationary laws. In that case (2) improves to
\(\nu\ge\rho\,dw\).

## Progression energy and the mass of folded atoms

Let \(H_N\to\infty\) and put
\[
 E_N(b)=H_N^{-1}\sum_{k=0}^{H_N-1}|t_{b+kr_N,N}|^2,
 \qquad b\in\mathbb Z.
\]
Along any joint subsequence in (2),
\[
 \limsup_N\sup_b E_N(b)
 \le \sum_w\nu(\{w\})^2
 \le (1-\rho)^2.
 \tag{3}
\]
For the first inequality expand the squared trace. The starting
frequency contributes a factor of modulus one. The geometric mean over
\(k\) is bounded by
\(\min(1,(2H_N\|w-w'\|_{\mathbb T})^{-1})\) for the two folded labels,
with value one at equality. Thus for any \(\eta>0\),
\[
 \sup_b E_N(b)\le
 (\nu_N\otimes\nu_N)\{\|w-w'\|_{\mathbb T}\le\eta\}
       +(2H_N\eta)^{-1}.
\]
Use weak product convergence and the closed-strip bound, then let
\(\eta\downarrow0\). The diagonal mass is the sum of squares of atoms;
their total mass is at most \(1-\rho\) by (2).
In particular, positive energy along a subsequence bounds the intensity
of every compatible local limit by \(1-\sqrt{\delta}\) if the limiting
lower bound for energy is \(\delta>0\).

If the first \(D-1\) nonzero harmonics \(t_{jr_N,N}\) tend to zero
for an integer \(D\ge2\), the nonnegative Fejér kernel
\[
 K_D(t)=D^{-1}\left|\sum_{j=0}^{D-1}e(jt)\right|^2
\]
has integral one against any translate of \(\nu\) and value \(D\) at
its center. It bounds each atom by \(1/D\). In the ergodic case apply
the same kernel to the positive measure \(\nu-\rho\,dw\), of mass
\(1-\rho\), to bound each atom by \((1-\rho)/D\). Together with (3) this
gives
\[
 \limsup_N\sup_b E_N(b)\le
 \begin{cases}
  \min((1-\rho)^2,(1-\rho)/D),&\text{without ergodicity},\\
  (1-\rho)^2/D,&\text{with an ergodic marginal}.
 \end{cases}
 \tag{4}
\]

The ergodic constant is sharp. Use \(\lfloor\rho N\rfloor\) equally
spaced background points and put the remaining points, with
multiplicities differing by at most one, on \(Dr_N\) equally spaced
centers. For \(\rho=0\) omit the background. The clusters are seen in
a fixed unfolded window with probability \(O(Dr_N/N)\); the marginal
local limit is the stationary lattice of intensity \(\rho\) or the
empty process, both ergodic. Their folded contribution to
\(t_{kr_N,N}\) is \((1-\lfloor\rho N\rfloor/N)\mathbf1_{D\mid k}
+O(Dr_N/N)\). In the background, when \(\rho>0\), a nonzero Fourier
coefficient can occur only at \(k\) divisible by
\(\lfloor\rho N\rfloor/\gcd(\lfloor\rho N\rfloor,r_N)\to\infty\).
Consequently \(E_N(0)\to(1-\rho)^2/D\), and the missing first
harmonics condition also holds.

### Application at the literal first Pell return

For odd Pell dimensions \(N=u_s\) take \(r_N=s\).
[TRACE-113](fixed_kick_uniform_trace_bound.md) has
\(|\operatorname{Tr}U_N^m|\le C a^m\) for \(a<\sqrt{\lambda}\),
and \(N\asymp\lambda^{s/2}\). Thus \(t_{s,N}\to0\). Formula (4)
with \(D=2\) gives
\[
 \limsup_{\substack{s\to\infty\\s\ \mathrm{odd}}}
       \sup_b E_{u_s}(b)\le\frac12
 \tag{5}
\]
for any \(H_{u_s}\to\infty\). Directly at finite \(N\), any two
consecutive summands in the progression have sum at most
\(1+|t_{r_N,N}|\): they are the squared projections of one unit
Fourier character in \(L^2\) of the spectral probability onto two unit
characters with overlap \(|t_{r_N,N}|\). The largest eigenvalue of
their two-vector Gram matrix is \(1+|t_{r_N,N}|\); a possible unpaired
term contributes at most one. If a progression saturates \(1/2\) in
(5), its folded weak limit on every corresponding joint subsequence
must consist of two opposite atoms each of mass \(1/2\), by (3) and
the bound \(1/2\) on every atom. Their first harmonic is zero, so
they are antipodal. Its local weak limit is empty and the second
folded harmonic has modulus tending to one. Neither saturation nor
a positive limiting progression energy is asserted for the physical
map.

## Sharp folded window feasibility and moment bounds

For \(0<w\le N\), let \(C_N(u)=\Xi_{N,u}([-w/2,w/2))\), and define
the occupied-origin measure
\(\alpha_N(J)=\mathbb P(C_N(u)>0,\ W_N\in J)\).
Let \(K_v\) be the uniform probability on \([-v/2,v/2]\) projected
to \(\mathbb T\), with \(v=wr_N/N\). From the Haar law of \(W_N\) and
(1), applied to the window indicator,
\[
 0\le\alpha_N\le dw,\qquad \alpha_N\le w(\nu_N*K_v).
 \tag{6}
\]
The inequalities hold at finite \(N\) including multiplicities.

If \(h=\alpha_N(\mathbb T)\), decompose
\(\nu_N*K_v=\alpha_N/w+\sigma\) with \(\sigma\ge0\) of mass \(1-h/w\).
The largest cosine integral against \(\alpha_N\), in any specified
direction, is \(\sin(\pi h)/\pi\): among densities bounded by one and
with mass \(h\), fill a length-\(h\) arc centered at the cosine maximum.
This is the elementary rearrangement principle, obtained by comparing
with the threshold value at the boundary of that arc. Therefore
\[
 \left|\operatorname{sinc}(\pi wr_N/N)t_{r_N,N}\right|
 \le 1-\frac{h-\sin(\pi h)/\pi}{w},
 \qquad \operatorname{sinc}(x)=\frac{\sin x}{x}.
 \tag{7}
\]

For fixed \(w>0\) and any specified integers \(1\le r_N=o(N)\), the
possible joint limits \((\nu_N,\alpha_N)\Rightarrow(\nu,\alpha)\) of
deterministic spectra are **exactly**
\[
 \nu\ \text{a probability},\qquad
 \alpha=g\,dw,\quad0\le g\le1,\quad \alpha\le w\nu.
 \tag{8}
\]
Necessity follows from (6), since \(K_v\Rightarrow\delta_0\).
For sufficiency choose \(K\to\infty\) with \(Kr_N=o(N)\), and partition
the folded circle into \(K\) equal half-open cells \(I\). In each of the
\(r_N\) preimages of \(I\), the unfolded length is \(D_N=N/(Kr_N)\).
Assign an integer number \(n\) of points differing by at most one
from \(N\nu(I)/r_N\), using floor/ceiling choices whose total is \(N\).
The intended length of occupied origins in that preimage is
\(H=N\alpha(I)/r_N\le D_N\) and \(H\le wN\nu(I)/r_N\).
Place \(\lfloor H/w\rfloor\) point centers spaced by \(w\) with their
whole windows inside the preimage; this many points are available
since \(\lfloor H/w\rfloor\le\lfloor N\nu(I)/r_N\rfloor\).
Put excess points on one of these centers, or in a single cluster
at the cell center if there was no such center. For large \(N\) all
preimages are longer than \(w\). The coverage error per preimage is
\(O(w)\), and the point-count error at most one. Hence both errors
vanish when normalized and summed over \(Kr_N\) copies. Continuous
folded phase tests vary by \(o(1)\) on each cell, which proves (8).

At fixed occupancy limit \(0\le h\le\min(1,w)\), the possible
limits of \(t_{r_N,N}\) fill the disk of radius
\(1-(h-\sin(\pi h)/\pi)/w\). All boundary points follow from (8) by
taking \(g\) to be the length-\(h\) centered arc and putting the
remaining \(\nu\) mass at its center. Interior follows by convexity,
including the radius-zero case. For a fixed direction of maximization
the extremal pair is unique up to null sets:
\(\alpha=\mathbf1_{\mathrm{arc}}dw\) and
\(\nu=\alpha/w+(1-h/w)\delta_{\mathrm{center}}\), with the natural
interpretation when one part has zero mass. More generally any real
trigonometric polynomial \(F\) has the sharp support bound
\[
 \max\int F\,d\nu
 =(1-h/w)\max F+\frac1w\int_0^h F^*(u)\,du,
 \tag{9}
\]
where \(F^*\) is its decreasing rearrangement on a circle of length one.
Put the remaining mass at a maximizer and fill the top-value region
for \(g\). All such bounds jointly describe the attainable first
several folded harmonics.

## Realizing a full stationary conditional point process

The necessary intensity comparison (2) is also sufficient. Let
\(Q_w\) be any measurable family of stationary locally finite
point-process laws on \(\mathbb R\), with multiplicities allowed
and intensities \(m(w)\). For any specified \(1\le r_N=o(N)\) there
exists a deterministic sequence of \(N\)-point spectra with
\[
 (W_N,\Xi_{N,u})\Rightarrow dw\,Q_w,\qquad \nu_N\Rightarrow\nu
\]
if and only if \(\nu\) is a probability and \(m(w)dw\le\nu\).
Necessity was proved in (2).

For sufficiency fix one approximation stage: partition the folded
circle into \(K\) equal half-open cells, and replace \(Q_w\) on each
cell \(I\) by its probability average \(Q_I=K\int_I Q_w\,dw\).
The average is stationary with intensity
\(m_I=K\int_I m(w)\,dw\). In every unfolded preimage of \(I\), take
disjoint blocks of length \(B\), leaving a tail of length below \(B\).
In each block independently put the restriction of one sample of
\(Q_I\) to that block. For fixed \(K,B\) the number of independent
blocks in that cell is \(r_N\lfloor N/(BKr_N)\rfloor\sim N/(BK)\).
The total unused tail length divided by \(N\) is \(O(BKr_N/N)\).

For a finite list of bounded continuous local tests of radius at
most \(R\), average over origins inside the blocks but farther than
\(R\) from their ends. Stationarity gives the desired expectations
under \(Q_I\), up to \(O(R/B)\) in the global normalized integral.
The averages per block are independent bounded variables. The
normalized point counts also converge to the intended intensity in
each cell by the law of large numbers for integrable counts
(their expected count per block is \(Bm_I\)). There is consequently
a deterministic realization meeting all finitely many test and
count tolerances. Products of those local tests with continuous
tests in folded phase recover the joint law, up to their uniform
variation on cells of length \(1/K\).

If the visible samples contain more than \(N\) points, delete the
excess \(o(N)\). The probability of seeing any deleted point in a
radius-\(R\) window is at most \(2R\,o(N)/N\). The remaining deficit
is placed in at most \(K\) clusters, one in each folded cell, matching
the residual measure \(\nu-m(w)dw\) at the cell level after integer
rounding. If its total mass is positive, normalize its cell masses to
the actual deficit; if it is zero there are only \(o(N)\) added
points. Clusters affect any fixed-radius local test with probability at
most \(2RK/N\), regardless of their multiplicities. They do, however,
supply the intended residual to the folded empirical measure.

Finally enlarge the finite determining family of local and folded
tests, take \(K\to\infty\) and \(B\to\infty\) stage by stage so that
the boundary and cell errors vanish, and choose increasing thresholds
in \(N\) after each fixed \(K,B\). This is possible because \(r_N=o(N)\).
Joint tightness follows from the exact finite-\(N\) first-moment
identity. This constructs the required joint weak limits.

In particular \(\nu=dw\) can coexist with **any** constant stationary
conditional law of intensity one, including a uniformly shifted
lattice. Even vanishing of every fixed nonzero folded harmonic is
therefore not a criterion for Sine₂.
