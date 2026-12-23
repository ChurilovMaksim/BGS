# Actual three-clock Hamiltonian ellipticity and positive two-hop crowding bridge

**BGS-TRACE-1045.**

Literal fixed map \(U=e^{iN\tau A}M\), \(\tau=10^{-80}\), \(N=41^n\), \(A=\operatorname{Op}_N(g)\), and \(U_s=e^{isA/N}U\). This establishes a native deterministic, uniform lower bound on \(\|A\psi\|\) in any sufficiently narrow spectral subspace, a sum-of-positive-rows inequality for the unweighted microscopic gap count, and an exact limitation on finite smooth rank-one frames. It does not bound the previously isolated one-hop kinetic measure or the required two-hop microscopic row moment.

## 1. Literal classical three-clock certificate

Use angular variables \(u,p\) in radians and
\[
 V(u)=.1\cos u-.05\cos6u+.9\cos7u-.05\cos8u+.01\sin u+
 .005\sin2u+.0025\sin5u+.005\sin6u-.005\sin8u-.0025\sin9u,
\quad a(u)=(1+\cos7u)(1-\cos u)/100 ,
\]
\[
 g(u,p)=V(u)+a(u)(-.6\cos p+.8\sin p),\qquad S=\begin{pmatrix}3&4\\2&3\end{pmatrix}.
\]
It suffices first to check the bare classical map. In coordinates \(v=3u+4p\bmod2\pi\), each of the four sheets \(h=0,1,2,3\) has
\[
 g_0(u,v)=g(u,(v-3u)/4+h\pi/2),\quad
 g_1(u,v)=g(v,(3v-u)/4+3h\pi/2),\quad
 g_2(u,v)=g(6v-u,(17v-3u)/4+9h\pi/2).
\]
The formulas ignore only whole \(2\pi\) turns. From the sum of absolute Fourier coefficients, \(|g_j-.9\cos(7u_j)|\le .27\), \(\|V'+6.3\sin7u\|\le .925\), \(\|a\|\le.04\), \(\|a'\|\le.16\). Hence if both \(|g_0|,|g_1|\le .0002\), their coordinates are within .06 of some \(u_i=(2i+1)\pi/14\), \(v_j=(2j+1)\pi/14\). Indeed \(|\cos(7u_j)|\le .301\).

On each of the \(14^2\cdot4\) closed .06 boxes, use
\[
 T(u,v)=(u+(-1)^i g_0(u,v)/6.3,\quad v+(-1)^j g_1(u,v)/6.3).
\]
The off-axis derivatives are at most \(.01/6.3\); each diagonal is at most \(1-\cos .42+(.925+.16+.03)/6.3\) in absolute value. Thus the max-norm contraction factor is less than .267. Center displacement is at most \(.27/6.3\), and \(.27/6.3+.267(.06)<.06\). There is one and only one joint zero of \(g_0,g_1\) in each box. The fixed integer replay below finds \(|g_2|>.00291\) at all those roots. The integer trial lower bound is >.0029175, leaving margin for the trial-to-root error and truncation in the stated .00291 root bound. Its trial max center distance is <.019; max equation residual is <\(4.2\cdot10^{-23}\). To pass trial to root, use \(\|z-z_*\|\le \max(|g_0|,|g_1|)/(6.3(1-.267))\). Since \(\|\nabla_{u,v}g_2\|_1\le 7(7.225+.16)+5(.04)<52\), any \(\max(|g_0|,|g_1|)\le .0002\) must have \(|g_2|>.00291-52(.0002)/(6.3(1-.267))>.0002\). Thus
\[
 \inf_z\max_{j=0,1,2}|g(S^jz)|>.0002 .
\]
The reverse-time statement is the same after precomposing by \(S^{-2}\). The angular Hamiltonian kick vector field has sup norm below 100 and \(\|S\|_\infty,\|S^{-1}\|_\infty\le7\). Through two dates, the finite displacement and the displayed derivative bounds cost less than \(10^5\tau\), for either time orientation; thus the margin transfers to \(\inf_z\max_{j\le2}|g(F^{\pm j}z)|\ge .0001\), with enormous room.

