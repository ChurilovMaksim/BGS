# A nearly natural reflected relative-deck cutoff at half-Heisenberg clocks

**BGS-TRACE-764.** Use the original zero-character fixed-coupling
map, odd \(N\) and \(\tau=10^{-80}\). Use \(T=\left(\begin{smallmatrix}3&2\\4&3\end{smallmatrix}\right)\)
in native labels, the ordinary integer Weyl cover
\(V=\exp(\tau L_N)T\) of [TRACE-496/501](physical_native_weyl_deck_eighty_percent.md),
and \(R_*=\pm\operatorname{diag}(1,-1)\). Write
\(u(q,p)=q+p/\sqrt2\), \(s(q,p)=q-p/\sqrt2\),
\(r=\max(|u|,|s|)\), and \(\lambda=3+\sqrt8\).

For centered finite raw labels \(a,b\ne0\), lift the first endpoint
to \(x=a+Nw\) and the second to \(y=R_*x+Nd\). The exact summand is
\[
 K_d(a,b;j)=\sum_{w\in\mathbb Z^2}
   \epsilon(a,w)\overline{\epsilon(R_*a,R_*w+d)}
   (V^j)_{x,b}\overline{(V^j)_{y,R_*b}},
 \qquad
 \epsilon(a,w)=(-1)^{a_q w_p+a_p w_q+Nw_qw_p}.
\]
Thus summing \(d\) yields the full **unmonitored** reflected graph
compression at clock \(j\). There is no graph projection between
its initial and final times. Put
\(D=\exp(1.7627j)\), for \(N/2\le j\le N\). Then
\[
 \sum_{a,b\ne0}\left|\sum_{r(Nd)\le D} K_d(a,b;j)\right|
                  \ll \exp(-j/2000).                            \tag{1}
\]
The inner deck sum is signed and uses precisely the physical phases.
The larger result (1) does not bound the sum of absolute contributions
of each relative deck. A smaller cutoff has that stronger property:
\[
 \sum_{r(Nd)\le e^{1.71 j}}\ \sum_{a,b\ne0}\ \sum_w
                   |(V^j)_{x,b}(V^j)_{y,R_*b}|\ll e^{-.01j}.     \tag{2}
\]
Both paths in each entry have already been summed coherently.
The natural truncated deck radius \(r(Nd)\) grows on the exponential
scale \(\lambda^j\), and the region beyond (1) is not controlled.
For example at zero kick, on \(N=7^a,\ j=6N/7\), all nonzero
reflected returns eventually lie beyond (1); this is not a
claim about those returns at the literal nonzero kick.

## One common cap and the weighted native estimate

Truncate the whole kick on the integer cover at degree \(J\), calling
the transfer \(V_J\). The exact finite generator on each Weyl fiber has
norm at most \(2N\sum|g_c|<4N\); the older bound \(104N\) also suffices
for \(J=\lceil j/100\rceil\) or \(\lceil j/10000\rceil\) used below.
The Taylor tail is at most \(2(e\,104N|\tau|/(J+1))^{J+1}\) in norm.
A retained flight changes either eigencoordinate at a kick by at most
\(9J\). Put \(K_s=9/(1-\lambda^{-1})\), \(K_u=9/(\lambda-1)\).
Both arms have terminal stable magnitude at most \(K_sJ+\lambda^{-j}N\).
Because \(R_*\) interchanges absolute stable and unstable coordinates,
the bound \(r(Nd)\le D\) bounds both terminal unstable magnitudes
by \(D+K_sJ+\lambda^{-j}N\).
Back-propagating the unstable bound from the endpoint forces both
coordinates of the initial \(b\) into \(r(b)\le K_uJ+1\), since the
other arm starts at \(R_*b\). At
\[
 q=\lceil\log_\lambda(2+2D+2K_sJ)\rceil,\qquad k=j-q
\]
the date \(k\) satisfies \(|u|\le K_uJ+1\), \(|s|\le K_sJ+1\)
on both arms. These bounds hold for every retained pair at sufficiently
large \(N\). If either arm has no retained path, inserting the caps
cannot create one. Therefore the SAME matrix
\(Y=V_J^q P_{\rm out}V_J^k P_{\rm in}\), with the indicated projections,
can be used for both entries of every paired product in either cutoff.
The output cap is inside the centered \(N\)-cell.

