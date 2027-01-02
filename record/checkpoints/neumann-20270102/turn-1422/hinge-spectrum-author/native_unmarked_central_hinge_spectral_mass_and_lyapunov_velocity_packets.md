# The true central unmarked hinge: spectral mass without an \(rs\) test, and its separation into Lyapunov velocity packets

Fix the literal FM001 kick \(\tau=10^{-80}\), the two true trivial Bloch pins, \(N=41^n\), \(H=\log(3+2\sqrt2)\), \(L=\log N/H\), \(\mathcal I=[L/2,2L]\cap\mathbb Z\), \(J=\lceil4L\rceil+2\). For each \(0\le j\le J\) choose any clock \(5N/4\le m_j\le7N/4\) of the parity of \(j\) and use the actual integer threshold \(l_j=(m_j+j)/2\); two clocks suffice for the whole measurement. Keep exactly the two central date indices and the indicated slip \(d\) of the once-counted flight union's unheated hinge expansion 65ef97c7 (2), after its \(m_j^2\) real placements. In units \(N^2/m_j^2\) this signed measurement is
\[
  \mathcal H_{d,N}(j)=-N^2\sum_{r,s\in\mathcal I}
                (r+s-d-j+1)_+\,a_{N,d}(r)\overline{a_{N,d}(s)} .              \tag{1}
\]
It is equivalent at our precision to using the actual signed two-flag data in (1), including distinct primitive geometries, by 65ef97c7 (1) and 1243d214. No \(rs\) mark, auxiliary external character, heat, or varying coupling is applied to (1). Crucially it is a specified **central, slip-resolved subtotal** of the original unmarked expansion, not a way to read a given slip from the full union without access to its terms.

**(i) Spectral mass of the actual hinge, uniformly on a growing prefix.**
\[
  \sum_{1\le d\le L/10} e^{d/50}
       \left|\sum_{j=0}^{J}\mathcal H_{d,N}(j)+|\operatorname{Tr}U_N^d|^2\right|
                       \ \longrightarrow\ 0 .                                 \tag{2}
\]
There is no sign presumption at an individual threshold. Both physical parities in (2) matter. The earlier theorem 0c3b4d90 recovers these same spectral intensities from an explicitly *\(rs\)-weighted* prescribed two-flag matrix. Here they are obtained by **unweighted accumulation of the genuine signed unmarked central hinges** across their ordinary integer thresholds.

**(ii) Where this mass travels, for every fixed \(d\).** At a true rooted \(F^dX=X\) write \(R_d(X)=J^u F^d(X)>1\), \(v_X=d/\log R_d(X)\), and let \(A_X(N)\) be its unaltered inverse prequantum holonomy from 226ed1d8 (1). For each actual velocity \(v\) define the complex amplitude
\[
   b_{v,N}=\sum_{X:v_X=v}{A_X(N)\over\sqrt{|\det(I-DF_X^d)|}} .
\]
This counts every genuine fixed point of \(F^d\), including points of smaller least period. Let \(\Sigma_d=\{v+w\}\) over its velocities, with possible additive collisions grouped rather than postulated away. For any fixed \(\sigma\in\Sigma_d\) choose fixed \(\delta>0\) smaller than one third of the distance to the other pair speeds (no restriction from an empty set), small enough that the following interval is interior to \([0,J]\) at large \(N\). Then for some \(c_{d,\delta}>0\)
\[
 \sum_{|j-\sigma\log N|\le\delta\log N}\mathcal H_{d,N}(j)
       =-\sum_{v+w=\sigma} b_{v,N}\overline{b_{w,N}}+O_{d,\delta}(N^{-c_{d,\delta}}).
                                                                               \tag{3}
\]
The right side is real but need not be negative. More generally the signed sum of \(\mathcal H_{d,N}(j)\,\varphi(j/\log N)\) on \(0\le j\le J\) differs from
\(-\sum_{v,w}\varphi(v+w)b_{v,N}\bar b_{w,N}\) by \(O_d((\|\varphi\|_\infty+\operatorname{Lip}\varphi)/\log N)\). No weak limit of the rotating \(b_{v,N}\) is claimed. Note the **sum**, not the difference, of velocities.

## 1. Why the actual half-threshold accumulation yields the unheated short spectrum

Uniformly for \(1\le d\le L/10\), the integer \(u=r+s-d\) throughout \(\mathcal I^2\) is nonnegative and at most \(J\). The exact discrete Green identity is
\[
 \sum_{j=0}^J(u-j+1)_+=\tfrac12(u+1)(u+2)
  =rs+\tfrac12(r^2+s^2)+\tfrac{3-2d}{2}(r+s)+\tfrac{(d-1)(d-2)}{2}.          \tag{4}
\]
In making the sum one can use the same physical pair matrix at an arbitrarily fixed reference band clock for all \(j\): the canonical \(a_{N,d}\) pair is independent of \(m_j\), and the macroscopic \(O(e^{-cm})\) error of 65ef97c7 (1) is uniform on these logarithmic indices. The half-threshold parity constraints apply to the observed (1), not to this algebraic bridge. No fractional threshold at an inadmissible clock is observed.

