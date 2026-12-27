# Actual Hamiltonian and bare transition transport at Heisenberg clocks

**BGS-TRACE-1044.**

Use the original zero-character \(U=KM\), \(K=e^{iN\tau A}\), \(N=41^n\), \(\tau=10^{-80}\), and the unchanged kick generator \(A=\operatorname{Op}_N(g)\), with \(g\) real, centered and nonzero. The normalized Hilbert--Schmidt norm is \(\|B\|_{2,N}=(N^{-1}\operatorname{Tr}B^*B)^{1/2}\), and \(\operatorname{tr}_N=N^{-1}\operatorname{Tr}\). Write \(F\) for the actual classical map, \(g_j=g\circ F^{j}\), \(c_r=\int g g_r\), \(c_0=\int g^2>0\). Its area measure is exponentially mixing, and its mixing Gibbs coding supplies the usual stationary relative estimate for two cylinders separated by \(d\) dates: the error is \(O(e^{-c d})\) times the product of their masses. In the actual corpus this is the stationary version of the fixed-window Ruelle argument [TRACE-651, §5](physical_native_raw_leclerc_pressure_prefix.md), with the related [asynchronous crossover](physical_native_raw_asynchronous_crossover.md) for fixed-window applications; the stationary estimate is proved directly below; bounded distortion and the rank-one transfer gap make the constants independent of the two word lengths. For the stationary Gibbs estimate, normalize the one-sided Ruelle operator by \(\mathcal L1=1\), \(\mathcal L^*\mu=\mu\). Uniform cylinder distortion gives \(\|\mathcal L^{|I|}1_I\|_{\mathrm{Hölder}}\le C\mu(I)\) for every finite cylinder \(I\), with the same mean. The rank-one gap applied across the free gap of length \(d\) therefore gives the relative error \(Ce^{-cd}\mu(I)\mu(J)\) for the later cylinder event \(J\); summation over partition atoms extends it to bounded block functions. The quantum inputs are the literal normalized trace theorem for fixed words in \(K,M\), the logarithmic smooth-symbol Egorov corridor, and the short scalar trace bound. This note does not assume microscopic occupation estimates.

There are two distinct actual conclusions: (i) quantitative positive-kick transport of most original eigenstates' *magnified* spectral rows on most Heisenberg clocks, plus a qualitative bare/kick unitary version; (ii) exact positive microscopic kinetic observable for the flow of actual very long powers under positive and negative changes of the one Hamiltonian coefficient. Neither determines the complete signed form factor.

## 1. Positive transition measure and density-one magnified rows

Use an eigenbasis \(U\psi_a=e^{i\theta_a}\psi_a\) (radian phases). For \(D=A,M,K\) put \(w_{ab}=|\langle\psi_a,D\psi_b\rangle|^2\), \(s_a=\sum_b w_{ab}\), and define a finite positive measure and its nonnegative Fourier coefficients by
\[
 \nu^{D,2}_N=\frac1N\sum_{a,b,c} w_{ab}w_{ac}\,
                     \delta_{\theta_b-\theta_c},\qquad
 p_D(r)=\widehat\nu^{D,2}_N(r)
       =\frac1N\sum_a\left|\sum_b w_{ab} e^{ir\theta_b}\right|^2.
 \tag{1}
\]
The sign of the Fourier convention is immaterial here: this measure is even and its coefficients are real and nonnegative. It is not the ordinary unweighted spectral pair measure. For either unitary \(D=M,K\), \(s_a=1\) exactly and
\[
        p_D(r)\longrightarrow0 \quad (r\ne0 \text{ fixed}).
 \tag{2}
\]
Indeed the row transform is the diagonal of \(D U^r D^*\). Its diagonal is unchanged by averaging \(J_0\) conjugations by \(U\), for each fixed \(J_0\). For two unequal dates the normalized HS Gram trace tends to zero by literal fixed-word freeness: \(U=KM\) and \(M\), or \(U=KM\) and \(K\), are free group bases by Nielsen substitution, and the words \(D U^r D^*\) and \(U^h\) do not commute for \(r,h\ne0\). The squared HS norm of the average tends to \(1/J_0\). Take a limsup and then \(J_0\to\infty\). Thus \(\nu^{M,2}_N,\nu^{K,2}_N\) tend weakly to Haar; no claim is made for growing \(r\) in (2).

