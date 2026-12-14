# Two-ended contraction and surviving singular values of a physical winding block (BGS-TRACE-741)

**14 December 2026. Scoped analytic proof.** At \(B=\log_\lambda N+O(1)\) the isolated compressed block retains at least \(cN^{1-O(\tau)}/\log^2(2N)\) singular values tending uniformly to one, and has a rank-\(O(N^{1+O(\tau)})\) approximation to arbitrary inverse-polynomial accuracy. In contrast its non-scalar trace norm decays at any divergent additive excess above the two-ended threshold \(2H\) of U5. The latter estimate controls a single prescribed signed cylinder with bounded Fourier cost. It does not bound the winding test of TRACE-740 at fixed Planck radius.

Use the original zero-boundary kick, \(\tau=10^{-80}\), and the conventions of
[the full-twist logarithmic blank proof](physical_logarithmic_blank_winding_suppression_2026-12-04.md), §§1–6. In particular
\[
 L=\begin{pmatrix}3&-4\\-2&3\end{pmatrix},\qquad
 A=L^{-t}=\begin{pmatrix}3&2\\4&3\end{pmatrix},\quad
 J(q,p)=(p,-q),\quad AJ=JL,\quad \lambda=3+\sqrt8 .
\]
In the eigenbasis \((1,\sqrt2),(1,-\sqrt2)\) of \(A\), put
\[
 d(l)=|l|_*=|l_u|+|l_s|=\max(|l_1|,|l_2|/\sqrt2),\qquad
 r(l)=\max(|l_u|,|l_s|).
\]
The following statements concern the actual twists used in full Fourier extraction, not arbitrary boundary ensembles. The rank statements are for the isolated, projected clean product on the space of operators, **not** for the monodromy trace, a scalar Fourier coefficient, or the signed total at critical length.

## U1. Uncentered lift: three edges suffice at each end

Fix the cut on the **total kick jump** \(d(u_j)\le J_0<N/100\) as in §2 of the cited proof, and take \(R=N/32\). Denote by \(P_R\) the projection in the finite Weyl basis onto residues represented by \(d(l)\le R\), including zero. For every prescribed blank of \(B_0\ge7\) consecutive wrap digits of a displacement \(a\), insert this same \(P_R\) at all vertices from three steps after the initial vertex to three before the terminal vertex, inclusive. There are \(B=B_0-6\) retained **edges**. This changes none of the cut Fourier coefficients corresponding to the specified cylinder. The same projections may be inserted for every twist before taking the Fourier coefficient, also for intersections of prescribed cylinders. It does not preserve unselected coefficients.

Indeed put \(a_j=\operatorname{center}(L^j a)\), \(a_m=a_0\), \(\kappa=J(L^m-I)a_0\). By full-twist orthogonality (§1), a contributing monomial has its unique lifted start \(w_0\) in its residue class for which
\[
 w_{j+1}=A w_j+u_j,\qquad w_m=w_0+N\kappa .
\]
Do **not** center the scaled lift. Use
\[
 v_j=NJ a_j,\qquad b_j=v_{j+1}-Av_j\in N\mathbb Z^2,\qquad
 c_j=v_j-A^jv_0\in N\mathbb Z^2,\quad c_0=0,\quad c_m=-N\kappa .
\]
Here \(v_j\) is real, not generally integral. Then
\[
 \ell_j=w_j+c_j=NJ a_j+z_j\in\mathbb Z^2,\qquad
 z_j=w_j-A^jv_0,\qquad z_{j+1}=A z_j+u_j,\qquad z_m=z_0 .
\]
Both \(\ell\) and \(z\) are periodic. The real periodic Green formula summing stable past and unstable future gives
\[
 d(z_j)\le \left(\sum_{q\ge0}\lambda^{-q}+\sum_{q\ge1}\lambda^{-q}\right)J_0
         =\sqrt2 J_0.
\]
There is no bound required on the size of the integers \(c_j/N\) or on the jumps \(b_j\) away from the blank.

Along a blank, numbered locally \(0,\ldots,B_0\) on vertices, the \(a_j\) evolve linearly. Hyperbolic interpolation between endpoints in the centered square bounds
\[
 \|a_i\|_\infty\le
 \frac{\sinh((B_0-i)\log\lambda)+\sinh(i\log\lambda)}
      {2\sinh(B_0\log\lambda)}
 \le\tfrac12(\lambda^{-i}+\lambda^{-(B_0-i)}).
\]
For \(3\le i\le B_0-3\) this is at most \(\lambda^{-3}<.006\). Hence \(d(\ell_i)\le .006N+2J_0<R\), while \(w_i\equiv\ell_i\bmod N\). Every contributing cut path is therefore retained by the very same finite projections, independently of \(a\). This is a path-selection statement after character extraction, not a bound for the unprojected trace at each twist.

