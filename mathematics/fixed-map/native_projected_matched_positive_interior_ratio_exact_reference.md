# The exact triangular matched reference for the positive interior determinant ratio is its finite CUE benchmark

Keep the literal native zero-twist tower N=41^n, original coupling, actual matched W6 ratio of TRACE1210/TRACE1208 and its exact finite triangular direct-and-reflected projection H_N. Let D_N be the original actual determinant. For fixed b>a>0 consider the genuine bounded positive single-point ratio Z_N of the previous positive interior ratio theorem,
\[
Z_N=e^{-2a}|D_N(e^{-(b-a)/N}e(-X))/D_N(e^{-(b+a)/N}e(-X))|^2.
\]
Here X is the one common uniform origin, and neither radius leaves the disk. In ratio variables put
\[
x=e^{-2(a+b)/N},\quad T=T'=e^{2a/N},\quad z_0=xTT'=e^{-2(b-a)/N}<1.
\]
The actual full represented ratio equals the genuine origin expectation after projection. This note does **not** evaluate the unmatched part. Its new observation is that the finite triangular projection already corrects the otherwise wrong diagonal reference at the first positive interior ratio, and the actual light-heavy matched multiplier changes it only by O(1/N). No signed cancellation estimate for the actual unmatched part is assumed.

**Theorem.** With
\[
R_0=\frac{(1-xT)(1-xT')}{(1-x)(1-xTT')},
\]
the exact finite triangular reference is
\[
\boxed{H_N R_0=1+\frac{x(1-T)(1-T')}{(1-x)(1-xTT')}[1-(xTT')^N].}       \tag{1}
\]
For the actual matched germ Z_match=R_0 L_light exp E_heavy of TRACE1210,
\[
 e^{-2a}H_N Z_{\rm match}\big|_{x,T,T'}=
 e^{-2a}\left[1+\frac{x(1-T)^2}{(1-x)(1-xT^2)}(1-(xT^2)^N)\right]+O_{a,b}(1/N).    \tag{2}
\]
The explicit finite term on the right is exactly the Haar U(N) expectation of Z_N, not merely an asymptotic CUE comparator. Consequently the matched positive ratio tends to
\[
 \mathcal M(a,b)= e^{-2a}+\frac{a^2}{b^2-a^2}(e^{-2a}-e^{-2b}).          \tag{3}
\]
It equals the Sine₂ positive ratio reference (equivalently follows from finite Haar weak law plus the bounded ratio passage in the previous theorem). The unprojected matched value would instead be e^{-2a}b²/(b²−a²), missing precisely the reflected correction −a²e^{-2b}/(b²−a²). Thus proving that the true projected unmatched **single ratio** tends to zero would establish (3) at the literal pin. Full weak Sine₂ still needs all joint positive tests of the one radius pair; this note evaluates only the matched part of the one-point first moment.

## 1. Exact shifted projection, not merely its derivatives

For any p≥max(r,s)≥0 integers, put L=r+s and D=N−L. For numerators T,T' and formal x, the exact shifted projected reference is
\[
H_N(x^p T^r T'^s R_0)=
\begin{cases}
x^pT^rT'^s\left[1+\frac{x(1-T)(1-T')}{(1-x)(1-xTT')}(1-(xTT')^{D})\right],&D>0,\\
x^pT^rT'^s/(1-x),&D=0,\\
0,&D<0.
\end{cases}                                                        \tag{4}
\]
All cases are coefficient identities. Expand R_0=1+Σ_{m≥1}x^m Σ_{n=0}^{m-1}(TT')^n(1−T)(1−T'). This is the exact reference construction of TRACE1210, section 6. Write a',b'∈{0,1}, δ=a'+b', sign (-1)^δ for the four terms. The projection preserves direct terms of total numerator degree≤N, and reflects a term x^{p+m}T^{r+n+a'}T'^{s+n+b'} for L+2n+δ<N into the one with output degree p+m+D−2n−δ and numerator powers N−s−n−b',N−r−n−a'. Reindex n'=D−n−δ in the reflected part. At fixed output clock p+j the reflected term exists precisely when n'≤D−δ, 2n'+δ>D, j≥n'+1, and its monomial after factoring x^pT^rT'^s is x^j T^{n'+a'}T'^{n'+b'}. The direct terms cover the complementary 2n+δ≤D with the same clock inequality and n≤D−δ. Thus together they give every eligible sign row exactly once, with no independence assumption. For D>0, rows 0≤n≤D−2 contain all four terms, row n=D−1 misses just the positive (TT')^D term, row n=D contains just the positive (TT')^D. At j=D, the missing positive term is precisely restored by the reflected original constant (x^pT^rT'^s maps to extra x^{p+D}T^{N-s}T'^{N-r}); at j>D the last row restores it. Thus the sum is exactly the complete four-sign rows n=0,…,min(j−1,D−1) for every j≥1. Summing formal geometric series gives the first line of (4). For D=0 only unreflected (0,0) term at n=0 and the unreflected constant remain, giving the second; negative D kills every term. The strict numerator seam in H_N is indispensable. Setting p=r=s=0 proves (1).

## 2. Uniform actual matched radial bound

Use the maintained actual factorization R_0 L_light exp E_heavy, with L_light uniformly exponentially summable coefficients \(l_{p,r,s}\) supported on p≥max(r,s), sum equal to one, and E_heavy=Σ_d η_d x^d(1−T^d)(1−T'^d) with absolute coefficient |η_d|≤C N^{-2} exp(Cd/N²) for all d. These actual light/heavy inputs used in the existing compact-clock matched theorem follow from the primitive modulus pressure; the explicit exp(Cd/N²) is retained here, rather than restricting to finite clocks. The argument works with finitely many low corrections included in L_light. The bound is used only for a fixed pair b>a, so radial series converge absolutely when N is sufficiently large, by the strict positive b−a gap. In addition every monomial of either factor satisfies the same support p≥max(r,s), preserved under convolution.

Let W(p,r,s)=x^p T^r T'^s at the specified real positive parameters. Then W≤exp(−2(b−a)p/N)≤1. For D>0, the bracket in (4) is uniformly O_{a,b}(1) since prefactor x(1−T)^2/[(1−x)(1−xT²)] is bounded, and 0≤1−z_0^D≤1. For small shifts L<N its difference from the unshifted (1) is at most O_{a,b}((p+r+s)/N) including the monomial weight: the exponent of W is nonpositive with magnitude O((p+r+s)/N), and the difference of 1−z_0^{N−L} and 1−z_0^N is O(L/N) by the mean value theorem. Thus light-factor error summed over L<N is O(1/N) by its bounded first moments and total sum one. At L=N or larger, p≥N/2 and the light coefficients have exponentially small total norm; exceptional bracket 1/(1−x)=O(N) and the missing H_NR_0 cause exponentially small error. This proves the claimed reference approximation for R_0 L_light.

For the heavy difference use the Banach algebra of power series with weighted absolute coefficient norm \(\sum|c_{p,r,s}|W(p,r,s)\); weights multiplicative, with all supports nonnegative. One has
\[
\|E_{\rm heavy}\|_{W,1}\le\sum_d |\eta_d|x^d(1+T^d)(1+T'^d)
\le C N^{-2}\sum_d e^{-2(b-a)d/N+Cd/N^2}=O(1/N).
\]
Hence \(\|\exp E_{\rm heavy}-1\|_{W,1}=O(1/N)\). For every positive total numerator degree L, the weighted shell of E_heavy at L contains at most the two possible d=L (one numerator) and 2d=L (both), and is O(N^-2), uniformly even for large L. The zero shell is O(1/N). For full exponential minus 1, each positive shell expansion contains at least one factor from positive numerator shell, so for convolution exponent j the bound is ≤ j O(N^-2)·O(N^-1)^{j−1}; dividing by j! and summing gives O(N^-2) uniformly. Multiplying by L_light preserves this bound for shell L=N: use a positive heavy numerator shell and bounded full light norm, or the zero heavy shell O(1/N) times exponentially small light shell N (p≥N/2). The weighted total error stays O(1/N). Apply (4): for D>0 bounded bracket costs O(1/N); for D=0 exceptional O(N) multiplies the O(N^-2) shell, again O(1/N); D<0 vanishes. All infinite sums justified by these absolute weighted series bounds: for each allowed reflected monomial the ratio of reflected to original positive radial weights is exactly (xTT')^{N-r-s}≤1, and direct terms retain the original weight. Thus the triangular map costs at most twice the weight norm. No high-clock unsigned bound on the actual unmatched germ is needed. This proves (2). Note the distinction from unprojected matched evaluation: the term (xTT')^N remains order one at these radii.

## 3. Direct finite CUE reference, via standard interlacing-free Schur specialization

For the ratio D(Cz)/D(Az) (A,C∈(0,1), A=e^{-(b+a)/N}, C=e^{-(b-a)/N}=AT) and z=e(-X), write its Taylor coefficient using the ordinary and dual Cauchy identities for identical single alphabets A and C with opposite sign:
\[
\frac{\det(I-CzU)}{\det(I-AzU)}
 =\sum_{\lambda} z^{|\lambda|}s_\lambda(U) s_\lambda[A-C].
\]
Here power specialization p_m[A−C]=A^m−C^m. The hook Schur coefficients are exactly s_{(m-j,1^j)}[A−C]=(A−C)A^{m-j-1}(-C)^j, j=0,…,m−1, and nonhook coefficients vanish. Indeed the generating function of complete functions is H(t)=(1−Ct)/(1−At), with h_n=(A−C)A^{n−1} for n≥1; the elementary generator is E(t)=(1+At)/(1+Ct), with e_n=(A−C)(−C)^{n−1} for n≥1. Hook Jacobi-Trudi or the finite hook identity s_(u,1^j)=Σ_{k=0}^j(−1)^k h_{u+k}e_{j-k} gives the stated factor; nonhook Jacobi-Trudi has its first two rows proportional if λ₂≥2 since their h-indices are all ≥1, so determinant zero. This uses the standard mixed/dual Cauchy and Schur theory proven/credited in the existing Schur sources; for the hook identity it also follows by expanding the first row in Jacobi-Trudi. Schur orthogonality for Haar of dimension N restricts j≤N−1. By absolute convergence or finite coefficient Parseval and monotone sum of squares,
\[
\mathbb E_{\rm Haar,X}|D(Cz)/D(Az)|²
 =1+(A−C)^2\sum_{m≥1}\sum_{0≤j≤\min(m−1,N−1)}
                       A^{2(m-j-1)}C^{2j}
 =1+\frac{(A−C)^2}{(1-A²)(1-C²)}(1-C^{2N}).
\]
This is (1) at x=A², T=T'=C/A. Normalization e^-2a yields (2) exactly. Sending N→∞ and using the standard CUE weak local Sine₂ theorem and the established bounded positive ratio passage gives (3) as the true Sine reference. No assumption of convergence of any unbounded local traces is used to establish the Haar reference.

**Boundary.** The genuine first positive ratio matched projection and its entire radial light-heavy correction are now identified. This does not claim that every matched higher ratio has this same finite CUE evaluation, nor that the unmatched value vanishes, nor that full weak BGS follows from this one bounded expectation. The unprojected matched all-order obstruction concerns a different partition; it is not contradicted by the finite reflected correction in (1). The actual complete positive test hierarchy from the earlier criterion still demands mixed shifts/powers and the physical unmatched phase estimate.
