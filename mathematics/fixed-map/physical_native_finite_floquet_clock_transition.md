# Exact Floquet slabs: loss of coherent return across a finite 93-period corridor

**BGS-TRACE-633**. Independently reviewed analytic source.

12 December 2026. Working theorem. This concerns the **complete unmodified zero-twist operator** at the literal \(\tau=10^{-80}\); no averaging over couplings, dimensions or boundary twists. The bounds below are **93 finite cases**, not a fixed-coupling asymptotic, a record largest dimension or an assertion of monotonicity. They complement raw_clock_literal_bands, raw_clock_literal_canonical_pair and the independent grouped fourth-moment audit.

## 1. Statement

For \(R\in\{107\}\cup\{109,110,\ldots,200\}\), let \(N\) be the odd part of \(\gcd(a_R-1,b_R)\), where \(S^R=\left(\begin{smallmatrix}a_R&2b_R\\b_R&a_R\end{smallmatrix}\right)\), \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\). Equivalently, if \((1+\sqrt2)^R=h_R+v_R\sqrt2\), use \(N=h_R\) for odd R and the odd part of \(v_R\) otherwise. Set
\[
 t=N\tau,\quad v=\frac{1650797}{4000000 R},\quad c=N t\sqrt v,\quad
 E_R=\frac{R}{N^3}\sum_{m=N+1}^{2N}|\mathrm{Tr}\,U_N^m|^2.
\]
Use the original canonical pair defect \(\Delta=\Delta_{2,N}(b_*)\), \(w\), \(J_q=\int_0^2 x^q w(x)\,dx\) from raw_clock_literal_canonical_pair. The following strict bounds hold.
\[
 \begin{array}{c|c}
 R & E_R\\ \hline
 107 & <.84\\
 109,110,112 & <.72\\
 111\le R\le200,\ R\ne112 & <.58
 \end{array}
 \tag{L1}
\]
On the **89 periods** in the last row, also
\[
              \frac{R}{N}\Delta < .58 J_0 <.036 .
 \tag{L2}
\]
Conversely, on **all 93 periods**,
\[
               \Delta>\frac{.045}{Rt\sqrt v}>60 .
 \tag{L3}
\]
In particular, on the first two reference sizes \(R=105,108\), \(E_R>.9966,.8813\) respectively and \((R/N)\Delta>.0609,.0603\), whereas the last row of (L1)–(L2) is separated from both. The large canonical discrepancy does **not** disappear with this loss of normalized resonance. The largest dimension here occurs at \(R=199\), \(N\simeq7.43586\cdot10^{75}\). At this size replacing the average by the bare-generator phases for m of order N using an error \(O(NRt^2)\) is meaningless.

## 2. An exact decomposition retaining every clock residue

The raw finite Weyl conventions and their Egorov covariance are odd-sector (2.1)–(2.4),(10.1). Write \(M=M_N,\ A=A_N,\ U=e^{itA}M,\ \mathrm{tr}=\mathrm{Tr}/N,\ L=6/5\). The Weyl coefficient norm of A is \(\le593/500<L\). By the scalar bare return, \(M^R=\rho I\), \(|\rho|=1\); let \(\omega_\ell\) denote the R roots of \(\rho\) and \(P_\ell\) their bare projections. The twirl \(Q=R^{-1}\sum_{j<R}M^jAM^{-j}\) restricts on each to \(P_\ell A P_\ell\). We prove below that every \(a_\ell=\mathrm{tr}\,P_\ell\) satisfies
\[
           |R a_\ell-1|\le R\gamma<10^{-17},
 \qquad \gamma=\max_{0<j<R}|\mathrm{tr}\,M^j|.
 \tag{L4}
\]

