# Opposite finite physical comparisons on the 41-power tower

**BGS-TRACE-786.** For the unmodified zero-character map \(U_N=e^{iN\tau A_N}M_N\),
\(\tau=10^{-80}\), and every \(N=41^n\), \(1\le n\le25\), the canonical
squared tent has weighted form factor greater than \(20\) (its Haar CUE
mean is less than \(3\)). On the same maps the smooth weight below has
weighted form factor less than \(1/3\) (its Haar CUE mean is at least
\(40/41\)). The same fixed weights apply at every listed dimension.
Neither finite comparison is an infinite fixed-strength result.

## Primitive labels and exact last-mark saving

Let \(p=41\) and \(S=\begin{pmatrix}3&4\\2&3\end{pmatrix}\); inverse or
transpose changes of label convention give the same period and kernel
statements. The identities
\[
S^5=\begin{pmatrix}3363&4756\\2378&3363\end{pmatrix},\qquad
(S^5-I)/p=\begin{pmatrix}82&116\\58&82\end{pmatrix},\qquad
\det((S^5-I)/p)=-4
\]
show that both eigenvalues modulo \(p\) have exact order five (they are
\(10,-4\), distinct, neither equal to one, and their fifth powers are one). For \(5\nmid m\),
\(S^m-I\) is invertible modulo \(p\). For \(5\mid m\), binomial lifting
gives \(S^m-I=p^{1+v_p(m/5)}\) times a unit matrix over \(\mathbb Z_p\).
For \(N=p^n\) put \(T=5N/p\) and
\[
d_m=\begin{cases}1 &(5\nmid m),\\
p^{\min(n,1+v_p(m/5))}&(5\mid m).\end{cases}
\]
The kernel modulo \(N\) equals \((N/d_m)(\mathbb Z/N\mathbb Z)^2\).
A primitive label modulo \(p^j\) has period \(5p^{j-1}\): a time
not divisible by five cannot fix it, and at a time divisible by five
its displacement has valuation exactly \(1+v_p(m/5)\) until that
valuation reaches \(j\).