For \(D=A\) there is the stronger uniform estimate for some \(\epsilon>0\):
\[
        p_A(r)= |c_r|^2 + O_\tau(1/\log N),
                    \qquad |r|\le\epsilon\log N .             \tag{3}
\]
Here is the quantitative ingredient. Put \(B_r=A U^r A U^{-r}\). Its diagonal differs from the row transform in (1) by the unit multiplier \(e^{-ir\theta_a}\); its trace is \(c_r+O_\tau(N^{-\eta})\) uniformly in this range by the product/trace calculus. Precisely \(B_r\) is approximated in operator norm by the quantization of \(h_r=g g_r\) or \(g g_{-r}\), according to Egorov orientation. For \(r<0\), \(h_{-r}=h_r\circ F^{-r}\), so all subsequent covariance bounds are identical. The finite \(C^k\) norms of these smooth symbols are \(O(e^{C_k|r|})\). The same calculus after \(J=\lfloor\epsilon\log N\rfloor\) conjugations approximates normalized HS inner products of centered copies by the corresponding classical correlations with uniform power-small error: the finite Fourier sine-commutator estimate gives time-dependent error \(N^{-2}e^{C(|r|+J)}\) at each kick, the exact metaplectic step adds no Egorov error, and Weyl product/Parseval cost at worst \(N^{-1}e^{C(|r|+J)}\). Choose \(\epsilon\) small for all the finitely many derivative norms used. The smooth-based logarithmic corridor also gives this directly. This proves the claimed approximation with a possibly smaller power \(\eta>0\).

Uniformly in \(r\), the classical correlation sum of \(h_r-c_r\) is absolutely bounded. For \(r\ge0\), \(1\le d\le r\), the variable \(g_0\) is isolated from the remaining three factors at dates \(d,r,r+d\) by a gap \(d\). Truncate the Hölder functions on the Gibbs coding to cylinders of radius \(\lfloor d/4\rfloor\) about their respective dates. This costs \(O(e^{-c d})\) in supremum norm, independent of \(r\). The product of the three truncated functions belongs to the single *future block* extending from its earliest to its latest date, even though its cylinders may have a long blank. The uniform two-cylinder relative estimate gives \(O(e^{-c d})\) for the difference between the four-point expectation and the product of the two block means, by expanding the bounded block functions on their respective partitions and summing the products of word probabilities. The first true mean is zero, so the four-point expectation is \(O(e^{-cd})\); center by \(c_r^2=O(e^{-2cr})\). For \(d>r\), isolate the blocks \([0,r]\) and \([d,d+r]\), approximate their endpoint functions with coding radius \(\lfloor(d-r)/4\rfloor\), and use the same gap estimate to get \(O(e^{-c(d-r)})\) for the centered covariance. The \(r=0\) argument uses just the latter case. Thus
\[
 \sum_{d\in\mathbb Z}
   \left|\int (h_r-c_r)((h_r-c_r)\circ F^d)\right|\le C_\tau ,
 \tag{4}
\]
without derivative growth in \(r\). Applying this to the logarithmic conjugation average of \(B_r-\operatorname{tr}_N(B_r)I\) gives squared normalized HS norm \(O(1/\log N)\) by the triangular average. Its diagonal is unchanged on conjugating by \(U\). Finally the squared norm of the diagonal splits *exactly* into squared scalar mean and centered squared norm, with no \(O((\log N)^{-1/2})\) cross error. This proves (3). For \(r=0\) it also gives \(N^{-1}\sum_a|s_a-c_0|^2=O(1/\log N)\).

