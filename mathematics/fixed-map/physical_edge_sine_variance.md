# Exact leading variance and an effective literal-coupling bound for the imaginary quadrature

**BGS-TRACE-395 (scoped).**

**10 December 2026.** This computes an entry of the positive covariance matrix in [the joint operator law](physical_edge_joint_law.md), not a microscopic variance of Floquet eigenphases. Use original \(\tau=10^{-80}\), real edge phase \(\Phi_\tau\), \(\nu=\int\sin\Phi_\tau\,dx\), and physical area. Put \(v_{\sin}(\tau)\) equal to the Green–Kubo variance of the **normalized** centered source \((\sin\Phi_\tau-\nu)/\tau\). Then
\[
 \left|v_{\sin}(10^{-80})-\frac{3196587}{160000}\pi^2\right|
          < 1.3\cdot10^{-34},
 \qquad \frac{3196587}{160000}\pi^2
             =197.18155702290643499565\ldots .                                   \tag{1}
\]
The covariance entry for the *unscaled* imaginary quadrature is \(\tau^2 v_{\sin}(\tau)\). In particular (1) is not inferred just from continuity at zero. The first-moment normalization \(\int\Phi_\tau=0\) and its single-time second moment \(209.142\ldots\,\tau^2\) are different quantities.

## 1. Exact time coboundary of the two-arm phase

Use the [actual phase formula, equations (2)–(4)](primitive_edge_normalization.md). In physical coordinates the inverse map is \(F_\tau=\Phi_g^{-\tau/(2\pi)}\circ S^{-1}\), \(\lambda=3+2\sqrt2\);
\(v_1=(1/2,-1/(2\sqrt2))\), \(v_2=-\lambda^{-1}(1/2,1/(2\sqrt2))\), and \(q_\tau(w,x)\) denotes the average of \(w\cdot\nabla g\) along the bounded one-step kick flow. It is linear in \(w\). With \(f=q_\tau(v_1,\cdot)\), \(k=q_\tau(v_2,\cdot)\),
\[
 \Psi_\tau:=\Phi_\tau/\tau
 =\sum_{j\ge0}\lambda^{-j}\big(f\circ F_\tau^{-j}
                                   + k\circ F_\tau^{j+1}\big).
\]
Since \((v_1+v_2)/(1-\lambda^{-1})=(1/2,-1/2)=:w_*\), one has **exactly**
\[
 \Psi_\tau=q_\tau(w_*,\cdot)+K_\tau\circ F_\tau-K_\tau,\quad
 K_\tau=\sum_{j\ge0}\lambda^{-j}
       \left(-\sum_{a=1}^j f\circ F_\tau^{-a}+\sum_{a=0}^j k\circ F_\tau^a\right). \tag{2}
\]
Subtract the two adjacent sums. The transfer converges uniformly by \(\sum(j+1)\lambda^{-j}<\infty\), and in a sufficiently small positive Hölder exponent by the same weighted composition bound as for the phase. Thus the actual normalized *phase* and the smooth \(q_\tau(w_*,\cdot)\) have identical pressure under every real tilt, all periodic/invariant means, and the same Green–Kubo variance. This is not an exact time-coboundary identity for the *sine* or for the coherent cosine.

At zero coupling \(D=q_0(w_*,\cdot)=(g_q-g_p)/2\) and \(\sin(\tau\Psi_\tau)/\tau\) extends to \(\Psi_0\). The smooth force has ordinary midpoint Fourier coefficients
\(\widehat D(k,l)=\pi i(k-l)c_{kl}\).
The only forward intersections of the native 32-mode support under \(C=S^{\mathsf T}\) are \((1,-1)\mapsto(1,1)\) and their negatives. There is no higher lag because the nonzero projection \(\sqrt2 k+l\) is expanded by \(\lambda\), while the ratio of its extreme magnitudes is at most \((9\sqrt2+1)/(\sqrt2-1)=19+10\sqrt2<\lambda^2\). Both lag-one intersections are annihilated by \(k'-l'=0\). In particular all **nonzero** lag correlations of \(D\) are exactly zero for linear-cat Haar (not an independence statement). Parseval, including negative frequencies, gives the full exact variance
\[
   \sum_{j\in\mathbb Z}\int D(D\circ S^j)\,dx
       =\int D^2dx=\pi^2\sum_{k,l}(k-l)^2 |c_{kl}|^2
       =\frac{3196587}{160000}\pi^2 .                                     \tag{3}
\]
Modulo-\(N\) folding is not appropriate for this classical identity.