Use \(h(v)=\exp(\beta(|s|-|u|))\), \(\beta=16/5\), and
\(S_J=hV_Jh^{-1}\) on nonzero integer labels. Write \(S_J=S_0+\Delta_J\),
where \(S_0\) is bare. For \(M=\|v\|_\infty\), the native
absolute ordered-word bound with \(z=50\tau e^{18\beta}\) gives
\[
 \|\Delta_J e_v\|_1\le 14z M e^{-.8\beta M+14zM},\qquad
 \|\Delta_J\|_{1\to1}\le700\tau e^{18\beta}.
\]
The absolute first column shell is summable. Bare \(n\)-step weight
decrement is at least
\(\beta\sqrt2(\lambda^{n/2}-\lambda^{-n/2})\) using
\(|us|\ge1/2\) on the nonzero integer lattice. For \(n=1,2,4\)
these exponents are \(2\sqrt2\beta,8\beta,48\beta\).
Expanding four steps, the no-perturbation contribution has bound
\(e^{-153.6}\); one perturbation has bound \(4e^{-154.69}\)
(the least costly bare split is \(1+2\)); two or more cost at most
\(11e^{-240}\). Consequently \(\|S_J^4\|_{1\to1}\le e^{-152}\),
and the initial shell then gives \(\|S_J^k\|_{\rm HS}\ll e^{-38k}\).
Both the shell and the decay are uniform in the truncation.
The actual input weights cancel on paired labels:
\(h(b)h(R_*b)=1\). On the cap \(h^{-1}\le e^{\beta(K_uJ+1)}\).

## Absolute lift check at radius \(e^{1.71j}\)

Take \(J=\lceil j/100\rceil\). For fixed \(x\), compatible \(d\)
lie in a slab of fixed width \(O(1+J/N)\) in the \(s(d)\) coordinate,
since \(|s(y)|\le K_sJ+1\); for fixed \(y\) the same holds in
\(u(d)\). Disjoint integer unit squares map to equal-area
parallelograms in a thickened rectangle, giving \(O(1+D/N)\)
choices in either direction. Cauchy first over pairs per input and
then over inputs, using the common cap and \(h(b)h(R_*b)=1\),
bounds the truncated sum by
\(C(1+D/N)\exp(-76k+2\beta K_u J)\).
For \(\max(|s(x)|,|s(y)|)\le200J\) the same slab bound with width \(200J\)
controls truncation errors: the norms of the restricted power error
and of either power on \(N^2\) input columns in Hilbert--Schmidt norm
are \(O(Nj\delta_J)\) and \(O(N)\). Their product costs
\(O((1+D/N)N^2j\delta_J)\), where
\(\delta_J\le2\,10^{-75(J+1)}\).
For a far pair put \(A=\max(|s(x)|,|s(y)|)\) and use degree
\(\lfloor A/50\rfloor\) on each step. At least one such endpoint
is impossible by the same stable bound, so the true product is
\(O(je^{-3A})\). For each \(d\), \(A\) is a translated \(r\)-norm of
\(x\); uniform integer shell counts give \(O(je^{-400J})\) per
\(d,b\). Summing at most \(O((1+D/N)^2N^2)\) such pairs is harmless.
The three exponential rates in \(j\), before polynomial factors,
are less than \(-.44,-.0169,-.57\), proving (2).

## Exact drifting characters and the hard-cutoff Fourier norm

