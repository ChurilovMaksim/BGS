# The true half-clock: all negative calendars disappear canonically, and the complete unmarked small-slip sector vanishes beyond one Lyapunov time

Let \(L=\log_\lambda N\), \(H=\log\lambda\), \(N=41^n\), \(h=1/N\), and keep the literal nonzero physical coupling, ordinary two zero twists and the genuine oriented once-counted flight expansion of 65ef97c7 (2). Write \(R=\lfloor bN\rfloor\) for its macroscopic box, \(u_+=\max(u,0)\), and abbreviate \(a_{N,d}(r)=a_d(r)\). Uniformly for physical integer threshold offsets \(0\le j\le .01 L\) (including \(j=0,1\) on their original clock parity),
\[
 N\sum_{1\le d\le R}\sum_{\substack{|r|,|s|\le R\\\min(r,s)<0}}
     (r+s-d-j+1)_+\,|a_d(r)\overline{a_d(s)}|
                                   = O(N^{-.5}).                              \tag{1}
\]
This is a sum of the **absolute values of the genuine signed two-flag coefficients**, not an absolute sum of individual orbit weights. For the complete set of dates, including all nonnegative calendars, we have
\[
 N\sum_{d\le1.48 L}\left|
 \sum_{|r|,|s|\le R}(r+s-d-j+1)_+ a_d(r)\overline{a_d(s)}\right|
                                   = O(N^{-.01}).                             \tag{2}
\]
Consequently one may delete all these terms from the true once-counted hard flight union after \(N^{-2}\sum_m w(m/N)\) with any bounded weights on physical band clocks. Indeed its actual free placements are \(m^2\), there are \(O(N)\) clocks, and \(m^2/N^2\) is bounded; the exponentially small errors of 65ef are harmless. At the two actual half thresholds the only slip terms not erased here have **both dates nonnegative and \(d>1.48L\)**. This is canonical, not the stronger order-one per-clock measurement: bounds (1)–(2) have the prefactor \(N\), not \(N^2\). The other slips and the no-flight complement remain; no cold pair law is asserted.

## 1. Quantified distortion of an actual long unstable holonomy on stable transversals

We give details because a qualitative polynomial-in-length bound with an unknown exponent cannot be inserted at the Planck scale. Put \(\delta=10^{-5},\ \eta=10^{-4}\), and use the true normalized physical adapted frames from bb7a85f5 §1, 11f97d1f and 1e568679. Stable arclength derivatives under \(F^{-1}\), in the dual-stable gauge, have logarithm in \([H-\delta,H+\delta]\): by invariance of the symplectic pairing the stable backward factor is the unstable forward factor at the preimage. Conversion to usual unit arclength, if made, costs only a bounded frame ratio at the two ends of the product. Log one-step Jacobians, frames and bounded-range stable and unstable holonomies have uniform \(C^{.99}\) norm (for the latter, this says the derivative is \(C^{.99}\)), by the actual \(C^{1,.995}\) lines and bounded-plane product boxes of bb7a §1 / 82698a05 §1. Use the same constants on translated plane boxes.

