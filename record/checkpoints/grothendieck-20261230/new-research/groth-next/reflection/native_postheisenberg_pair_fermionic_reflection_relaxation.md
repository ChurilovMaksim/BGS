# A uniform spectral gap on the exact post-Heisenberg two-particle/two-hole observable, and sharp reflection relaxation

This is a universal finite circular result, applicable to the unchanged spectrum of the literal odd-dimensional native operator. The reflection steps below are **auxiliary**, not the physical deterministic evolution. We do not assume rank-one stationarity of the pin, or substitute this chain for the actual BGS model.

Let N=2h+1, S_N={-h,...,h}. For a fixed continuous real weight w compactly supported in (1,∞), set
\[
V_{N,w}(U)=N^{-2}\sum_{m\ge1}w(m/N)|\operatorname{Tr}U^m|^2,\qquad
v_{N,w}=N^{-1}\sum_m w(m/N).
\]
Let c>0 be fixed. Independently at each step, choose v Haar on the complex unit sphere and a phase r in (0,2π) with normalized density proportional to |1-e^{ir}|^{N-1} exp(-c N r). Multiply by the unitary reflection I+(e^{ir}-1)vv*. Write T for the resulting Markov operator on class functions; Haar on U(N) is stationary. This tilted reflection law and its character eigenvalues are prior work: Metcalfe–O'Connell–Warren, *Interlaced processes on the circle*, Ann. Inst. H. Poincaré Probab. Stat. 45(4) (2009), 1165–1184, DOI 10.1214/08-AIHP305, §5 Eq. (23), printed p.1180 (PDF p.16), kernel normalization p.1181 (PDF p.17); proof of Proposition 2.1, printed p.1183 (PDF p.19). Their q=e^{-cN}; divide the character eigenvalue formula in that proof by its trivial-character value to obtain (1) below. Our result is the exact native-observable two-particle/two-hole expansion, its antisymmetric coefficients, gap, sharp relaxation law and uniform linear-order threshold.

## 1. Exact diagonalization of the whole signed observable

For a strictly increasing set M of N integers let
\[
\chi_M(U)=\frac{\det(e^{i\mu_j\theta_k})_{\mu_j\in M}}{\det(e^{is_j\theta_k})_{s_j\in S_N}},\qquad e^{i\theta_k}\in\operatorname{spec}U.
\]
The quotient extends continuously to repeated roots as the irreducible character whose dominant weight is the correspondingly ordered M minus the Weyl shift. The characters are orthonormal in Haar L². From the cited tilted reflection formula, with the normalization fixed by T1=1, precisely
\[
T\chi_M= r_M\chi_M,\qquad
 r_M=\prod_{s\in S_N}(cN-is)\big/\prod_{\mu\in M}(cN-i\mu).                 \tag{1}
\]
Here conjugating the chosen convention merely conjugates the spectral multiplier and does not affect the gap or relaxation statements. In particular T is normal on Haar L².

For a<b in S_N and integer u>h, put v=a+b-u and keep only v<-h. Set
\[
M_{a,b,u}=(S_N\setminus\{a,b\})\cup\{u,v\},\qquad
D_{a,b,u}=w((u-a)/N)-w((u-b)/N),
\]
and let ε_{a,b} be the sign of the permutation sorting the increasing row list S_N after replacing in its original slots a→u and b→v. It is independent of u at a retained state. Then
\[
F_{N,w}:=V_{N,w}-v_{N,w}
=N^{-2}\sum_{a<b,u>h,v<-h} \epsilon_{a,b}D_{a,b,u}\chi_{M_{a,b,u}}.        \tag{2}
\]
Weights are zero outside their prescribed support; the sum is finite. There is NO additional sector and no approximation, even with repeated eigenangles. The two possible assignments to the holes have opposite signs. The characters in (2) are distinct.

