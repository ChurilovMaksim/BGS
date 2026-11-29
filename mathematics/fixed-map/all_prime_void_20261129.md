# A unit-spacing void test across prime dimensions and toral kicks

Let \(p\ge10^{16}\) be any prime, split or inert for \(\sqrt2\). Use the original quantization with real \(|\tau|\le p^{-7/4}\) and one uniform origin. Write \(C_1\) for the forward count in a window of one mean spacing. Then
\[
\begin{array}{ll}
\Pr(C_1=0)<0.043,& \text{if the inert Pell order is maximal},\\
\Pr(C_1=0)>0.304,& \text{in every other case}.
\end{array}
\]
Both same-dimensional Haar CUE and Sine₂ have \(\Pr(C_1=0)\in(0.094,0.212)\). Thus the same bounded local observable, with a gap strictly greater than \(0.05\) in absolute value, separates all these primes. The prescribed weighted pair statistic at split primes is also above its CUE value by more than \(0.032\). Together with the prior inert results the prescribed pair statistic is separated for all large primes in this coupling window. At the literal \(\tau=10^{-80}\) this covers all primes \(10^{16}\le p\le10^{320/7}\). The unbounded-dimension claim concerns a varying coupling. [Model](fixed_map_path_model.md); [inert comparison and weight calibration](inert_band_two_20261129.md).

## The short-period branch includes all split primes

When 2 is a square mod \(p\), choose \(s^2=2\). The cat diagonalizes with reciprocal eigenvalues \(3+2s=(1+s)^2\) and \(3-2s\). Thus their common order \(r\) divides \((p-1)/2\). In the inert nonmaximal case \(r\le(p+1)/3\), so all nonmaximal or split dimensions satisfy \(r\le(p+1)/2\). The literal nonzero labels have unit norm because their nonzero integer norms have magnitude at most 162. In the split ring this means both eigen-coordinates are nonzero, so every input label still has full orbit length \(r\). This is the only orbit hypothesis needed for the crude cohomological Duhamel comparison. Exact Weyl covariance makes \(M^r=\rho I\). With \(t=p\tau\) and \(C=6/5\), telescoping the conjugated one-step norm estimate gives
\[
L:=\|\rho^{-1}U^r-I\|_2
\le C|t|\sqrt r+C^2t^2(2r^{3/2}/\sqrt{12}+r).
\]
Here the 2-norm is normalized Hilbert–Schmidt. If \(r\le(p+1)/2\) then \(L<0.295\): the leading quadratic constant is \(2C^2/(2^{3/2}\sqrt{12})<0.294\), the linear term is below \(0.000121\) at \(p\ge10^{16}\), and the remaining quadratic term is below \(1.5\cdot10^{-8}\). Therefore \(|\operatorname{tr}_p U^r|>1-0.295^2/2\).