The following slab comparison uses only \(R\ge107,\ Rt<.015\). The roots are separated by \(d=2\sin(\pi/R)>6/R\). Along \(U(s)=e^{isA}M,\ 0\le s\le t\), every eigenvalue is within chord distance \(Lt\) of a bare root by normality and the resolvent bound. The discs stay separated, so each contains the original rank by continuity of the spectral projections. At \(s=t\), write every eigenvalue in disc \(\ell\) as
\[
                    \omega_\ell e^{it\sqrt v\,\widetilde X}.
\]
Use the small real angle with absolute value \(\le2Lt\). The shifts are the exact ones, not first-order replacements. Equivalently the Hermitian Floquet generator is \((iRt)^{-1}\log(\bar\rho U^R)\) on the principal branch, and its eigenvalues are \(\sqrt v\,\widetilde X\). Within each disc order these values and the bare eigenvalues \(\sqrt v X\) of \(Q|_{P_\ell}\) increasingly. Then
\[
      |\widetilde X-X|\le e_*:=.53Rt/\sqrt v .
 \tag{L5}
\]
Here is a direct proof uniform in the dimension and all multiplicities. For the perturbed projection \(\widetilde P\), \(P=P_\ell\), \(\omega=\omega_\ell\),
\[
 \|(I-P)\widetilde P\|\le 2Lt/d\le e:=.4Rt
\]
by applying \(M-\omega\) to that subspace. Choose an isometry \(J:P\mathcal H\to\widetilde P\mathcal H\) onto the disc with \(C=PJ\) positive on \(P\mathcal H\), by polar decomposition; \(\|I-C\|\le e^2\). Let \(\bar\omega UJ=J e^{itH}\) in this basis with \(\|H\|\le2L\). Then
\[
 C(e^{itH}-I)/(it)=P((e^{itA}-I)/(it))\bar\omega M J .
\]
Subtract \(PAP C\), noting \(P\bar\omega M J=C\). The integral Taylor formula gives \(\|CH-PAP C\|\le(5/2)tL^2+Le\). Thus
\(\|H-PAP\|\le(5/2)tL^2+Le+3Le^2<.53Rt\), proving (L5) by the Hermitian min-max principle. Importantly we use (L5) only for **positive spectral concentration**, never multiplied by m in a clock phase.

Let \(\widetilde\mu_\ell\) be the probability distribution of the exact shifts \(\widetilde X\) in disc \(\ell\), and set \(f_\ell(x)=|\int e^{icx z}\,d\widetilde\mu_\ell(z)|^2\). Then
\[
 \begin{split}
 E_R &=R\sum_\ell a_\ell^2\int_1^2 f_\ell(x)\,dx+\mathcal E_1,\\
 \frac RN\Delta &=R\sum_\ell a_\ell^2\int_0^2 w(x)f_\ell(x)\,dx+\mathcal E_2,\qquad
 |\mathcal E_i|\le 10 R^2/N .
 \end{split}
 \tag{L6}
\]
Expand all ordered pairs in the exact trace. For different discs the chord between the two eigenvalues exceeds \(5/R\), so **any** consecutive partial sum of that phase is at most \(2R/5\) in modulus; the same holds with the nonincreasing weight \(0\le w\le1\) from raw_clock_literal_canonical_pair. This gives an overall error \(\le 2R^2/(5N)\), including the prefactor R. Within a disc the angle difference u is at most \(4Lt<1\). Uniformly for each integer k,
\[
 \left|\frac1N\sum_{m=1}^{k} e^{imu}-\int_0^{k/N} e^{iNux}\,dx\right|\le 2/N\quad(k\ge0).
\]
Indeed factor \(e^{iku}-1\) and use \(|(1-e^{-iu})^{-1}-(iu)^{-1}|\le1\) by the second-order Taylor bound and \(|1-e^{-iu}|\ge |u|/2\); use continuity at zero. At an arbitrary endpoint this costs at most \(3/N\). Now subtract endpoints for the first line or apply integration by parts with w for the second. The CUE subtraction costs at most \(2R/N\) after scaling. This proves (L6), with errors independent of the size of c. The discarded terms in (L6) are **between different bare spectral discs**, not between different clock residues; all residues enter the diagonal measures.

## 3. Exact short moments and a uniform concentration bound

