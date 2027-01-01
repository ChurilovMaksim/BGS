# A genuinely occupied first-return clock through all 33 literal levels; continuum response spectrum and exact sine calibration

**Summary.** For the original fixed \(\tau=10^{-80}\), \(N=41^n\), the rank-one first-return response \(S_N\) of an independent Haar port, precisely as in 4a31cb40, has a macroscopic coherent coefficient at the **specified individual linear clock** \(T=5N/41\). At \(1\le n\le32\), \(\mathbb E|[z^T]S_N|^2>.527\); at the actual \(n=33\) it still exceeds \(.009\), via a different Poisson/Schwarz argument. The full positive response probability \(\nu_N\) of a2b2cc4e thus has expected mass \(>.32\) and \(>.0054\), respectively, at \(T/N=5/41\). A finite Haar-CUE reference at that clock has expected mass at most \(1/(N\zeta(2))\). These are not assertions about every frozen finite port, nor the literal \(n\to\infty\) asymptotics. On the true shrinking-coupling corridor (A) of 63e45eb4 a genuine single frozen native fixed-design port has a limiting atom of weight at least \((443/607)^2/\zeta(2)\) at \(5/41\), AND a nonzero absolutely continuous response. No singular continuous response survives there. We also evaluate the ENTIRE reference probability required by any original weak Sine limit, without any prelimit square-count UI.

## 1. Averaging at the genuine arithmetic teeth: a positive Fourier coefficient