All split primes have \(r/p<1/2\). For the inert nonmaximal branch \(r/p\le(p+1)/(3p)<1/2\). With the origin in turns \(u\), the centered count for an interval of turn length \(1/p\) has Fourier coefficient of modulus
\(p^{-1}|\operatorname{Tr}U^r|\,|\sin(\pi r/p)/(\pi r/p)|\) at frequency \(r\): integrate each translated arc indicator against the Fourier character. Since the expected count is one and the count is integer-valued, \(2\Pr(C_1=0)=\mathbb E|C_1-1|\). Bounding the Fourier coefficient by that mean absolute deviation yields
\[
\Pr(C_1=0)>\tfrac12(1-0.295^2/2)\frac{2}{\pi}
>\tfrac12(1-0.295^2/2)\frac7{11}>0.304 .
\]
The single return also contributes more than \(0.05773838(1-0.295^2/2)^2\) to the prescribed weighted band statistic, by \(w(r/p)\ge w(1/2)>0.05773838\) and the certified weight enclosure. The weight is decreasing on the
positive half of its support because the convolution of two symmetric
decreasing nonnegative functions is symmetric decreasing (decompose
both functions into positive mixtures of centered interval indicators). Subtract the upper Haar reference \(0.0206353+5/p\) to obtain \(>0.032\). Even the weaker previously certified \(w(1/2)>0.02888183\) gives \(>0.0057\). [Cohomological comparison below](#uniform-kicked-comparison).

In the inert maximal branch the bare clock has one missing site, so its length-one void has probability \(<1/p\). The published-style grid RMS estimate \(<0.02147\) implies total circular displacement \(<0.02147\) in turns: Cauchy–Schwarz multiplies the grid RMS by \(\sqrt{p/r}\le1\) after summing displacements and converting grid sites to turns. The unfolded mean displacement equals this sum of turn distances. For each phase pair the membership disagreement set has size at most twice that pair's turn distance. Thus the physical void is \(<1/p+2(0.02147)<0.043\).

## A reference certificate common to finite Haar and Sine₂

Write \(A_j=\mathbb E\binom{C_1}{j}\). The integer Bonferroni inequalities imply \(A_2-A_3\le\Pr(C_1=0)\le A_2\), since the mean is one. The pair intensity is \(1-|K(s)|^2\), for \(K(s)=\sin(\pi s)/(\pi s)\) in Sine₂ and modulus \(|\sin(\pi s)/(p\sin(\pi s/p))|\) in unfolded finite CUE. Thus \(A_2=\int_0^1(1-s)(1-|K(s)|^2)ds\). For \(s\in[1/4,1/2]\), \(|K(s)|^2<0.82\); for \(s\in[1/2,1]\), it is \(<0.41\). For the finite correction use \(1/[p\sin(\pi s/p)]\le (1+10^{-5})/(\pi s)\) at \(p\ge1000\), and the monotonicity of the sinc on \([0,1]\) gives the same numerical bounds by \(\pi^2>9.8\). Consequently \(A_2>0.18(5/32)+0.59(1/8)=0.101875\).

For a triple the intensity is a Gram determinant of the centered unit vectors \(v(x)\) of phases over the occupied frequency band. For the sine kernel the frequency measure is uniform on \([-1/2,1/2]\), and finite \(p\) uses the midpoints of the \(p\) equal bins. Jensen on each bin gives \(\|v'\|^2\le\pi^2/3\) and \(\|v''\|^2\le\pi^4/5\) in either case. Newton divided differences and Gram–Hadamard bound the intensity by \((\pi^6/60)\prod_{i<j}(x_i-x_j)^2\). In detail, transform columns to the zeroth, first and second divided differences. Multilinearity produces the Vandermonde factor, and the derivative integral formulas bound their norms by \(1,\sup\|v'\|,\sup\|v''\|/2\). The integral of the squared Vandermonde on the unit cube is \(3!\det[(i+j+1)^{-1}]_{i,j=0}^2=1/360\). Hence \(A_3\le \pi^6/129600<1000/129600\). This proves the lower void bound. For the upper bound, on \(0\le s\le1/2\) both kernels have \(|K(s)|^2\ge1-(10/3)s^2\), by \(\sin x/x\ge1-x^2/6\) and \(\pi^2<10\). Integrating over that segment gives \(A_2\le1/8+25/288<0.212\). [Finite unitary reference and local Fourier projection](https://statistics.berkeley.edu/sites/default/files/tech-reports/577.pdf)

## A class of exact Weyl quantizations

Let \(S\in{\rm SL}_2(\mathbb Z)\) be hyperbolic, and let \(p\ge10^{16}\) be any odd prime with \(p\nmid(\operatorname{tr}S)^2-4\). Let \(M_p\) be an exact periodic-Weyl quantization, so \(M_pT(v)M_p^{-1}=T(Sv)\) on the \(p^2\) Weyl labels. Let \(A_p\) be any Hermitian kick, with its scalar part removed, and put \(C_p=\sum_{v\ne0}|c_v|\) in its periodic Weyl expansion. This includes any fixed real symbol with absolutely summable Fourier coefficients, with \(C_p\) then uniformly bounded by the absolute Fourier mass. Aliases modulo \(p\) only decrease the mass bound, and zero-label aliases change the kick by a scalar phase. Let \(U_p=e^{ip\tau A_p}M_p\). If
\[
 C_p|\tau|\le \tfrac14 p^{-7/4},
\]
then the one-spacing void probability at a uniform origin is **below \(0.019\) at maximal order and above \(0.318\) at nonmaximal order**. The same-dimensional Haar CUE and Sine₂ probabilities lie in \((0.094,0.212)\). This is a bounded microscopic obstruction across a class of deterministic kicked maps. The theorem is a shrinking-coupling result and does not decide any fixed nonzero coupling's limit. The Sine₂ comparison is specifically the unitary spectral class. The theorem does not assign a symmetry class to a kick. [Exact Weyl setting](https://people.math.wisc.edu/~sgurevich/Selecta.pdf); [Hecke spectral context](https://arxiv.org/abs/chao-dyn/9901031).

## The bare spectrum at prime dimensions

If \(r\) is the order of \(S\bmod p\), the two eigenvalues over the splitting field are \(\lambda,\lambda^{-1}\) with order \(r\). Thus every nonzero Weyl label has orbit length \(r\), and \(S^n-I\) is invertible when \(r\nmid n\). Here \(r\mid p-1\) over a split prime and \(r\mid p+1\) over an inert prime. Exact Egorov identifies conjugation by \(M_p^n\) with a permutation of the Weyl basis, so \(|\operatorname{Tr}M_p^n|^2=1\) off \(r\mathbb Z\) and \(p^2\) on it. Also \(M_p^r\) is a scalar \(\rho I\) by Weyl irreducibility.

In either maximal-order case \(r=p\pm1\). Fourier orthogonality on the rotated \(r\)-grid gives \(\sum m_i^2=(p^2+r-1)/r\), where \(\sum m_i=p\) are the phase multiplicities. Hence \(\sum(m_i-1)^2=1\). The bare grid has exactly one vacancy when \(r=p+1\), or one double occupancy when \(r=p-1\). Its one-spacing void probability is at most \(1/p\). In the latter case all \(r\) gaps between distinct grid sites contribute \(p/r-1\) unfolded units, giving exactly \(1/p\). In the former case only the double-length gap contributes. At nonmaximal order \(r\le(p+1)/2\).

## Uniform kicked comparison

Put \(t=p\tau\), \(A_j=M^j A_p M^{-j}\), \(\bar A=r^{-1}\sum_jA_j\), and \(G=\sum_{j=0}^{r-1}(r-1-2j)A_j/(2r)\). Each individual label's orbit is orthonormal in normalized Hilbert–Schmidt norm. Triangle over input labels gives
\[
 \|\bar A\|_2\le C_p/\sqrt r,\quad
 \|G\|_2\le C_p\sqrt{r/12},\quad
 \|A_p\|_{\rm op},\|\bar A\|_{\rm op}\le C_p.
\]
The coboundary identity \(G-MGM^{-1}=A-\bar A\) and the Duhamel comparison for two exponentials, applied twice, give
\[
 \|e^{-itG}Ue^{itG}-M\|_2
 \le C_p|t|/\sqrt r+C_p^2t^2(2\sqrt{r/12}+1).
\]
The two commutators are \([-G,A]\) and \([A-G,\bar A]\), whose sum of normalized Hilbert–Schmidt norms is bounded by \(4C_p\|G\|_2+2C_p^2\). This proves the displayed inequality and applies for both split and nonsplit semisimple primes. [Duhamel and spectral matching](eleven_power_clock_20261129.md#grid-displacement-from-the-original-kick).

At maximal order the normal-matrix matching and chord bound imply that the unfolded RMS is at most \(p/4\) times the right side. With \(C_p|t|\le p^{-3/4}/4\), the linear term is below \(0.00000626\), the leading quadratic term below \(0.009024\), and the remainder below \(2\cdot10^{-10}\). Thus RMS is below \(0.0091\), and the interval membership union bound gives void probability below \(1/p+2(0.0091)<0.019\).

At nonmaximal order, telescope the \(r\)-th power. Its distance from the return scalar is at most
\[
 \|\rho^{-1}U^r-I\|_2
 \le \tfrac14 p^{-3/4}\sqrt r+\tfrac1{16}p^{-3/2}(2r^{3/2}/\sqrt{12}+r)<0.013.
\]
The main quadratic bound is less than \(0.01276\), the linear term less than \(0.000025\), and the remaining term less than \(10^{-9}\). Thus the normalized return trace has modulus greater than \(1-0.013^2/2\). Its frequency-\(r\) count Fourier coefficient has modulus at least this return times \(\operatorname{sinc}(\pi r/p)\) with the convention \(\operatorname{sinc}(x)=\sin(x)/x\). For \(r/p\le1/2+1/(2p)\), the sinc is at least \(7/11-(11/7)10^{-5}\). This follows by differentiating \(\int_0^1\cos(\pi xt)\,dt\), giving derivative at most \(\pi/2\), and using \(2/\pi>7/11\). The mean count is one, so \(2\Pr(C_1=0)=\mathbb E|C_1-1|\) is at least the modulus of that Fourier coefficient. This gives the claimed bound above \(0.318\).

The same mechanism therefore explains a nonuniform crossover from bare arithmetic behavior in a whole class. In the specific BGS map the sharper constants extend from \(C_p|\tau|\le p^{-7/4}/4\) to the full \(|\tau|\le p^{-7/4}\) envelope and prove the all-prime finite claim at \(\tau=10^{-80}\).

## Consequence for the crossover

For fixed small nonzero \(\tau\), suppose there is an onset dimension
\(N_{0.05}(\tau)\) beyond which all odd sizes are within 0.05 of the
Sine₂ unit void. The original-model theorem implies
\[
 \liminf_{\tau\to0,\,\tau\ne0}|\tau|^{4/7}N_{0.05}(\tau)\ge1
\]
if a nonexistent onset is assigned \(+\infty\). Indeed a prime
\(p\le |\tau|^{-4/7}\) still fails the tolerance when it is large enough,
and the largest prime below that ceiling is asymptotic to the ceiling by
the prime number theorem. The quantified generic version gives the
same lower scale with coefficient \((4C)^{-4/7}\) if \(C_p\le C\) uniformly for some \(C>0\).
This lower bound neither proves a finite onset nor makes the exponent
optimal. The void indicator is continuous in law at the reference
process, because its interval endpoints almost surely contain no points.

The [exact rational replay](../../computations/verification/all_prime_void_replay.py)
checks the numerical margins, with the previously audited prescribed
bump calibration. The [Lean bounds](../../formalization/Bgs/AllPrimeVoidRounding.lean)
check selected terminal rational comparisons. Neither verifies the
semisimple classification, analytic transport or a spectral limit.