For clarity on signs, the finite product is left in its original Weyl convention, including the terminal conjugation and all closing signs of §1. With \(V_w=W(-Jw/N)\), a change \(w\mapsto w+Nq\) has sign
\[
 (-1)^{Nq_1q_2+\Omega(w,q)},\qquad \Omega(w,q)=w^tJq .
\]
On a blank \(q=c_j/N\) evolves to \(Aq\). The product of its input/output signs on a jump \(w\mapsto Aw+u\) is exactly \((-1)^{\Omega(u,Aq)}\), since \(A\equiv I\bmod2\) and \(\Omega(Aw,Aq)=\Omega(w,q)\). This is also the change in the lifted kick coefficient: the sine factor for each elementary jump changes by the corresponding sign, and these multiply using the total jump. Thus no raw gauge is discarded. More directly, in the *finite* compressed edge both labels already use the small representatives, and
\[
 \|\ell'-A\ell-u\|_\infty\le\sqrt2(7R+J_0)<N
\]
forces exact equality whenever the congruence holds. The only twist factors are the genuine translations of the kick symbol; there is no alias or extra sign. The scalar is still an invariant summand, with coefficient one before the nonzero-displacement test. A terminal Weyl **conjugation** at a cut is diagonal of modulus one in this basis and preserves every aperture and the zero summand. One may place the cyclic cut outside the retained edges.

Thus §§5–6 of the blank argument can use the fixed trim \(3+3\), replacing its clean length by \(B_0-6\) and its radius by \(N/32\). The same adaptive \(J_q\) there is admissible whenever \(J_q<N/100\). This removes the prior two logarithmic end losses; it does not by itself make the weighted contraction effective at \(B_0=\log_\lambda N+O(1)\).

## U2. Precisely which clean matrix is estimated

For a sequence of the actual translated kicks, let \(T_j\) be the finite adjoint step (bare cat, then the translated kick), and \(T_j^{[J_0]}\) its total-jump cut. Set
\[
 {\cal P}_B=P_R T_{B-1} P_R\cdots P_R T_0 P_R,\qquad
 {\cal P}_B^{[J_0]}=P_R T^{[J_0]}_{B-1}P_R\cdots P_R T^{[J_0]}_0P_R.
\]
We restrict to the orthogonal complement of the scalar. All estimates are uniform over the translations, and apply to either product. Fix an accuracy \(D>0\), \(1\le B\le2N\) and
\[
 240\tau N+100(D+10)\log(2N)\le J_0<N/100.
\]
The lower endpoint can be rounded up and is eventually admissible. For other cutoffs one keeps the indicated cutoff error. As in §2 of the blank proof the cut costs, per step, in the finite and infinite spaces,
\[
 \delta=\exp(12\tau N-J_0/10)
 \le e^{-12\tau N}(2N)^{-10(D+10)}.
\]
The full steps are unitary and their cuts have norm at most \(1+\delta\). By U1 each compressed cut edge equals the corresponding compressed infinite-lattice cut edge exactly. Consequently either displayed product differs from the product of compressed **uncut** infinite-lattice steps by at most \(2B\delta(1+\delta)^B\) in operator norm under the aperture identification. All these estimates respect the scalar splitting.

## U3. An operator-norm approximation of explicitly bounded rank

Let \(10^5\tau\le\epsilon\le10^{-3}\) and put
\[
 k=20(D+10)\log(2N),\qquad a_\epsilon=\lambda^{-1}+2\epsilon,\qquad
 s=a_\epsilon^{\lfloor B/2\rfloor} R+\frac{k}{1-a_\epsilon}.
\]
There is a matrix of rank at most
\[
                  (1+4s)(1+4\sqrt2\,s)                              \tag{U3}
\]
within \(O_D(N^{-D})\) in operator norm of either clean product. This is not an exact rank bound on the uncut operator.

