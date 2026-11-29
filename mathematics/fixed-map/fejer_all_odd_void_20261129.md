# Fejér averaging gives a one-spacing witness at all large odd sizes

For the original BGS model the one-spacing void separates from finite Haar CUE and Sine₂ by more than \(0.002\) throughout either range:
\[
\begin{array}{ll}
N\ {\rm odd},\ N\ge10^{28}, & |\tau|\le N^{-7/4},\\
N\ {\rm odd},\ N\ge10^{16}, & |\tau|\le N^{-5/3}/250.
\end{array}
\]
At the literal \(\tau=10^{-80}\), the second range runs through every odd integer from \(10^{16}\) to \((10^{80}/250)^{3/5}\), about \(10^{46.56}\). The statements for unbounded \(N\) vary the coupling. At a fixed nonzero coupling the ranges are finite. The method also gives separation for \(\tau=o(N^{-5/3})\) along all odd dimensions. [Canonical model](fixed_map_path_model.md).

## Arithmetic order and the orbit loss

Write \(E=1+\sqrt2\), so \(S\) acts as multiplication by \(E^2\) in
the quadratic-ring coordinates. For an odd modulus the identity
\(E^{2m}-1=E^m(E^m-E^{-m})\) writes it as \(2E^m\) times the rational
coefficient of \(E^m\) for odd \(m\), and \(2E^m\sqrt2\) times its
\(\sqrt2\) coefficient for even \(m\). All factors outside the
integer coefficient are units. Thus a primitive Weyl label over
\(\mathbb Z/p^a\) returns exactly at the order of \(S\bmod p^a\).
For a label of content valuation \(s<a\), its period is the order
modulo \(p^{a-s}\). Between levels one may lose at most a factor \(p\)
by the binomial theorem. If the label vanishes entirely at that
factor, the loss is at most \((1+1/p)p^s\). The only potentially
nonprimitive labels have \(l=0\), \(1\le|k|\le9\); at most one odd
prime divides \(k\), and the largest possible loss is 12 at \(p=3\).
The Chinese remainder theorem passes this bound to the least common
multiples of the full and label-specific orders.

At a split prime the eigenvalue of \(S\) is \((1+s)^2\) with
\(s^2=2\), so the order divides \((p-1)/2\). At an inert prime,
\(E^{p+1}=-1\), so the order of \(S\) is even and divides \(p+1\).
Orders grow by at most \(p\) per level. Their dimension ratio is
at most \(1/2\) at split factors and \(1+1/p\) at inert factors.
The least common multiple of \(b\) even orders is at most their
product divided by \(2^{b-1}\). If there are two inert factors the
largest contributing ratio is \((4/3)(6/5)/2=4/5\), and each further
inert factor costs at most \((1+1/p)/2<1\). With one inert factor
and any split factor the ratio is at most \(2/3\). With only split
factors it is at most \(1/2\). Therefore \(r/N\le4/3\) always and
\(r/N\le4/5\) for at least two distinct prime factors. Exact Weyl
covariance makes \(M_N^r\) scalar.

## The Fejér estimate

Let \(r=\operatorname{ord}_N S\), \(t=N\tau\), and \(C=6/5\). The arithmetic above gives \(\ell_v\ge r/12\). Let \(A_m\) be the orthogonal normalized-Hilbert–Schmidt projections of \(A\) onto the eigenspaces of \({\rm Ad}\,M\) with characters \(e^{2\pi im/r}\) for centered \(m\). The projection of an individual label of period \(\ell\) has norm either zero or \(1/\sqrt\ell\), by Fourier summation of its distinct orthogonal labels. Hence \(\|A_m\|_2\le C\sqrt{12/r}\).

