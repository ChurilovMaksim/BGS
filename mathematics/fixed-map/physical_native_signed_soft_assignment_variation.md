# Signed variation of all soft near-date deficit bins at the genuine quantum radius

**BGS-TRACE-621.** 12 December 2026. **A signed exponential-rate result for a soft geometric record, not a hard-event estimate or an \(o(N)\) bound.** No perturbation of the original propagator, action linearization, or sum over assignment schedules is made. The second construction tests the *optimal injective deficit*, not merely absence of a close date. Both use a small Wiener representation and the exact all-character cap, not an inference from positive typicality.

## 1. Statement

Use the original \(\tau=10^{-80}\), odd \(N\to\infty\), \(a_*N\le m\le b_*N\), physical periodic roots \(x=\chi X,\ y=\chi Y\) and their exact rooted coefficients \(\beta_X,\beta_Y\). Here \(\chi\) conjugates the linear \(L=S^{-1}\) to the physical map \(F\), and \(X,Y\in G_m=\operatorname{Fix}(L^m)\). Use ordinary Euclidean torus distance; a fixed equivalent flat norm changes only grid constants. Set \(\delta=R/\sqrt N\) with \(R>0\) fixed. Write
\[
 U_\delta(x;y)=\#\{i:\min_j d(F^ix,F^jy)>\delta\},\quad
 D_\delta=U_\delta(x;y)+U_\delta(y;x),
\]
and \(J_\delta\) for the least number of unused dates on **one** side of a partial injective matching of the two \(m\)-date lists at radius \(\delta\), without an order requirement. The date index is always an individual vertex even on repeated roots.

For fixed \(a\ge0\) and a real probability mask \(p=p(X,Y)\in[0,1]\), \(n=\lceil m^a\rceil\), define the soft record
\[
 B_r=\binom nr p^r(1-p)^{n-r},\quad
 Z_r=\sum_{X,Y\in G_m}\overline{\beta_X}\beta_Y B_r(X,Y),
 \qquad 0\le r\le n .
\]
Then \(\sum_r B_r=1\) pointwise and \(\sum_r Z_r=|\mathrm{Tr}\,U_N^m|^2\) exactly on the full rooted set only. No samples or independence of the quantum amplitudes are assumed: binomial notation defines deterministic weights.

* **Unsupported dates.** For any fixed \(A>0\) there is such a mask \(p_U\), uniform on all root pairs, with
\[
 \frac{D_{2\delta}}{2m}-m^{-A}\le p_U\le\frac{D_\delta}{2m}+m^{-A},
 \qquad
 \sum_{r=0}^n|Z_r|\le N^2\exp(C_A m^{1/2+a}\log^2m).
\tag{1}
\]
* **Optimal injective deficit.** For any fixed \(0<b<1/2\) a mask \(p_J\) satisfies, uniformly,
\[
 \frac{J_{2\delta}}m-C m^{-b}\le p_J\le\frac{J_\delta}m+C m^{-b},
 \qquad
 \sum_{r=0}^n |Z_r|\le N^2\exp(C m^{1/2+3b+a}\log m).
\tag{2}
\]
The exponents in these bounds are sublinear when \(a<1/2\) and \(3b+a<1/2\), respectively. The same statements hold on ordered distinct primitive orbits in rooted convention after replacing the prefactor \(N^2\) by \((N+C)^2+O(m)\).