## 2. A two-variable effective pressure disk

Here only numerical constants and *established fixed-coding estimates* from [the explicit tripling pressure disk, §§2–4](physical_exact_tripling_pressure_sign.md) are reused. The new observable bound below is needed: smoothness or analytic perturbation claimed for the geometric potential alone would not prove (1).

In eigen coordinates \(E=[(\sqrt2,1),(-\sqrt2,1)]\), use the quotient sup metric of diameter at most one, \(\alpha=1/4\), \(R=10^{-19}\). Let \(H_t=\mathrm{id}+u_t\) be the holomorphic structural conjugacy there, \(\|u_t\|_{C^\alpha}\le10^{-4}\) on \(|t|\le2R\), and let \(\phi_t\) be the pulled-back *forward* unstable multiplier in the eigenline gauge. The fixed source gives
\[
 \|\phi_t-\log\lambda\|_{C^\alpha}\le3\cdot10^{10}|t|.
\]
Here \(H_t\) is holomorphic in the **Hölder norm**, not just in an unweighted Wiener algebra. More explicitly write \(S\Phi_{X_g/(2\pi)}^t x=Sx+\mathcal R_t(x)\). The strip Cauchy estimates in the cited derivation give eigen-coordinate sup, first-derivative and second-derivative bounds \(600|t|,\ 1.2\cdot10^6|t|,\ 10^{10}|t|\) on the needed strip. The inverse of \(u\mapsto u\circ S-Su\) acts componentwise: its unstable Green series is \(-\sum_{j\ge0}\lambda^{-j-1}f_u\circ S^j\), its stable series is \(\sum_{j\ge1}\lambda^{-(j-1)}f_s\circ S^{-j}\). Summing the additional factors \(\lambda^{\alpha j}\) bounds its \(C^\alpha\) operator norm by 6 (allowing the sum of the two component norms). On \(\|u\|_{C^\alpha}\le10^{-4}\), \(\|\mathcal R_t(\mathrm{id}+u)\|_{C^\alpha}\le2\cdot10^6|t|\). For the difference of two such compositions, integrate \(D\mathcal R_t\) along the straight segment of the two displacements and use the Hölder product inequality: each derivative coefficient has induced Hölder norm at most \((1.2\cdot10^6+10^{10}(1+10^{-4}))|t|<2\cdot10^{10}|t|\). Thus the Green transform of the composition maps the ball to itself, with Lipschitz constant below \(12\cdot10^{10}|t|\). Its Picard iterations are holomorphic as \(C^\alpha\)-valued functions by uniform Taylor expansion on the wider strip. Their uniform contraction limit on \(|t|\le2R\) is a holomorphic \(u_t\) in this same space. For real \(t\), shadowing uniqueness identifies it with the physical conjugacy.

For real \(t\), \(H_t\) also conjugates the inverse map to \(S^{-1}\). The forward and inverse unstable log potentials have identical closed-orbit sums, by determinant one; after pullback they give the same integrals for every invariant probability (alternatively use the periodic-sum coboundary criterion). Entropy agrees for \(S\) and \(S^{-1}\). Thus the forward potential can compute pressure and variance for the inverse-iterate \(h\) as well.