Consider any two transverse stable arcs originally on bounded local boxes, joined across corresponding points by actual unstable arcs of length \(\le CK\), \(K\ge2\), with both normalized transverse coordinate intervals bounded. Write \(b\) for their orientation-preserving unstable holonomy in these local stable labels. Then for \(\sigma=.985\) and \(.99\),
\[
 cK^{-\eta}\le b'\le CK^\eta,\qquad
 [\log b']_\sigma\le C K^{\sigma+3\eta},\qquad
 [b']_\sigma+[\sqrt{b'}]_\sigma\le C K^{\sigma+5\eta}.                      \tag{3}
\]
Take \(T=\lceil(\log K+C_1)/(H-\delta)\rceil\) to shorten EVERY connecting arc to a fixed small atlas scale by backward contraction. The derivative of the long holonomy equals the ratio of the two stable backward \(T\)-Jacobians, times the final bounded local holonomy derivative, times conversions between the original coordinates and intrinsic stable tangent lengths. The last factors and their reciprocals are bounded. The ratio lies between \(\exp(\pm2\delta T)\), up to a constant; \(2\delta/(H-\delta)<\eta\). Thus the output coordinate is \(CK^\eta\)-Lipschitz in the input. Take logs of the derivative identity. Each of the \(T\) log-Jacobian differences has \(\sigma\)-seminorm \(\le C e^{\sigma(H+\delta)T} K^{\sigma\eta}\), by stable arclength propagation of both input and output increments in their own plaques. The final short holonomy satisfies the same estimate: use a local box for neighboring coordinates whose separation is \(\le c e^{-(H+\delta)T}K^{-\eta}\). At larger separation its bounded log sup already implies this Hölder bound. This pointwise-local argument does not require the entire backward transversal to fit a torus chart. Initial coordinate conversions obey a smaller bound by the bounded-box regularity and the just-proved Lipschitz bound. Since \((H+\delta)/(H-\delta)<1+.12\eta\) and \(1+\log K\le C_\eta K^\eta\), sum the \(T\) terms to obtain the middle inequality in (3). The last follows by the exponential/square-root chain rule and the first bound. No uniform transverse analyticity of a distant foliation or bounded derivative independent of \(K\) was used.

## 2. Two oriented ribbon derivatives on an original negative hard tile

