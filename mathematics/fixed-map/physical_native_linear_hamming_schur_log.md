# A linear Hamming sector of the native signed return sum

Registered scope: **BGS-TRACE-855**.

Use the original zero-character fixed-strength \(U_N\), \(\tau=10^{-80}\),
\(N=41^n\), and its exact uncut return \(\Phi\) for the three-strip hidden
aperture. Let \(d\) be the number of ports, \(p_N=d/N\), \(L=\log(2N)\),
and
\[
 b_{C,m}(A)=\left.\partial_s[w^m]\prod_{j\bmod k}
                    \Phi_{U_s}(w)_{C_j,C_{j+1}}\right|_{s=0},
 \qquad U_s=e^{isA} U_N .
\]
Thus \(b_{C,m}(I)=im\,a_{C,m}\) where \(a_{C,m}\) is the corresponding
unmarked coefficient. Let \(w(t)=16(1-4|t-3/2|)_+^2\).
A pair is eligible when the minimum over cyclic lags of its port
Hamming distance lies in \([1,B]\). The signed subtotal is
\[
 \frac1{N^2}\sum_m w(m/N)\sum_{k\in I}\frac1{k^2}
   \sum_{\substack{C,D\in\mathcal P^k\\1\le\min_t {\rm Ham}(C,\mathrm{rot}_t D)\le B}}
     b_{C,m}(A)\overline{b_{D,m}(B')}.
 \tag{1}
\]
The following assertions hold:

* Without auxiliary marks (\(A=B'=I\)), (1) is \(o(1)\) for any
  hard common-port band \(I=[aN,cN]\cap\mathbb Z\), \(a>0\), and common
  threshold \(B\) with \(B/k\le\beta\) on \(I\) for any fixed
  \(\beta<1/3\). The same holds for all \(k\) with
  \(B=\lfloor\epsilon N/L\rfloor\) and sufficiently small fixed
  \(\epsilon>0\).
* Each of the two occupation sectors (equal or unequal occupation
  vectors) separately has the same unmarked limit.
* For arbitrary, possibly \(N\)-dependent complex operator marks
  \(\|A\|,\|B'\|\le1\), the same estimates hold on the exact equal-
  occupation sector. This is not a statement for arbitrary marked
  totals without that restriction.

These are Boolean unions, each pair counted once. Neither a fully
linear threshold simultaneously for shorter return counts nor the
complete signed remainder is evaluated. Allowing an arbitrary
\(k\)-dependent cutoff would require a separate joint coefficient
test.

## 1. Paired compression and the two-step intensity

Write \(P\) for the coincident-coordinate projector in the doubled
port space, \(Q=I-P\), \(e=\operatorname{vec}(I)/\sqrt d\),
\(P'=P-ee^\ast\), and \(E=I-ee^\ast\). These \(P,Q\) are not the
one-copy physical port and hidden projections.
Let \(Y=\Phi(e^{i(\theta+\sigma)})\otimes\overline{\Phi(e^{i\theta})}\).
Uniformly in \(\theta,\sigma\),
\[
 \|P'YP'\|\le \kappa,\qquad \kappa<1/3,                  \tag{2}
\]
for all sufficiently large \(N\). We give details because the
level of this strict gap determines the admissible overlap range.

By TRACE-849 §§2,4 the cross Hadamard products of different
fixed return lengths are \(o_{\rm op}(1)\), and a fixed one-
or two-step branch intensity is its diagonal-image contribution
plus \(o_{\rm op}(1)\). For two-step distinct-image products this
uses the nonconstant mixed endpoint derivative, as follows also
directly from the exact 24-image comb of \(L^2\).
With \(X=(x,(y-17x)/24)\) the first correction of the stationary
action is \(t[g(X)+g(SX)]+O(10^{12}t^2)\). The bounded-displacement
saddle and the one-step Hamilton--Jacobi bounds give this error
uniformly on the endpoint torus. Its \((0,1)\) coefficient from
\(g\) is nonzero, while \(g\circ S\) has none; distinct images
multiply the coefficient difference by \(e^{2\pi i(\ell-\ell')/24}-1\),
and both endpoint derivatives of the corresponding mode are
nonzero. For different lengths the bare mixed coefficient is
different, so its periodic correction cannot make the difference
identically zero. Apply discrete \(TT^\ast\) on finitely many
regular small rectangles, choosing them to avoid aliases for row
phase increments. The bad mixed-derivative sublevel and rectangle
boundaries can be removed at arbitrarily small Frobenius cost
because entries have size \(O(N^{-1})\). The hard-mask limit uses
the row/column \(\ell^2\) aperture telescope of TRACE-849; extend
finite length cutoffs by its uncut geometric entry tail. Angles
multiply the fixed-length products by scalars only.

For the two-step diagonal-image intensity \(W_2\), the bare
intermediate coordinate is \((x+y+\ell)/6\), six residues each
repeated four times. For strip \(j\) the missing arc in
\(x+y\bmod1\) has length \(1/7\) and center \(6(j-3)/7+1/2\).
The three centers for either allowed hidden triple are separated
by at least \(2/7\). Hence two or three of the six residues lie
in the hidden aperture; the lower and upper counts persist
after a sufficiently small smoothing/rounding margin and the
tiny fixed saddle displacement. One image has squared
coefficient \(1/(24N)\) times \(1+O(10^{-54})\):
the open comb normalization is \(C_\hbar^2/N\) and the
one-interior Gaussian factor is
\((2\pi\hbar/(3/2+O(\tau)))^{1/2}\).
These assertions use the maintained exact amplitude bound,
not a zero-strength substitution. Thus
\[
   (1/3-\delta_0)/N\le (W_2)_{xy}\le (1/2+\delta_0)/N
\]
for a fixed tiny \(\delta_0\). Centering at \(5/(12N)\)
costs at most \(p_N/12+O(\delta_0)\) on \(P'\).
The direct intensity \(W_1\) is \(p_N J_d\) up to the
maintained tiny operator error.

For each angle, decompose the bistochastic matrix
\(|\Phi|^2=W_1+W_2+|L_{\ge3}|^2+\mathrm{Err}\), with
\(\|\mathrm{Err}\|=o(1)\) plus arbitrarily small smoothing
error, uniformly in angle. Applying this error and its
transpose to the uniform vector shows that all but \(o(d)\)
rows and columns satisfy the same intensity upper bound
\(1-4p_N/3+O(\delta_0)+o(1)\) for \(|L_{\ge3}|^2\);
precisely one first takes a row-error threshold small and the
smoothing error still smaller. Remove exceptional rows and
columns at both angles from the residual paired matrix, at
\(o(1)\) Frobenius cost by its \(O(N^{-1})\) entries. Row and
column Cauchy--Schwarz then bounds its operator norm by
\(1-4p_N/3+O(\delta_0)+o(1)\). The residual crossed with the
first two lengths is \(o_{\rm op}(1)\) as above. Summing yields
\(\kappa\le 1-5p_N/4+O(\delta_0)+o(1)\to 2/7+O(\delta_0)\).
This proves (2). The scalar \(\kappa\) can be increased by a
fixed tiny margin to absorb all perturbations used below.

## 2. Fugacity, occupation extraction, and scalar log reduction

With \(X_u=(P+uQ)Y\), \([u^j]\operatorname{Tr}X_u^k\)
is the exact one-lag sum of paired products with \(j\) mismatches.
A common diagonal port unitary \(D_\xi\) multiplying the left
of each return inserts the difference of the two occupation
vectors as a character. Integration of its independent unit
phases projects exactly onto equal occupations. In the doubled
space this multiplication fixes \(P\) pointwise, preserves
(2), and preserves the circular contraction and the coefficient
identities. It is not a replacement of the physical map by an
ensemble in the unrestricted assertion.

For \(A=B'=I\), replace \(w(t)\) by \(t^2w(t)\), which
accounts for the \(m^2/N^2\) in (1). The \(k\) identical
cyclic-lag contributions leave \(1/k\) in the lag-counted
normalization. In this normalized sum the generating object is
\[
 F(z,u)=-\log\det(I-zX_u),\quad
 [z^k]F=\operatorname{Tr}X_u^k/k.
\]
Use \(z=r_z e^{i\omega}\), \(r_z=1-1/N\).
The hard \(k\)-interval coefficient test
\(K_I(\omega)=\sum_{k\in I}r_z^{-k}e^{-ik\omega}\)
obeys \(C\min(N,|\omega|_{\mathbb T}^{-1})\). Integration
over \(\theta\) forces the two physical times to be identical;
integration over \(\sigma\) then inserts the two-difference
kernel \(|W_{2,N}(\sigma)|\le CN/(1+N^2|\sigma|_{\mathbb T}^2)\).

Split relative to \(e\):
\[
 F=-\log\det(I-zT_u)+\log G_e,\quad
 T_u=(P'+uQ)EYE,\quad
 G_e=\langle e,(I-zX_u)^{-1}e\rangle .
\]
The complementary term is small up to a fixed linear
fraction, with no eigenvector regularity assumption.
For \(Z=EYE\), the stacked compression bound
\(\|P'v\|^2+\|P'Zv\|^2\le(1+\kappa)\|v\|^2\)
follows by forming the two-row operator times its adjoint:
diagonal blocks have norm at most one, and the cross block
at most \(\kappa\). Let \(D=P'+uQ\) and \(r=|u|\).
For \(y=Zv\), \(w=Dy\), apply this inequality to \(w\)
and expand \(\|DZ w\|^2\). The coefficients of
\(\|P'y\|^2,\|Qy\|^2\) are at most
\(\kappa+(1-\kappa)r^2\), so
\[
 \|T_u^2\|^2\le\kappa+(1-\kappa)r^2.
\]
For \(B/k\le\beta<(1-\kappa)/2\), choose a fixed \(r<1\)
so that the Cauchy cost \(r^{-B}\) is dominated by
\((\kappa+(1-\kappa)r^2)^{(k-1)/4}\).
The coefficient prefix of the complement is exponentially
small (polynomial trace dimension is harmless). By (2) this
works throughout any fixed \(\beta<1/3\).

For the scalar term \(\Re G_e\ge1/2\): with
\(x=(I-zX_u)^{-1}e\), \(2\Re G_e-1=\|x\|^2-\|zX_u x\|^2\).
The analytic logarithm has imaginary part bounded by \(\pi/2\).
The positive \(u\)-coefficients of \(\log G_e\) at radius
\(1-1/N\) are twice \(i\) times the positive Fourier
coefficients of its imaginary part there, times the compensating
radial power. The weighted Dirichlet bound gives
\[
  \left|\sum_{j=1}^B[u^j]\log G_e\right|\le C\log N,
  \qquad B\le N,
\]
uniformly on the \(z\) circle. This, \(K_I\), and the physical
kernel make the contribution from \(|N\sigma|>L^3\)
\(O(L^{-1})\).

## 3. Resolvent deletion of the scalar channel

Write \(a=\langle e,Ye\rangle\), \(b=e^\ast YE\), \(c=EYe\),
and let subscripts denote \(P',Q\) components. Eliminating \(P'\)
first, put
\[
\begin{split}
 G&=(I-zP'YP')^{-1}, &s_0&=1-za-z^2 b_P Gc_P,\\
 \Psi&=zQYQ+z^2 QYP'G P'YQ,&
 c_{\rm eff}&=c_Q+zQYP'G c_P,\\
 b_{\rm eff}&=b_Q+z b_P G P'YQ,&
 \Psi_+&=\Psi+(z^2/s_0)c_{\rm eff} b_{\rm eff}.
\end{split}
\]
The scalar positive \(u\)-log coefficients are exactly those of
\(\log\det(I-u\Psi)-\log\det(I-u\Psi_+)\).
Both \(\Psi,\Psi_+\) are contractions: in the \(zY\)
contraction inequality insert the unique feedback component in
\(P'\) or \(P'\oplus e\), respectively, and subtract its
unchanged squared norm. Without any cancellation their rank-one
telescoping prefix is bounded by
\(CB\sigma^2/|s_0|\).

At the unmarked base \(z=1,\sigma=0\) the doubled operator
on \(e^\perp\) is \(V=\operatorname{Ad}_\Phi\). In blocks
write \(V=\left[\begin{smallmatrix}A&B\\C&D\end{smallmatrix}\right]\)
on \(P'\oplus Q\).
Now \(G_0=(I-A)^{-1}\), \(W=D+CG_0B\) is unitary,
\(L_0=(G_0B,I)^t\), and
\[
 (I-V)L_0=J_Q(I-W),\quad B^\ast G_0^\ast=W^\ast C G_0,\quad
 L_0^\ast(I-V)=(I-W)W^\ast QV,
 \tag{3}
\]
where \(J_Q\) includes \(Q\) into \(E\).
If \(f\) is the centered left angular delay vector, then
\(c_{\rm eff}/(i\sigma)\) at the base tends to
\(h=f_Q+CG_0f_P=WL_0^\ast f+(I-W)f_Q\).
Uniform normalized Hilbert--Schmidt control of the first and
second angular derivatives follows from
\(\sum_j j^r\|A_j\|_{2,d}<\infty\); the operator derivative
can instead cost \(O(L^2)\). Thus \(\Psi-W\) and the
error in \(c_{\rm eff}/(i\sigma)\) are
\(O(|z-1|+|\sigma|L^2)\) in the local window where these
expressions are used.

Suppose first \(\|M^{-1}\sum_{p<M}V^p f\|\le C M^{-1/2}\)
with \(M\asymp\log N/\log\log N\). Decompose \(f\) into its
Cesàro mean plus \((I-V)B_M f\), where \(\|B_M\|\le M\).
Using (3) and \(\|J^{-1}\sum_{p<J} W^p(I-W)\|\le2/J\),
take \(J=M^2\) and obtain
\(\|J^{-1}\sum_{p<J}W^p h\|=O(M^{-1/2})\).
Uniformly for \(|x=N\sigma|\le L^3\), \(|y=N\omega|\le L^6\),
the difference between these finite block means for \(W\) and
\(\Psi\) is negligible. Contraction of \(\Psi\) gives
\[
 \left\|\sum_{p<\ell}\Psi^p c_{\rm eff}\right\|
       \le C|\sigma|(\delta_N\ell+J),\qquad
       \delta_N=O(M^{-1/2}).
\]
In the trace rank-one telescope put \(\Psi^p\) on
\(c_{\rm eff}\) by cyclicity. For fixed right power \(q\),
Abel summation in \(p\) against \(1/(p+q+1)\), then summing
\(q\), bounds the scalar prefix by
\[
 C\,\frac{\sigma^2}{|s_0|}
                      (\delta_N B+J\log(B+2)).             \tag{4}
\]
Since \(a=1+i\mu\sigma+O(\sigma^2)\),
\(\mu=\operatorname{Tr}_d(\Gamma)=N/d+O(d^{-1})\)
normalized, the denominator satisfies
\(|s_0|\gtrsim (1+|y+\mu x|)/N\) in the local rectangle.
For \(|y|>L^6\) and \(|x|\le L^3\) the same reasoning gives
\(|s_0|\gtrsim (1+|y|)/N\). Use the raw rank-one bound there.
After the changes \(x=N\sigma,\ y=N\omega\), convolution
of \((1+|y|)^{-1}\) and \((1+|y+\mu x|)^{-1}\) is at most
\(C\log(2+|x|)/(1+|x|)\). With the physical kernel this
bounds the local integral by \(O(\delta_N(\log L)^2)=o(1)\);
the far \(y\) integral costs \(O(L^{-3})\). This proves the
scalar estimate once the delay-mean bound (or its phase-average
version) is supplied.

## 4. Quantitative induced-return delay mean

Let \(\Omega\) be the union of four classical port strips,
\(p=4/7\), \(R\) the classical first-return map to \(\Omega\),
and \(r(x)\) its delay. The classical normalized measure on
\(\Omega\) is denoted by \(\mu_\Omega\).
Let \(h_0=1_\Omega-p\), \(V_t=\sum_{\ell=1}^t1_\Omega(F^\ell x)\)
and \(H_M=\sum_{j<M}r\circ R^j\).
The primitive Gibbs construction in [periodic equidistribution](weighted_periodic_equidistribution.md), the relative-mixing estimate from [the short-link analysis](physical_native_two_short_links_absolute_bound.md), and the coding diameter give
fourth moment
\(\mathbb E|\sum_{\ell=1}^t h_0(F^\ell x)|^4\le Ct^2\).
Indeed sort four times and split at the largest of the three
gaps; approximate the indicators by cylinders of radius a
quarter of that gap, with exponentially small seam error.
The one-versus-three split has zero product mean; the
two-versus-two split adds the product of the two exponentially
decaying pair covariances. Summation gives \(O(t^2)\).
The same bound for any nonnegative expression conditioned on
\(\Omega\) loses at most \(1/p\).

By the inverse count relation
\(\{H_M>t\}=\{V_t<M\}\), fourth moments give
\(CM^2/u^4\) tails for deviations \(u\) between \(\sqrt M\)
and \(M\), and \(C/u^2\) for \(M<u<C_1 M\log M\).
Beyond that use invariance under \(R\) and
\(M\mu_\Omega(r>u/M)\), which is exponential by the
uncut first-return estimates and their fixed-time classical
trace limit. Integrating gives
\(\mathbb E_{\mu_\Omega}|H_M-M/p|^2\le CM\).
The mean \(1/p\) is the exact tower identity.

For the quantized comparison use positive coherent-state
quantization \(T_N\) with resolution of identity; discrete
Weyl translates of a periodized Gaussian suffice.
It is an operator and normalized Hilbert--Schmidt contraction
for bounded and square-integrable symbols, respectively.
Comparison to Weyl quantization is \(O(N^{-1/2}\|a\|_{C^4})\)
in operator norm: the coherent-state multiplier differs from
one by \(O(|\ell|/\sqrt N)\), and the remaining Fourier first
moments are summable. Initially replace physical sharp
position projections by the ordinary diagonal smooth
\(\mathrm{Op}(\chi_\varepsilon)\), with normalized HS error
\(O(\sqrt{\varepsilon+N^{-1}})\); then use the coherent-state
comparison, rather than assuming it for sharp symbols.

Choose \(\varepsilon=N^{-b}\), a return-time cutoff
\(J_0=A\log\log N\), and \(M=\lfloor c\log N/J_0\rfloor\).
Use small \(b,c\) and large fixed \(A\). Replace each flight
\(A_j,\ j\le J_0\), by \(U^j T_N(\chi_{E_j}^{\varepsilon})\)
using the maintained one-step product and Egorov estimates in [the native symbol calculus](physical_native_unmarked_deck_planck_test.md)
and telescoping. Terms \(A_j^\ast T_N(a)A_\ell\) for
\(j\ne\ell\) vanish on hard symbols because the backwards
return images \(F^j E_j\) are disjoint; insertion of the
smooth histories changes only the union of \(O(J_0)\) seam
pullbacks. Normalized HS tails of \(\Phi\) and its derivative
are \(O(\rho^{J_0})\), \(O(J_0\rho^{J_0})\);
the finite partial sums have operator norms at most
\(O(J_0)\), \(O(J_0^2)\). Thus the quantum delay approximates
the classical delay, and one induced Egorov step has error
\(N^{-\gamma}\operatorname{poly}(J_0)+
 \operatorname{poly}(J_0)\rho^{J_0}\)
on the smooth symbols below.

Use soft first-return weights
\(d_j=\chi_\varepsilon\circ F^j
          \prod_{\ell<j}(1-\chi_\varepsilon\circ F^\ell)\),
\(j\le J_0\), and set \(a_0=\sum j d_j\),
\(a_{t+1}=\sum d_j(a_t\circ F^j)\).
These symbols are bounded by \(J_0\), with
\(C^K\) seminorm at most
\(J_0^{t+O(1)}\varepsilon^{-K}e^{C_K(t+1)J_0}\);
for \(t\le M\) this is \(N^\eta\) for any sufficiently small
fixed \(\eta\) by choosing \(b,c\). They coincide with the
true histories away from seam pulls and delay tails, giving
normalized classical \(L^2\) error at most
\(CJ_0\sqrt{t+1}\rho^{J_0}
 + CJ_0\sqrt{(t+1)J_0\varepsilon}\).
Telescope using the full unitary \(\Phi\), not powers of a
truncated return, and average. The final port compression
must be maintained: for the average symbol \(A\), compare
\(P_{\rm port}T_N(A)P_{\rm port}\) to
\(T_N(\chi_\varepsilon^2 A)\) in HS before using the
normalized \(L^2(\Omega)\) bound. All approximation errors
are \(o(M^{-1/2})\).
The variance of \(H_M\) therefore gives, uniformly in
\(\theta\), the asserted \(O(M^{-1/2})\) centered quantum
Cesàro delay mean. Left and right delays differ by unitary
conjugation and satisfy the same estimate.

## 5. Averaged occupation and arbitrary marked directions

For exact equal-occupation extraction one can use a separate
short-time estimate under the common port phase rather than
assuming any quantum ergodicity for each fixed phase.
The right delay is independent of \(D_\xi\); the left delay
is \(V_\xi f\) for the same right centered vector,
\(V_\xi=\operatorname{Ad}_{D_\xi\Phi}\).
More generally take any traceless \(f\) with
\(\|f\|_{2,d}=O(1)\), \(\|f\|=O(L^C)\),
and \(g=\Phi f\Phi^\ast\). Expand
\(\mathbb E_\xi\langle f,V_\xi^t f\rangle\) for
\(t\le M\) in two open \(t\)-port words. Integrating row
phases imposes multiset equality. With distinct labels in
one word the other is its permutation. Collisions and the
error from extending permutation terms to unrestricted
words are at most \(d^{-1}t!t^2C^{2t}L^{2C}\), using
flat entries. The identity permutation gives the normalized
pairing of \(\operatorname{diag}f\), \(\operatorname{diag}g\)
against \(|\Phi|^{2}\) taken entrywise and raised to power
\(t-1\); the centered diagonal gap gives \(C\kappa_0^{t-1}\).
If the permutation moves an endpoint, summing over the
two independent endpoint labels uses the normalized HS
bound and gains \(d^{-1/2}\). For a nonidentity
permutation fixing both endpoints an exclusive undirected
edge exists (the same undirected path with the same starting
endpoint fixes order). Fix other labels, and use the operator
norm of \(\Phi\) on that edge; all remaining factors at its
endpoints separate, giving the same \(d^{-1/2}\) gain over
flatness. Thus the nonidentity total is negligible for
small fixed \(c\), and
\(\mathbb E_\xi\|M^{-1}\sum_{p<M}V_\xi^p f\|^2=O(1/M)\).
The uniform kernel/tail estimates above allow inserting
the resulting phase-averaged \(O(M^{-1/2})\) block mean in
(4). The unmarked unequal-occupation result follows by
subtraction from the unconditional unmarked result.

For two marked derivatives use the interior physical-clock
radius \(r_w=e^{-4/N}\). On \(|s|,|t|\le1/N\),
\(\|w U_s\|\le e^{-3/N}\); all Schur transfers, the doubled
transfer, and the two feedback transfers remain contractions,
also with a common port character. In physical time replace
the test by \(e^{8m/N} w(m/N)\) at the sampled times
(the argument of \(w\) remains \(m/N\)). This has the
same two-difference bound. There is no \(t^2\) weight now:
mixed Cauchy costs \(N^2\), exactly canceling the original
\(N^{-2}\) in (1). The \(k\)-lag factor still changes
\(k^{-2}\) to \(k^{-1}\).

Expand the relative product about the unit-circle base
in local angular/radial and mark directions. Its centered
first derivatives are fixed right-gauge vectors independent
of the common phase, after multiplying by \(V_\xi\);
both left/right offblocks are \(O(|\sigma|+1/N)\) in
normalized HS. The derivative estimates follow by Schatten
Hölder on the Schur resolvents:
\(\|K_Q^j\|_{q,N}\le C_q \rho^{2j/q}\) for fixed \(q\ge2\),
from the normalized HS geometric bound and operator contraction.
Two resolvents hence give uniform HS first derivatives,
and fixed higher \(q\) controls the Taylor remainder;
operator perturbation may lose powers of \(L\) but
\(L^C(|\sigma|+1/N)^2\) is negligible on the local rectangle.
The phase-averaged short-path lemma applies even to the
arbitrary marked centered right vectors. Repeat (4)
with \(\sigma^2\) replaced by \((|\sigma|+1/N)^2\).
For \(s_0\), contraction gives
\(|1-za|\ge1-r_z\) at small scaled offsets, and
\(a=e^{i\mu\sigma}+O(\sigma^2+1/N)\) handles larger
\(|y+\mu x|\); the offblock contribution is \(o(1/N)\)
locally. All integrations and tails work as before.
This proves the stated marked estimate only after exact
equal-occupation projection.

## 6. True union and all-port-count cutoff

Two different cyclic lags define disjoint complete matchings
between two \(k\)-cycles. Their union has cycles of length
at least four. After deleting at most \(2B\) nonmatching
edges the remaining graph has \(2k\) vertices,
\(E\ge2(k-B)\) edges, and at most \(E/4\) cycles.
There are therefore at most \(k/2+3B/2\) free labels.
The forced equality choices cost only \(4^k\), whereas
paired amplitude flatness is \(C^{2k}N^{-k}\) times
polynomial factors for up to two marked entries.
This is negligible for any fixed \(B/k<1/3\) on the
macroscopic band. It controls overlaps of two positive
admissible lags and excludes any exact rotation counted
by a different positive lag. Thus the lag sum already
estimated equals the Boolean sector up to an absolute
negligible term.

For the all-\(k\) conclusion, take
\(B=\lfloor\epsilon N/L\rfloor\) and
\(k_{\min}=\lfloor N/L\rfloor\).
Above \(k_{\min}\), the same scalar proof and hard interval
test apply; the complementary and overlap exponential bounds
still beat all polynomials. Below \(k_{\min}\), outer-circle
Parseval at fixed \(r_0>1\) bounds the squared return coefficient
sum by \(r_0^{-2m} C^k\) times a polynomial. Polynomial mark
costs do not change this physical exponential. More explicitly
choose \(r_0<\rho^{-1}\) with
\(\gamma=\log r_0/(2|\log\rho|)<1/4\); splitting the hidden
power sum where \(\sqrt N\rho^j\) reaches one gives
outer-circle resolvent norm \(O(N^\gamma)\).
An \(O(1/N)\) mark perturbs the outer return in operator norm
by \(O(N^{-1+2\gamma})=o(N^{-1/2})\), retaining flat
entries for the Parseval estimate. Each word has at most
\(k(B+1)N^{2B}=\exp(2\epsilon N+o(N))\) neighbors over
the true lag union, and \(2|a_Ca_D|\le |a_C|^2+|a_D|^2\)
allows use of the radial square. Choose \(\epsilon\) below
the resulting radial decay rate. Finally \(k>7N/4\)
vanishes identically since \(\Phi(w)=O(w)\).