The limit of \(\nu^{A,2}_N\) is the analytic continuous density with Fourier coefficients \(|c_r|^2\). Positivity follows by convergence from (1), and \(|c_r|\) decays exponentially. More usefully, (3) and Fejér at degree \(H=\lfloor\epsilon\log N\rfloor\) imply its uniform arc bound
\[
  \sup_{|I|\le H^{-1}}\nu^{A,2}_N(I)\le C_\tau/H.
\]
Indeed the normalized Fejér convolution has norm bounded by the sum of the first \(H\) absolute coefficients, bounded by (3). At any degree \(K\ge H\), a Fejér kernel of degree \(2K-1\) is bounded by \(CK/(1+K^2 d(x,2\pi\mathbb Z)^2)\) and has Fourier weights at least \(1/2\) for \(|r|\le K\). Nonnegativity of all \(p_A(r)\) gives
\[
              \sum_{|r|\le K}p_A(r)\ll_\tau K/\log N.          \tag{5}
\]
For \(M,K\) the same reasoning yields \(o(K)\) when \(K\asymp N\): weak Haar implies the supremal mass of arcs of length \(O(1/N)\) tends to zero, by a fixed partition into very small consecutive arcs and then weak convergence.

Let \(\mathcal I_N\) be the integers in any fixed relative band \([\alpha N,\beta N]\), \(0<\alpha<\beta\), in any fixed proper or improper arithmetic progression \(m\equiv u\bmod d\), \(d\ge1\). For a nonzero fixed \(\ell\), the map \(m\mapsto\ell m\) is injective into a segment of size \(O_\ell(N)\). Hence
\[
   \frac1{|\mathcal I_N|}\sum_{m\in\mathcal I_N}p_A(\ell m)
        = O_\ell(1/\log N),
   \qquad
   \frac1{|\mathcal I_N|}\sum_{m\in\mathcal I_N}p_D(\ell m)=o_\ell(1)
                  \quad(D=M,K).                              \tag{6}
\]
In the Hamiltonian case the explicit bound is \(C_\tau |\ell|N/(|\mathcal I_N|\log N)\), valid also for shrinking bands of growing size and varying congruence classes when it tends to zero. This includes, e.g., neighborhoods of radius \(N/(\log N)^b\), any fixed \(b<1\), about \(jT\), for any fixed \(j\ge1\) and fixed progression. It does **not** control the single clock \(jT\).

For every fixed Fourier test with mean zero, its row integral for the measure \(\sum_b w_{ab}\delta_{m\theta_b}\) tends to zero in \(L^2\) over \(a\), for a density-one set of these clocks, by (6) and Cauchy on the finite test. Approximating continuous tests and, for arcs, using fixed-degree smooth majorants and minorants, gives convergence of the folded row measures to \(\mathrm{Haar}\) (for \(M,K\)) or \(c_0\,\mathrm{Haar}\) (for \(A\)), for most original eigenstates on most such clocks. The two density-one choices can be made simultaneous for any fixed finite list; taking a diagonal sequence permits any fixed countable dense family of continuous tests. No pointwise row claim is made. For example
\[
 \|[U^m,D]\|_{2,N}^2\longrightarrow
       \begin{cases}2,&D=M,K,\\ 2c_0,&D=A,\end{cases}
\]
on a density-one set: the correlation
\(\operatorname{tr}_N(DU^mD^* U^{-m})\) has absolute value at most \(p_D(m)^{1/2}\). In particular that typical long power stays a positive normalized HS distance from the *full* commutants of the bare operator and the native Hamiltonian, not just from their smooth functions. The general Fourier test gives the analogous formula \(2\|D\|_{2,N}^2\operatorname{Var}_{\mathrm{Haar}}(f)+o(1)\) for the commutator with \(f(U^m)\) for each fixed continuous f, after also imposing native scalar quiet harmonics. The latter condition is simultaneous by the positive spectral difference energy from the ordinary short trace cap (or weak Haar of the eventual scalar spectral law). In this formula the limiting mass is \(1\) or \(c_0\); use row averages also for \(|f|^2\) and for the product of the two row terms. For all marks use \(w_{ab}\) as defined (no selfadjointness of D needed for the commutator formula).

There is an exact signed bare counterpart. Set \(A_- = M^* A M\). Because \(A\) commutes with \(K\), \(A_-=U^* A U\) exactly. Thus in the same actual eigenbasis its matrix elements are \(e^{i(\theta_b-\theta_a)}A_{ab}\). Mixed \(A_-/A\) transition tests are obtained from the positive weights by multiplication by the original gap character, not by inserting an independently rephased kick. This gives the correct positive/negative direction and identifies the particular native conservation used; it does not determine the unweighted pair phases.