The source complex-flow bound is \(\|X_g/(2\pi)\|_\infty<100\) in the original coordinate strip \(|\operatorname{Im}x|_\infty\le.02\), and trajectories starting in width \(.01\) move at most \(100|t|\) in complex time \(|t|\le2R\). In that strip the components of \(\nabla g\) at the sampled flow points are \(<700\). For real \(\|w\|_\infty\le1\) and the two physical arms, \(q_t(w,y)\) is a holomorphic function bounded by \(1400\) on original width \(.009\). Its directional first seminorm at width \(.0003\) in original coordinates, with domain direction norm taken in eigen coordinates, is bounded by \(2\cdot1400/.001=2.8\cdot10^6\), by a Cauchy polydisk of eigen-coordinate radii \(.001\) and \(\|E\|_\infty<3\). The straight segment joining any matched lifts of \(H_t x,H_t y\) lies in the same \(.0003\) original strip; the separation in eigen coordinates is at most \((1+10^{-4})d(x,y)^\alpha\). Therefore
\[
       \|q_t(w,H_t \cdot)\|_{C^\alpha}<3\cdot10^6.                        \tag{4}
\]
Composition is holomorphic into \(C^\alpha\) on this disk by uniform holomorphic Taylor expansion on the wider strip (or its Banach-space composition series).

Define the labeled continuation of \(\Psi_t\) by using \(H_t S^j x\), \(H_t S^{-j-1}x\) in the physical two-arm sum. This agrees with \(\Psi_t\circ H_t\) for real nonzero \(t\), and avoids transporting a complex orbit for arbitrarily many iterates. Composition by \(S^{\pm j}\) costs at most \(\lambda^{\alpha j}\) in the chosen Hölder norm. Thus this series is normally convergent and holomorphic, and
\[
 \|\Psi_t\circ H_t\|_{C^\alpha}
    \le 3\cdot10^6 \frac{1+\lambda^{1/4}}{1-\lambda^{-3/4}}
    < 2\cdot10^7
       \qquad (|t|\le2R).                                                   \tag{5}
\]
With the analytic value at zero, define \(a_t=\sin(t\Psi_t\circ H_t)/t\). The \(C^\alpha\) norm is a Banach-algebra norm, so
\(\|a_t\|\le\|\Psi_t\circ H_t\|\exp(|t|\|\Psi_t\circ H_t\|)<3\cdot10^7\).
The same bound holds for the unsined phase \(\Psi_t\circ H_t\). The scalar \(\nu/t\) can be left out: subtracting a constant does not affect a second tilt derivative.

For a complex tilt \(z\), put \(W_{t,z}=-(\phi_t-\log\lambda)+z a_t\). Use one copy of the fixed two-state Haar code in the cited proof. Its projection \(\pi\) maps sequences matching on \([-j,j]\) to points within \(20\lambda^{-j}\); consequently the sup and centered matching oscillation of \(W_{t,z}\circ\pi\) are bounded by \(K\) and \(K(\lambda^{-1/4})^j\), with
\[
     K=10^{11}|t|+10^8|z|.
\]
The explicit past-to-future cohomology bound in that proof costs at most \(100K\) in the one-sided sup plus Lipschitz norm for metric \(.81^{\text{matching length}}\). The one-coordinate Parry backward transfer \(P\) has \(\|P\|\le9\), centered powers \(\|P^n-\Pi\|\le8(.81)^n\), and unweighted resolvent norm \(<80\) on \(|\zeta-1|=.05\), and for \(|\zeta|\ge.95,\ |\zeta-1|\ge.05\). For clarity on these numerical operator estimates: prepend identical reverse edges for matching starting vertices. If vertices are different, couple their preceding vertices at zero with probability at least \(.8\) at each still-unmatched step: the two individual probabilities are \(5/\lambda\) and \(4/[\lambda(\lambda-5)]\), since a stationary two-state chain is reversible. The meeting edges can differ; after meeting at step \(k\), take all earlier edges equal, so the matching length at time \(n\) is at least \(n-k\). The expected matching distance is at most \((.2)^n+\sum_{k=1}^n(.2)^{k-1}(.81)^{n-k}\le(1+1/(.81-.2))(.81)^n<4(.81)^n\). If the initial futures already match at least one edge, prepending identical edges gives the stronger contraction by \((.81)^n\) of their initial distance. Integrate the resulting Lipschitz estimate against the stationary law to bound also the sup deviation; the sum of the two seminorms is at most \(8(.81)^n\). The resolvent on the stated region is bounded by \(1/.05+8/(.95-.81)<80\), by the constant projection and the centered Neumann series. In particular these are fixed-code bounds, not asserted spectral estimates for a merely nearby smooth physical map.

