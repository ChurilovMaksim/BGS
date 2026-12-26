# The logarithmic second-moment endpoint for circular spectral selection

**Registry:** BGS-TRACE-1596.


**Conditional theorem with sharp log-power boundary, not a native BGS estimate.** Suppose deterministic circle spectra of unit unfolded intensity satisfy the count-preserving finite-circle beta-two residual (C). If the uniform-origin count C_N in one unit interval satisfies

    sup_N E[C_N²/log(2+C_N)] < infinity,                         (O)

then the weak limit is pure unit-intensity Sine-2. More generally, for a single weak subsequence the two limiting assumptions E M=1 and E[M²/log(2+M)]<infinity suffice; M is its limiting spatial density. No weak-L² tail hypothesis or finite second moment is required. Conversely the full-intensity, nonpure conducting-arc foil may be chosen so that for EVERY delta>0,

    sup_N E[C_N²/(log(2+C_N))^(1+delta)] < infinity.             (S)

This last bound also holds with its determinant, eigenbasis and entire known literal logarithmic trace prefix matched, not with the native dynamics matched. All logarithms natural. Nothing here proves (C) or (O) for the prescribed quantum propagator.

## Input and normalization

We use the circular shielding and Jensen theorems from the following frozen prospective texts, not a claim about a generic stationary line DLR:

* circular_beta2_residual_vacuum_tilt_selection.md SHA256 3c6fd1521dba66983bb0a17a63aece99d05705affc3712de0990f206bb7f89db (§§4–5).
* nonnative_hard_arc_circular_dlr_sharpness_exact_prefix.md SHA256 dcca639a954b7b8115368caab05f608c82d451be7652333154f3cc44db468921 (§§1–5).
* Optional alternative proof below uses circular_beta2_one_void_neighbor_harnack_selection.md SHA256 de59d1d10989ae24a5d7c756ffa3e12aaafd37b728fc8c52b54de8fc52633969 (§4), itself using circular_beta2_jensen_green_density_domination.md SHA256 956ba50fc0977e5e64c3be2b67c6d9ba58bdc256fabce152d06e50ef7950eff7.

On each limit the law is the mixture of Sine_{2,M}, vacuum included. There is a possibly unobserved mark Y with M≥0, MY=0, Z=M+iY, and real W=Z². On M=0 the signed mark has (positive) density P_1(y)−E[P_M(y); M>0], where P_m(y)=m/[pi(m²+y²)]. It vanishes on the material in the sense Y=0 there. Moreover E log|W-z|≥log|1-z| for every Im z>0. Positive logarithms are integrable. The conditional expectation of the origin unit count onto the integer-translation invariant sigma-field is M, and E M is the limiting intensity (not automatically one). These are the only circular inputs for the independent proof.

## 1. Shielding transfers the critical Orlicz bound

Put f(u)=u−arctan u, so 0≤f(u)≤min(u,u³/3) by integrating u²/(1+u²). For T>0, integrating the shielding density on |y|>T gives (Y=0 contributes nothing)

    Pr(|Y|>T)=(2/pi)[arctan(1/T)−E arctan(M/T)]
              =(2/pi)[E f(M/T)−f(1/T)] ≤ (2/pi) E f(M/T).

The second equality requires E M=1. Use the convex increasing function Phi(x)=integral_0^x t/log(2+t) dt: its derivative is increasing because log(2+t)>t/(2+t) for t≥0. There are absolute constants c,C>0 such that c x²/log(2+x)≤Phi(x)≤C x²/log(2+x) for all x≥0. For the lower bound integrate over [x/2,x]; for the upper bound, x≤4 is immediate and for x>4 split at sqrt(x), using log(2+sqrt x)≥(1/2)log(2+x) and sqrt(x)²≲x²/log(2+x).

By layer cake and Tonelli, E Phi(|Y|) is bounded by an absolute multiple of E J(M), where for z>0

    J(z)=integral_0^infty [t/log(2+t)] f(z/t) dt
        ≤ z integral_0^z dt/log(2+t)
          +(z³/3) integral_z^infty dt/[t² log(2+t)]
        ≲ z²/log(2+z).

Indeed integral_0^z dt/log(2+t)≲z/log(2+z), by the same split at sqrt z for large z and boundedness for small z; the second integral is ≤1/[z log(2+z)]. J(0)=0. Thus E Phi(M)<infinity implies E Phi(|Y|)<infinity. Since MY=0 and log(2+x²) is comparable to log(2+x) on x≥0, psi(w)=w/log(2+w) satisfies E psi(|W|)<infinity. The same holds for |W-x| at any fixed real x, by monotonicity of psi and psi(2w)≤2psi(w), splitting at w=|x|. In particular E log(2+|W|)<infinity.

## 2. A real-potential lemma at one power of a logarithm

**Lemma.** Let W be real, with E[|W|/log(2+|W|)]<infinity. If E log|W-x-iy|≥log|a-x-iy| for all x real, y>0, and fixed real a, then W=a almost surely.

Write D_y(x) for the nonnegative difference. It is finite and continuous on R and jointly smooth in the upper half-plane: on compacta with y≥eta>0, the logarithm is bounded below by log eta and above in absolute positive part by C+log(2+|W|); first derivatives are bounded by 1/eta and higher derivatives locally by constants. For b>0,

    P_b * D_y = D_{b+y}.

For each real t, the scalar logarithm has this Poisson identity: differentiate in y, use 2-Cauchy stability P_b*P_y=P_{b+y}, then fix the common additive constant by subtracting log y and letting y→infinity. The latter limit is justified, for y≥1, by the logarithmic integrability of the Cauchy kernel; it applies for each fixed t. Absolute Fubini with W follows from the fixed-y lower bound log y and the upper bound C_y+log(2+|W|)+log(2+|x|+|v|) against P_b(v)dv.