## 2. Two-sided operator transport under the exact Hamiltonian kick

Use \(U_s=e^{is A/N}U=e^{iN(\tau+s/N^2)A}M\), not an arbitrary eigenphase transport. For every integer \(m\ge1\), exact Duhamel gives
\[
 \partial_s U_s^m
     =\frac{i}{N}\left(\sum_{j=0}^{m-1}\operatorname{Ad}(U_s)^j A\right) U_s^m .
 \tag{7}
\]
Let \(J=\lfloor c\log N\rfloor\) with \(c\) small. At \(s=0\), centered classical exponential mixing and logarithmic Egorov give
\(\|J^{-1}\sum_{0\le j<J}\operatorname{Ad}(U)^j A\|_{2,N}\le C/\sqrt J\).
The estimate is uniform for all real \(|s|\le N^\delta\), any fixed \(0<\delta<1\): \(\|U_s-U\|\le C|s|/N\), so telescoping on that short block adds at most \(C J|s|/N=o(J^{-1/2})\). For any \(m\asymp N\), partition its sum in (7) into complete \(J\)-blocks translated by powers of \(\operatorname{Ad}(U_s)\) and the residual of length less than \(J\). Each translation is an HS isometry; triangle over blocks and the trivial residual give
\[
 \sup_{|s|\le N^\delta}\ \sup_{\alpha N\le |m|\le\beta N}
                 \|\partial_s U_s^m\|_{2,N}\le C_{\alpha,\beta,\delta}/\sqrt{\log N}.
 \tag{8}
\]
Negative powers follow by taking adjoints. Therefore the *operators* \(U_s^m\), not just normalized traces, have
\(\sup_{\alpha N\le |m|\le\beta N}\|U_s^m-U^m\|_{2,N}=o(1)\) for both signs \(|s|=o(\sqrt{\log N})\). This bound cannot be inferred merely from \(\|U_s-U\|=O(N^{-1})\); the exact centered smooth Hamiltonian is used to average an actual conjugation block in (7).

Under a positive **or** negative pin neighborhood of radius \(S\le N^\delta\), every actual original macroscopic trace spike has a quantitative persistence cost. Put \(q_m(s)=\operatorname{tr}_N U_s^m\), fix \(r>0\), and set \(a_m=|q_m(0)|\). From (8) the integrand \(|q_m(s)|^r\) is at least \((a_m/2)^r\) on the portion \(0\le s\le \min(S,a_m\sqrt{\log N}/(2C))\); same for the negative half. Thus, for either sign,
\[
 \frac1S\int_0^S |q_m(\pm s)|^r\,ds
 \ \ge\ 2^{-r} a_m^r\min\left(1,\frac{a_m\sqrt{\log N}}{2CS}\right).
 \tag{9}
\]
This transfers any deterministic bound on a one-sided physical coupling average of weighted high trace moments into a bound on native *rare* spike mass, with no occupation hypothesis: sum (9) with any nonnegative clock weight. For \(S=\sqrt{\log N}\), for example, a uniform vanishing average of \(\sum w(m/N)|q_m(\pm s)|^r\) would prove \(\sum w(m/N)|q_m(0)|^{r+1}\to0\). Choosing \(r=4\) is a test for rare coherent clocks rather than the ordinary plateau; an \(L^4\) positive average of this kind is not established here. From elementary trace/HS triangle alone, (8) controls the bulk whole-band norm difference only by \(O(|s|\sqrt{N/\log N})\). Do not use (8) as additive stability of the full canonical energy for \(s=O(1)\).

## 3. Exact microscopic kinetic target distinct from unmarked BGS