Use the actual product matching of 226ed1d8 §§2–3 and bd53b09d (2). The leading factor is \(b_{m,h} G(r)\overline{G(s)}\) with common real \(b_{m,h}=1+O(N^{-1})\); after \(N^2\) scaling even a quadratic logarithmic weight and all pair indices cost \(O(N^{-.89})\) in the positive remainder there (a harmless smaller power would suffice). On this complete central interval let \(P=N\sum G\), \(Q=N\sum tG\), \(T=N\sum t^2G\). Equations (6) and its proof in 226ed1d8 give \(P=O(N^{-.19})\), \(|Q|\le C N^{.050001}\), \(|T|\le C(1+\log N)^2N^{.050001}\). For the last bound, the absolute calendar mass per calibrated short root is bounded by the geometric two-tail estimate in that proof (at worst a logarithm would suffice here); all root stability prefactors sum to at most \(N^{.050001}\), and the summed absolute error in \(NG-W\) is \(O(N^{-.19})\). Thus every term of (4) except \(rs\), after integration, is bounded by
\[
 C(1+\log N)^2N^{-.139999}+O(N^{-.89})=O(N^{-.13})
\]
since it contains \(P\) or \(\bar P\): explicitly the leading extra terms are \(b_{m,h}[\Re(T\bar P)+(3-2d)\Re(Q\bar P)+(d-1)(d-2)|P|^2/2]\). All these errors are summable even after the displayed \(e^{d/50}\). Apply the actual short spectral bridge 0c3b4d90 (1) only to the surviving \(rs\)-term; it already includes stationary-phase orientation, transverse errors and summation over \(d\). This proves (2); no new uniform growing-\(d\) stationary-phase assumption is used.

## 2. Isolate a packet without assuming its interference is a positive square

Fix \(d\). Use 1243d214 (2) and the true inner-to-next-outer calendar tiling 226ed1d8 (4)–(5). Write \(c_X=1-R_d(X)^{-1}\), \(h_X=1/v_X\), and \(u_{X,r}=N/R_r(X)\). With the true full outer unstable interval at \(F^r X\), hard stable shell at \(X\) and original common sign, put
\[
 D_X(r)=\int_{-u_{X,r}a_-(F^rX)}^{u_{X,r}a_+(F^rX)}
                   \int_{I_s(X;c_d)}e(\epsilon c_X x y)\,dy\,dx,\qquad
 W(r)=\sum_X{A_X(N)\over\sqrt{R_d(X)}}[D_X(r)-D_X(r+1)] .
\]
Exactly as in that source, \(|D_X(r)|\le C_d\min(u_{X,r},1/u_{X,r})\). Since \(R_{r+d}(X)=R_r(X)R_d(X)\) at a rooted \(d\)-orbit, \(R_r(X)e^{-r h_X}\) lies between two positive \(d\)-dependent constants (*not* identically one along a nonconstant orbit). It follows that
\[
       |D_X(r)|\le C_d e^{-h_X|r-v_X\log N|}.                                  \tag{5}
\]
The calibrated tails of \((1+|r|)W(r)\) off \(\mathcal I\) total \(O_d((1+\log N)N^{-.499})\). Replacing the pair matrix in (1) by \(W(r)\overline{W(s)}\) costs \(O_d((1+\log N)N^{-.24})\) uniformly \(0\le j\le J\), and extension of just the calibrated expression to all integer \(r,s\) costs \(O_d((1+\log N)^2 N^{-.499})\). These are not physical estimates at negative overhang. The actual forward finite differences on both dates and integer second backward difference of the hinge now give
\[
 \mathcal H_{d,N}(j)=
 -\!\sum_{X,Y}{A_X(N)\overline{A_Y(N)}\over\sqrt{R_d(X)R_d(Y)}}
           \sum_{r+s=j+d}D_X(r)\overline{D_Y(s)}
           +O_d(N^{-.23}).                                                     \tag{6}
\]
In particular the internal orientation is a reflected convolution; dropping its conjugation, or treating the fixed slice as a norm, gives incorrect signs. The \(O(\log N)\) output errors remain polynomially small.

By (5) the pair with velocities \(v,w\) is exponentially localized about \(j=(v+w)\log N-d\). The fixed \(d\) translation is not neglected inside (6). Outside a window in (3) containing its centre, at least one of the offsets \(|r-v\log N|,|s-w\log N|\) exceeds \(\delta\log N/3\), up to a constant. Summing the two independent geometric tails proves power-small loss; similarly all pairs with other speeds are power-small inside. For a test with Lipschitz bound, subtract its value at \(v+w\) and use the uniformly bounded zeroth and centred first absolute moments of both majorants in (5), costing \(O_d(\operatorname{Lip}\varphi/\log N)\). The endpoints 0 and \(J\) leave a fixed logarithmic margin for all these speeds by \(|h_X-H|<10^{-5}\). Thus the packet sum becomes the product of the *unrestricted* sums in \(r,s\), after grouping roots of equal velocities.