If D_y is nonzero for any y, there is a bounded interval I of positive integral. For fixed real x, b P_b(x-u)≥1/(2pi) uniformly for u in I once b≥sup_I|x-u|. Hence b D_{y+b}(x)≥c_I>0 for all large b, and

    integral_e^infty D_{b+y}(x) db/log b = infinity.

On the other hand, subtracting log(b+y) inside each logarithm yields

    D_{b+y}(x) ≤ (1/2) E log(1+(W-x)²/b²).

Uniformly for w≥0 there is an absolute upper bound

    K(w)=integral_e^infty log(1+w²/b²) db/log b ≲ w/log(2+w).

For 0≤w≤16 the bound follows from log(1+w²/b²)≤w²/b², with K(0)=0. For w>16 split at sqrt(w) and w. On [e,sqrt w] the crude bound C sqrt(w)log(2+w) is ≤C' w/log(2+w), since (log(2+w))²/sqrt(w) is bounded there. On [sqrt w,w], 1/log b≤2/log w; change variables b=w v and use integral_0^1 log(1+v^(-2))dv<infinity. On [w,infinity) bound by w²/b² and 1/log w. This proves the claimed bound at both endpoints. Tonelli and E psi(|W-x|)<infinity contradict divergence above. Thus D_y=0 for every y. Differentiating in y gives P_y*law(W)=P_y*delta_a, and letting y↓0 against compact continuous tests gives law(W)=delta_a. Applying the lemma with W=Z² and a=1 shows M=1 a.s., since Re Z≥0 and no pure imaginary square is one.

## 3. Observable finite-count version

Condition (O) gives uniform integrability of C_N, since Phi(x)/x→infinity. At any subsequential weak limit stationarity and finite intensity give no deterministic endpoint atoms, so the unit count converges in law. Passing truncated first moments and then removing the truncation gives E C=lim E C_N=1. Fatou/truncation gives E Phi(C)≤liminf E Phi(C_N)<infinity. Conditional Jensen for the convex Phi and M=E[C | invariant sigma-field] gives E M=1 and E Phi(M)≤E Phi(C)<infinity. Apply §§1–2 and use tightness. This proves the assertion without invoking finite-units prelimit second-moment uniform integrability. Replacing sup_N by finite limsup is equivalent after omitting finitely many levels.

## 4. Sharpness in the logarithmic-power scale, including the finite arrays

For the conducting arc M=rho(Phi_0), Phi_0 uniform on the angle circle and rho² asymptotic to cot(a/2)/(a−|phi|) at the two edges. Hence (tail coefficient c=cot(a/2)/pi)

    Pr(M>T)~c/T²,
    E[M²/(log(2+M))^beta]<infinity iff beta>1.

This alone is not a finite-array uniform moment bound. Fix beta>1. Define ell(x)=log(A+x), A>=max(e,exp(2beta)), and Phi_beta(x)=integral_0^x t/ell(t)^beta dt. Its derivative is increasing (ell(t)≥2beta). For fixed beta, Phi_beta(x) is comparable on [0,infinity) to x²/(log(2+x))^beta; prove as in §1 by splitting at sqrt x (the small range is bounded with beta-dependent constants). Moreover Phi_beta is convex. Conditional on the fixed spatial center in the parent ensemble, write C for the unfolded unit-window count, lambda for its local mean. Determinantal projection gives E C²≤lambda²+lambda. For lambda≤1 use Phi_beta(C)≲_beta C². For lambda>1, on C≤lambda use monotonicity; on C>lambda use Phi_beta(C)≲_beta C²/ell(lambda)^beta. Consequently

    E_parent[Phi_beta(C)] ≲_beta lambda + Phi_beta(lambda).

The center average of lambda is 1. Jensen on the unit spatial interval and translation invariance of the origin bound the center average of Phi_beta(lambda) by integral Phi_beta(rho) dphi/(2pi), independent of dimension and finite by the edge asymptotic. This proves the uniform *outer expectation* of the center-averaged moment of the random parent array. Impose bounds on these spatial moments at beta_j=1+1/j by thresholds 2^(j+4)(1+C_j) at each size: Markov and union give probability at least 15/16 simultaneously. Intersect with the high-probability events for weak local convergence and (C) and, if desired, the subquadratic constraints of the conducting-arc proof. Select deterministically there, discarding finitely many sizes if necessary. Bounds for any beta>1 follow by growth domination at infinity and boundedness near zero, since some beta_j≤beta. Exact replication and the rigid whole-cell prefix correction leave *all fixed microscopic local count laws unchanged* at sufficiently large sizes by §5 of the foil, so the estimates survive the determinant/eigenbasis/full literal prefix improvement. On this nonpure limit a bound with beta=1 is impossible by §§1–3. Stronger still, the mean of C²/log(2+C) at finite sizes tends to infinity along that convergent foil by Fatou, convexity, and the divergence for M.

## 5. Short alternative, and general weighted consequence

If the Green/Harnack quantitative theorem §4 of the input note is used, any nonpure full-mean limit obeys T E[M;M≥T]≥c>0 for all sufficiently large T. For every measurable nonnegative w on [1,infinity) with integral_1^infty w(t)dt/t=infinity, Tonelli gives

    E[ M integral_1^(max(1,M)) w(t)dt ] = infinity

provided w is integrable on each bounded subinterval (so divergence is at infinity). Indeed the left side equals integral_1^infty w(t) E[M;M≥t]dt. Taking w(t)=1/log(2+t) yields the selection criterion, and further iterated logarithms are allowed. The positive-count log-power sharpness refers to the beta family above; no assertion of equivalence or necessity of (O) for genuine Sine convergence outside these examples is made.