In any eigenbasis of \(U_s\) let
\[
 \mu^A_{N,s}=N^{-1}\sum_{a,b}|A_{ab}(s)|^2
                      \delta_{\theta_a(s)-\theta_b(s)} .
\]
This is the positive weighted *one-step* gap measure, distinct from \(\nu^{A,2}\) in (1) which controls row-to-row oscillations. Formula (7) gives the exact normalized kinetic squared speed
\[
 \|\partial_s U_s^m\|_{2,N}^2
   = \left(\frac{m}{N}\right)^2
      \int \left|\frac1m\sum_{j=0}^{m-1} e^{ijx}\right|^2\,d\mu^A_{N,s}(x).
 \tag{10}
\]
Consequently \(\mu^A_{N,s}(|x|_c\le a/N)\le C_a\|\partial_s U_s^m\|_{2,N}^2\) for \(a>0\) sufficiently small relative to \(m/N\), and the reverse upper bound holds with the dyadic sum
\(\sum_{j\ge0} 2^{-2j}\mu^A_{N,s}(|x|_c\le 2^j/N)\)
up to a fixed band-dependent constant. These follow from the sine formula, its lower linear bound near zero, and positive annular estimates. In particular a genuine native weighted bound
\[
         \mu^A_{N,s}(|x|_c\le R/N)\le C R/N \quad(1\le R\le \pi N)
 \tag{11}
\]
uniform on the coupling path under study would improve (8) to \(O(N^{-1/2})\). It would extend individual-clock normalized-HS stability and the one-sided spike transfer to the natural \(s=o(\sqrt N)\), equivalently \(\delta\tau=o(N^{-3/2})\), and could remove the thin physical average as a blocker for coherent return exclusion. This positive test asks for control of *Hamiltonian matrix-element mass*, not unweighted pair occupancies. It includes the actual diagonal \(N^{-1}\sum_a |A_{aa}|^2\). The exact intertwining \(A_-=U_s^* A U_s=M^*AM\) holds throughout this path and expresses the same measure through simultaneous positive/negative bare kick insertions. Estimate (11) is genuinely open; (3), (6), and mesoscopic spectral transversality do not imply it, nor does (11) by itself settle all \(O(N)\) incoherent terms in the canonical energy.

In sum, this moves actual nonlinear quantum transport to density-one Heisenberg clocks (with a quantitative Hamiltonian result even in many shrinking neighborhoods of the bare return times), and isolates the precise positive microscopic kinetic statistic needed to freeze coherent spikes over the natural variation scale. Isolated exact bare return dates, additive full canonical energy and its signed uncharged complement remain unresolved. No randomization of the pinned map or replacement by a comparator is involved in the assertions at \(s=0\).

## Addendum: a single positive kinetic number, and an exact rare-clock flag

The arc-by-arc criterion (11) can be replaced by the one scalar
\[
 \mathcal K_{N,s}=\int (1+N^2 d(x,2\pi\mathbb Z)^2)^{-1}\,d\mu^A_{N,s}(x).
\]
For \(0<\alpha<\beta\), uniformly at every real s,
\[
 c_{\alpha,\beta}\mathcal K_{N,s}
 \ \le\ \frac1N\sum_{\alpha N\le m\le\beta N}\|\partial_s U_s^m\|_{2,N}^2
 \ \le\ C_{\alpha,\beta}\mathcal K_{N,s},\qquad
 \max_{\alpha N\le m\le\beta N}\|\partial_s U_s^m\|_{2,N}^2
 \le C_{\alpha,\beta}\mathcal K_{N,s}.                          \tag{12}
\]
To prove this, the scalar kernel in (10), including its prefactor, is exactly \(\sin^2(mx/2)/(N^2\sin^2(x/2))\), interpreted continuously at zero. The upper bound follows from the minimum of the bound \(m/N\) on the square root and the sine denominator bound. For the averaged lower bound, write \(y=N|x|_c\). On \(y\le y_0(\beta)\), the numerator is uniformly \(\gtrsim (mx)^2\) by the sine lower bound near zero. On \(y_0\le y\le Y\) with \(Y\) fixed, \(N^{-1}\sum_m\sin^2((m/N)y/2)\) tends uniformly to the strictly positive integral on \([\alpha,\beta]\), with positive compact minimum. For \(y\ge Y\), the mean numerator is bounded below by a fixed positive multiple of \(\beta-\alpha\) using \(|\sum_m e^{imx}|\le|\sin(x/2)|^{-1}\) and \(N|\sin(x/2)|\gtrsim Y\) for sufficiently large \(Y\). The denominator is bounded above by \(y^2/4\). Integrate the resulting pointwise kernel comparison against the same positive measure, with constants independent of s. Thus \(\mathcal K_{N,s}=O(N^{-1})\) is the scale equivalent to a uniform \(O(N^{-1/2})\) kinetic derivative on all band clocks, and is weaker than (11) as an input. It suffices for the \(o(\sqrt N)\) transport window; it is not necessary for endpoint stability after possible cancellation. It can be evaluated without Floquet eigenvectors by the squared Hilbert–Schmidt norm of the differentiated power sum in (7), at any positive/negative coupling after this uniform comparison. This criterion does not imply the complete canonical form factor.