**Resolution and mass.** Let \(d_*=1-t_*-p_{\rm pr}(t_*)/(2P)\) in the [quantum-radius deficit theorem](physical_native_quantum_radius_exact_injective_deficit.md), where \(p_{\rm pr}(t)=P_F(-t\phi)\), \(P=p_{\rm pr}(1/2)\) and \(-p'_{\rm pr}(t_*)=2P\). The precise positive-law input needed is the already separate assertion that \(D_{\delta},D_{2\delta},J_{\delta},J_{2\delta}=m^{1-d_*+o_{\Pr}(1)}\) under independent \(w_X=|\beta_X|/\sum|\beta|\). The strict pressure-deficit result gives \(d_*>0\) independently; its bounds \(t_*>.74,\ p_{\rm pr}(t_*)/P>.47\) give \(d_*<.025\). Thus one may use e.g. \(a=b=1/16\). In general choose \(a,b>d_*\), \(3b+a<1/2\), \(A>d_*\). For either mask,
\[
 p=m^{-d_*+o_{\Pr}(1)},\qquad
 \sum_{m^{a-d_*-\epsilon}\le r\le m^{a-d_*+\epsilon}}
       \sum_{X,Y}|\beta_X\beta_Y| B_r(X,Y)
                  =(1-o(1))\big(\sum_X|\beta_X|\big)^2
\tag{3}
\]
for each fixed \(\epsilon>0\). Indeed the sandwiches give the first statement; on the typical event \(np\to\infty\) polynomially, the binomial probabilities have relative fluctuation at most \(1/\sqrt{np}\) by variance. Rooted positive mass is \(\exp(2Pm+O(1))\). In contrast the sum of magnitudes of the signed totals over **all** the bins is \(\exp(o(m))\) or smaller. This includes any bounded reweighting of the recorded bins, even one chosen after seeing their signed totals. The exponent in (3) uses only the cited positive-law result; the uniform sandwiches and signed bounds (1)–(2) are independent of that input.

## 2. Fourier cap, approximation and binning

Write \(e(u)=\exp(2\pi i u)\). Characters on \(G_m\) are
\[
 \xi_k(X)=e(k\cdot X),\qquad
 k\in\mathbb Z^2/(L^m-I)^T\mathbb Z^2 .
\]
The annihilator formula follows by testing \(X=(L^m-I)^{-1}n\bmod1\). These are all characters by cardinality. The exact all-character cap from [the dense winding character theorem](physical_dense_winding_mass_and_sign_20261202.md) §1 and final section, equivalently [the primitive phase-modulus paper](physical_primitive_diagonal_phase_modulus_joint_20261208.md) §1 (2), is
\[
                  \sup_k\Big|\sum_X\beta_X\xi_k(X)\Big|\le N .
\]
Use the normalized Fourier coefficient \(c_{kl}=|G_m|^{-2}\sum_{X,Y}f(X,Y)\overline{\xi_k(X)\xi_l(Y)}\), with Wiener norm \(\|f\|_A=\sum_{k,l}|c_{kl}|\). Fourier inversion, the cap and the same cap at the negative character for the conjugate factor give
\[
 \Big|\sum_{X,Y}\overline{\beta_X}\beta_Y f(X,Y)\Big|\le N^2\|f\|_A .
\tag{4}
\]
The norm is submultiplicative by convolution. Restriction from a bare-torus trigonometric polynomial does not increase its coefficient sum, nor does composing either variable with an arbitrary linear iterate \(L^i\), since only integer characters are produced and coincident coefficients combine. No long-time smoothness constant of \(F^i\) enters. For primitive roots the cap becomes \(N+C\) by the \(O(1)\) total absolute radius on imprimitive roots in the same source. Deleting equal primitive orbits costs at most \(m\sum_X|\beta_X|^2=O(m)\) in **total variation over all bins**, since the \(B_r\) are nonnegative and sum to one on each pair.

For any mask,
\[
 \sum_r |Z_r|\le N^2(\|p\|_A+\|1-p\|_A)^n
                    \le N^2(1+2\|p\|_A)^n .
\tag{5}
\]
For a one-variable mark the analogous single-amplitude bound has prefactor \(N\); the actual pair mark uses both factors, so evaluating them successively does not justify replacing \(N^2\) in (4) by \(N\).

Here is the sole spatial approximation. The fixed conjugacy \(\chi\) is Hölder, with a fixed exponent \(\gamma\in(0,1)\); see [the physical label conjugacy](physical_native_interleaved_winding_threshold.md) §2. A cutoff in one or two physical points with sup at most 1 and Lipschitz bound \(m^{O(1)}\) becomes a Hölder function of the two or four scalar **bare** coordinates with Hölder constant \(m^{O(1)}\). Convolve it with the product of ordinary Fejér kernels of order \(Q\) in those coordinates. The normalized one-dimensional kernel is bounded by \(C\min(Q,(Q\|t\|^2)^{-1})\), hence its \(\gamma\)-moment is \(O(Q^{-\gamma})\). The product convolution has uniform error \(O(m^{O(1)}Q^{-\gamma})\), so any prescribed \(m^{-D}\) is reached with polynomial \(Q\). It preserves \([0,1]\) and partition-of-unity identities exactly, by positivity and integral one. Its Wiener norm is polynomial in \(m\) by counting frequencies and bounding each coefficient by 1. Crucially, every polynomial constructed below defines the actual **soft** test. One never multiplies a polynomial approximation error by an exponential signed-summation budget.

## 3. Unsupported dates

Choose a Lipschitz cutoff \(h(z,z')\) equal to 1 at distances \(\le\delta\), 0 at distances \(\ge2\delta\), linearly interpolated in between. Apply §2 to \(h(\chi X,\chi Y)\) with error \(m^{-D}\), \(D>A+5\), calling the result \(B(X,Y)\). For each source date \(i\) put \(t_i=\sum_j B(L^iX,L^jY)\); use the transpose for the other side. Then \(0\le t_i\le m\) and \(\|t_i/m\|_A\le m^{O_A(1)}\).

For \(k=\lceil C_A\sqrt m\log m\rceil\) use the polynomial
\[
 P_k(t)=\left[\frac{T_k((m+1/2-2t)/(m-1/2))}
                       {T_k((m+1/2)/(m-1/2))}\right]^2 ,
\]
where \(T_k\) is the first-kind Chebyshev polynomial. It lies in \([0,1]\) on \([0,m]\), equals 1 at zero and is at most \(m^{-D}\) on \([1/2,m]\), by \(T_k(\cosh u)=\cosh(ku)\) and \(\operatorname{arcosh}((m+1/2)/(m-1/2))\gtrsim m^{-1/2}\). Increase \(C_A\) as required. At a \(\delta\)-supported date \(t_i\ge1-m^{-D}\), so \(P_k(t_i)\le m^{-D}\). At a \(2\delta\)-unsupported date \(t_i\le m^{1-D}\), giving \(P_k(t_i)\ge1-O(k^2 m^{-D})\) by the polynomial derivative bound \(\sup_{[0,m]}|P'_k|\le 8k^2/m\) (Markov's inequality for polynomials). Average \(P_k(t_i)\) over the \(2m\) oriented dates for \(p_U\). This proves its sandwich for all large \(m\). The recurrence for \(T_j\) bounds \(\|T_j(f)\|_A\le(1+2\|f\|_A)^j\). Applied to the affine argument, the square and then the average, it gives \(\log(1+2\|p_U\|_A)=O_A(\sqrt m\log^2 m)\). Equation (5) proves (1).

## 4. Injective deficit: local transport instead of schedule enumeration

Let \(l=\lceil m^b\rceil\), \(H=\lceil C_0/(l\delta)\rceil\), \(s=1/(lH)\), with \(C_0\) sufficiently large and fixed. Thus \(s\asymp\delta\), and the \(K=(lH)^2\asymp m\) fine centers form the regular grid on the two-torus. Use nonnegative product tent functions \(\rho_c\) at the centers, summing to one, supported within distance \(r_0=\sqrt2\,s\) of each center. Take \(4r_0\le\delta\). Partition the grid into \(H^2\) blocks of \(l\times l\) sites, averaging over all \(l^2\) shifts of the block boundaries by integer grid steps.

For each block and shift take the maximum fractional flow \(M\) between its source and target cells, on the bipartite graph joining centers at distance \(\le\delta+2r_0\). The capacities at the cells are
\[
                 x_c=\sum_i \rho_c(\chi L^i X),\qquad
                 y_c=\sum_j \rho_c(\chi L^j Y).
\]
Call the sum over blocks averaged over shifts \(Q_0\). Then
\[
                        m-J_\delta-Cm/l\ \le Q_0\le m-J_{2\delta}.
\tag{6}
\]
For the upper, split each cell flow among the individual visits in proportion to their tent weights on its two sides; a zero capacity has zero incident flow. This gives a fractional partial matching of dates with all distances \(\le\delta+4r_0\). Integrality of bipartite matching bounds its total by the hard optimum at \(2\delta\). For the lower, distribute each edge in an optimal \(\delta\)-matching across all pairs of cells by the product of its two tent weights. Its center pairs are allowed and differ by \(O(1)\) grid steps in each periodic coordinate. The fraction split by a block boundary is \(O(1/l)\) on averaging the shifts. Keep the others. Capacities hold because no original date is used more than once. This proves (6).

The block optimum \(M\) changes by at most the sum of absolute changes in its capacity list. To see this, trim a feasible flow at every cell losing capacity; this deletes at most the sum of the losses, and the reverse direction is the same. Apply the positive Fejér construction to all \(\rho_c\circ\chi\) with a common order and uniform per-cell error \(m^{-5}\). The new capacities are still in \([0,m]\), with the sum on each side exactly \(m\). The change in the sum of optima at each shift is \(O(mK m^{-5})\), by the Lipschitz bound. Denote the new capacities by the same letters below. Each \(x_c/m,y_c/m\) has polynomial Wiener norm.

### 4.1. Positive finite-degree replacement of a block optimum

Take \(d=\lceil m^{1/2+b}\rceil\). For each of the \(2l^2\) capacities \(x\) in a block write \(x=m(1-\cos\theta)/2\). Independently replace each \(\theta\) by \(\theta+t\), with the same even probability density proportional to
\[
                 \left(\frac{\sin(dt/2)}{\sin(t/2)}\right)^4
                   \quad(-\pi\le t\le\pi).
\]
This is a trigonometric polynomial of degree \(2(d-1)\). Its normalization integral is \(\asymp d^3\) and \(\mathbb E|t|\le C/d,\ \mathbb E t^2\le C/d^2\), by bounding the numerator ratio by \(C\min(d,1/|t|)\) and using \(|t|\le1/d\) for the lower bound. Let \(\widetilde M\) be the expectation of \(M\) under these replacements. It is nonnegative, and an even trigonometric polynomial in each original angle, hence an algebraic polynomial in each \(1-2x/m\) of degree at most \(2(d-1)\). The expectation introduces no physical randomness.

In fact \(\eta=\mathbb E\cos t=1-3/(2d^2+1)\): the Fourier coefficients of the squared sine ratio are \(a_j=(d-|j|)_+\), so \(1-\eta=\sum_j(a_j-a_{j+1})^2/(2\sum_j a_j^2)\), with numerator \(2d\) and \(\sum_j a_j^2=d(2d^2+1)/3\). For each replaced capacity \(x'\), the addition formula, \(|\sin\theta|\le2\sqrt{x/m}\) and \(\mathbb E\sin^2 t\le2(1-\eta)\) give
\[
             \mathbb E|x'-x|\le m(1-\eta)/2+\sqrt{2mx(1-\eta)}
                           \le C(\sqrt{mx}/d +m/d^2).
\]
By the flow Lipschitz inequality and \(\sum_c\sqrt{x_c}\le\sqrt{Km}\), the total error at each shift is
\[
                  O(m\sqrt K/d+Km/d^2)=O(m^{1-b}).
\tag{7}
\]
There is no multiplication by the number of blocks beyond the displayed sum over all \(K\) capacities per side. The total expected source capacity is exactly
\[
         Z=\eta m+(1-\eta)Km/2=m(1+O(m^{-2b})),
\]
using \(0\le1-\eta\le C/d^2\). The same holds for the target. Thus if \(\widetilde Q\) is the sum of \(\widetilde M\) over blocks, averaged over shifts, then \(0\le\widetilde Q\le Z\) and \(p_J=1-\widetilde Q/Z\) is in \([0,1]\). Equations (6)–(7) give exactly the sandwich in (2), with no truncation of the polynomial or of its values.

### 4.2. Wiener cost

In the angular variables each Fourier coefficient of \(\widetilde M\) is at most \(ml^2\) in modulus, by the crude capacity bound. There are at most \((4d)^{2l^2}\) terms. Combining opposite signs into cosines does not increase the sum of coefficient magnitudes. Each \(\cos(j\theta)=T_j(1-2x/m)\) has Wiener norm at most \(\exp(O(d\log m))\) after substituting its Fejér capacity, by the recurrence in §3. Therefore
\[
       \log(1+2\|p_J\|_A)=O(l^2d\log m)=O(m^{1/2+3b}\log m).
\]
The sum and average over polynomially many blocks and shifts do not change this order. Equation (5) proves the signed estimate (2).

## 5. Exact scope and limitations

The signed bound controls magnitudes **after summing roots in each soft record bin**, including all recurrences, choices of close partners, and obstructions to injection. It is not a bound for individual schedules, their absolute sum, or any hard family obtained by rounding the score or keeping only the witnesses of an assignment. The constant factor in the radius is harmless for the positive power statement, but not removable by a signed comparison. A leakage probability \(o(1)\) still multiplies an absolute mass exponential in \(m\); neither it nor the Fejér approximation is discarded from a signed sum. No communication/switch constraint is encoded by \(p_J\). The subexponential upper bounds remain much larger than \(N\) and do not determine the true pinned Heisenberg scalar or Sine₂.

## 6. Joint soft records in every winding sector

Write \(c(X)=(L^m-I)\widetilde X\bmod2\). It does not depend on the
lift, since \(L\equiv I\bmod2\). For \(\ell\in(\mathbb Z/2)^2\),
the character \((-1)^{\ell\cdot c(X)}\) equals \(e(k_\ell\cdot X)\),
where \(k_\ell=(L^m-I)^T\ell/2\) is integral. Fourier–Walsh inversion
therefore gives \(\|\boldsymbol 1_{\{c(X)=c\}}\|_A\le1\), and the
product of two chosen color indicators also has Wiener norm at most
one. The all-character estimate applies to each of the sixteen
ordered color blocks with the same constants. Taking a signed sum
of all sixteen absolute color totals costs at most a factor four.
Indeed the cell totals are the inverse Walsh transform of sixteen
twisted signed sums, each bounded by the same \(N^2\|f\|_A\) for the
chosen mask \(f\). Parseval bounds their \(\ell^2\) norm by that cap;
Cauchy–Schwarz gives the factor four. In the strict band \(N<m<2N\), under normalized absolute
primitive weights each block has probability \(1/16+O(N^{-1})\)
by the [winding mass theorem](physical_native_relinking_positive_mass.md).
Hence in that band the pressure-typical positive bin mass persists
in each block without any assumption that matching and winding are
independent. Distinct colors cannot lie on the same orbit.

Likewise one may use both soft scores concurrently. For indices
\(r,s\), let the joint weight be \(B_r^U B_s^J\), the product of their
two binomial polynomials. These weights are nonnegative and sum to
one exactly. Submultiplicativity gives the joint signed variation
bound with the sum of the two logarithmic Wiener budgets:
\[
  \sum_{r,s}|Z_{r,s}|
       \le N^2(1+2\|p_U\|_A)^{n_U}(1+2\|p_J\|_A)^{n_J}.
\]
It remains valid after inserting prescribed colors, and the same
positive probability argument controls both coordinates at once.
This is a simultaneous soft record, not a hard-event sign statement.