Let \(-55L\le t<0\), \(1\le d\le55L\), \(K=\lambda^{-t}\). Use the same two locally normalized charts on each original positive-\(d\) branch, split into \(O(K)\) output unstable tiles per root as in 1e568679. Relative inputs, targets and crossings are
\[
 p=(v/\varrho,s),\qquad q=(v,s/\varrho),\qquad z=(v,b_i(s)),\qquad
 \varrho=J^u F^d(p_i),                                                        \tag{4}
\]
where \(p_i,q_i=Gp_i\) are the true moving axis centers. We write \(s\) here for the local stable integration variable, not the other calendar date. All local box sizes/ranges are bounded, \(b_i\) is as in (3), and \(\varrho\ge e^{(H-\delta)d}\). Denote the two honest area densities by \(a_p,a_q\). The pulled-back half-density is \(\varrho^{-1/2} A\,dv\,ds\), \(A=\sqrt{b_i'(s)}\sqrt{a_p(v/\varrho,s)a_q(v,b_i(s))}\). The old physical sign, including all branch deck phases, is unchanged. For the local real lift \(\Phi\) of the native seam phase,
\[
 |\Phi_v|=\left|\int_{s/\varrho}^{b_i(s)} a_q(v,y)\,dy\right|\in[c,C].       \tag{5}
\]
The lower bound uses the genuine bare stable separation in the hard shell \(V\) and the uniform inverse conjugacy on the plane, not a local coordinate difference at arbitrary points (1e568679 (8)).

There is also a **long** derivative. Fix \(v\) and move the two inputs in the stable direction. The reference stable arc from input to input transports by the fixing lift \(G\) to the arc between their \(q\)'s, by actual connection invariance. The two terminal \(z\)-to-\(q\) stable segments and that arc cancel down to the stable segment between the two \(z\)'s. The two remaining long unstable edges between \(p\) and \(z\) enclose exactly their genuine area ribbon. This is the stable-direction counterpart of the bounded ribbon in (5), using original line holonomies; it determines the derivative without replacing the phase by bare area.

Here is a useful exact way to differentiate that long ribbon. In bare coordinates at the fixed anchor the endpoints of its horizontal interval are the input label \(x\) and the output label \(\lambda^d x\); their separation has magnitude in \(K|U|\), hence between \(cK\) and \(CK\) by the **other** true maximality failure. They are independent of the vertical variable. Decompose that horizontal segment into fixed small bare-axis columns (including the two fractional end columns). At each column put its own actual local chart at its center point on the fixed unstable axis. The two horizontal endpoint labels \(w_{k,-},w_{k,+}\) in that chart are independent of \(s\), since the columns follow stable leaves. The local stable label for the moving unstable edge is \(b_k(s)\), an unstable holonomy from the input transversal to this chart. All its connecting arcs have length \(\le CK\) by the actual cone and equivariant lift. On each complete column the normalized horizontal length \(w_{k,+}-w_{k,-}\) lies between two positive uniform constants by the fixed nonzero bare width and the continuous equivariant conjugacy and its inverse. Each partial end column has bounded length. Thus, for one common sign on the tile, the derivative's absolute value is
\[
 |\Phi_s(v,s)|=
  \sum_k b_k'(s)\int_{w_{k,-}}^{w_{k,+}} a_k(w,b_k(s))\,dw .                 \tag{6}
\]
Area orientation is fixed throughout the plane ribbon; there is no cancellation between these positive summands. The area formula follows first for a finite nonzero increment by summing the areas between \(b_k(s)\) and \(b_k(s+\Delta)\), then differentiating. It applies for each fixed \(v\), including when a column boundary lies exactly at one moving end. For large \(K\) there are \(\asymp K\) complete columns; at bounded \(K\) the nonzero horizontal shell keeps a uniform positive lower length, after using smaller fixed columns if necessary. With \(D=|\Phi_s|/K\), (3) and bounded actual areas give
\[
 cK^{-\eta}\le D\le CK^\eta,\qquad [D(v,\cdot)]_\sigma\le C K^{\sigma+5\eta}.
                                                                                \tag{7}
\]
For the seminorm differentiate no chart a second time: each term in (6) has the bound in (3) times bounded width, plus \(O(K^{(1+\sigma)\eta})\) from the composed density; add at most \(CK\) terms and divide by \(K\). The variation of the column partition in \(v\) is **not** differentiated. The two separate nonzero stable and unstable exclusion faces in the actual hard shell are essential.

## 3. Count only the real loss in the second coordinate

On every tile use the mixed \(C^{.99}_v(C^{.99}_s)\) regularity of each *bounded local* area density established in 806af14a §1. Put \(\alpha=.99\). For \(F=A/\Phi_v\) the following estimates suffice,
\[
 \|F\|_{C_v^\alpha(L_s^\infty)}\le CK^\eta,\qquad
 \|F\|_{C_v^\alpha(C_s^\alpha)}\le CK^{\alpha+10\eta}.                      \tag{8}
\]
Indeed the two local densities and their product and square root before multiplication by \(\sqrt{b_i'}\) are bounded in the first norm and in the second cost \(CK^{2\eta}\): composition in the second variable uses only the transverse Lipschitz bound of (3). From (5) its fixed-\(v\) variation in \(s\) changes two endpoints with Lipschitz cost \(CK^\eta\), also after a \(v\)-difference and division by that increment to power \(\alpha\). The inverse \(1/\Phi_v\) is bounded in the first norm and costs at most \(CK^{2\eta}\) in the second by the ordinary finite-difference rule. The sole (K^\alpha) comes from the transverse derivative factor \(\sqrt{b_i'}\), using (3). The same sup/seminorm separation works with \(\sigma=.985\) when needed. Multiplying two bounds crudely as full Hölder norms would falsely square the derivative cost.

For use at fixed \(v\), suppose
\(\|g\|_\infty\le M K^{2\eta}\), \([g]_\sigma\le M K^{\sigma+13\eta}\).
Change variable to \(y=\pm\Phi(v,s)/K\). The interval length is \(O(K^\eta)\), inverse Lipschitz constant \(CK^\eta\), and (7) gives \(\|1/D\|_\infty\le CK^\eta\), \([1/D]_\sigma\le CK^{\sigma+7\eta}\). Hence \(g/D\) after composition has sup \(CMK^{3\eta}\), seminorm at most \(CMK^{\sigma+15\eta}\) by the two-term product rule. Translating by \(1/(2NK)\), including end strips, proves
\[
 \left|\int g(s)e(N\Phi(v,s))\,ds\right|
                       \le C M N^{-\sigma}K^{20\eta},\qquad e(x)=e^{2\pi i x}.  \tag{9}
\]
The price \(K^\sigma\) of fine transverse modulation was absorbed by the **actual frequency \(NK\)**, not by an extra assumed unit-frequency cancellation.

Mollify \(F\) in \(v\) at scale \(N^{-1}\) after clamping it to the actual (possibly short last) tile endpoints. The residual is bounded in the two norms of (8) after dropping the \(v\)-seminorm by the additional factor \(N^{-\alpha}\); the corresponding bounds on the smoothed derivative have factor \(N^{1-\alpha}\). Apply (9) to the residual times \(\Phi_v\), then integrate in bounded \(v\). For the smooth part integrate by parts once in \(v\) against \(\Phi_v e(N\Phi)\). The inner derivative divided by \(2\pi N\) again uses (9); both hard edge terms use (9) after that explicit \(1/N\). In the residual product the \(s\)-sup cost is at most \(K^{2\eta}\) and the \(s\)-seminorm cost at most \(K^{\alpha+13\eta}\) by the estimates just proved. Thus
\[
 \left|\int A(v,s)e(N\Phi(v,s))\,dv\,ds\right|
                               \le C N^{-1.98} K^{20\eta}.                   \tag{10}
\]
No smoothness across artificial tile boundaries is required, and no cancellation of independent tile phases has been postulated.

For the actual W6 correction use the genuine \(\|v_h\|_{C^{.985}}\le Ch\) of 806af14a §3. In \(D_d v_h\) the past difference has sup \(O(h(1+\log K))\) by splitting its long incoming arc at the same \(T\) as in (3), and \(C_v^{.985}\) seminorm \(O(h)\) because varying \(p,z\) in a tile moves each along a bounded unstable plaque, contracted in the past. The future difference has sup \(O(h)\) (bounded stable arc) and \(C_s^{.985}\) seminorm \(O(hK^\eta)\) from (4) and stable contraction. The finite signed word on \(p\) costs \(O((1+d)h)\) in the same stable norm. Expand the unit exponential through these three linear terms, before estimating any modulus. Integrating the past term in \(v\) at frequency \(N\) using (5) and the first norm of the amplitude gives \(C h(1+\log K)N^{-.985}K^\eta\). The future and finite terms times \(A\) have the hypotheses of (9) with \(\sigma=.985\), \(M=C(1+d)h\), using (3) at that exponent. The square remainder is \(O(h^2(1+d+\log K)^2)\) after integration since \(\int\sqrt{b_i'}\le C\) by the true half-density Cauchy bound. Multiplying back \(\varrho^{-1/2}\), adding \(O(K)\) tiles per anchor and \(O(\lambda^d)\) anchors yields
\[
 |G_{d,h}(t)|\le C(1+\log N)^2\lambda^{d/2-t}e^{\delta d}
                               N^{-1.98} K^{20\eta}.                         \tag{11}
\]
The pointwise correction in (11) is a complex signed one-endpoint integral, not a statement on the unsigned orbit population.

## 4. Genuine tilted coefficients, far indices and actual canonical sum

The finite-cylinder argument and exact normalization of 806af14a §4 also compare the negative-date field on **this fixed logarithmic window**:
\[
 |a_d(t)-G_{d,h}(t)|
 \le C N^{-2}(1+\log N)\,\lambda^{d/2-t}e^{\delta d}+O_M(N^{-M}).           \tag{12}
\]
Here the proof, not an extrapolation of its bounded-chart positive estimate, is as follows. The generic signed-window functions and their genuine affine face cuts have polynomial complexity and Hölder bounds for signed overhangs of either sign by 45f85dec §1/82698a05. The relative Gibbs comparison on every common centered cylinder of length \(A\log N\) is \(1+O_A(N^{-2}\log N)\) by the auxiliary *positive* periodic argument of 806af14a. Choose the smooth collars then the cylinder radius as there for arbitrary additive accuracy even after all branch sup norms. The true-signed integral difference costs that relative error times its actual \(L^1\) majorant. The real local log correction in the admitted lifts costs \(O((d+|t|+\log N)/N^2)\), using \(O(N^{-2})\) sup, the elapsed logarithmic incoming length, and the genuine Hölder tails. The unsigned zero-order area majorant, which must now be estimated at negative \(t\), is at most \(C\lambda^{d/2-t}e^{\delta d}\) by exactly the same output tiles, (4) and \(\int\sqrt{b_i'}\le C\) on each. The two reference calibration integrals are unchanged; the true exchange, inverse branch and Livšic constant cancel the same \(\lambda^{\pm d/2}\) as in 806af14a §4. This proves (12), with arbitrary \(M\) still available in the additive error.

First reduce the entire (1) to \(d,|r|,|s|\le C_0\log(2N)\) at arbitrary precision by 907d3fe2 (6). A nonzero term with \(r<0\) has \(s\ge d-r+j\ge d+|r|\); both negative is impossible. Thus if any index leaves that coarse log box, the large positive index suppresses the other polynomial cap, even with polynomially many placements/weights. Sharpen the cutoff to \(55L\) independently of the size of \(C_0\). For \(s\ge d\) use the true diagonal \((s,s)\) at a balanced start (both lengths exceed half) in the positive envelope bd53b09d (1) and macroscopic Gram 65ef97c7 (1). Here \(E=2s-d\ge s,\ Q_*=d,\ B_*=(d+s)+\max(d,s-d)\le3s\). This gives \(|a_d(s)|\le C\lambda^{-.499 s}+O(e^{-cm/2})\) since \(\omega<10^{-5},\ 1-\beta<10^{-7}\). Every other index has the independent exact maximal-flag Fourier cap \(CN^{19}\) of 1e568679 (9). Hence \(s>55L\) is negligible even after log counts and either normalization. All remaining \(d,|r|,s\le55L\), with \(r<0\) or its exchanged label.

Use (11)–(12) at the negative index and (806af14a (7) or the positive shell estimate of bb7a §1 and its relative comparison) at the nonnegative one:
\[
 |a_d(s)|\le C\lambda^{d/2-s}e^{\delta(d+s)}+O_M(N^{-M}).
\]
All unsigned factors remaining in front are polynomial on this explicit box, so choose the additive accuracy first. Since \(K\le N^{55}\), \(K^{20\eta}\le N^{.11}\) and \(e^{\delta(2d+s)}\le N^{.001}\); moreover \(\lambda^{d-r-s}\le1\). Thus the canonical absolute cost \(N|a_d(r)\overline{a_d(s)}|\le C(1+\log N)^2N^{-.869}\) per mixed entry, and the remaining dates, hinge and slips cost only powers of log. This proves (1).

For the two nonnegative dates one can now use the actual half-line computation of 806af14a §§4–5 *at the required canonical precision*. Those single-end estimates and boundary identities are established for every fixed logarithmic range before the final choice of the slip cutoff. Repeating its (8) and the explicit bounds immediately below it, with the extra \(N^{-1}\) from our normalization, gives up to polynomial logs three terms with exponents at most
\[
 -2.96+(1.48+.98(1.48+.01))(1.000006)<-.019,quad
 -1.98+1.48(1.000006)<-.49,quad -2+1.48(1.000006)<-.51.
\]
The positive-time far tail is removed at arbitrary accuracy by the same (6) of 907d; any fixed logarithmic comparison box large enough for that tail suffices here. W6 finite differences are taken before the absolute value at each slip. The three strict margins absorb the sum over slips and all powers of logs into \(O(N^{-.01})\). This proves (2) with the actual half-open flags and the original physical correction. We neither apply (1) to unsigned individual orbit amplitudes nor upgrade these canonical estimates to the unmeasured per-clock normalization.