The **individual fixed root's** \(\sum_rD_X(r)\) cannot simply be set equal to \(1/c_X\) for nontrivial cycles. First sum over a complete true periodic orbit with that velocity. At each \(r\) reindex by its final \(Y=F^rX\), so \(A_X\), \(R_d(X)\), \(c_X\) do not change; the Lyapunov velocity classes are unions of such full orbits. In \(D_X(r)\) use \(x=u_{X,r}u,\ w=u_{X,r}y\). At each now fixed final root \(Y\) the stable intervals in \(w\) over all \(r\) tile both real half-lines by the exact *previous*-outer to *current*-inner relation 226ed1d8 (4). The full fixed unstable interval at \(Y\) contains zero in its interior. The projected kernel has total improper integral \(1/c_Y\) by the same Dirichlet/Gaussian calculation in that source (ordinary Fubini with no damping over all \(w\) is not valid). The grouped weighted result is therefore precisely \(b_{v,N}\), since \(\sqrt{R_d(X)}c_X=\sqrt{|\det(I-DF_X^d)|}\). Taking the other shore's conjugate gives (3) and the bounded-Lipschitz statement.

## 3. Ten actual packets for slip one: two opposite universal signs, and the original phase recovered in the other packets

The four true fixed points \(00,01,10,11\) have one-step traces \(T_i=6-\epsilon c_i\), \(\epsilon=2\pi10^{-80}/125>0\), \(c_i=(-19606,-19594,24306,24894)\), by 09fac7ff/bdfc585e. The ten unordered sums \(v_i+v_k\) are all distinct at the actual fixed strength, not merely assumed nonresonant. Indeed \(v_i=g(6-\epsilon c_i)\), \(g(x)=1/\operatorname{arcosh}(x/2)\). On \(5.99\le x\le6.01\), \(|g'(6)|>1/30\) and \(|g''(x)|<2\): differentiate \(g'=-1/[\sqrt{x^2-4}\operatorname{arcosh}(x/2)^2]\). Taylor's pair-sum remainder is at most \(2(25000\epsilon)^2\); the ten integer sums
\[
 -39212,-39200,-39188,\ 4700,4712,5288,5300,\ 48612,49200,49788
\]
differ by at least 12, so even the difference of two remainders cannot close the linear gap. The necessary resolution in \(\log N\) may consequently be extremely late; no practical onset is asserted.

Each **complete pure packet** \(2v_i\) has genuine signed mass \(-1/(T_i-2)+O(N^{-c_\tau})\), approximately \(-1/4\) after normalization in (1). In particular this fixes *all* the mass of the slowest-root packet surrounding the two moving parity pulses of 4caa24cf, at each sufficiently large level, without averaging over the wandering position inside an integer cell. For the entire \(v_{00}+v_{01}\) packet the mass is \(+2/\sqrt{(T_{00}-2)(T_{01}-2)}+O(N^{-c_\tau})\), whereas for \(v_{10}+v_{11}\) it is \(-2/\sqrt{(T_{10}-2)(T_{11}-2)}+O(N^{-c_\tau})\), approximately \(+1/2\) and \(-1/2\), respectively. These are integrals over separate packets of an actual signed **unmarked central** expansion, not signs of isolated marked matrix entries.

For the other four cross packets the magnitude of the leading term is
\[
 {2|\sin(2N\tau)|\over\sqrt{(T_i-2)(T_k-2)}} .
\]
Indeed the genuine bare odd W6 actions are \(0,\frac12,\frac34,\frac34\), in the above order, and \(N=41^n\equiv1\bmod4\). The inverse unit phases at zero kick are \(1,-1,i,i\). At the literal kick these are equilibria of the entire Hamiltonian path, so the exact relative kick angles are the common oriented \(N\tau\) times the differences of \(9/10,9/10,-11/10,-11/10\), as checked directly by 1243d214 §3 and 179051c3 §2. An orientation change cannot affect the displayed *magnitude*. No conjecture on distribution of a lacunary sequence is needed: \(\limsup_n|\sin(2\tau41^n)|\ge\sin(\pi/42)>0\). Otherwise the distance from \(\alpha41^n\) to its nearest integer would eventually be uniformly \(<1/42\), for \(\alpha=2\tau/\pi\). Its nearest integers \(k_n\) would then satisfy \(|41k_n-k_{n+1}|<1\). Hence their error would grow by exactly 41 each step while remaining bounded, forcing it to vanish and making the irrational \(\alpha\) rational. This is only an infinite-subsequence lower bound, not a positive-density or equidistribution assertion.

**Boundary.** The accumulated values are from a family of neighbouring ordinary threshold levels with both clock parities; integration does not assign that mass to the exact half \(j=0,1\). For fixed \(d\), the packet masses are generally complex-amplitude interferences rather than independent intensities, even though summing all packets gives the negative total intensity. Neither early/negative calendars nor the other original slips have been erased from the full once-counted union, and neither an original Heisenberg-clock trace intensity nor the full cold BGS law follows.