Proof: multiplication of an alternant by p_m=Σ_k e^{imθ_k} is exactly the sum of determinants obtained by shifting each one row momentum by m, by the Leibniz formula. For m>N, every m-shift of an original sea momentum leaves the sea. Apply p_{-m} next. Shifting that same row back gives N copies of the original determinant. Shifting any different original row down by m gives exactly two holes and two exterior momenta. For fixed unordered holes a<b and exterior momenta u,v, total momentum preservation forces u+v=a+b. The possibilities are a→u,b→v with m=u-a, or b→u,a→v with m=u-b, and interchanging the two new rows reverses the determinant sign. If one of the m values falls outside the support its weight is zero. No shift producing a one-hole final state is possible by total momentum. This proves (2) on distinct eigenangles, then by continuity on all spectra. The constant term is v_{N,w}, the exact Haar mean for post-Heisenberg clocks. Equivalently this follows directly by orthogonality, without assuming any CUE form-factor identity.

## 2. Uniform gap, exact relaxation and a finite signed Poisson equation

If support lies in [1+δ,B] with δ>0, every retained state in (2) has |u|,|v|≥(1/2+δ)N, since at least one of its two assignments has m/N≥1+δ. Thus
\[
|r_{M_{a,b,u}}|
=\frac{|cN-ia|\,|cN-ib|}{|cN-iu|\,|cN-iv|}
\le \kappa_{c,δ}:=\frac{c^2+1/4}{c^2+(1/2+δ)^2}<1.                    \tag{3}
\]
It follows from exact orthogonality, for every integer k≥0,
\[
\|T^kF_{N,w}\|_{L^2(\mathrm{Haar})}^2
=N^{-4}\sum_{a<b,u>h,v<-h}|D_{a,b,u}|^2|r_{M_{a,b,u}}|^{2k}.           \tag{4}
\]
The entire canonical weighted pair discrepancy is in a uniformly gapped exact sector; the slow global reflection modes do not enter. This is specific to the post-Heisenberg two-shore balanced observable, not a gap on all class functions. The centered observable has only O_B(N³) coefficients of order N^-2, so the Haar variance is O_w(1/N). Also the exact solution to (I-T)G=F on this sector has the same signed coefficients divided by 1-r_M. Its Haar norm is at most (1-κ)^-1 ||F||₂. This character solution is valid pointwise for all U because the sums are finite. A genuine sufficient pin criterion is therefore G(U_N)-E[G(RU_N)]→0 for these particular auxiliary reflections, not merely invariance of V itself under one step. Neither that criterion nor native approximate reflection stationarity is established.

For a fixed k and continuous w, the ordinary Riemann sum in (4) gives
\[
\lim_{N\to\infty} N\|T^kF_{N,w}\|_2^2
=\int_{-1/2<a<b<1/2}\int_{\mathbb R}
 |w(u-a)-w(u-b)|^2
 \left(\frac{(c^2+a^2)(c^2+b^2)}{(c^2+u^2)(c^2+(a+b-u)^2)}\right)^k
 \,du\,da\,db.                                                        \tag{5}
\]
Only u>1/2, a+b-u<-1/2 contribute because support is above 1. At k=0 the right side is equivalently ∫_0^1(1-d)∫|w(t)-w(t-d)|² dt dd. In particular overlapping assignments are combined *before squaring*; treating them as independently phased misses the subtraction.

## 3. Sharp canonical edge for a diverging sublinear number of reflection steps

