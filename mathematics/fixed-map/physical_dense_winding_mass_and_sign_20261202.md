# Physical half-entropy cancellation and positive-mass localization on the full dense no-blank complement

Use the literal fixed pin, odd \(N\), compact Heisenberg band \(aN\le m\le bN\), \(D=\#G_m\asymp \lambda^m\), \(h_*=\log\lambda\). Write \(r_z=|\beta(z)|\); \(A_{\rm pr}(v)\) is the original complex physical sum over primitive endpoints \(z,z+v\) on different cycles, and \(W_{\rm pr}(v)\) the same sum with summands replaced by their absolute radii. All estimates below retain every signed class, except in the separately specified blank mask. They control internal phase cancellation before taking an absolute value **per complete displacement**, not the total sign at the single physical boundary needed for the plateau.

## 1. Operator square bound and the physical unsigned mass

The exact Bloch-return identity proved in the final section shows that the unnormalized character Fourier transform \(\widehat\beta(\theta)\) is a unitary return trace up to a global scalar on each of the \(D\) invariant Bloch fibres, and hence is bounded by \(N\) uniformly. This fibre identity is prior work, not a new inference about the frequency \(\theta=0\). Also \(H_2=\sum r_z^2=1+O(1/N)\). The geometric energy estimate gives \(r_z=e^{S_m g(z)}(1+O(1/N))\) relatively pointwise, with \(g=-h_*/2+\log\gamma_0\) in the label dynamics (or its cohomologous half unstable potential), \(|\gamma_0-1|<0.0002\). The choice of label dynamics, forward or inverse, does not alter complete periods or the arguments below if used consistently. \(H_1=\sum r_z\asymp e^{mP(g)}\), \(P(2g)=0\), \(P(g)\ge h_*+\inf g\). Exact weights and pressure comparison follow from the [Gaussian cocycle](../spectral_research/proofs/research_continuation_2026_10_20/gaussian_cocycle_and_modulus.md), (6.1), (8.6), (9.5), (9.6), plus the normalized hyperbolic partition sums. The [physical affine note](physical_affine_normalizer_partner_suppression_20261202.md) uses the same fixed-potential comparison.

The nonprimitive set has \(\sum_{\rm imp}r_z=O(1)\). Indeed, each proper period \(d\mid m\), \(k=m/d\ge2\), contributes at most \(C e^{(k-2)d\sup g}\sum_{G_d}e^{S_d(2g)}\), uniformly bounded when \(k=2\), exponentially small in \(m\) when \(k\ge3\) since \((k-2)d\ge m/3\), \(\sup g<0\), \(P(2g)=0\). Thus the Fourier transform of \(b(z)=\beta(z)1_{\rm prim}\) satisfies \(\|\widehat b\|_\infty\le N+C\). On the finite group let \(A_b=b\star\bar b\) denote the correlation with \(A_b(v)=\sum_z b(z+v)\overline{b(z)}\). Then
\[
 \sum_v|A_b(v)|^2=D^{-1}\sum_\theta|\widehat b(\theta)|^4
 \le (N+C)^2 H_2 .
\]
The same-primitive-orbit contribution \(C(v)\) is pointwise nonnegative by exact cyclic invariance, \(C(v)\le H_2\) by Cauchy, and \(\sum C(v)=m\sum_{\rm prim}r_z^2\le mH_2\). Hence \(A_{\rm pr}=A_b-C\) and
\[
 \|A_{\rm pr}\|_2 \le (N+C)\sqrt{H_2}+\sqrt{m}\,H_2=O(N).
\tag{1}
\]
The same bound for the untruncated \(A\) is immediate. In particular for **any** coefficient mask \(t_v\), even data-dependent, \(|\sum t_v A_{\rm pr}(v)|\le C N\|t\|_2\).

Since \(\sum_v W_{\rm pr}(v)=(\sum_{\rm prim}r_z)^2-m\sum_{\rm prim}r_z^2\asymp e^{2mP(g)}\),
\[
 \frac{\sum_v |A_{\rm pr}(v)|}{\sum_v W_{\rm pr}(v)}
 \le C N e^{-[2P(g)-h_*/2]m}.                                    \tag{2}
\]
This is a deterministic statement on the actual map; no averaging replaces the physical input. The auxiliary Bloch Fourier representation is used to prove an inequality, not to infer the value of its distinguished fibre.

A sharper tail describes what (2) means for individual complete labels. Put \(c_0=-2\log(1-0.0002)<0.000401\). Uniformly for \(v\ne0\),
\[
 W_{\rm pr}(v)\ge c\, e^{-c_0 m}.
\tag{3}
\]
Indeed each exact product is \(\ge c\lambda^{-m}(1-0.0002)^{2m}\) by the uniform sector lower bound above. At most \(O(m^2\lambda^{m/2})\) root pairs are lost for fixed \(v\ne0\): proper period labels have this bound, and for each proper time shift \(j\) the equation \((S^j-I)z=v\) has at most \(\#G_{\gcd(j,m)}\) solutions on \(G_m\). The zero displacement has \(W_{\rm pr}(0)=0\) and is excluded. Thus for \(\mathcal B_s=\{v\ne0: |A_{\rm pr}(v)|>e^{-s m}W_{\rm pr}(v)\}\), (1) gives
\[
 \frac{\#\mathcal B_s}{D}\le C N^2 e^{-(h_*-2s-2c_0)m},\qquad
 \frac{\sum_{\mathcal B_s}W_{\rm pr}}{\sum W_{\rm pr}}
 \le C N^2 e^{-(2P(g)-2s-c_0)m}.                                  \tag{4}
\]
Each bound is informative when its exponent is positive; for example \(s=0.8\) works in both. The second uses \(W \le e^{2sm}|A|^2/W\) on \(\mathcal B_s\). In particular typical complete displacements retain at most an \(e^{-0.8m}\) fraction of their unsigned mass in their signed magnitude; this holds with exponentially small exceptional fraction under both uniform counting and true positive primitive-pair mass.

## 2. A long blank is negligible even in true positive mass

Fix bounded winding digits, one of the arithmetic seeds, and a circular blank of length \(\ell\le m/2\) in an arbitrary description of a displacement \(v\). The valid midpoint estimate in the [six-digit winding cover](complete_six_digit_winding_coverage_20261202.md) implies that after subtracting that seed and cyclic rebasing, \(S^jv-u\) is within \(C\lambda^{-\ell/2}\) of zero for one of at most \(4m\) choices of \(u,j\). No uniqueness or uniform sampling of descriptions is assumed. The construction below works even without selecting canonical digit words.

For \(\pi_m(z)=r_z/H_1\), let \(X,Y\) be independent with law \(\pi_m\), so the unrestricted positive difference law is that of \(Y-X\). By stationarity and the independent-pair normalization, the fraction of total positive mass carried by *any* word admitting such a blank is at most \(4m\) times the maximum, over centers, of \(\Pr(Y-X\in B(u,C\lambda^{-\ell/2}))\). We give two estimates, both directly on the finite periodic group.

First, the ball \(B(x,C\lambda^{-\ell/2})\) forces any two labels in it to stay within the expansivity margin on \(n=\max(0,\ell-C_1)\) centered consecutive iterates, since \(\|S^{\pm j}\|\le C'\lambda^j\). On the complementary \(m-n\) times they must therefore form a separated set: if two different \(m\)-periodic labels stayed close there too, expansivity would make them equal. The \(m-n\) separated partition sum for the Hölder potential \(g\) is \(\le C e^{(m-n)P(g)}\). This estimate follows, e.g., by summing the lower Gibbs bound over disjoint fixed-small-radius Bowen balls. On the common \(n\) times the weight is \(\le e^{n\sup g}\). Normalizing the periodic sum and using the relative comparison with the actual \(r_z\) gives uniformly
\[
 \sup_x \pi_m(B(x,C\lambda^{-\ell/2}))\le C e^{-[P(g)-\sup g]\ell}.
\tag{5}
\]
A bounded change of \(\ell\) only changes constants. In particular the putative vanishing relative weight is not paid an additive \(O(1/N)\) at each seed or at each label.

There is a stronger uniform translation estimate for the actual positive *pair* measure:
\[
 \sup_u\Pr(Y-X\in B(u,C\lambda^{-\ell/2}))
   \le C e^{-[2P(g)-P(2g)]\ell}=C e^{-2P(g)\ell}.
\tag{6}
\]
For \(u=0\), the common \(n\)-block above has the bounded-distortion property \( |S_n g(Y)-S_n g(X)|\le C\) (center it by rebasing). Indeed scores of the base points at time \(j\) differ by at most \(C'(\lambda^{-j}+\lambda^{-(n-1-j)})\) after indexing this block by \(0\le j<n\) with exponential decay from either endpoint towards the center, by the original ball estimate and Hölder regularity. Consequently the bound in (5), conditional on \(X=x\), admits \(e^{S_n g(x)-nP(g)}\) in place of \(e^{n(\sup g-P(g))}\).

To sum this tilted conditional bound over \(x\), split an \(m\)-periodic history into blocks of lengths \(n\) and \(m-n\). Choose fixed sufficiently fine maximal separated (hence spanning) sets for the two blocks; assign to each endpoint and its itinerary one nearby spanning point in each block. This assignment of a periodic label to a pair of spanning points is injective by expansivity (choose radius with twice the radius below the expansivity constant). The total variation of \(S_k g\) on one such \(k\)-step Bowen ball is uniformly bounded in \(k\): for the linear torus automorphism the stable and unstable decomposition gives distance \(\le C(\lambda^{-j}+\lambda^{-(k-1-j)})\) at time \(j\), using common lifts when the initial radius is small enough to prevent integer jumps; sum the Hölder variations geometrically. The same holds for \(2g\). Thus
\(\sum_{G_m}\exp(S_mg+S_n g)\le C e^{nP(2g)+(m-n)P(g)}\).
Dividing twice by \(e^{mP(g)}\) with the complement factors proves (6) at center zero.

For every translation, partition the torus into a uniform square grid of side between \(r\) and \(2r\) with \(r=C\lambda^{-\ell/2}\) (for coarse radii the result holds by adjusting the constant). A translated radius-\(r\) ball can couple a source cell only to a fixed bounded set of translated cell offsets independent of the source cell. For each offset the sum of products of cell masses is at most \(\sum p_i^2\) by Cauchy. The latter is bounded by \(\Pr(\|Y-X\|\le3r)\), which the centered argument bounds with identical exponent. This proves (6) without any derivative of the conjugacy in space.

It follows for the unrestricted or distinct-primitive positive law that
\[
 \Pr_{\rm positive}(\text{some bounded-digit coding has an }\ell
          \text{-blank})\le C m\,e^{-2P(g)\ell}.                    \tag{7}
\]
Indeed nonprimitive truncation and same-orbit removal only decrease the numerator; the denominator is comparable to the original \(H_1^2\). For all \(B>1/(2P(g))\), (7) tends to zero at \(\ell=\lceil B\log N\rceil\). Thus the no-blank complement actually carries \(1-o(1)\) of the physical unsigned mass. In particular restricting (2) to this complement costs only \(1+o(1)\) in its denominator. Four-corner or Fourier estimates on individual blank configurations cannot prove the true full signed target merely by covering most of the original unsigned mass.

The bound (1) costs only a polynomial on the full set in squared norm, but absolute summation converts it into \(O(N\sqrt D)\), still exponential. It neither controls the missing residual at its polynomial scale nor fixes the sign at the physical boundary. No conclusion proving or refuting the physical pair plateau or Sine₂ is claimed.

## 3. Sharp centered positive collision exponent

In fact at the origin the local finite-group estimate used in (6) has a matching lower bound. For sufficiently small fixed \(c_*>0\) (or any other fixed positive factor by changing the constants), \(1\le\ell\le m/2\), and all sufficiently large \(m\),
\[
 \Pr(\|Y-X\|\le c_*\lambda^{-\ell/2})\asymp e^{-2P(g)\ell}.
\tag{8}
\]
This is a nonrandom property of the normalized actual positive pair sum on each finite periodic group. A two-sided bound for a prescribed blank anchor follows separately below, using the cover converse.

Proof of the lower bound. Choose a fixed expansivity-scale shadowing radius \(\epsilon>0\) small enough for two errors of size \(2\epsilon\) to be in injective local lifts. Use periodic specification for the mixing toral automorphism: two arbitrary orbit segments can be shadowed to error \(\epsilon\) with two fixed connecting gaps \(t=t(\epsilon)\) and closed with precisely the given period \(m\). Primitivity of the shadowing point is unnecessary. For \(n=\ell+C_2\) take fixed maximal \((n,4\epsilon)\)- and \((m-n-2t,4\epsilon)\)-separated sets \(E,F\), respectively. The Gibbs upper bound plus the spanning property gives lower partition estimates \(\sum_{u\in E}e^{S_n(2g)(u)}\ge c e^{nP(2g)}\) and \(\sum_{q\in F}e^{S_{m-n-2t}g(q)}\ge c e^{(m-n-2t)P(g)}\). For each pair \((u,q)\) choose one \(m\)-periodic specification point. Different pairs give different labels by \(4\epsilon\)-separation. Bounded distortion on each shadowed segment and the uniformly bounded costs of \(2t\) gaps give, for each fixed \(u\), total \(\pi_m\)-mass over the chosen extensions at least \(c e^{S_ng(u)-nP(g)}\). Sample \(X,Y\) independently; the extensions associated with the same \(u\) agree to \(2\epsilon\) throughout the \(n\)-block, hence, at its midpoint, are at distance at most \(C\lambda^{-n/2}\) (linear hyperbolicity and consistent lifts). Stationarity puts that midpoint at the observation time. Taking \(C_2\) fixed so that \(C\lambda^{-n/2}\le c_*\lambda^{-\ell/2}\), squaring these mutually disjoint block masses, and summing in \(u\) gives the lower bound. Constants absorb the fixed shifts and short-block cases. Discarding nonprimitive/same-orbit pairs retains (8) on \(\ell=O(\log N)\), or more generally \(\ell\le(1/2-\delta)m\) for any fixed \(\delta>0\): those excluded pairs have total unrestricted normalized unsigned mass \(O(e^{-P(g)m}+m e^{-2P(g)m})=o(e^{-2P(g)\ell})\). The unconditional upper estimate remains valid without this extra restriction. We make no joint-existence claim for all seed rotations, and do not infer a lower for actual signed amplitude.

For clarity, (4) says that the retained signed **magnitude** is at most \(e^{-0.8m}\) times the unsigned mass outside an exponentially small exceptional fraction, not that only a fraction \(e^{-0.8m}\) is lost. No finite replay evaluates the physical oscillatory sector integrals.

## 4. A matching positive-mass bound for one specified canonical blank anchor


Use the physical one-orbit probability
\(\pi_m(z)=|\beta_{N,m}(z)|/\sum_{y\in G_m}|\beta_{N,m}(y)|\).
On compact Heisenberg bands this is uniformly comparable, pointwise,
to \(e^{S_m g(z)}/Z_m(g)\) with the fixed Hölder half-density potential
\(g\) in linear label coordinates, \(Z_m(g)\asymp e^{mP(g)}\),
and \(P(2g)=0\). Choose \(1\ll \ell=O(\log N)\), fixed center
position, and cells of a square grid of diameter \(c\lambda^{-\ell/2}\).

Then
\[
  \sum_C \pi_m(C)^2\asymp
    \exp\big(\ell[P(2g)-2P(g)]\big)=e^{-2\ell P(g)}.
\]
For the lower bound choose a small mixing Markov partition and its
bounded-to-one symbolic coding for the linear torus automorphism,
as in [Bowen's Markov partition and Gibbs theory](https://link.springer.com/book/10.1007/978-3-540-77695-6).
The set of points of a centered itinerary of length \(\ell+O(1)\)
has diameter \(O(\lambda^{-\ell/2})\) by simultaneous stable/unstable
expansion. Thus it meets at most a constant number of grid cells;
the fixed \(O(1)\) may also be increased to make its diameter
smaller than the cell scale. For every admissible itinerary \(a\),
its normalized symbolic period-\(m\) weight is comparable to
\(e^{S_\ell g(z_a)-\ell P(g)}\), where \(z_a\) is any representative
on the cylinder. This follows by bounded distortion and the uniform
fixed-end mixing partition estimates for the complementary
\(m-\ell-O(1)\) symbols. The coding has bounded multiplicity,
the pushforward of each symbolic periodic point is physical periodic,
and the two symbolic and physical periodic weight normalizers are
comparable. Thus for every grid cell \(C\), \(\pi_m(C)\) bounds its
symbolic pushed mass below up to a constant. Splitting each
itinerary mass over the bounded number of intersected cells costs
only a constant in its sum of squares. Summing these bounds over
itineraries gives the pressure \(P(2g)-2P(g)\).

For the upper bound, a grid cell is inside a centered two-sided
Bowen ball of length \(\ell-O(1)\). Distinct physical periodic
labels of the cell are separated over the complementary block,
so the Gibbs bound for separated partition sums gives
\(\pi_m(C)\lesssim e^{S_\ell g(z_C)-\ell P(g)}\), for any fixed
center \(z_C\) there. Such a grid of centers has bounded multiplicity
in any centered Bowen ball of length \(\ell\), by the linear
hyperbolic estimates in both directions. The separated partition
upper bound for potential \(2g\) then proves the upper estimate.
An arbitrary fixed translate of a radius-\(O(\lambda^{-\ell/2})\)
ball of differences has the same upper bound for its pair
probability: each grid cell shifted by the center meets a bounded
number of grid cells, and Cauchy-Schwarz bounds the sum of products
of their masses by a constant times \(\sum_C\pi_m(C)^2\).

Combine these facts with the [exact canonical cover converse](complete_six_digit_winding_coverage_20261202.md#6-a-local-converse-to-the-winding-blank-obstruction-on-the-fourfold-cover). A
fixed length-\(\ell\) blank position in some canonical representation
of the actual unseeded difference already has probability
\(\gtrsim e^{-2P(g)\ell}\). Allowing the allowed seeds only changes the
constant in the upper bound, by the cover tail and translated-ball
estimate. Therefore for a fixed prescribed position the physical
positive pair mass fraction is \(\asymp e^{-2P(g)\ell}\). Restricting
to distinct primitive cycles changes the normalized unsigned law
by an exponentially small amount in \(m\), harmless at logarithmic
\(\ell\). Union over \(m\) positions is an upper bound only; this
calculation does not yet prove the sharp law for the longest
physical positive-mass blank over all positions. It does not bound
the corresponding complete signed residual.

## Short self-contained derivation of the Fourier cap from the public odd comb proof

This repeats only the needed cap so the packet need not depend on an unpublished new operator assertion. In the notation of the [public odd-comb proof](../spectral_research/proofs/research_continuation_2026_10_20/odd_trace_and_algebraic_rigidity.md), let \(L=S^{-1}\), \(G=L^m\) and \(R_n\) be its honest commuting lattice operators, with \(V^m R_n=R_{Gn}V^m\). A character \(\chi\) of the integer winding quotient \(\mathbb Z^2/(G-I)\mathbb Z^2\) is \(\chi(a,b)=e(\alpha a+\delta b)\) with \(\chi(Gn)=\chi(n)\). Define \(P_\chi=\sum_{n\in\mathbb Z^2}\overline{\chi(n)}R_n\) on Schwartz input as a tempered distribution. The same Dirac-comb calculation as its §3 now yields
\[
 (\Theta_\chi f)_j=N^{-1/2}\sum_{a\in\mathbb Z} e(-\alpha a)
                      f((j+\delta)/N-a),\quad 0\le j<N,
 \qquad
 \langle\Theta_\chi f,\Theta_\chi q\rangle=\langle f,P_\chi q\rangle .
\]
Indeed the integer-lattice signs cancel in \(R_{(a,b)}f(q)=e(Nbq)f(q-a)\), the \(b\)-sum fixes \(Nq\in\delta+\mathbb Z\), and grouping residues produces the displayed sesquilinear identity. The map \(\Theta_\chi\) is onto by choosing disjoint test bumps on the \(N\) representatives. It gives \(V^m\) a unitary return matrix on this \(N\)-dimensional fibre: \(V^m\) and its inverse preserve Schwartz, commute with \(P_\chi\) by the character condition, and preserve the sesquilinear pairing by plane unitarity. The Gaussian coherent frame \(N\int|\Theta_\chi\psi_z\rangle\langle\Theta_\chi\psi_z|\,dz=I_N\) holds on the same unit cell: the \(p\)-integral first forces equal residue and summation indices as in public §6, the twists then cancel, and the shifted \(q\)-sum tiles \(\mathbb R\). Taking the return trace via that frame and replacing \(n\) by \(-n\) in the \(P_\chi\)-sum weights the cell integral of \(\langle z|R_{-n}V^m|z\rangle\) by \(\chi(n)\). All rearrangements keep exactly the absolute majorant of public §7. The coefficient is constant on each winding coset, so (7.7) unrolls the cell to the plane. Thus the fibre trace equals the \(\chi\)-weighted sum of the same original physical sectors, up to their common unimodular comb scalar. Mapping \(n\) to \((G-I)^{-1}n\bmod\mathbb Z^2\) identifies the quotient with \(G_m\); choosing inverse powers or the conjugate Fourier sign only permutes its characters. The operator bound for every character follows for odd \(N\), without averaging or assuming \(N\) coprime to \(D\).

The [finite exact replay](../../computations/verification/replay_dense_mass_and_sign_20261202.py) verifies the finite group, grid-collision, and two-replica identities on separate fixtures. It does not evaluate the physical oscillatory sector integrals or prove the asymptotic estimates.