For integer \(1\le B\le r/2\), retain low modes with coefficients \((1-|m|/B)_+\) and call their sum \(A_{\rm lo}\). These are the Fourier coefficients of the nonnegative discrete Fejér averaging kernel \(|\sum_{j=0}^{B-1}e^{2\pi i j\ell/r}|^2/(rB)\), so \(\|A_{\rm lo}\|_{\rm op}\le C\). Orthogonality gives \(\|A_{\rm lo}\|_2\le C\sqrt{24B/r}\). Solve \(G-{\rm Ad}(M)G=A-A_{\rm lo}\) on the nonzero modes. Since \(|1-e^{2\pi im/r}|\ge4|m|/r\), the squared norm is at most
\[
(C^2\,12r/8)\left(B^{-1}+\sum_{m>B}m^{-2}\right)
\le C^2\,12r/(4B).
\]
The Hermitian adjoint pairs modes with complex-conjugate characters, so the paired coefficients make \(G\) Hermitian. The two Duhamel commutators are the two-exponential commutators in the [unsmoothed proof](eleven_power_clock_20261129.md#grid-displacement-from-the-original-kick), with \(\bar A\) replaced by \(A_{\rm lo}\). For \([A,A_{\rm lo}]\) use \(2C\|A_{\rm lo}\|_2\) and for the other two use \(2C\|G\|_2\) each. This gives the chord distance bound
\[
\epsilon:=\|e^{-itG}Ue^{itG}-M\|_2
\le C\sqrt{24}(|t|+Ct^2)\sqrt{B/r}+C^2\sqrt{12}\,t^2\sqrt{r/B}.
\]

Choose \(B=\lfloor N t_0\rfloor\) with either \(t_0=N^{-3/4}\) in the first envelope, or \(t_0=N^{-2/3}/250\) in the second. Then \(|t|\le t_0\), \(Nt_0>800\), \(B\ge0.998Nt_0\), and \(Ct_0<10^{-6}\). If \(r>N/2\), one has \(B\le r/2\), and \(r/N\le4/3\) gives
\[
m:=\text{mean unfolded displacement}\le N\epsilon/4
\le 4N t_0^{3/2}.
\]
For the constant, the linear term costs at most \(C\sqrt{48}(1+10^{-6})/4<2.079\) times \(N t_0^{3/2}\), and the second costs \(C^2\sqrt{16/0.998}/4<1.442\) times that quantity. If \(2B\le r\le N/2\), telescoping the \(r\) powers gives
\[
\|\rho^{-1}U^r-I\|_2\le r\epsilon\le6N t_0^{3/2}.
\]
The terms cost at most \(C\sqrt{12}(1+10^{-6})<4.158\) and \(C^2\sqrt{12}/(2^{3/2}\sqrt{0.998})<1.766\) times \(Nt_0^{3/2}\). For \(r<2B\) direct telescoping costs at most \(2Ct_0^2N<6Nt_0^{3/2}\). In either class \(Nt_0^{3/2}\le10^{-3.5}\) in its stated dimension range. Thus \(m<0.001265\) for \(r>N/2\), and scalar return distance \(<0.001898\) otherwise.

## Bare void and the three physical cases

If \(r\le N/2\), the normalized return trace is at least \(1-0.001898^2/2\). Its one-spacing count Fourier coefficient implies void probability \(>0.31\) using \(\sin(\pi r/N)/(\pi r/N)\ge2/\pi\). If \(r>N/2\) and \(N\) has at least two distinct prime factors, \(r/N\le4/5\), so the bare void is at least \(1-r/N\ge1/5\) by the union bound over the \(r\) bare root locations. A match changes a void expectation by at most its total circular matching distance in turns, equal to the mean unfolded displacement. In either direction, the event that a previously absent level enters the window costs at most its phase displacement, by the one-sided symmetric difference of arcs of equal length. Thus physical void \(>0.198\).

For \(N=p^a\), split orders are at most \(N/2\), and an inert order below \((p+1)p^{a-1}\) also lies at most \(N/2\). Only full inert order remains. The fixed-label trace squares and Fourier orthogonality make the occupied full torus grid simple. Indeed, full order at a prime power with \(a\ge2\) forces
the first lift of the base-prime order to have valuation one.
The binomial valuation argument and trace orthogonality are then
exactly those of the [11-power calculation](eleven_power_clock_20261129.md#exact-bare-trace-and-simple-spectrum),
with \(p\) in place of 11. In the inert unramified quadratic ring the kernel of \(S^n-I\) has size \(p^{2\min(a,v)}\) when its scalar
valuation is \(v\). At top level \(a\ge2\), the hole set has size \(p^{a-1}\). At frequency \(r/p\) the unnormalized bare trace modulus before division by \(N\) is \(p^{a-1}\), by the kernel size \(p^{2(a-1)}\). The full grid trace is zero. Equality in the triangle inequality for the hole character forces all holes into one residue class modulo \(p\). Thus they are isolated, including the cyclic seam. At \(a=1\) there is one hole. The exact bare unit-window void is then \((p-1)/(p(p+1))\le1/6\), from \(p^{a-1}\) double gaps of size \(2p/(p+1)\) in unfolded units. Adding the matching error gives physical void \(<0.1680\). These arguments do not require the entire prime-power multiplicity description.

## Reference comparison in (0.17018, 0.17211)

Write \(A_j=\mathbb E\binom{C_1}{j}\), so \(A_2-A_3\le \Pr(C_1=0)\le A_2\). The centered real kernels of Sine₂ and CUE on the unit interval are \(f(s)=\operatorname{sinc}(\pi s)\) or \(\sin(\pi s)/(N\sin(\pi s/N))\). Approximate both by \(P(s)=\sum_{j=0}^6 (-1)^j(\pi_0s)^{2j}/(2j+1)!\) with \(\pi_0=3.1415926536\). The alternating tail is bounded by \((22/7)^{14}/15!<7.016\cdot10^{-6}\). Changing \(\pi\) to \(\pi_0\) costs less than \(10^{-10}\) by a derivative bound below 3 and \(0<\pi_0-\pi<2\cdot10^{-11}\). The finite CUE denominator correction costs less than \(1.668\cdot10^{-6}\) for \(N\ge1000\). Thus the common uniform error is \(<9\cdot10^{-6}\).

The exact polynomial \(A_2\) is in \((0.17208,0.17209)\), and its \(A_3\) is below \(0.001865\). For the triple, use the gap coordinates \(a,b\ge0,\ a+b\le1\), weight \(1-a-b\), and determinant \(1-P(a)^2-P(b)^2-P(a+b)^2+2P(a)P(b)P(a+b)\). Monomials integrate with weight \(i!j!/(i+j+3)!\). The pair kernel error after integration is under \(0.0000091\). The triple determinant changes by less than 13 times the kernel error by expansion and \(|P|\le1+9\cdot10^{-6}\); its integration volume is \(1/6\), so the change is below \(0.0000195\). These give the claimed reference interval and margin above \(0.002\) even in the \(3^a\) case. [Haar projection and trace setting](https://statistics.berkeley.edu/sites/default/files/tech-reports/577.pdf) [Prime-power Weil background](https://arxiv.org/abs/0802.3237)

## Reproduction and limits

The [independent rational replay](../../computations/verification/fejer_all_odd_void_replay.py)
checks the reference kernel and determinant integrals, explicit
terminal margins, and 10,341 orbit cases across the first 1,149
nontrivial odd moduli. The uniform order and perturbation theorems
come from the arguments above, not the finite replay. The [Lean companion](../../formalization/Bgs/FejerAllOddVoidRounding.lean) checks the terminal rational margins. No infinite
sequence at a fixed nonzero coupling is claimed.