Now use the actual w(t)=16(1-4|t-3/2|)_+². Put
\[
 A=c^2+1/4,\quad B_0=c^2+9/16,\quad
 \kappa=A/B_0,\quad \alpha=A^{-1}+\tfrac32 B_0^{-1},\quad \beta=3B_0^{-1}.
\]
For ANY integer k=k_N→∞ with k=o(N),
\[
\boxed{\ 
 N\|T^{k} F_{N,w}\|_2^2
 =(1+o(1))\,\frac{1572864}{\alpha^2\beta^5}\,k^{-7}\kappa^{2k}.\ }        \tag{6}
\]
This gives the exact decay edge as well as a strict gap. The canonical edge is attained only as a→-1/2,b→1/2,u→3/4,v→-3/4, w argument →5/4 from the right. To see uniqueness, use the numerator bound A² and denominator bound B_0² from support; simultaneous equality requires |a|=|b|=1/2, |u|=|v|=3/4 and ordered holes. The second w argument there is 1/4, so vanishes in a neighborhood. With a=-1/2+x,b=1/2-y,m=u-a=5/4+s, x,y,s≥0, the retained weight difference is exactly 256s² sufficiently near that corner. The logarithm of the squared multiplier is
\[
2\log\kappa-\alpha(x+y)-\beta s+O_c((x+y+s)^2).
\]
This follows by direct derivative of log(c²+z²); derivatives in x and y are -α, in s -β. In a sufficiently small fixed neighborhood its excess over 2 log κ is bounded above by -c_1(x+y+s) for a c_1>0. The complement of that neighborhood in the compact nonzero-weight domain has a strict smaller maximum, including its boundary. Thus after scaling x,y,s by k, the summand normalized by κ^{2k} is dominated by a constant times S⁴ exp[-c_1(X+Y+S)] and converges on every compact subbox to 65536 S⁴ exp[-α(X+Y)-βS]. On the scaled grid (mesh k/N→0), lower endpoints x,y are k/(2N) and s has a translated mesh offset <k/N, all tending to zero. The compact uniform Taylor expansion controls Riemann sums; a product geometric bound controls tails uniformly for mesh ≤1 (sum of mesh times exp(-c t) t^j beyond R bounded by C_j(1+R^j)e^{-cR/2}). Outside the fixed corner the bound is exp(-c_2 k), which remains negligible against k^-7 after multiplying by the at most O(N³) grid count and the normalized N^-3 summation; no relation stronger than k=o(N) is needed. The limiting product integral is 65536/(α²)·4!/β⁵=1572864/(α²β⁵). This proves (6), without replacing a deterministic native spectrum by Haar. For the sequential limit N→∞ then k→∞ the same argument applies directly to (5).

## 4. Uniform pointwise pair equilibration after linear-order rank-one steps

For any compact weight as in §2 there is C_{c,w}>0 such that
\[
\sup_{U\in U(N)} |T^k V_{N,w}(U)-v_{N,w}|
\le C_w N\exp(C_w N)\kappa_{c,δ}^k.                                \tag{7}
\]
For simple spectra with discriminant deficit E_N=N log N-log|Disc|, the factor exp(C_w N) can also be replaced by exp(E_N/2). Indeed Hadamard gives the latter quotient bound for every character in (2), and continuity extends the dimension bound below to repeated spectra. For the uniform bound use |χ_M(U)|≤dim M=Δ(M)/Δ(S_N) from its unitary irreducible representation. All surviving momenta have magnitude ≤(B+1)N. The quotient cancels every retained-retained factor and leaves only the N-2 factors involving each replacement, and their mutual factor. The numerator is at most [2(B+1)N]^{2N-3}, denominator equals
\[
\frac{(a+h)!(h-a)!(b+h)!(h-b)!}{b-a}.
\]
Each factorial pair ≥(N-1)!/2^{N-1}; Stirling's elementary lower bound therefore gives dimension ≤exp(C_B N) uniformly (enlarge constant for fixed small N). There are O_B(N³) terms with coefficient O(N^-2), yielding (7).

Consequently for k≥C'_{c,w}N the auxiliary expected centered statistic tends to zero exponentially, uniformly in the initial spectrum, even a maximally concentrated one. Linear order cannot be improved for worst-case initial states: start from I. After k rank-one unitary updates the rank of the difference from I is at most k by telescoping the products. At least N-k eigenvalues equal 1, so |p_m|≥N-2k for every m. For every fixed nonzero nonnegative post-Heisenberg w and every k≤(1/2-ε)N, V_{N,w}≥4ε²N·(∫w+o(1)), for every realization. In particular no sublinear number suffices uniformly. This lower estimate includes the actual sharp canonical tent weight. The argument does not assert that the auxiliary reflection walk has mixed globally; it concerns its pair statistic only.

**Boundary.** The new uniform fast sector suppresses exactly the nontrivial high-clock trace-square modes under this specified central kernel and preserves the signed double-hole cancellation. In particular the reflection-averaged literal native pin at linear auxiliary time has V→8/3, and its own unmodified fixed U_N would follow from the explicit Poisson criterion in §2. There is no estimate on that native stationarity residual, no identification of these reflections with the physical kick or its iterations, no all-order Sine₂ conclusion, and no evaluation of the physical signed J₂ at zero auxiliary time. The cited interlacing chain/character formula and ordinary Weyl character theory are prior; the new claims are the exact post-Heisenberg signed excitation sector and its sharp relaxation including the k^-7 edge. Finite and Lean controls test only the specified algebra.