### Reproducible exact integer certificate

All following operations are integer truncation toward zero with scale \(D=10^{40}\). Set \(P=\lfloor\pi D\rfloor=31415926535897932384626433832795028841971\); the bound on \(\pi\) may be checked by the alternating Machin series \(16\arctan(1/5)-4\arctan(1/239)\) with 40 terms. Reduce each angle to \([-P,P]\) modulo \(2P\), then take 41 sine/cosine Taylor terms. The reduced arguments are bounded by \(\pi\), full arguments used by the replay are below \(10^3\), and changing \(\pi\) by \(D^{-1}\) changes the reduced argument by fewer than \(10^3/D\). Starting at term 2 each recurrence has multiplier below one, so truncation error accumulated through 40 steps and summed is less than \(10^4/D\). The sine/cosine Taylor tails at order 80 are much smaller. The rescaled expression for \(g\) and fixed quarter-angle truncations hence have error \(<10^{-32}\) at every trial, independently of how those trial values were produced. No correctness of floating point centers is assumed.

The [exact integer verifier](../../computations/verification/native_hamiltonian_ellipticity_integer.py) uses the displayed scale and integer truncation rule, checks the Machin enclosure of pi, and repeats all 784 contractions with explicit error checks active in both ordinary and optimized Python.

The three rescaled diagnostics were \(29175642928791554868945364548261826510\), \(419184816020652914\), \(183165082724517835275254126391864440484\). This is a finite root residual replay with fixed analytic margins, not sampling the torus.

## 2. Native quantum ellipticity and true spectral windows

Fixed-time Egorov and the product calculus give
\[
 B_N:=\sum_{j=0}^2\operatorname{Ad}(U)^j(A^2)=
 \operatorname{Op}_N\left(\sum_{j=0}^2(g\circ F^{\pm j})^2\right)+O_\tau(N^{-1}) .
\]
The symbol in parentheses is \(\ge10^{-8}\) everywhere. Quantizing the smooth square root of that symbol minus \(10^{-8}/2\) proves \(B_N\succeq 10^{-8}I/4\) eventually, by one fixed product estimate. The same holds with a slightly smaller margin for \(U_s\) uniformly on \(|s|\le N^\delta\), \(0<\delta<1\): \(\|U_s-U\|\ll N^{\delta-1}\), so the three bounded-length terms change by \(o(1)\). No long-time propagation is used.

In particular for each eigenstate, \(s_a=\langle\psi_a,A^2\psi_a\rangle\ge c_A>0\). There is a stronger subspace version. If \(P_I\) is a spectral projector of \(U_s\) on a circular arc \(I\) of width \(d_I\), \((U_s^j-\lambda_I^j)P_I=O(jd_I)\) in norm, hence
\[
 P_I A^2 P_I \succeq (c_A-C d_I)P_I.
\]
It is a uniform coercive column norm on microscopic spectral subspaces and on all sufficiently narrow fixed arcs. It is not coercivity of \(P_I A P_I\).

## 3. Exact unweighted spectral moment from positive Hamiltonian row moments

