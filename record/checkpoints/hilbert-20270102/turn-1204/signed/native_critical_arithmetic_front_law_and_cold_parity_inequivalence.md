# The arithmetic law of the two bare critical clocks, and an exact parity distinction at the literal coupling

Take \(N=41^n\) and ANY original band clock \(m_\epsilon\) of parity \(\epsilon=0,1\). Let \(U(m;t)\) be the true once-counted unmarked \(\lceil m/2\rceil\)-flight union on distinct primitive geometries at parameter \(t\), with the original hard labels and no other pruning. Put
\[
  Z_{n,\epsilon}=-{\pi^2\over4}(N/m_\epsilon)^2\Re U(m_\epsilon;0).
\]
There are three separate conclusions; do not apply bare sizes or signs to the cold nonlinear statistic.

1. The deterministic pair \((Z_{n,0},Z_{n,1})\) has a joint empirical limit in law along the **entire sequence of exponents n with equal counting weight**. We calculate it from one uniform real fraction and one independent uniform compatible residue; this is a limit theorem, not an independence assumption about physical quantum orbits. Its two components are not independent.
2. With constants \(0<c<C\), the limit \((Z_0,Z_1)\) satisfies for all large \(x\)
\[
 \Pr(Z_0<-x,\ Z_1>x)\ge c x^{-1/2},\qquad \Pr(Z_0>x,\ Z_1>x)\ge c x^{-1/2},
 \qquad \Pr(\max_\epsilon |Z_\epsilon|>x)\le Cx^{-1/2}.                         \tag{1}
\]
Its moment threshold is exactly 1/2 for each component and the maximum. All empirical absolute \(p\)-moments for \(0<p<1/2\) converge to their limit moments; for \(p\ge1/2\) they tend to infinity. In particular these are signed two-parity spikes at the *critical unshifted threshold*, not effects of choosing another threshold after looking at the register.
3. At a positive lower density of genuine exponents \(n\), simultaneously at EVERY even/odd pair of band clocks, the two real **literal** normalized scores \(A_m=\Re U(m;10^{-80})/m^2\) are nonzero and \(A_{m_0}\ne q A_{m_1}\) for EVERY nonnegative real algebraic \(q\). More generally a nonzero nonnegative algebraic sum of the even scores cannot equal a nonnegative algebraic sum of odd scores (or vice versa if only odd weights are nonzero). On a set of positive lower density, no nonempty nonnegative algebraic sum of the scores across both parities can vanish. Thus even a *single* common parity-independent exact clock coefficient is impossible on positive lower density; 800e38cd and 1333e99d may still have the same limits or agree to every inverse power. The cold assertions are exact finite algebraic inequivalences, NOT a sign or magnitude result. No asymptotic cold \(J_2\) conclusion.

## The limiting probability space