Use the alias \(\Pi_\theta e_{a+Nw}=\epsilon(a,w)e(-\theta\cdot w)e_a\)
on absolutely summable columns; \(e(t)=e^{2\pi it}\).
It is not a bounded operator on the entire integer \(\ell^2\).
In a kick rebase \(a+c=a'+Nt\), the sine sign
\((-1)^{\Omega(c,w)}\) cancels the corresponding ordinary alias sign;
the remaining shift phase is \(e(-\theta\cdot t)\).
The reversed step gives the negative conjugate coefficient, so
\(\Pi_\theta L_N=L_{N,\theta}\Pi_\theta\) with skew-adjoint
\(L_{N,\theta}\) and the uniform norm bound above.
Bare covariance and \(\theta\cdot Tw=(T^t\theta)\cdot w\) give
\(\Pi_\theta T=M_{N,\theta}\Pi_{T^t\theta}\); each finite phase
permutation is unitary. On the centered cell \(\Pi_\theta\) is
an isometry for every \(\theta\).

For a finite mask \(\chi\) let \(F_\chi(\theta)=\sum_d\chi(d)e(-\theta\cdot d)\).
Fourier inversion yields exactly
\[
 \sum_d\chi(d)K_d(a,b;j)
 =\int_{\mathbb T^2}F_\chi(\theta)
   (\Pi_{R_*^t\theta}V^je_b)_a
   \overline{(\Pi_\theta V^je_{R_*b})_{R_*a}}\,d\theta.            \tag{3}
\]
The integral extracts the relative-deck mask; it does not change
the zero-character statistic into a boundary ensemble.

For the exact diamond \(r(d)\le H\), \(\|F_\chi\|_1\ll\log^2(2+H)\).
In a quadrant, sum the second coordinate first as a geometric
series to \(\lfloor\sqrt2(H-k)\rfloor\), \(0\le k\le\lfloor H\rfloor\).
With second angle \(v\), the numerator is a Dirichlet polynomial
plus a horizontal Dirichlet sum modulated by
\(f_v(\{\sqrt2 H-\sqrt2 k\})\), \(f_v(t)=e(-v\{t\})\).
The denominator has modulus \(|1-e(v)|\).
The strip \(|v|\le H^{-2}\) contributes \(O(1)\) by the crude
\(O(H^2)\) pointwise bound. Off it, Fejér truncate \(f_v\) at
\(M=\lceil(H+1)^4\rceil\). The absolute Fourier sum is
\(O(1+|v|\log M)\) by the coefficient formula.
At distance \(\rho\) from its jump the error is bounded by
\(C|v|(\log M/M+1/(M\rho))\), by splitting the Fejér kernel into
its local Lipschitz and tail ranges; the crude bound is \(C|v|\).
The sample spacing is at least \(c/H\) since
\(\|\sqrt2 m\|\ge1/(4|m|)\) for \(m\ne0\).
Thus at most one sample is within \(c'H^{-2}\) of the jump,
and the sum of sample errors is \(O(|v|)\). Each Fourier
coefficient multiplies a translate of a horizontal Dirichlet
polynomial of \(L^1\) norm \(O(\log(2+H))\).
Integrating \(\log(2+H)(|v|^{-1}+\log M)\) outside the small
strip gives the squared logarithm. Reflected quadrants and
axis corrections preserve it.

## Signed estimate at nearly the natural exponential radius

For (1) use \(J=\lceil j/10000\rceil\), so
\(\delta_J\le2\,10^{-73(J+1)}\).
The exact and truncated drifting products have uniform operator
difference \(O(j\delta_J)\) on centered columns. Equation (3)
and finite Frobenius Cauchy give error \(O(\|F_\chi\|_1N^2j\delta_J)\)
after summing absolute values over \(a,b\); there is no slab or
deck factor in this signed error.
For the truncated terms on the cutoff, replace both arms by \(Y\)
before applying (3). The \(q\)-step tail propagates the drifting
character, and \(\Pi_\theta P_{\rm out}\) is isometric because the
cap is centered. Thus
\(\|\Pi_\theta Y e_b\|\ll e^{\beta(K_uJ+1)}h(b)\|S_J^k e_b\|\),
uniformly in \(\theta\). Multiply paired columns, cancel the input
weights, and apply Cauchy. The truncated bound is
\(C\|F_\chi\|_1\exp(-76k+2\beta K_uJ)\).
For \(D=e^{1.7627j}\), its exponential rate in \(j\) is below
\(-.00084\) and the drifting-tail rate is below \(-.0168\).
Since \(\|F_\chi\|_1=O(j^2)\), this proves (1).

At the literal fixed coupling a further asymptotic variant takes
\(J=\lceil100\tau j\rceil\), \(D=e^{(\log\lambda-50\tau)j}\).
Use the actual norm \(<4N\), so \(e\,4N\tau/(J+1)<1/4\).
The tail costs \(2e^{-100\log(4)\tau j}\) and the cap exponent is
less than \(-900\tau j\) asymptotically. The result is
\(O(e^{-50\tau j})\), with no practical dimension onset asserted.
The support of this cutoff is still not all decks.

The full reflected graph trace, including identity, is
\(N^2\sum_v p_j(v)p_j(-R_*v)\) for
\(p_j(v)=|\operatorname{tr}(D_v^*U_N^j)|^2\), by Weyl character
orthogonality. This is a reflected intensity correlation, not the
complete signed quartic at two different half clocks. Neither the
uncut graph, the distant-deck part, nor the physical form factor
is evaluated by these bounds.

## The remaining moving tubes

There is also a hard far-offset bound with an input-dependent
center. Set \(d_0(b)=(T^jR_*-R_*T^j)b/N\) and
\(H=400\tau\lambda^j\). Then
\[
  \sum_{a,b\ne0}\left|\sum_{r(d-d_0(b))>H}K_d(a,b;j)\right|
                                    \ll e^{-50\tau j}.           \tag{4}
\]
Indeed with degree \(J=\lceil100\tau j\rceil\) each lifted terminal
label differs from its bare terminal label by at most
\(K_uJ\lambda^j\). Thus every retained pair satisfies
\(r(d-d_0(b))\le2K_uJ\lambda^j/N\le H\) for all sufficiently
large \(N\). Its truncated outside-tube sum is exactly zero.
The hard diamond Fourier bound is uniform for real centers:
translate the center by an integer vector, split quadrants at
the fractional center, and apply the same horizontal sum with
\(A-\sqrt2 k\) in the upper vertical endpoint for a real \(A\).
The proof uses spacing independent of \(A\).
Apply (3) and its uniform truncation error per fixed input \(b\)
before summing \(b\), since the cutoff now depends on \(b\).
For the unmasked sum simply take \(\theta=0\). The difference
between these two bounds proves (4), with the preceding literal
tail estimate. The mass inside the moving tubes remains open.