In any eigenbasis write \(w_{ab}=|A_{ab}|^2\). By self-adjointness, both row and column sums are \(s_a\ge c_A\) on their respective labels. For any nonnegative kernel \(K\) and \(p\ge1\), the pointwise Jensen bridge is
\[
 \left(\frac1N\sum_b K(\theta-\theta_b)\right)^p
 \le c_A^{-p}\frac1N\sum_a
       \left(\sum_b w_{ab}K(\theta-\theta_b)\right)^p .       \tag{1}
\]
Indeed the average of row masses on the right before taking powers is
\(N^{-1}\sum_b s_b K(\theta-\theta_b)\).
For \(K=\mathcal P_\rho\), \(p=2\), integration gives the exact positive Abel-energy bound
\[
 \sum_m \rho^{2|m|}|q_m|^2
 \le c_A^{-2}\sum_m \rho^{2|m|}p_A(m),\qquad
 p_A(m)=N^{-1}\sum_a|\sum_b w_{ab}e^{im\theta_b}|^2.         \tag{2}
\]
The right positive gap measure is the actual **two-hop** \(\nu^{A,2}\), not kinetic \(\mu^A\). With a box kernel, or by partitioning into arcs of width comparable to \(R/N\), (1) similarly controls the unweighted micro pair mass by a constant times \(\nu^{A,2}\) mass in a comparably sized arc about zero: same-bin pair counts and immediate neighboring counts are comparable by Cauchy across bins. Thus genuine actual \(\nu^{A,2}([-R/N,R/N])\lesssim R/N\) would prove a bounded unweighted Abel energy, unlike the analogous one-hop statement. Existing results on \(p_A\) only yield \(O(N/\log N)\) in (2), already the unweighted coarse scale.

There is an alternative finite operator identity. For \(P=P_I\) put \(C=APA\), positive. The Fejér-weighted average, normalized by dividing by \(J\), of \(\|P A U_s^j A P\|_{\mathrm{HS}}^2\) at \(|j|<J\) equals
\[
 \sum_{c,d}|C_{cd}|^2\left|\frac1J\sum_{a=0}^{J-1}e^{ia(\theta_c-\theta_d)}\right|^2
 \ \ge \sum_c C_{cc}^2 \ge [\operatorname{Tr}(P A^2)]^2/N \ge c_A^2(\operatorname{rank}P)^2/N .
\]
This follows from \(\|P A U_s^j A P\|_{\mathrm{HS}}^2=\operatorname{Tr}(C U_s^j C U_s^{-j})\). It neither requires simple eigenvalues nor excludes exact aliases. It retains diagonal terms; such terms must be handled separately if one tries to estimate centered kinetic speed.

## 4. Exact limitations of one-hop finite frame arguments

For any list of \(L\) fixed matrices \(G_\ell\), even depending on N, and spectral subspace \(P_I\) with dimension at least \(L+2\), choose unit \(\phi\in P_I\) and unit \(\psi\in P_I\) orthogonal to \(\phi\) and all \(P_I G_\ell\phi\). Then every matrix element \(\langle\psi,G_\ell\phi\rangle\) vanishes exactly. Such an actual arc exists with width \(C_L/N\) by pigeonhole. Hence a finite **basis-free rank-one lower frame** on all microscopic spectral subspaces cannot hold. This does not exclude a Hilbert–Schmidt aggregate inequality, nor a lower bound restricted to individual distinguished eigenvectors. Taking a finite list of \(U\)-conjugates or commutators does not repair it; on each eigenpair those linear operations only supply gap-dependent factors of the same matrix element.

Using positive \(A^2\) as a one-hop replacement also directly fails at the relevant scale: its one-hop weighted measure has diagonal atom at least \(|\operatorname{tr}_N A^2|^2\to c_0^2>0\), by Cauchy, whereas the desired microscopic mass is \(O(R/N)\). The positive column ellipticity above therefore gives a useful two-hop frame but no one-hop kinetic estimate.

Finally for a b-block tuple expansion \(U^b=\sum_a\kappa_a F_a\), one has exactly
\[
 \sum_a \kappa'_a F_a=\partial_\tau U^b=
 iN\Big(\sum_{j=0}^{b-1}\operatorname{Ad}(U)^j A\Big)U^b .
\]
In eigenbasis the right entry is \(iN\lambda_c^b\sum_{j<b} e^{ij(\theta_a-\theta_c)}A_{ac}\). This is a *coherent* derivative in the coefficients. The independently obtained relative-uniform p-law lower frame for random \(F_a\) controls incoherent squares, not the derivative vector's overlap, and gives no such lower bound on \(A_{ac}\). Exact b=42 nonalias concerns equality and cannot supply control of nearby phases. No full form-factor or native Heisenberg-time row bound is claimed.