Use the strictly periodic modular Weyl basis of TRACE-106. For these
translations \(D_v\), exact Egorov (no phase on the adjoint basis
permutation) and the adjoint trace give
\[
|\operatorname{Tr}(D_v M_N^m)|^2
=\sum_{u\in\ker(S^m-I)}e_N(\pm\sigma(u,v))
=d_m^2{\bf1}_{d_m\mid v}.
\tag{1}
\]
Divisibility refers to both coordinates. TRACE-765's kick symbol
\(g=\cos(14\pi q)+r(q)/10+r(q)\sin(2\pi q)/100+
r(q+1/2)\cos(2\pi p'-\alpha_0)/100-1/10\), with
\(r=(1-\cos(14\pi q))(1+\cos(2\pi q))\) and \(p'\) here a coordinate,
has Fourier support in \(|v_q|\le9,\ |v_p|\le1\). Its constant term
vanishes: the mean of \(r\) is 1, the sine product has zero mean by
parity, and the vertical cosine has zero mean. Thus all supported
labels are primitive modulo 41. Its Wiener norm is bounded by
\(1+4/10+4/100+4/100+1/10=79/50\) (the raw/ordinary Weyl sign conversion
does not change coefficient moduli).

Write \(A_j=M_N^j A_NM_N^{-j}\), and expand
\((\prod_{j=0}^{m-1}e^{iN\tau A_j})M_N^m\) in chronological order.
At total degree \(k\ge1\), use absolute values *after* applying (1)
to the Weyl product, whose endpoint label is the sum of its labels.
After this step the endpoint constraint and product of coefficient
moduli are symmetric in the \(k\) pairs (date, primitive starting
label). Counting all ordered tuples of such pairs and dividing by
\(k!\) is exact for this numerical majorant: a fixed allocation of
\(k_j\) positions to each date has \(k!/\prod_j k_j!\) date words,
and assignments of labels to the positions within each date are
still summed as in \(A_j^{k_j}\). Weyl phases are not interchanged in
the original trace; they are discarded only in the majorant.

Fix the starting labels and the first \(k-1\) dates. If \(d_m>1\), the
last primitive label either never visits its prescribed endpoint residue
modulo \(d_m\), or does so exactly \(41m/(5d_m)\) times because its
period \(5d_m/41\) divides \(m\). If \(d_m=1\), all \(m\) dates qualify,
still at most \(41m/(5d_m)\). This count cancels the factor \(d_m\) in (1). The degree
zero term is exactly the bare trace. Consequently, with \(z_m(V)=
\operatorname{Tr}(V^m)/N\),
\[
|z_m(U_N)-z_m(M_N)|
\le \frac{41}{5N}\left[\exp((79/50)|\tau|Nm)-1\right],\qquad m\ge1.
\tag{2}
\]
Absolute convergence follows from the finite time and exponential
series. The factor saved here is the endpoint divisor; the remaining
exponential in \(\tau N^2\) must not be used as an asymptotic estimate
at this fixed \(\tau\).

## The two fixed clock tests

Write \(V_N^f=\sum_m f(m/N)|z_m(U_N)|^2\). On post-Heisenberg support
the Haar CUE mean is \(N^{-1}\sum_m f(m/N)\) by the exact covariance
used in TRACE-672. For the canonical tent
\(w(s)=16(1-4|s-3/2|)_+^2\), the four bare return times \(m=kT\),
\(k=11,12,13,14\), have normalized bare trace modulus 1. Their
weights sum to
\[
(14400+78400+46656+3136)/6724=142592/6724.
\]
At \(N=41^{25}\),
\(\tau N^2<9/2\), \(N>10^{38}\), and
\(4100\,3^{18}<5N\). For \(m\le2N\), (2) is bounded by
\((41/(5N))(\exp(4\tau N^2)-1)\), an increasing function of \(N>0\)
(as is clear from its nonnegative power series). The endpoint integer
inequalities and \(e<3\) make it less than \(1/100\) at all 25 levels.
Therefore \(V_N^w>(99/100)^2(142592/6724)>20\). Its finite Haar
mean is smaller than \(3\), either by TRACE-672's exact sampled
formula or by the trapezoid bound \(|N^{-1}\sum w-8/3|\le64/N^2\)
using \(\operatorname{Var}(w')=512\).

For the smooth test let \(\rho\) be any even nonnegative unit-mass
smooth bump supported in \([-1/80,1/80]\); fix one such bump once and for
all. Let \(u\) be the uniform probability density on \([-1/40,1/40]\)
and \(f(s)=(u*\rho)(s-125/82)\). Then \(\int f=1\), \(\sup f\le20\),
\(\operatorname{Var} f\le40\), and its support half-width \(3/80\)
is smaller than half the top mesh \(5/82\). The center is the
half-integer multiple \(25/2\) of the mesh \(5/41\), hence no top
return is sampled. The exact divisor expansion is
\[
d_m^2=1+\sum_{j=1}^n(p^{2j}-p^{2j-2}){\bf1}_{5p^{j-1}\mid m}.
\]
Omit the absent term \(j=n\) and bound each other Riemann sum by
reciprocal mesh plus variation. The constant term costs at most
\(1/41+40/1681\); the terms \(d=n-j\ge1\), extended to infinity,
cost at most \(42/205+40/1681\), by the two geometric series in
\(p^{-d}\) and \(p^{-2d}\). Thus the bare weighted squared norm is
smaller than \((8/15)^2\). By (2), its weighted norm changes by at most
\(15N^{-1/2}(\exp(4\tau N^2)-1)\), using
\(\sum_m f(m/N)\le N+40\le2N\). This estimate also increases with
\(N\) by its nonnegative power series, and at the last level is
less than \(1/100\), since \(1500\,3^{18}<10^{19}<\sqrt{41^{25}}\).
The actual form factor is therefore \(<(8/15+1/100)^2<1/3\).
For \(N\ge41^2\), \(N^{-1}\sum f(m/N)\ge1-40/N\ge40/41\).
For \(N=41\) the two central times \(62,63\) are in the constant
height 20 region \(|s-125/82|\le1/80\); this yields the same bound.

The signs are opposite for these two weights on the *same* finite
maps. Neither the bare reference nor the estimate (2) controls the
signed coherent endpoint class at arbitrarily large dimension.

[Finite verification and scope](../../evidence/research/20261215_41power_two_clock_weights/README.md).