Finally the actual rare spikes have a positive intrapropagator flag \(p_D\) from §1, **with a pointwise inequality at every integer clock**, not just typical clocks. For the bare unitary or actual exponential kick, the row-weight matrix is bistochastic, so Jensen gives
\[
 |q_m|^2=\left|\frac1N\sum_a\sum_b w_{ab}e^{im\theta_b}\right|^2
          \le p_M(m),\ p_K(m).
\]
For \(A\), the same inner average equals \(\operatorname{tr}_N(A^2U^m)\). The column masses are the row masses as \(A=A^*\); by the \(r=0\) case of (3) and Cauchy, this inner average is \(c_0 q_m+O((\log N)^{-1/2})\) uniformly in *all* m. Hence
\[
     \bigl(c_0 |q_m|-C(\log N)^{-1/2}\bigr)_+^2\le p_A(m).
                                                                    \tag{13}
\]
Thus a coherent order-one native trace at a specific arithmetic date requires genuinely nonuniform folded-angle transitions for all the indicated detectors at that *same* date. The quantitative density-one result cannot by itself exclude such an exceptionally timed spike. Equations (12) and (13) use two different positive tests, one for real coupling response and one for the original clock's angular coherence; neither must be confused with the unweighted pair count.

## Sharp structural separation from the full native Hamiltonian algebra

The same clock can be used in the earlier increasing spectral-transport construction and in the native positive \(A\)-row theorem: add \(p_A(m)+p_A(2m)\) to the nonnegative minimizing sum used there for the \(\log^{1/10}\) harmonic/shift constraints. In the shrinking band of radius \(N(\log N)^{-1/10}\) about \(3N/2\), their means are \(O((\log N)^{-9/10})\) by (6), and the previous constraints keep their stated bound. Thus the appended terms vanish at the selected even \(m_N\) without weakening the earlier result. For the actual high-clock observable
\[
 G_N=\frac{\rho N}{m_N}
        \left(\sin(m_N\arg U+\phi)-
                \operatorname{tr}_N\sin(m_N\arg U+\phi)\,I\right)
\]
the row-magnification formula yields
\[
        \|[A_N,G_N]\|_{2,N}^{\,2}
               \longrightarrow \frac{4\rho^2}{9}c_0>0 .
\]
This follows already from (1) at \(m_N,2m_N\): \(g\)-weighted row integrals of sine and cosine average to their Haar values in \(L^2\), the \(\sin^2\) term has Haar mean \(1/2\), and all scalar centering drops from the commutator. The earlier exact paired short-trace repair changes \(G_N\) by \(o(1)\) in norm, so this conclusion is unaffected if it is included. For any matrix \(H_N\) commuting with \(A_N\), \(\|[A_N,G_N]\|_{2,N}\le2\|A_N\|\|G_N-H_N\|_{2,N}\). Hence \(G_N\) stays a strictly positive normalized HS distance from the *full* native Hamiltonian commutant, not just from fixed smooth symbols. This strengthening does not rely on analyticity or semiclassical smoothness of \(H_N\).

