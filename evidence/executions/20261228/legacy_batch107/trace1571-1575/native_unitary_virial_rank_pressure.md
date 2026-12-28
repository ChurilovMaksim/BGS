# Actual native unitary virial and rank-excess weighted crowding pressure

**Registry: BGS-TRACE-1573.** This note gives a positive quantitatively vanishing *generator-weighted rank-excess crowding pressure* over a fixed dimensionless common-coupling interval, using a circular spectral potential and the exact unitary eigenphase acceleration equations. It does not bound the unweighted local phase-pair count, transfer a wide coupling interval to the pin, or prove an order-one two-port budget. The weight and interval are essential. No external novelty claim for the classical Pechukas-type eigenphase dynamics or the circular spectral potential.

## 1. Native setting and conclusion

Retain the actual \(N=41^n\), \(\tau=10^{-80}\), centered bounded Hermitian kick generator \(A=A_N\), bare metaplectic matrix \(M_N\), and \(U_0=e^{iN\tau A}M_N\) (fixed physical zero-twist pin). Use the actual common-coupling flow
\[
 U_s=e^{isA} U_0,\qquad -b\le s\le b
\]
with fixed \(b>0\). Its physical coefficient is \(\tau+s/N\); this interval is wider than the \(O(N^{-2})\) coefficient corridor of TRACE-1556. Let \(L=\lfloor c_0\log N\rfloor\) for a sufficiently short positive logarithmic clock, decreased to suit the finite-order native estimates below.

At every simple-spectrum parameter, order lifts of the native eigenangles cyclically. Let \(x_{ab}\in(0,\pi]\) be the shortest angular distance of a distinct pair, and let \(k_{ab}\) be the number of cyclic rank steps on its corresponding short arc, so \(1\le k_{ab}\le N-1\); at antipodal distance choose either arc (its contribution to the virial below is zero). Let \(B(s)=\Phi(s)^* A\Phi(s)\) in a Floquet eigenbasis, ordered consistently. All pair sums below are unordered pairs, multiplicity retained away from the finite collision set.

Define
\[
 d_N=\sqrt{\frac{\log(2+L)}{L}},\qquad
 \mathcal P_N(s)=\sum_{a<b}|B_{ab}(s)|^2
       \left(k_{ab}-\frac{N x_{ab}}{2\pi}\right)_+
                       \cot(x_{ab}/2).                             \tag{1}
\]
The term measures excess local ordinal density relative to uniform phase length, weighted by the actual kick matrix elements and the positive short-gap cotangent.

**Theorem.** Uniformly over subintervals \(I\subseteq[-b,b]\),
\[
 \int_I \mathcal P_N(s)\,ds
 \le C_b N^2\left[
        \frac{d_N}{\sqrt L}+|I|\,d_N\log(2/d_N)\right].              \tag{2}
\]
The finitely many exact degeneracy parameters may be omitted in these Lebesgue integrals. In particular for every \(0<R\le\pi/2\),
\[
 \int_I\sum_{\substack{a<b\\x_{ab}\le R}}|B_{ab}(s)|^2
          \left(k_{ab}-\frac{NR}{2\pi}\right)_+\,ds
 \le C_b R N^2\left[
         \frac{d_N}{\sqrt L}+|I|\,d_N\log(2/d_N)\right].             \tag{3}
\]
At \(I=[-b,b]\), \(R=C_*/N\) with any fixed \(C_*>0\), the left side is
\[
 O_{b,C_*}\left(N\frac{(\log\log N)^{3/2}}{\sqrt{\log N}}\right)
       =o(N).                                                       \tag{4}
\]
The estimate is uniform over the indicated whole range of angular radii, including shrinking and microscopically enlarged radii.

This is not the raw local pair count. The factor \(|B_{ab}(s)|^2\) cannot be removed using an upper moment estimate or qualitative nonzero entries, and the rank-excess factor omits rank steps whose spacing is compatible with the specified radius. At intervals of dimensionless length comparable to \(N^{-1}\), the boundary term in (3) does not give a vanishing normalized pin bound. No claim is made that the actual joint-return budget is controlled by (4).