Indeed the lifted kick \(K_j\), also for a translated symbol, satisfies the weighted absolute column estimate from §3 of the blank proof:
\[
 \sum_u |(K_j)_{Al+u,Al}|\,e^{d(u)/10}
 \le e^{1200\tau d(Al)}\le e^{7200\tau d(l)} .
\]
Briefly, the elementary weighted column is bounded by \(600d(l)\), and a move increases \(d\) by at most 9; summing the exponential series gives \((1-5400\tau)^{-d(l)/9}\le e^{1200\tau d(l)}\) at kick input \(l\). Translations preserve all absolute symbol coefficients. Dropping entries only reduces these column sums. In the compressed cut edge make the further deletion
\[
                  d(u)>\epsilon d(l)+k .
\]
The deleted absolute column sum is at most
\[
 e^{(7200\tau-\epsilon/10)d(l)} e^{-k/10}\le (2N)^{-2(D+10)}.
\]
There are at most \(N^2\) columns, so the operator error per edge is at most \(\eta=N(2N)^{-2(D+10)}\) by the Hilbert–Schmidt bound. No claim is made that an entrywise mask is contractive. Telescoping costs at most \(B\eta(1+\delta+\eta)^B\) in addition to the possible original cutoff error.

For a surviving path \(l_0,\ldots,l_B\) write \(r_j=r(l_j)\). At an interior site, using the incoming edge for the stable component and the outgoing edge for the unstable one,
\[
 |l_{j,s}|\le(\lambda^{-1}+2\epsilon)r_{j-1}+k,\qquad
 |l_{j,u}|\le\lambda^{-1}r_{j+1}+\lambda^{-1}(2\epsilon r_j+k).
\]
If the latter component realizes \(r_j\), it follows that \(r_j\le(r_{j+1}+k)/(\lambda-2\epsilon)\). As \(1/(\lambda-2\epsilon)\le a_\epsilon<1\), in both cases
\[
                r_j\le a_\epsilon\max(r_{j-1},r_{j+1})+k .
\]
Starting from \(r_j\le R\) and iterating on successively smaller interior intervals yields \(r_{\lfloor B/2\rfloor}\le s\). This handles small labels and all type changes without any cone transition assumption. The further-cut product factors **exactly** through the midpoint states \(d(l)\le2s\). Counting their integer coordinate rectangle gives (U3).

## U4. Matching survival at the level of powers