Start with the complete native bare specialization 0ebb424505c625b28aca0f62d34a1016346310d4d25d416e3ab996e765919b96 (4), uniform in all the original \(m\). Use \(\lambda=3+2\sqrt2,\ A=\pi/\sqrt 2,\ T_n=\log_\lambda(AN)=b+rn,\ u_n=\lfloor T_n\rfloor,\ t_n=T_n-u_n,\ r=\log_\lambda41\). Write \(h(t)=H(\lambda^t)\), \(H(z)=\int_{z/\lambda}^{z}\sin(v)/v\,dv\), and define
\[
 C_i(t)=\sum_{s\in\mathbb Z}h(t-s)h(t-i+s),\qquad 0\le t\le1,\ i\in\mathbb Z.
\]
We have \(|h(t)|\le C\lambda^{-|t|}\), \(|h'(t)|\le2\log\lambda\) (differentiate at both ends), hence \(C_i\) is uniformly Lipschitz and \(|C_i(t)|\le C e^{-c|i|}\) for fixed \(c>0\). Lipschitz follows by bounding the absolute sum of the *other* translated factor by a common constant. At a fixed or growing positive slip \(d\), the original field \(J_d(\epsilon)\) is \(C_{d+\epsilon-2u_n}(t_n-\log_\lambda(1-\lambda^{-d}))\), exactly. The shift in its argument is \(O(\lambda^{-d})\); use the same uniform bounds on the slightly larger bounded \(t\)-interval. For \(d\) between \(u_n\) and \(3u_n+10\) the aggregate shift error is \(O(\mathrm{poly}(n)e^{-cn})\) since \(K_{d,N}\le C(1+d)^2\); outside, both geometric envelopes and the same polynomial bound give that error. Thus, with \(j=d-2u_n\), the original \(Z_{n,\epsilon}\) equals
\[
    \sum_{j:2u_n+j>0} K_{2u_n+j,N} C_{j+\epsilon}(t_n)+o(1)                  \tag{2}
\]
uniformly for both parities and ALL representative choices. The cutoff \(n\) in the 41-valuations is inactive on every \(d=O(n)\) for large \(n\).

Let \(G=\mathbb Z/5\mathbb Z\times\mathbb Z_{41}\), the inverse limit of residues modulo \(5\cdot41^h\). Take \(w\) Haar on \(G\), \(t\) independent uniform on \([0,1]\). For \(w+j\), define \(K(w+j)=1\) if its mod-5 component is nonzero and \(K(w+j)=41^{2(1+v_{41}(w+j))}\) otherwise (any value on the null infinite-valuation set). The common two-component law is
\[
                  Z_\epsilon=\sum_{j\in\mathbb Z}K(w+j) C_{j+\epsilon}(t).     \tag{3}
\]
For \(y\ge1\), \(\Pr(K(w+j)>y)\le C/\sqrt y\) directly by uniform residues. Almost surely these weights are eventually \(\le\exp(c|j|/2)\) in both directions, by the summable union bound. Hence (3) converges absolutely despite infinite mean of individual positive \(K\).

For clarity, convergence of (2) to (3) is not inferred by pretending the integer \(2u_n\) is random at all primes. For fixed truncations \(|j|\le R,\ v_{41}\le V\) (cap higher valuations at \(V\)), the pair is a bounded function continuous in its real \(t\) argument on each finite residue cell of \(2u_n\bmod 5\cdot41^{V+1}\). The number \(r\) is irrational: a putative \(\lambda^p=41^q\) with nonzero integers \(p,q\) would give \(\lambda^{-p}=41^q\) by conjugation. For each fixed modulus \(Q=5\cdot41^{V+1}\), the sequence \(T_n\) mod \(Q\) is equidistributed on the continuous circle (each nonconstant Fourier average is a bounded geometric series divided by the number of exponents). Decomposing that circle into integer cells gives the joint uniformity of \((u_n\bmod Q,t_n)\); multiplication by two permutes the odd residues. Endpoint ties are null. Thus the truncated empirical laws converge; the probability of a wrong cap within \(|j|\le R\) is \(O(R41^{-V})\) in the limit.

Here is explicit empirical tightness of the discarded tails (needed for the unbounded weights). Write \(1\le n\le X\) and \(D_X=C_1X\) for a sufficiently large fixed \(C_1\). Contribution from \(d>D_X\) is uniformly \(O(e^{-c'X})\), since \(2u_n\le2rX+O(1)\) and \(K_{d,N}\le C(1+d)^2\). If the absolute geometric tail \(|d-2u_n|>R,\ d\le D_X\) exceeds a fixed \(\delta>0\) then some \(d\) has \(K_{d,N}>c_2\delta\exp(c|d-2u_n|/2)\), since the remaining exponential summation is bounded. For large \(R\) this forces \(5\mid d,\ v=v_{41}(d/5)\ge c_3R-C_\delta\) and \(|d-2u_n|\le C_\delta+C_3(v+1)\). Each \(d\) can thus affect only \(O_\delta(v+1)\) exponents because \(u_n=rn+O(1)\); the number of such \(d\) up to \(D_X\) at level \(v\) is \(\le D_X/(5\cdot41^v)\). The upper empirical density is at most \(C_\delta\sum_{v\ge c_3R-C_\delta}(1+v)41^{-v}=o_R(1)\). The limiting series tail tends to zero in probability as already shown. First remove the valuation cap at fixed \(R\), next send \(R\) to infinity. This establishes the full joint weak limit. Formula (3) also gives an immediate upper bound in (1): if the smoothed sum exceeds \(x\), then \(K(w+j)> c'x\exp(c|j|/2)\) for some \(j\); sum \(C x^{-1/2}e^{-c|j|/4}\).

## An analytically certified sign-changing pair of convolution slots

Take \(t_*=\log_\lambda3\). Then \(H(3)>5/4\) and \(H(3\lambda)<-1/5\). For reproducible elementary verification let \({\rm Si}(z)=\int_0^z \sin(t)/t\,dt\). Taylor-truncate its series after the \(z^{81}\) term; by the sine Taylor remainder
\[
 \left|{\rm Si}(z)-\sum_{k=0}^{40}{(-1)^k z^{2k+1}\over(2k+1)(2k+1)!}\right|
 \le {z^{83}\over83\cdot83!}.
\]
At rational inputs this gives \({\rm Si}(3)>46/25\), \({\rm Si}(35/2)<157/100\) (finite rational certificates). Since \(3/\lambda<13/25\), \(|3\lambda-35/2|<1/50\) and \({\rm Si}\) is 1-Lipschitz, the asserted \(H\) bounds follow. Integration by parts gives \(|H(z)|\le2\lambda/z\), and trivially \(|H(z)|\le z\). In \(C_{-1}(t_*)\) the two central terms are precisely \(2H(3)H(3\lambda)<-1/2\); all others together have modulus at most \(4\sum_{v\ge1}\lambda^{-2v}=4/(\lambda^2-1)\). In \(C_0(t_*)\) the central term is \(H(3)^2>25/16\) and the remaining modulus is at most \(4\lambda/(\lambda^2-1)\). Consequently on some fixed OPEN interval \(J\) about \(t_*\), \(C_{-1}(t)<-1/4,\ C_0(t)>1/2\). This is an actual reversed sign at successive true parity indices, not a phase guess.

There also exists a fixed positive integer \(j_+\) and \(b_+>0\) with both \(C_{j_+}(t),C_{j_++1}(t)>b_+\) for every \(0\le t\le1\): in the interval \(t\le s\le j-t\) both sine arguments are \(\le1\), giving at least \(c(j-2t-1)\lambda^{-(j-2t)}\); the two exterior geometric tails are \(O(\lambda^{-(j-2t)})\). Choose \(j_+\) large but FIXED. This differs from incorrectly assigning nonnegative sign to all annular Fourier coefficients.

For either marked index \(j_*=-1\) or \(j_+\), condition on mod-5 zero and exact valuation \(v_{41}(w+j_*)=s\), probability \((1/5)(40/41)41^{-s}\). For \(0<|e|<41^s\), \(K(w+j_*+e)\le C(1+|e|)^2\) deterministically. At all larger \(|e|\), conditional union bound using the unconditional marginal tail gives probability at most \(C41^s\sum_{|e|\ge41^s}e^{-c|e|/4}=o_s(1)\) of even one weight greater than \(\exp(c|e|/2)\). On the remaining at least half the conditional event, all competitors of this spike in BOTH sums have total absolute size \(O_{j_*}(1)\), whereas \(K(w+j_*)=41^{2(s+1)}\). For \(j_*=-1\) also restrict the independent \(t\) to \(J\). For \(j_+\) no \(t\) restriction. Choose \(s=s(x)\) minimal above a fixed bound so that the genuine spike exceeds \(2x\) plus the competitor bound in both coordinates, after multiplying by the fixed signed lower magnitudes of its two slots. Then \(41^{-s}\asymp x^{-1/2}\). The two open sign events in (1) follow, proving the sharp joint cone and marginal tail exponents.

For empirical moments the counting argument above also gives
\[
     \#\{1\le n\le X:\max_\epsilon |Z_{n,\epsilon}|>x\}\le C X/\sqrt{x}
\]
for \(x\ge1\), after enlarging \(C\) to cover finitely many original small levels and bounded approximation errors uniformly. Indeed a contributing \(d\le D_X\) must satisfy \(K_{d,N}\ge c_4 x\,\exp(c|d-2u_n|/2)\), so \(v\ge j=\lfloor\log_{41}\sqrt{x}\rfloor-O(1)\) and it affects only \(O(1+v-j)\) exponents, provided \(x\) exceeds a fixed constant. Summing \(D_X(1+v-j)/41^v\) gives the bound, using positive \(d\) from 1 rather than adding one item to every high valuation count. The omitted \(d>D_X\) tail is harmless. Uniform integrability for \(p<1/2\) now follows by integrating the tail; the genuine lower cones in (1) and bounded truncation/weak convergence give divergence even at \(p=1/2\). The components of (3) cannot be independent: the joint probability in the opposite-sign cone is order \(x^{-1/2}\), whereas independence and the two marginal upper bounds would give \(O(x^{-1})\).

## Exact implication on the physical nonlinear clocks

Take fixed \(x>1\) large in (1), with a slightly smaller open cone if needed, e.g. apply the lower bound with \(2x\). Weak convergence and the uniform-in-clocks bare formula give positive lower density of \(n\) on which all even bare reals and all odd bare reals have strict opposite signs, and positive lower density on which both have the same strict sign. Use here the single scale \(N\) shared by both clocks; all \((m_\epsilon/N)^2\) are positive. As established via the original Bloch-plane finite coefficients in TRACE1958 §1 and the Lindemann–Weierstrass specialization in 0ebb4245 §4, vanishing of a real algebraic linear combination of these finite fixed-label scores at nonzero algebraic \(\tau\) would force its bare value to vanish. On the first class of levels all differences of the two indicated nonnegative algebraic clock sums have a strict bare sign when the combined weights are not zero; on the second class all nonempty sums have a strict bare sign. This proves 3, with no inference about the signs at \(\tau\) and no exchange of specialization with limiting probability measures. The heavy-tailed joint law (1) is for the linear comparator only; exact finite algebraic parity inequivalence is for the real nonlinear experiment.