## 2. Uniform native short-time estimates on the wider corridor

Two registered inputs at the exact pin are used. TRACE-651 (L1) gives power-small normalized raw traces through a positive logarithmic clock. TRACE-1477's common-direction proof gives empirical sub-Gaussian squared velocity bounds from the log-time time average of \(A\), via the native smooth-symbol Egorov and positive coherent-frame pressure estimate. The native classical mixing and log Egorov also bound the normalized correlations of the fixed centered symbol \(A\).

The extension to the wider dimensionless corridor must not be justified by the operator bound \(\|U_s-U_0\|=O(1)\). Instead write \(Q_s=\operatorname{Ad} U_s\). Exactly
\[
 Q_s^h A-Q_0^h A=\sum_{j=0}^{h-1}
       Q_s^{h-1-j}(\operatorname{Ad}e^{isA}-I)Q_0^{j+1}A.
\]
By unitary Duhamel,
\[
 \|(\operatorname{Ad}e^{isA}-I)Q_0^{j+1}A\|
       \le |s|\|[A,Q_0^{j+1}A]\|.
\]
For \(j<L\), the actual pin logarithmic-time Egorov replaces \(Q_0^{j+1}A\) in operator norm by the ordinary Weyl quantization of its actual transported symbol, with uniform inverse-power error after choosing \(c_0\) small. The fixed finite Fourier support of the generator and the exact Weyl sine commutator give its commutator with this transported symbol \(O(N^{-1}e^{Cj})\) in operator norm (the weighted Fourier/Lebesgue Sobolev bound is fixed order). This estimate is explicitly used in TRACE-1477 and the native logarithmic spectral-row proofs. Thus after a further fixed shortening of the window, for all \(|s|\le b\) and \(h<L\),
\[
 \|Q_s^h A-Q_0^h A\|\le C_b L N^{-\eta_0}                          \tag{5}
\]
with \(\eta_0>0\). This only compares conjugates of the fixed smooth generator; it does not assert short trace suppression for \(U_s^h\) by this argument.