Write \(M=\lambda e^{2000\tau}\). For every integer \(h\ge1\) such that \(h M^{\lceil B/2\rceil}/R=o(1)\), at least \(\#\{l\in\mathbb Z^2:0<d(l)\le h\}\gg h^2\) non-scalar singular values of either clean product are at least
\[
         1-O\!\left(hM^{\lceil B/2\rceil}/R+B\delta(1+\delta)^B\right).   \tag{U4}
\]
This holds for the **kicked** map; there is no substitution of the unperturbed cat.

On the infinite lattice let \({\mathsf D}\) be multiplication by \(d(l)\). The translated kick is \(\exp(\tau G_j)\) with skew-adjoint generator supported on the finite symbol shifts \(v\). Its entry at \(l\mapsto l+v\) has modulus
\[
 2N|\widehat g_v||\sin(\pi\Omega(v,l)/N)|
        \le100|\widehat g_v|\,d(l).
\]
Indeed \(|v_1|\le9,\ |v_2|\le1\) and \(2\pi(9\sqrt2+1)<100\). Also \(|d(l+v)-d(l)|\le 9\), \(\sum_v|\widehat g_v|<2\), so by summing the shift norms
\[
           \|[{\mathsf D},G_j]f\|_2\le2000\|{\mathsf D} f\|_2 .
\]
This first holds on finite support and extends to the graph domain: \(G_j\) is bounded at fixed \(N\) and the displayed inequality makes it bounded in the graph norm as well. Its exponential preserves the domain. By unitary Duhamel and Gronwall the kick and its inverse increase \(\|{\mathsf D} f\|_2\) by a factor at most \(e^{2000\tau}\); the cat and inverse cost at most \(\lambda\). The infinite zero label is isolated throughout and is excluded.

At time \(b=\lfloor B/2\rfloor\) take an arbitrary unit vector \(f_b\) in the span of \(0<d(l)\le h\). Evolve by the full infinite-lattice steps forward to \(B\) and inversely to 0; denote the states by \(f_j\). Then
\[
 \sum_{j=0}^B\|(I-P_R)f_j\|_2
 \le \frac hR\sum_{j=0}^B M^{|j-b|}
 \le \frac{2M}{M-1}\frac{h M^{\lceil B/2\rceil}}R .
\]
Here the projection on the infinite lattice is the literal aperture, identified with the finite one. The map \(f_b\mapsto P_R f_0\) is injective and contractive, losing \(o(1)\) uniformly on this entire unit sphere. Feeding that input through the sequence of projected infinite steps costs at most the displayed sum relative to \(f_B\), by telescoping contractions. U2 transfers the bound to the finite products, so the min–max principle proves (U4).

In particular, at \(B=\log_\lambda N+O(1)\), the rank in U3 is
\[
 O_{D,\epsilon}\!\left(N^{1+\log_\lambda(1+2\lambda\epsilon)}\right)
                    \ \le\ O_{D,\epsilon}(N^{1+7\epsilon}),
\]
where the bounded offset may also enter the constant. Taking
\(h=\lfloor R M^{-\lceil B/2\rceil}/\log(2N)\rfloor\)
in U4 gives
\[
             \gg N^{1-2000\tau/\log\lambda}/\log^2(2N)
\]
singular values \(1-o(1)\). Even the operator norm cannot tend to zero when \(B\le(2-10^{-74})\log_\lambda N\) at the literal pin, by U4 with \(h=1\). These estimates show why fixed end trimming is valid but a single critical block need not contract. They do **not** show that its surviving directions pair coherently with the actual rest of the periodic product, nor estimate \(E_{\rho,N}\) or \(V_N\) asymptotically.

## U5. Trace-norm decay for any divergent additive excess

Take fixed \(D\ge10\) and \(\epsilon\) as in U3. Put
\[
 a=a_\epsilon,\qquad H=\left\lceil\frac{\log R}{|\log a|}\right\rceil,\qquad
 W=B-2H .
\]
When \(W\ge1\) and \(B\le 2N\), both products in U2, restricted to the orthogonal complement of the scalar, obey
\[
 \boxed{\ \|{\cal P}_B^\perp\|_1
   \le C_{\tau,\epsilon}(W+1)^{10}8^{-W}+O_D(N^{2-D}).\ }              \tag{U5}
\]
Here \(\|\cdot\|_1\) is the ordinary trace norm (sum of singular values). This tends to zero for **any** \(W\to+\infty\), not merely for an excess of order \(\log\log N\).

Start with the globally cut product. For the middle interval of vertices \(I=[H,B-H]\cap\mathbb Z\), perform U3's further deletion on edge \(j\) from vertex \(j\) to \(j+1\), now with
\[
                 k_j=40W+\operatorname{dist}(j,I).
\]
The deleted absolute column sum is at most
\[
  \exp\{-k_j/10-(\epsilon/10-7200\tau)d(l)\}.
\]
The second coefficient is at least \(2800\tau>0\). The sum over all \(l\in\mathbb Z^2\) of \(\exp(-2800\tau d(l))\) is finite, with a constant that need not be small. Each individual entry multiplies a rank-one matrix unit of trace norm one. Thus the trace norm of the deletion on edge \(j\) is at most \(C_\tau e^{-k_j/10}\), and the sum of these norms over the whole block is
\[
                S\le C_\tau(W+1)e^{-4W}
\]
by two geometric tails outside \(I\). Telescoping the products costs at most \(S\exp(B\delta+S)=O_\tau((W+1)e^{-4W})\) in trace norm: the operator norm of each switched factor is at most \(1+\delta\) plus its deletion norm. This argument remains valid with additional orthogonal projections in place. In particular it does not multiply the deletion cost by the full dimension.

For each surviving path, the inward recursion of U3 now has additive term \(\max(k_{j-1},k_j)\) at interior vertex \(j\). Starting at \(i\in I\), after \(h\) recursive steps every possible site \(j\) lies within \(h\) of \(I\); the additive term there is at most \(40W+h+1\). There are at least \(H\) steps to either boundary. Iterating the maximum inequality gives
\[
 r_i\le a^H R+\sum_{h=0}^{H-1}a^h(40W+h+1)
      \le 1+\frac{40W+1}{1-a}+\frac{a}{(1-a)^2}
      \le C(W+1).
\]
Thus the switched product is unchanged by inserting the same smaller aperture of radius \(R'=\min(R,2C(W+1))\) at all vertices of \(I\). **Restore the original globally cut steps while retaining those apertures.** The same telescoping estimate pays for this restoration.

The middle \(W\)-edge product is now an ordinary compressed zero-deck product. U1 excludes folding inside either aperture. The [dyadic-conjugation estimate, §4](physical_logarithmic_blank_winding_suppression_2026-12-04.md) bounds its non-scalar operator norm by \((8R')^8 8^{-W}\); the dyadic argument uses only the aperture bound on the weight and the uniform one-step estimate, not any relation between \(R'\) and \(J_0\). Multiplying by the inner dimension \(O((1+R')^2)\) bounds the trace norm. Apply the trace ideal inequality with the two exterior products, whose combined operator norm cost is at most \((1+\delta)^B\). Scalar invariance holds throughout. Since \(e^{-4W}\le 8^{-W}\), this proves (U5) for the globally cut product. For the original uncut product the extra trace-norm cost is at most \(N^2 B\delta(1+\delta)^B=O_D(N^{2-D})\).

The upper threshold \(2H\) equals
\[
 \frac{2\log\lambda}{\log\lambda-\log(1+2\lambda\epsilon)}
       \log_\lambda N+O(1).
\]
For comparison, U4 with \(h=1\) gives non-decay whenever \(2\log R/\log M-B\to+\infty\). At \(\epsilon=10^5\tau\) these leading coefficients bracket two within \(O(\tau)\), but at fixed nonzero coupling they are not identical. We do not assert decay at \(2\log_\lambda N\) plus an arbitrary divergent correction without accounting for the coefficient in \(H\).

## U6. From a single prescribed cylinder to a signed bound

Use \(N<m<2N\), \(G_m=\mathrm{Fix}_{\mathbb T^2}(L^m)\) and the actual unmarked winding autocorrelation \(C_m(v)=\sum_{x\in G_m}\overline{\beta_m(x)}\beta_m(x+v)\), as in [TRACE-740](physical_native_unmarked_deck_planck_test.md). Suppose \(f:G_m\to\mathbb C\) is supported on displacements with a **prescribed** blank of \(B_0=B+6\le m\) consecutive digits in a fixed position, \(f(0)=0\). With \(\widehat f\) the normalized finite Fourier transform, for \(W=B-2H\ge1\),
\[
 \left|\sum_{v\in G_m}f(v)C_m(v)\right|
 \le \|\widehat f\|_{\ell^1}
       \left[C_{\tau,\epsilon}(W+1)^{10}8^{-W}
                   +O_D(N^{2-D})\right].                         \tag{U6}
\]
Indeed the [full-twist projection, §§1 and 5](physical_logarithmic_blank_winding_suppression_2026-12-04.md), identifies the autocorrelations with the Fourier coefficients of the twisted adjoint trace under the dual-group labeling. The global jump cut before extraction costs at most \(N^2m\delta(1+\delta)^m\) in supremum norm. U1 permits inserting the common aperture for the selected coefficients. The scalar contributes a constant one in the twisted trace and is killed by \(f(0)=0\). For the other part use (U5) against the remaining twisted product, of norm at most \((1+\delta)^m\) including the unitary closing conjugation. Pair the resulting supremum bound with the Fourier coefficients of \(f\). This proves (U6) uniformly for the actual signed sum.

This conclusion tends to zero for uniformly bounded Wiener norm and divergent excess. It is **not** a bound for arbitrary masks of a cylinder with no Fourier cost, or for a union over all rotations. For example use the product tent centered at zero of half-width \(b_N\), minus its value at zero times the point indicator there. Its Wiener norm is at most two by [the positive tent calculation, §D3](physical_native_unmarked_deck_planck_test.md). As in §D2 there, the support forces a rooted run of \(2\log_\lambda(1/b_N)+O(1)\) zero digits, capped at the period. To apply (U6) this way one needs \(\log_\lambda(1/b_N)-H\to+\infty\). In contrast, \(b_N=\rho/\sqrt N\) at fixed \(\rho\) guarantees only \(\log_\lambda N+O_\rho(1)\) digits. U4 shows that uniform contraction of this isolated critical block cannot justify the required estimate. It does not rule out signed cancellation with the rest of the true cyclic product.

## U7. Finite checks and limits of the certificates

The [replays](../../evidence/research/20261214_blank_threshold/README.md) check the lift, residues and gauge exactly and give separate finite singular-value enclosures for the original uncut compressed product. For those finite enclosures only, the compressed cat product is a partial permutation up to phases, since a step starting in the aperture cannot fold back into it. Its non-scalar unit singular values count precisely the nonzero integral labels staying in the aperture for all \(B\) steps. The finite translated kick generator has norm at most \(2N\sum_v|\widehat g_v|\le4N\). Unitary Duhamel, telescoping contractions and the singular-value perturbation bound put the corresponding kicked singular values in \([1-4B\tau N,1]\), and all others in \([0,4B\tau N]\). This gives tight enclosures in the displayed finite cells only; this perturbation estimate is not used to pass to the large-\(N\) conclusions of U3–U6.