Take \(S_0=10^{-14}\). For \(|t|\le2R,\ |z|\le2S_0\) the one-sided bound \(100K<3\cdot10^{-4}\) gives perturbation norm at most \(9(e^{3\cdot10^{-4}}-1)<1/80\). The spectral projection along the parameter homotopy remains rank one, the simple leading eigenvalue is in \(|\zeta-1|<.05\), and its holomorphic logarithm \(\mathcal P(t,z)\) has
\[
                         |\mathcal P(t,z)|<.06.                             \tag{6}
\]
For real \(t,z\) this logarithm is the physical pressure \(P_S(-\phi_t+z a_t)\): the code projects the *reference* Parry measure to Haar for the linear cat, and the stationary exponential growth rate weighted by \(W_{t,z}\) is \(P_S(W_{t,z})-\log\lambda\), by the linear-Haar Bowen ball mass or its Gibbs property. Thus one is not assuming the reference Haar code projects to physical area at \(t\ne0\); the \(-\phi_t\) tilt supplies the correct equilibrium. These real identities identify the relevant analytic pressure branch and its second tilt derivative.

Cauchy in \(z\) on radius \(S_0\) bounds \(|A(t)|\le 2(.06)S_0^{-2}=1.2\cdot10^{27}\) on \(|t|\le R\), where \(A(t)=\partial_z^2\mathcal P(t,0)\). Cauchy again in \(t\) bounds
\[
 |A(\tau)-A(0)|
  \le 1.2\cdot10^{27}\frac{|\tau|/R}{1-|\tau|/R}
  <1.3\cdot10^{-34}.
\]
Using (2)–(3) proves (1).

There is a still smaller comparison **at the same physical coupling**. Let \(v_{\rm sm}(\tau)\) be the variance of \(q_\tau(w_*,\cdot)\) for actual area. Replacing \(a_t\) in the bidisk proof by \(\Psi_t\circ H_t\) gives the analytic continuation of this variance by (2). The two source families differ by \(O(t^2)\) in \(C^\alpha\) since \(\sin(tY)/t=Y+O(t^2)\) for bounded holomorphic \(Y\). The pressure logarithms therefore have identical constant and first \(t\)-derivatives for each small fixed \(z\): the transfer perturbations and their rank-one branches are analytic in the source and agree to order one. Taking two \(z\)-derivatives preserves these two zero coefficients. Applying Cauchy to the difference with sup bound \(2.4\cdot10^{27}\) gives
\[
                  |v_{\sin}(\tau)-v_{\rm sm}(\tau)|
      \le 2.4\cdot10^{27}\frac{(|\tau|/R)^2}{1-|\tau|/R}
        < 2.5\cdot10^{-95}.                                                \tag{7}
\]
The Hermitian imaginary-quadrature operator thus inherits a quantitatively nondegenerate Gaussian fluctuation, on the logarithmic observation clock and with the scope of the operator theorem. No central form factor or pair law follows.


The exact default replay checks all finite coefficient, rational perturbation, and disk margins, using a Machin enclosure for \(\pi\). Its outward interval for \(v_{\sin}(10^{-80})\) is
\((197.1815570229064349956518067613819144,\ 197.1815570229064349956518067613819147)\).
The separate Lean certificate checks the integer coefficient \(319658700\) in Gaussian-integer units \(4000\), exact lag-one annihilation, the all-higher-lag support consequence, and the final two rational Cauchy margins. The latter file does not formalize analytic transfer or pressure theory.