The companion integer replay proves
\[
 \mathrm{tr}\,Q=0,\quad \mathrm{tr}\,Q^2=v,\quad
 |\mathrm{tr}\,Q^3|<.011 v^{3/2},\quad \mathrm{tr}\,Q^4<3.07 v^2.
 \tag{L7}
\]
Here are the details allowing the finite proof to be checked without any large matrices. At each \(j\) the gcd of the two Smith factors of \(S^j-I\) with odd N is the same \(g_j=\gcd(N,a_j-1,b_j)\) for both factors. Indeed for an odd prime dividing \(a_j-1\), its valuation there is twice its valuation in \(b_j\), by \((a_j-1)(a_j+1)=2b_j^2\). The same argument works with \(S^j+I\), switching signs. Thus the kernels mod N are the vectors both of whose coordinates are divisible by \(N/g_j\), with \(a_j+1\) used for the plus case. This follows also by unimodular changes of coordinates in Smith reduction. As in raw_clock_literal_bands, \(|\mathrm{tr}\,M^j|=g_j/N\) and \(|\mathrm{tr}\,T(w')M^j|\le g_j/N\) for every Weyl label \(w'\). For fixed labels \(j\) can be replaced by \(\gcd(j,R)\) by Bézout. Hence \(\gamma\) is computed on proper divisors of R, and (L4) follows by the R-term Fourier formula for \(P_\ell\).

The exact raw symbol is grouped first into its 30 surviving nonzero S-orbits, all of length R, so
\(Q=R^{-1}\sum_u c_u\sum_{j=0}^{R-1}T(S^ju)\).
The squared moduli give v by orthogonality. To verify the remaining two bounds, consider triples \(u,w',j\) with mass \(|c_u||c_{w'}|\) and output \(y=u+S^jw'\). As in raw_clock_literal_bands_independent_audit, summing the masses on any output orbit O of length d gives \(B_O\); by common rotation its individual \(Q^2\) coefficients have modulus at most \(B_O/(R d)\). Instead of enumerating O one may group outputs by the coarser invariant
\[
             D(y)=(y_1^2-2y_2^2\bmod N,\ \gcd(N,y_1,y_2)),
\]
with total \(B_D\). Every orbit in this group has the same length d and same self-antipodal status by the Smith rule just proved: writing \(g=\gcd(N,y_1,y_2)\), its period is the least divisor \(j\mid R\) with \(N/g\mid g_j\), and the negative lies on the orbit precisely for zero or for even d with \(S^{d/2}y=-y\). In the latter test use the plus Smith rule. If not self-antipodal, orbits occur as distinct opposite pairs of equal mass, because the absolute input coefficients are opposite-symmetric and changing orbit representatives does not affect the aggregate relative-lag counts. Thus
\[
 \mathrm{tr}\,Q^4\le R^{-2}\sum_D B_D^2/d'_D,\qquad
 |\mathrm{tr}\,Q^3|\le R^{-2}\sum_u |c_u| B_{D(u)},
\]
where \(d'_D=d\) on self-antipodal groups and \(2d\) otherwise. Indeed in the first estimate use \(\sum_{O\subset D} B_O^2\le B_D^2/2\) for opposite pairs; in the second only output orbits meeting the support of Q can contribute, and all those have length R. The replay rounds magnitudes up by integer square root on the grid \(1/(4000\cdot10^8)\); the rounding respects the antipodal symmetry. A total of 1,699,885 invariant classes are checked.

Within **each** bare slab the moments of X up to order four differ from \(\mathrm{tr}\,(Q/\sqrt v)^j\) by less than \(10^{-6}\). Indeed the nontrivial terms in the Fourier formula for \(P_\ell\) cost at most \(R\gamma(L/\sqrt v)^j\) before division by \(Ra_\ell\), and \((L/\sqrt v)<200\); use (L4) and \(|\mathrm{tr}\,(Q/\sqrt v)^j|\le(L/\sqrt v)^j\). This includes the slight mass normalization. Consequently, for every real y,
\[
 \mathbb E (X-y)^2\ge .9999(1+y^2),\qquad
 \mathbb E (X-y)^4\le 3.1(1+y^2)^2.
 \tag{L8}
\]
For example the latter follows from \(3.071+.048|y|+6.001y^2+.0004|y|^3+y^4\) and \(2|y|\le1+y^2\). Expectations here and below are within a single slab. Apply Markov to \((1-(X-y)^2/(3.1(1+y^2)))^2\). For \(0\le u<1\) this gives
\[
 \Pr\{|X-y|\le u\}\le p(u):=
       \frac{1-.9998/3.1}{(1-u^2/3.1)^2}.
 \tag{L9}
\]

## 4. Loss in the full raw and weighted bands

For two independent exact shifts in the same slab write \(Z=\widetilde X-\widetilde X'\). The two integrals in (L6), the second divided by \(J_0\), are expectations of real kernels at Z bounded above by
\[
 \min(1,3/(c|Z|)).
\]
For the first this follows by integrating \(\cos(cx Z)\); for the second use bounded variation and \(w(0)/J_0<3\), by \(w(0)\le(\|\phi\|_\infty/(2I))^2<.18\), \(I>.44,\ \|\phi\|_\infty<.37,\ J_0>.0609\), as certified in the canonical pair calculation. The ratio is interpreted by continuity at zero. For every interval length \(\delta>0\),
\[
 \min(1,3/(c|z|))\le(1-|z|/\delta)_+ +3/(c\delta).
\]
For \(3/c\le |z|\le\delta\) this reduces to \((|z|-3/c)(\delta-|z|)\ge0\); the other cases are immediate. The triangular term is the probability that two real points fall in the same bin of a uniformly shifted grid of spacing \(\delta\). Every bin has mass at most \(p(\delta/2+e_*)\) by (L5),(L9). If this is bounded by \(p_0\in[1/2,1]\), the collision probability is at most \(p_0^2+(1-p_0)^2\): use the largest bin and its complement if it exceeds \(1/2\), or the bound \(1/2\) otherwise.

In the last row of (L1) the exact replay gives \(c>1400\), \(e_*<.18\), and either \(e_*<.01\) or \(c>10^6\). In the first case take \(\delta=.3,\ p_0=.69>p(.16)\). Otherwise take \(\delta=.02,\ p_0=.695>p(.19)\). In both cases \(p_0^2+(1-p_0)^2+3/(c\delta)<.5799\). Applying (L4),(L6) proves the stated .58 bounds.

For the other four periods \(e_*<10^{-10}\). By (L5),(L7) and the bare conditional moments, the true single-slab first through fourth moments have absolute mean \(<.0001\), second moment within \(.0001\) of 1, absolute third moment \(<.012\), and fourth moment \(<3.071\). For instance \(|X|\le L/\sqrt v<30\) in these four cases, so the fourth moment perturbation is \(\le4\cdot31^3\cdot10^{-10}\). Thus \(\mathbb E Z^2>1.999,\ \mathbb E Z^4<12.2\). Write \(S(y)=\int_1^2\cos(x y)\,dx\). Then
\[
 1-S(y)\ge\tfrac12\min(y^2,1).
\]
For \(0\le y\le1\) integrate the global fourth-order Taylor upper of cosine. For \(1\le y\le\pi\) use \(S(y)=2\sin(y/2)\cos(3y/2)/y\), in which the positive cosine is at most \(\cos(3/2)<1/2\). For \(\pi\le y\le4\), \(\sin(2y)-\sin y\le1+y-\pi\le y/2\), and for \(y\ge4\) use \(2/y\). Set \(P(z)=z^2/3-z^4/36\le1\). Therefore \(1-S(cz)\ge P(z)/2\) if \(c\ge1\), and \(\ge7P(z)/8\) if \(c\ge16\): for \(|z|\ge1\) in the second case use \(2/(c|z|)\), otherwise \(P(z)\le z^2/3\). The replay gives \(c>1\) at 107 and \(c>16\) at 109,110,112. Taking expectations and applying (L4),(L6) proves (L1).

## 5. A positive lower bound without a long-time approximation

For the canonical weight the inter-slab terms need not be subtracted at their crude absolute error. The Fourier transform of w is nonnegative: it is a positive constant times the convolution of two squares of the real Fourier transform of \(\phi\). For any real angle u, Poisson summation gives
\[
 \frac1{2N}\sum_{m\in\mathbb Z}w(m/N)e^{imu}
 =\frac12\sum_{j\in\mathbb Z}\widehat w(Nj-Nu/(2\pi))
 \ge \int_0^2 w(x)\cos(Nu x)\,dx\ge0.
\]
Apply this to all ordered eigenvalue pairs, discard the nonnegative cross-disc terms and retain the displayed integral on each common disc. The omitted zero clock costs exactly \(Rw(0)/(2N)\); the positive CUE reference costs at most \(RJ_0/N\) after scaling since w is decreasing. Hence
\[
 \frac RN\Delta\ge R\sum_\ell a_\ell^2\int_0^2w(x)f_\ell(x)\,dx
                  -(.09+.061)R/N .
\]
By (L5),(L7) the second moment of the actual normalized shift is at most \((\sqrt{1.000001}+.18)^2<1.4\). The cosine lower \(1-y^2/2\) gives \(f_\ell(s/c)\ge1-1.4s^2\). Since \(c\ge1\), restrict the integral to \(x\le2/c\), put \(s=cx\) and first use \(w(s/c)\ge w(s)\) against the **nonnegative** \(f_\ell\). This yields
\[
 \int_0^2 w(x) f_\ell(x)\,dx\ge (J_0-1.4J_2)/c > (.0609-1.4\cdot .011)/c .
\]
Now \(R\sum a_\ell^2\ge1,\ cR/N=Rt\sqrt v<.00075\) by the replay. This proves (L3). The proof isolates a finite loss of resonance together with a surviving canonical defect, without inferring asymptotic growth, asymptotic vanishing, or any spectral spacing law.