**Velocity upper moments.** Let \(\bar A_L(s)=L^{-1}\sum_{h<L} Q_s^h A\). For any Floquet eigenvector of \(U_s\), its expectation of \(A\) equals that of \(\bar A_L(s)\). At the literal pin, the proof of TRACE-1477's sub-Gaussian strengthening represents the time average as a positive coherent-frame (anti-Wick) operator with inverse-power operator error. Its scalar Jensen and Gibbs-pressure estimate hold for sums over *any* orthonormal basis: the only use of such a basis in the coherent averaging step is completeness. It proves
\[
 \frac1N\sum_j \exp\bigl(u L\langle \psi_j,\bar A_L(0)\psi_j\rangle\bigr)
       \le C e^{C u^2L},\qquad |u|\le u_0
\]
for arbitrary orthonormal \(\{\psi_j\}\), with fixed \(u_0>0\). The pressure has centered first derivative, because the transported kick generator is centered. Formula (5) transfers this estimate to \(\bar A_L(s)\), uniformly \(|s|\le b\): the additional multiplicative factor is at most \(\exp(C |u|L^2 N^{-\eta_0})\). Exponential Markov in both signs, with \(u\) proportional to the deviation and the proportionality chosen small enough for the fixed generator norm cap, gives for every \(s\) and its instantaneous eigenbasis
\[
 N^{-1}\#\{j:|\langle\phi_j(s),A\phi_j(s)\rangle|>x\}
       \le C e^{-c L x^2},\qquad x\ge0.                             \tag{6}
\]
The set is empty beyond the generator norm cap. In particular the normalized squared velocity sum is \(O(1/L)\), and a sufficiently small positive \(c'\) gives the empirical exponential bound
\(N^{-1}\sum_j\exp(c'L |\langle\phi_j,A\phi_j\rangle|^2)\le C\), by tail integration. One could instead use only TRACE-1477's fourth moment, also stable by (5); it would give the weaker but still vanishing discrepancy \(O(L^{-1/4})\) and error in (4) of \(O(N\log\log N/(\log N)^{1/4})\). The sub-Gaussian step supplies the stated sharper scale.

**Global kick-weighted gap mass.** Define at each \(s\)
\[
 \mu_{A,s}(E)=\sum_{\substack{a,b\\(\theta_a-\theta_b)\in E}}
                    |B_{ab}(s)|^2 .
\]
This is a finite positive measure, including diagonal terms if \(E\) contains zero, with total \(\operatorname{Tr}A^2=O(N)\). Pin classical exponential mixing for the centered symbol, together with the pin logarithmic Egorov and the fixed Weyl trace rule, yields
\[
 N^{-1}|\operatorname{Tr}(A Q_0^j A)|\le C e^{-c|j|}+C N^{-\eta_1},
      \qquad |j|<L.
\]
Formula (5) extends it uniformly to \(Q_s\) with a power-small error (negative times by adjointness). For any center \(\beta\), the exact positive modulated time-average norm is
\[
 \frac1N\left\|\frac1L\sum_{h<L}e^{-ih\beta}Q_s^h A\right\|_{HS}^2
 \le \frac C L .
\]
Indeed expand the square, use the just-proved absolute correlation estimate at differences \(h-k\), and sum the exponential sequence. In the actual Floquet basis this square equals \(N^{-1}\sum_{a,b}|B_{ab}|^2 L^{-2}|\sum_{h<L}e^{ih(\theta_a-\theta_b-\beta)}|^2\). The normalized Fejér filter is bounded below by a positive constant on a centered arc of radius \(c/L\). Covering an arc of width \(w\) by \(O(1+Lw)\) such arcs therefore gives, uniformly in \(s\) and all centers, in particular
\[
 \sum_{\substack{a<b\\x_{ab}\le w}} |B_{ab}(s)|^2
                       \le C N(w+L^{-1}),\qquad 0<w\le\pi.         \tag{7}
\]
This is a global weighted gap measure, not a rowwise pointwise estimate, and no spectral cap or simplicity assumption is needed for its proof.

## 3. Uniform wider-corridor phase discrepancy

At the literal pin use TRACE-651's bound \(|\operatorname{tr}_N U_0^h|\le CN^{-\beta}\) for \(1\le h<L\). In circular probability normalization, the standard positive Fejér convolution of the empirical eigenphase probability \(\rho_0\) is \(1+O(LN^{-\beta})\) uniformly. For clarity an elementary buffer argument suffices: the degree-\((L-1)\) Fejér kernel has tail outside circular distance \(\epsilon\) at most \(C/(L\epsilon)\), using \(|\sin(x/2)|\gtrsim|x|_{\mathbb T}\). Convolution of the indicator of an \(\epsilon\)-enlarged arc is at least \(1-C/(L\epsilon)\) on the original arc. Integrating against \(\rho_0\) and using the stated uniform convolution density gives the arc upper bound by its normalized length plus \(O(\epsilon+1/(L\epsilon)+LN^{-\beta})\). Apply the upper bound to its complement for the lower bound. Choosing \(\epsilon=L^{-1/2}\) proves uniform arc discrepancy \(O(L^{-1/2})\) at the pin; no stronger Fourier approximation theorem is needed.

Along \(|s|\le b\), match continuous eigenangle branches using local Hermitian logarithms of the analytic unitary paths. At almost every parameter their derivatives are the expectations \(v_j(s)=\langle\phi_j(s),A\phi_j(s)\rangle\), also by diagonalizing the compressed generator at a multiplicity. For periodic distances between matched endpoint eigenangles, \(\delta_j(s)\le\int_0^{|s|}|v_j(\pm u)|\,du\). The convex square-exponential estimate from (6) and Jensen along the path (if necessary extend by zero up to length \(b\)) give, uniformly in \(s\),
\[
 \frac1N\sum_j\exp(c' L(\delta_j(s)/b)^2)\le C.
\]
Thus only \(O(L^{-2})\) of the labels in normalized counting probability can move by angle exceeding \(C_b\sqrt{\log(2+L)/L}\). Every arc count at \(s\) is bounded above by the pin count in its enlargement by this threshold plus that exceptional probability, and bounded below using erosion/complements. Consequently
\[
 \sup_{|s|\le b}\sup_{\text{circular arcs }I}
 \left|\rho_s(I)-\frac{|I|}{2\pi}\right|\le C_b d_N.                \tag{8}
\]
Fixed half-open, closed or open endpoint conventions are immaterial at simple points up to \(O(1/N)\); the bound also holds with multiplicities by matching counts and using an infinitesimal enlargement.

## 4. Exact acceleration and the circular virial

At a simple parameter choose smooth Floquet eigenvectors \(\Phi(s)\), \(U_s=\Phi\Lambda\Phi^*\), \(\Lambda_{aa}=e^{i\theta_a}\). Put \(X=\Phi^*\Phi'\) (skew-Hermitian), \(B=\Phi^*A\Phi\). From \(U_s'=iAU_s\),
\[
 \Lambda'+[X,\Lambda]=iB\Lambda,\qquad
 v_a=\theta'_a=B_{aa},\qquad
 X_{ab}=\frac{iB_{ab}\lambda_b}{\lambda_b-\lambda_a}\quad(a\ne b).
\]
Since \(B'=[B,X]\), the diagonal acceleration is exactly
\[
 \theta_a''=\sum_{b\ne a}|B_{ab}|^2\cot\!\left(\frac{\theta_a-\theta_b}{2}\right). \tag{9}
\]
For instance \(i/(1-e^{-i\delta})=\frac12\cot(\delta/2)+i/2\) proves the sign explicitly, with \(\delta=\theta_b-\theta_a\). The trace diagonal gauge cancels.

Use the real circular potential \(\psi(x)=x(2\pi-x)\) for \(0\le x\le2\pi\), extended periodically, and set
\[
 \mathcal G(s)=\sum_{a<b}\psi(\theta_a(s)-\theta_b(s)\bmod 2\pi).
\]
The value is independent of order and circular cut, since \(\psi(x)=\psi(2\pi-x)\). In any ordered chamber take lifts \(0\le x_1<\cdots<x_N<2\pi\), with arbitrary common cut, and write \(g_a=\partial_{x_a}\mathcal G\). Direct differentiation gives
\[
 g_a=2\pi(2a-N-1)-2N x_a+2\sum_b x_b,\qquad
 v^T(\nabla^2\mathcal G)v=-2N\sum_a(v_a-\bar v)^2 .
\]
For \(a>b\) put \(d=x_a-x_b\in(0,2\pi)\), \(k=a-b\), so \(g_a-g_b=4\pi k-2Nd\). If \(d>\pi\), replace \(d,k\) by \(2\pi-d,N-k\); the difference and the cotangent both reverse sign. By (9), the exact circular virial at simple parameters is
\[
 \mathcal G''(s)
 =-2N\sum_a(v_a-\bar v)^2+
 4\pi\sum_{a<b}|B_{ab}|^2
       \left(k_{ab}-\frac{N x_{ab}}{2\pi}\right)\cot(x_{ab}/2).       \tag{10}
\]
Here the short-distance notation \(x_{ab}\) is as in (1). At antipodal points the cotangent is zero so either rank choice gives the same product. This is an exact eigenphase acceleration identity, not a perturbation expansion in small kick strength.

The spectral discriminant is a nonidentically-zero real-analytic function at fixed \(N\) (nonzero at the literal algebraic pin by FM-008), so its zeros are finite on a compact real parameter interval. Local analytic Hermitian logs give analytic phase branches through each collision. A coincident pair's local potential is \(2\pi|\delta(s)|-\delta(s)^2\) for its lifted analytic gap \(\delta\), hence its derivative jump at a crossing is nonnegative (zero if tangential with \(\delta'=0\)). Other smooth pair terms have no jump. The potential is also differentiable across a change of circular cut away from a collision since it is defined by the pairwise periodic function. Therefore (10), as a lower inequality after discarding its negative parts, holds distributionally with a possible additional **nonnegative** atomic contribution to \(\mathcal G''\). Integrals below are taken on the simple parameters; such atoms only strengthen the lower inequality. Endpoint derivatives can use one-sided limits.

## 5. Bound the negative pressure and integrate

From (8), writing \(e_a=2\pi a/N-x_a\) in a fixed ordered cut gives \(|e_a|\le C_b d_N+O(N^{-1})\). Since \(g_a=2N e_a-2\sum_b e_b\), at all simple parameters \(\max_a |g_a|\le C_b N d_N\). Combining with (6),
\[
 |\mathcal G'(s)|\le C_b N d_N \sum_a |v_a|
       \le C_b N^2d_N/\sqrt L.                                    \tag{11}
\]
Likewise the negative kinetic term in (10) has magnitude at most \(C_b N^2/L\).

For every pair the short-arc rank count differs from the uniform density count by at most \(C_b N d_N\), again by (8) (one endpoint convention changes the rank by at most one). Also \(k_{ab}\ge0\). The negative rank excess obeys
\[
 \left(\frac{N x}{2\pi}-k\right)_+\cot(x/2)
          \le C_b N\min(1,d_N/x),\qquad 0<x\le\pi .
\]
Here \(\cot(x/2)\le2/x\), and we took the minimum of the two lower bounds for \(k\). Subdivide the small-distance weighted spectral measure (7) into \([0,d_N]\) and shells \([2^\ell d_N,2^{\ell+1}d_N]\) up to \(\pi\). On the central window use weight one; on shell \(\ell\) use \(2^{-\ell}\) and mass bound \(C N(2^{\ell+1}d_N+L^{-1})\). Summing the \(O(\log(2/d_N))\) dyadic shells and the summable error weights gives
\[
 \sum_{a<b}|B_{ab}|^2
      \left(\frac{Nx_{ab}}{2\pi}-k_{ab}\right)_+
                        \cot(x_{ab}/2)
 \le C_b N^2\bigl[d_N\log(2/d_N)+L^{-1}\bigr].                      \tag{12}
\]
This is the improvement over the crude \(O(N\operatorname{Tr} A^2)\) bound: the actual native trace discrepancy and weighted kick spectrum constrain the *negative* part of the virial, while large positive rank excess remains to be tested.

Substituting (12) and the kinetic bound in the distributional lower inequality from (10) yields
\[
 \mathcal G''\ \ge\ 4\pi\mathcal P_N
        -C_b N^2 d_N\log(2/d_N)
\]
on the corridor, with any collision atoms nonnegative. Integrate over an arbitrary subinterval with one-sided boundary convention, and use (11) at both endpoints; this proves (2). For \(x\le R\le\pi/2\) the positive factor in (1) is at least \((k-NR/(2\pi))_+\) and \(\cot(x/2)\ge c/R\). Apply this pointwise inequality and (2) to get (3). Finally \(R=C_*/N\) and fixed interval length \(2b\) give (4).

**Interpretation at native microscopic scales.** If one circular arc of length \(R\) contains \(K\) ordered nodes, a pair joining its early and late quartiles has short-arc rank distance at least \(K/2-O(1)\) as long as \(R<\pi\) (the counts are relative along that arc). When \(K\gg NR+1\), the local term in (3) weights such an actual cross-cluster transition by \(\gtrsim K\). It is therefore a quantitative crowding pressure against large clusters with substantial internal kick matrix elements. Nothing here proves that those matrix elements are bounded below: the available native mixing and velocity upper estimates can make such compressions small. Nor is the dimensionless width \(2b\) small enough to preserve microscopic gaps by operator norm. The boundary term for \(|I|\asymp N^{-1}\) in (3) explicitly prevents interpreting (4) as a pin bound. For that narrow corridor the earlier deterministic positive Poisson transfer remains valid, but it does not transfer this wider weighted estimate. No new conditional spectral criterion is asserted as a solved one.

## 6. Independent finite controls and negative boundary checks

The following read-only controls independently verify the acceleration and exact rank-excess formula. They do not prove an asymptotic bound by numerical extrapolation.

- Seed 20261227, 150 random unitary matrices of sizes 7,11,19 with centered bounded diagonal generator, random \(s\in[-.5,.5]\). At simple spectra choose the midpoint of the largest gap as cut, order Schur eigenvectors, compute exact-form (9), gradient/Hessian and (10), and compare with symmetric differences of phases and of the value of \(\mathcal G\) at \(s\pm\epsilon\) (\(\epsilon\le10^{-4}\), chosen below \(1/100\) of the minimum gap divided by generator norm). Minimum gap among tested fixtures \(0.0386453\). Maximum discrepancies: exact rearrangement (10) versus the gradient-acceleration formula \(2.14\cdot10^{-14}\) absolute; phase velocity \(7.08\cdot10^{-8}\) relative; phase acceleration \(4.90\cdot10^{-7}\) relative; first virial derivative \(5.52\cdot10^{-7}\) relative; second virial derivative \(5.70\cdot10^{-5}\) relative. Relative denominators are \(\max(1,\text{absolute prediction})\).
- Independent actual-format \(N=41\) kick-generator eigenbasis and bare metaplectic matrix, finite dimensionless stress parameters \(s=3,\ldots,20\) (literal \(\tau=10^{-80}\) is unresolved in double precision; these are finite stress checks, outside the small corridor but testing the exact identities). Of 25 sampled values, 24 had minimum gap above \(0.008\) and were retained to avoid unstable numerical differentiation; smallest retained gap \(0.00832518\). Exact rearrangement residual \(4.55\cdot10^{-13}\); phase velocity relative \(1.57\cdot10^{-7}\), acceleration \(1.74\cdot10^{-6}\), first virial derivative \(1.26\cdot10^{-6}\), second virial derivative \(1.31\cdot10^{-4}\).
- In the same finite actual-format dimension, at \(s=.4\) independently compared conjugations \(Q_s^jA\) and \(Q_0^jA\) for \(1\le j\le11\), against the direct Duhamel-telescope upper \(|s|\sum_{h=1}^j\|[A,Q_0^hA]\|\). Maximum ratio observed \(0.9939411\). This verifies the comparison structure, not the asymptotic native Egorov rate.

A simple exact boundary fixture for any unweighted inference is a diagonal unitary \(U_s\), with the generator diagonal in the same basis. All \(B_{ab}=0\) for \(a\ne b\), hence the positive rank pressure is identically zero regardless of how crowded the phases are. The virial then reduces exactly to the negative kinetic term (and possible positive crossing cusps). This diagonal illustration is not the native map; the separate, much stronger logarithmic-clock comparators from the preceding proof match native upper velocity and marginal outputs while having severe crowding. Neither qualitative simplicity nor algebraic phase transversality is a quantitative lower bound for the internal generator couplings. Any attempt to deduce an order-one native positive pin from (4) must provide a genuinely new lower or delocalizing dynamical estimate on those close-phase matrix elements, and a reason their pressure controls the zero-twist pin instead of only its wide coupling average.

No claim of Lean verification. Elementary ordered-gradient identities, the cyclic shortest-arc conversion, dyadic pressure bound and exact trace-weighted Fejér expansion are possible finite formalization kernels. The native Egorov/pressure inputs, eigenphase branch regularity and distributional virial integration require their explicit analytic justification. The unweighted positive microscopic pin and signed canonical BGS limit remain open.



**Independent source precision.** The wide-corridor operator comparison is derived using the finite Fourier support of the centered ordinary symbol g and the logarithmic operator-norm Egorov estimate of TRACE-1044, not assumed as a wider-corridor assertion of TRACE-1477. The latter supplies the pin sub-Gaussian pressure estimate and arbitrary orthonormal-basis Jensen step. The weighted estimate does not become an order-one unweighted pin bound merely from a hypothetical matrix-element lower scale of order 1/N.