Equivalently the previous comparator \(U'=e^{iG_N/N}U\) cannot be reproduced to \(o(N^{-1})\) normalized HS error by any \(V_N'=\widetilde K_N M_N\) with \([\widetilde K_N,A_N]=0\), \(\widetilde K_N\) unitary, and \(\|V_N'-U\|=O(N^{-1})\). Indeed \(\widetilde K_N K_N^*\) also commutes with \(A_N\) and is norm-close to identity, so its principal logarithm is \(iH_N/N\) with bounded real Hermitian \(H_N\) in that commutant. Expanding the uniformly bounded exponentials makes \(N(U'-V_N')U^*=i(G_N-H_N)+O(N^{-1})\) in normalized HS, contradicting the lower bound. This explicitly identifies exact native Hamiltonian functional structure excluded by the leading WKB barrier. It is not a proof of spectral rigidity under general changes of the Hamiltonian or of BGS.

There is also an exact forward/backward identification of the two unitary marks, at every \(N,s\) and in every \(U_s\) eigenbasis. Since \(M=K_s^*U_s\), one has \(|M_{ab}|^2=|(K_s)_{ba}|^2\), i.e. the two bistochastic row transition matrices are transposes. In particular, if \(z_r=(e^{ir\theta_a(s)})_a\) and \(P_M\) is the bare transition matrix, then
\[
  p_M(r)=N^{-1}z_r^*P_M^*P_M z_r,\qquad
  p_{K_s}(r)=N^{-1}z_r^*P_M P_M^* z_r .
\]
The two positive tests are forward and reverse, not independent lower bounds coming from unrelated detectors. The corresponding complex commutator traces \(\operatorname{tr}_N(DU_s^rD^* U_s^{-r})\) are exact conjugates for \(D=M,K_s\). This exact identity holds on the native pin and its two genuine real coupling sides; the density-one assertions above are proved at the pin.

## Bare-return shell corollary: transport of an actual unmarked selected energy

On the \(41\)-tower write \(T_N=5N/41\). For \(q=41^a<N\), let
\[
  \mathcal R_{N,q}=\{m: w(m/N)>0,\ T_N/q\mid m\},\qquad
  V_{N,q}^{\rm ret}(s)=\sum_{m\in\mathcal R_{N,q}}
                              w(m/N)|q_m(s)|^2 .
\]
This is exactly the cumulative high-return shell \(d_m\ge N/q\) of the bare arithmetic, inside the actual positive-clock window. It comprises \(O(q)\) dates, including all exact Pell dates. Equation (8) gives *additive* stability of this selected unmarked subtotal with no boundedness hypothesis:
\[
 \big|V_{N,q}^{\rm ret}(s)-V_{N,q}^{\rm ret}(0)\big|
        \ll q\,\frac{|s|}{\sqrt{\log N}},\qquad
 \big|\sqrt{V_{N,q}^{\rm ret}(s)}-\sqrt{V_{N,q}^{\rm ret}(0)}\big|
        \ll \sqrt q\,\frac{|s|}{\sqrt{\log N}} .
\]
Use \(|q_m|\le1\) for the first estimate and weighted Hilbert triangle for the second. Both signs of the real coupling perturbation are included. In particular for fixed q and \(|s|=o(\sqrt{\log N})\) the *complete cumulative return-shell subtotal* is unchanged at \(o(1)\) precision; unlike most-clock statements this includes each individual arithmetic residue. Nothing is proved here about its value.

The same square-root estimate with \(\sqrt q\) controls the full sum of squared differences of all normalized mixed return vectors, with no \(q^2\) dimension loss. Use \(E_q\) for the HS projection onto the coarse bare Weyl algebra \(\mathcal A_q\) of TRACE-790. Right multiplication by the exact \(M^{-m}\) is an isometry and \(E_q\) is a contraction, so
\[
 \left(\sum_{m\in\mathcal R_{N,q}}
     \|E_q((U_s^m-U^m)M^{-m})\|_{2,N}^2\right)^{1/2}
      \ll \sqrt q\, |s|/\sqrt{\log N}.
\]
At the pin, TRACE-790 estimates the transverse part of this vector and leaves its scalar part \(q_m(0)\). The present estimate transfers every coarse readout Lipschitz in the displayed Hilbert--Schmidt vector norm to a two-sided real coupling window with the indicated loss; it does not fill the missing scalar bound or evaluate the rest of the canonical band.