Use the exact bare teeth \(t_l\) of pitch \(D=41/5\) in unfolded turns, with multiplicities \(r_l\) from TRACE2278. Their inverse eigenvalues are \(z_l=z_0 e^{2\pi il/T}\). For Haar weights \(w_i\) in the eigenbasis group \(w_l=\sum_{i\text{ at }l}w_i\); these have Dirichlet\((r_l)\) law. Let \(S=1-g^{-1}\), \(g(z)=\sum_i w_i/(1-z\lambda_i)\). At each occupied tooth \(S(z_l)=1,\ z_lS'(z_l)=1/w_l\), by the simple pole of \(g\). The analytically projected Schur function
\[
  F(w)=T^{-1}\sum_{l=1}^T S(z_l w^{1/T})
     =\sum_{j\ge1} b_{1,jT}z_0^{jT} w^j
\]
is independent of the branch, a disk self-map, \(F(0)=0,\ F(1)=1,\ F'(1)=T^{-2}\sum_l 1/w_l=:L_w\). For any such map analytic at 1, Schwarz–Pick on \(F(w)/w\) gives
\[
       \Re F'(0)\ge 2/L_w-1 .
\]
For explicit proof, let \(B=F(w)/w\), \(B(1)=1\). If \(B\equiv1\) this is equality. Otherwise boundary Julia at 1 gives \(|1-B(0)|^2/(1-|B(0)|^2)\le B'(1)=L_w-1\); this follows also by Schwarz–Pick between 0 and radius \(r\uparrow1\). Writing \(u=B(0)\) and multiplying the inequality, \((1-\Re u)/(1+\Re u)\le |1-u|^2/(1-|u|^2)\), gives the quoted lower bound. No averaging of the reciprocal of a single Haar label of shape one is used.

The exact Dirichlet reciprocal gives
\[
 \mathbb E L_w=(N-1)T^{-2}\sum_l(r_l-1)^{-1}\le L_0:=607/525 .
\]
For \(n\ge2\) one tooth in 41 has \(r_l\ge16\), others have \(r_l\ge8\), giving the bound \(D[(40/41)/7+(1/41)/15]=607/525\). For \(n=1\) four teeth have 8, one has 9; \(40(4/7+1/8)/25<L_0\). Jensen now gives
\[
       \mathbb E\Re(z_0^T b_{1,T}(S_M))\ge 2/L_0-1=443/607.         \tag{1}
\]
The sign and the bare global phase are fixed before sampling. The observable modulus does not need this phase calibration.

For a matching of the TRUE physical \(U\) to \(M\) with mean unfolded length \(W\), couple Haar weights label by label in their two respective eigenbases, preserving each marginal. At radius \(r=e^{-a/N}\) the single-angle kernel \((1+r e^{it})/(1-r e^{it})\) has angular derivative of circle-averaged modulus \(2r/(1-r^2)\le N/a\). The Herglotz traces therefore differ in angular \(L^1\) by at most \((2\pi/a)\sum_i w_i|\delta_i|\). Their Schur transforms differ by at most twice this, since \(|1+H|\ge1\). Averaging the weights, and taking the specific coefficient at \(r=e^{-1/T}\), gives
\[
    \left|\mathbb E b_{1,T}(S_U)-\mathbb E b_{1,T}(S_M)\right|
                      \le 4\pi e W/D .                                \tag{2}
\]
For literal \(n\le32\), maintained native_missing_literal_complete_raw_prefix_and_true_diffusive_pressure.md §1 gives \(W<D/10000\); (1),(2) imply \(\mathbb E\Re(z_0^T b_{1,T}(S_U))>.726\), so \(\mathbb E|b_{1,T}|^2>.527\) and \(\mathbb E\nu_N(\{5/41\})>.32\). There is also a second genuine line: for \(X=z_0^T S(e^{i\theta})e^{-iT\theta}\), \(|X|=1\), \(\mathbb E\Re(X^2)=2\mathbb E(\Re X)^2-1\ge 2(.726)^2-1>.054\). Thus the \(k=2\) contribution alone to \(\mathbb E\nu_N(\{10/41\})\) is \(>(.054)^2/[4\zeta(2)]\). Here and below a strict bound on \(\mathbb E\Re\) gives a squared-power bound by Jensen, not a pathwise guarantee.

## 2. A separate robust estimate retaining the actual level \(n=33\)

TRACE1600, native_n33_cartan_transport_upper_palm_tails.md (1), proves the ACTUAL mean unfolded matching \(W<.355\) to the same aligned bare teeth. Estimate (2) is uninformative there. Keep each assigned group of actual labels (even if their angles have left their old cell); define the tooth projection \(F\) as in §1 but using the ACTUAL \(S_U\). It remains a disk self-map vanishing at zero; we do not assert \(F(1)=1\) for the actual map.

Let now \(a=7/8,\ \rho=e^{-a},\ r=e^{-a/T}\). At the input \(r z_l\) of \(S_U\) the real Herglotz kernel on a label at actual matched distance \(\delta_i\) from that tooth is precisely
\[
          P_{\max}/(1+s_i^2),\quad P_{\max}=\coth(a/(2T)),\quad
          |s_i|={|\sin(\pi\delta_i/N)|\over\sinh(a/(2T))}
                     \le {2\pi|\delta_i|\over aD}.
\]
Discard all other teeth from the positive \(\Re H_U\). Put \(x=P_{\max}w_l,\ \alpha_i=w_i/w_l\) in that group. By convexity in \(b\ge0\) of \(b\mapsto(1+xb)^{-1}\),
\[
 {1\over1+\Re H_U(rz_l)}
 \le \sum_{i\in l}\alpha_i{1+s_i^2\over1+x+s_i^2}
 \le {1\over1+x}+
       \frac1{3\sqrt3}\sum_{i\in l}\alpha_i|s_i|.
\]
Indeed the difference in a summand is \(x s^2/[(1+x)(1+x+s^2)]\le x|s|/[2(1+x)^{3/2}]\), whose prefactor is maximal at \(x=2\). For the average over the tooth and the genuine independent marks, \(\mathbb E(1/x)\le(a/2)L_0\) by §1 and \(T\tanh(a/(2T))\le a/2\), so concavity in \(1/x\) bounds the averaged first term by \(aL_0/(2+aL_0)\). Within each group \(\mathbb E\alpha_i=1/r_l\le1/8\); the deterministic distance sum is \(NW\). Hence for the deterministic averaged Schur function \(\bar F=\mathbb E F\),
\[
 \Re\bar F(\rho)\ge m:=1-2\left[{aL_0\over2+aL_0}
                          +{\pi W\over12\sqrt3\,a}\right].
\]
This uses \(S=1-2/(1+H)\), hence \(\Re S\ge1-2/(1+\Re H)\). No inverse Gamma moment of an isolated label was introduced.

Finally for \(G=\bar F/w\), writing \(A=\Re G(0)\), Schwarz–Pick between \(0,\rho\) yields \(\Re G(\rho)\le(A+\rho)/(1+\rho A)\). Indeed the Pick disk's maximal real part is \([(1-\rho^2)A+\rho(1-|G(0)|^2)]/(1-\rho^2|G(0)|^2)\), decreasing in \(|G(0)|^2\), so use \(|G(0)|^2\ge A^2\). Therefore
\[
 \mathbb E\Re(z_0^T b_{1,T}(S_U))
              \ge {m-\rho^2\over\rho(1-m)}>.095 .                   \tag{3}
\]
For reproducible arithmetic use \(\pi<22/7,\ \sqrt3>1.732,\ .4168<e^{-7/8}<.4169\); those rational cuts with \(W=.355\) already give a lower bound above .095. This implies \(\mathbb E|b_{1,T}|^2>.009\), \(\mathbb E\nu_N(\{5/41\})>.0054\). It does not imply the \(n\le32\) large second individual line at \(n=33\).

## 3. Fresh marks add an absolutely continuous dynamical spectrum

For ANY subsequential true Haar/native-good-port experiment retain the unmarked point configuration \(X\) and its real escaped scalar from the parent (spatially fixed), jointly as base \({\cal B}\). Conditional on this base attach independent Exp(1) marks per label. In the radian normalization of ff14ebd8 the genuine unit-circle boundary observable equals off its atoms
\[
          W(t)={iL(t)-1\over iL(t)+1},\qquad
          L(t)=2\,{\rm PV}\sum_{x\in X} E_x/(t-x)+g .
\]
Here \(g\) includes the factor converting the real escaped field to these units; at repeated sites use the summed marks. This follows directly by \(H_N(e^{i(\theta+t/N)})=i\sum_i w_i\cot((t-x_i)/(2N))\) and the frozen broad-field convergence (C),(D) of 63e45eb4; for each fixed point location the limiting probability of a pole is zero by stationarity. To pin the pathwise \(L^2_{\rm loc}\) boundary specifically, either use common finite lists of real points plus stationarity and the mean-square translation bound, or use convergence of all positive-height \(P_y*W_N\), where the Schur expression is determined by the canonical field with its tag, then boundary recovery as \(y\downarrow0\). Thus no extra ideal phase independent of the true input is inserted.

For an arbitrary square-integrable function \(f\) of the marked base, its centered part \(f-\mathbb E(f\mid{\cal B})\) has absolutely continuous translation spectral measure. Indeed approximate in \(L^2\) by a function of the entire base and only the marks in a fixed \([-R,R]\), subtracting its conditional expectation. For translations \(|t|>2R\), conditional independence of disjoint local mark lists makes the correlation exactly zero. Its bounded continuous autocorrelation is thus compactly supported, and its spectral measure has continuous Lebesgue density by Fourier inversion. The closed spectral subspace of absolutely continuous vectors contains the limit (equivalently all spectral projections on Lebesgue-null sets vanish by \(L^2\) continuity). The base projection commutes with shifts; the base part and its centered complement are orthogonal under every translation. This is relative mark noise, not an independence assumption on the positions or the escaped scalar. The presence of an invariant tag introduces no new singular-frequency support beyond the unmarked dynamical spectrum: approximate by sums of \(h(X)b(g)\); their individual autocorrelations are those of \(h(X)\sqrt{\mathbb E(|b(g)|^2\mid X)}\) under \(X\), since the conditional weight is spatially invariant. Linear combinations and closure preserve all common null spectral projections.

Whenever \(X\) is nonempty with positive probability, \(W(0)^k\) is not almost surely determined by the base, for EVERY fixed \(k\ge1\). Conditional on that base and all marks except the first nearest label (break ties deterministically), \(L(0)\) varies with a nonzero reciprocal coefficient times a fresh exponential, since a fixed zero is not a pole. Its Cayley transform to the \(k\)-th power is nonconstant on any real open interval. Thus the centered part has positive \(L^2\) norm and contributes strictly positive absolutely continuous mass to \(\mu_k\), hence \(\nu\). If the cold local process is almost surely vacuum, the boundary field is constant in space given \(g\), and \(\nu=\delta_0\). This establishes a dichotomy: nonempty cold with positive probability gives genuine positive continuous radiation; an entirely singular response is possible only for vacuum and is then the single zero atom. In particular any positive-frequency return atom requires a spatial eigenfrequency of the underlying unmarked system; absence of such eigenfrequencies (e.g. weak mixing for an ergodic unmarked law) excludes positive atoms. This does not equate dynamical point spectrum with the linear diffraction of one count statistic.

Along \(|\tau_N|N^{3/2}(1+\log N)^{1/4}\to0\), the maintained prime-tower law from 63e45eb4 is the unit-density suspension over the Haar 41-adic adding machine, with pitch \(D\) in mean-spacing coordinates, \(2\pi D\) in the radian coordinates used for \(m/N\). The base has pure point spectrum exactly contained in \(D^{-1}\mathbb Z[1/41]\): finite digit functions in the suspension have roof period \(2\pi D41^j\), and form a dense union. The escaped scalar is zero by unit component density. Its iid marked extension is ergodic (earlier companion); the stationary \(W^k\) have zero mean since the prelimit inner functions vanish at disk center, and averaging a bounded local spatial integral passes the mean to the limit. Hence no atom zero, no singular continuous part, and any atom belongs to that module. The true pulse/free Haar, bare/perturbed arrays give the SAME limiting marked Schur field by unit-density common-origin transfer; tight finite \(\mu_k\) are identified from its correlations by ff14ebd8. From the exact bare (1) and closed-set Portmanteau this common \(\mu_1\) has atom at \(c=5/41\) of mass \(\ge(443/607)^2\); \(\nu(\{c\})\ge(443/607)^2/\zeta(2)\). The corresponding second harmonic lower bound is \([2(443/607)^2-1]^2/[4\zeta(2)]\). This passes to the limit law of the single frozen native pulse; it is **not** a uniform lower bound at the one exact finite clock for every \(n\) on the wider weak corridor. A fixed neighborhood of the carrier captures the limiting mass; one cannot freely prescribe its shrinking rate. Together with the preceding positive continuous contribution this proves coexistence on an actual moving-coupling physical family.

## 4. All-frequency necessary calibration for an actual weak sine input

If the original unheated unmarked input has weak unit Sine₂, then the limiting native marked field of the frozen good port is uniquely the canonical exponential-marked Sine field with no escaped imaginary drift. Consequently each \(\mu_k\) and \(\nu\) is uniquely determined by that input just as in §3. They can therefore be evaluated using an independent Haar-CUE reference, without replacing the *physical* operator in an unbounded statistic. The complete response law is
\[
    \boxed{\quad d\nu_*(t)=\frac{\log(1+\min(t,t^{-1}))}{\zeta(2)t}\,dt,
               \qquad t>0.\quad}                                     \tag{4}
\]
No count-square UI required. This is a necessary positive-law output of a weak Sine input; the converse is not asserted. In particular exactly half the benchmark probability is before Heisenberg scale \(t=1\), half after, and it is invariant under reciprocal scale \(t\leftrightarrow1/t\).

Indeed in finite Haar CUE the independently rotated full matrix remains Haar, giving \(\mathbb E|\operatorname{Tr}U_q^m|^2=\min(m,N)\). The rank-one truncation of dimension \(N-1\) is the disk polynomial projection on the monomials \(1,z,\ldots,z^{N-2}\) with uniform area (Życzkowski–Sommers, *Truncations of random unitary matrices*, https://arxiv.org/abs/chao-dyn/9910032; also https://arxiv.org/abs/1501.05160, Theorem 1.1 at \(\beta=2\)). The rotational mean is zero, and determinantal variance for the analytic linear statistic \(z^m\) is \(\|(1-K)z^m K\|_{\rm HS}^2\). Orthogonal monomials immediately give
\[
 \mathbb E|\operatorname{Tr}C^m|^2=
 \sum_{j=\max(1,N-m)}^{N-1} {j\over j+m}.
\]
Thus at \(m/N\to t>0\), \(\mathbb E c_m/N\to t\log(1+\min(t,t^{-1}))\), uniformly on compact positive \(t\)-intervals by the Riemann sum (the extra \(1\) for \(m\ge N\) divided by \(N\) vanishes). In (1) of a2b2cc4e this gives (4) on compact interior tests. It carries full mass: \(\int_0^1\log(1+t)dt/t=\sum_{k\ge1}(-1)^{k-1}/k^2=\zeta(2)/2\); reciprocal substitution gives the equal other half. For \(m=T<N\), subtraction gives exactly \(\mathbb E c_T=\sum_{j=N-T}^{N-1}T/(j+T)\le T^2/N\), proving the advertised same-finite-dimension Haar comparator. Unlike simply subtracting two separately uncontrolled native pair traces, this reference passage uses the bounded positive probability channel, local weak convergence, tightness and complete mass.

**Scope and prior work.** TRACE2031, native_prepared_opening_energy_calibration.md, already gives the finite-dimensional truncation/hook control and true prepared-open vs closed energy calibration on the canonical squared-tent band under weak Sine. We do not claim new priority for the truncated Haar law, the bare 41-adic spectrum or first-return renewal itself. New here are the true linear-clock port amplitudes with genuine marks and an \(n=33\) radial stability argument, the relative absolutely continuous radiation theorem and exact coexistence, and the complete positive reciprocal-scale probability rather than an individual tent-band difference. None proves the weak Sine or its failure in the infinite literal fixed-strength tower, and no new original unmarked value of \(J_2\) follows.
