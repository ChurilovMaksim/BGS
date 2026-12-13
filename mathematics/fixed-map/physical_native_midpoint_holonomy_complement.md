# Mixed physical midpoint modes on the actual complementary family

**BGS-TRACE-710.**

## J8. Two independent endpoint modes on the actual geometric sets

Use the [exact midpoint identity](physical_native_midpoint_holonomy.md) and its [quantitative symbol](physical_native_midpoint_holonomy_symbol.md), J1–J7, with the midpoint \(h=\lfloor k/2\rfloor\) and fixed
integers \(b=-J\ell,\ b'=-J\ell'\). Keep the original root labels,
both with all physical flights. Put
\[
  \alpha_{b,X}=e(b\cdot L^h X)\alpha_X,\qquad
  \mu_b=\int_{\mathbb T^2} e(b\cdot H^{-1}z)\,dz ,
\]
where H in this integral is the structural conjugacy. Write
\(H_k=\lfloor\gamma k\rfloor\) for the lag bound in R1,
\(0<\gamma\le 1/2-10^{-50}\). To track phases even for mixed modes
define, using the profile (J2) for \(d=-b\),
\[
 \Omega_b=(-1)^{b_1b_2}
    e\big(\sigma(\theta_0^\infty,T\theta_{-1}^\infty)/(2N)\big),
 \qquad
 p_{m,b}=\tau_N(\Omega_b B_{N,\ell} U^k A).
\]
The marks \(\Omega_b B_{N,\ell}\) are independent of the clock.
Uniformly on the adjacent band, for fixed b and \(b'\),
\[
 \begin{split}
 N^{-1}\sum_{X\in G_k}\alpha_{b,X}
       &= p_{m,b}+O_b(e^{-c k}),\\
 \sum_{(X,Y)\in\mathcal R_k}
           \overline{\alpha_{b,X}}\alpha_{b',Y}
       &=2H_k(1-|z_1|^2)\overline{\mu_b}\mu_{b'}
                                          +O_{b,b'}(N^{2/5}),\\
 \sum_{j=0}^{k-1}\left|\sum_{X\in G_k^{\rm prim}}
      \overline{\alpha_{b,X}}\alpha_{b',L^jX}\right|
       &\le C_{b,b'}\log N .                                       \tag{J14}
 \end{split}
\]
Here \(\mathcal R_k\) is the same once-counted translated family as
in R1. For the true complementary primitive distinct pairs
\(\mathcal C_k\), the actual weighted identity is
\[
 \boxed{
 \frac1{N^2}\sum_{m\in I_N} w_*(m/N)
        \sum_{(X,Y)\in\mathcal C_k}
                 \overline{\alpha_{b,X}}\alpha_{b',Y}
  =\sum_{m\in I_N} w_*(m/N)\overline{p_{m,b}}p_{m,b'}
     -8\gamma\,\overline{\mu_b}\mu_{b'}
     +O_{b,b'}(N^{-3/5}).}                                        \tag{J15}
\]
No bound for the marked energies is needed in this formula. It
applies by finite linearity to every fixed trigonometric-polynomial
test of the two bare endpoints \(L^h X,L^h Y\), including but not
restricted to midpoint differences. For \(b=b'\) the full product
is precisely the absolute square in J1. Replacing the two physical
marks by center-projected ordinary quantizations of
\(e(b\cdot H^{-1})\) and \(e(b'\cdot H^{-1})\) costs \(o(1)\)
in J15 **if both corresponding marked energy norms are bounded**,
by J4–J5 and Cauchy--Schwarz, since the raw parity in J4 cancels
that of \(\Omega_b\). The unconditional statement uses the exact
marks. The physical marked energies, including the unmarked case
\(b=b'=0\), are not evaluated by these identities.

## J9. The all-fibre identity, with its scalar

Let \(\eta\) be any background compatible comb parameter. Use plane
Weyls \(E_v\) also for real v with product
\(E_v E_w=e(-\sigma(v,w)/(2N))E_{v+w}\), and the fixed plane bare
operator \(\mathcal M\) with covariance
\(\mathcal M E_v\mathcal M^{-1}=E_{Tv}\) on real translations.
The plane Weyl \(E_{-\theta}\) maps the \(\eta\)-comb onto the
\(\eta+\theta\)-comb. Indeed its pullback of \(E_{Nw}\) multiplies
that generator by \(e(-\sigma(\theta,w))=e((J\theta)\cdot w)\);
the remaining central sign is unchanged. The comb is the simultaneous
central eigenspace and the inverse is \(E_\theta\). Equivalently
this is the translation of the sampled lattice with its modulation
in the comb formula. For the real periodic profile of J2 one has
the **plane** identity, on every background fibre,
\[
 \begin{split}
   E_{\theta_i}\mathcal U E_{-\theta_{i-1}}
     &=e(\sigma(\theta_i,T\theta_{i-1})/(2N))
        \,\boldsymbol\kappa(\theta_i) E_b^{{\bf1}_{i=h}}\mathcal M,\\
   E_{\theta_0}A^\# E_{-\theta_0}
     &=\sum_n a_n e((J\theta_0)\cdot n/N) E_n=:A_b^\# .             \tag{J16}
 \end{split}
\]
Here \(\boldsymbol\kappa\) is the translated exponential in the
integer Weyl algebra, before evaluation on any fibre. This follows
by inserting \(E_{-\theta_i}E_{\theta_i}\) between kick and bare
step; \(\theta_i-T\theta_{i-1}=b{\bf1}_{i=h}\).
Use \(\boldsymbol D_b=(-1)^{b_1 b_2}E_b\) in place of \(E_b\)
and write
\[
 D_i^b=\boldsymbol\kappa(\theta_i)
            \boldsymbol D_b^{{\bf1}_{i=h}},\qquad
 \mathcal F_i^b=D_i^b\mathcal M,\qquad
 \Omega_b^{(k)}=(-1)^{b_1 b_2}
             e(\sigma(\theta_h,T\theta_{h-1})/(2N)).
\]
Only the seam contributes a scalar. It is independent of \(\eta\)
and \(\Omega_b^{(k)}=\Omega_b+O_b(e^{-ck})\) by periodization.
The periodic gauges in J16 telescope exactly, because the lifts at
zero and k are equal. Hence (B4) gives
\[
   \sum_X\chi_\eta(X)\alpha_{b,X}
     =\Omega_b^{(k)}\,{\rm Tr}_\eta
          (\mathcal F_k^b\cdots\mathcal F_1^b A_b^\#).              \tag{J17}
\]
Indeed the left side is the original transform at
\(\eta+\theta_0\). This equality precedes all insertion sums and
holds with the **same scalar at every background**. At \(\eta=0\)
the J3 product argument now proves the first line of J14 as a
complex identity. One cannot infer J17 from equality in modulus
at a single return fibre.

## J10. The central scalar lives on the integer cover

Write \(\boldsymbol{\mathcal A}\) for the integer Weyl algebra,
with the norm given by the supremum of operator norms in all comb
representations. The coefficient involution is \(E_v^*=E_{-v}\).
Its tracial state is
\[
    \tau_{\rm int}(Q)=\langle e_0,Q\rangle_{\ell^2}
       =\int_{\mathbb T^2}\tau_N(\pi_\eta Q)\,d\eta .
\]
For Fourier polynomials the equality follows immediately by
integrating the central multipliers of the \(N\mathbb Z^2\)
labels, including the signs. The extension to the norm completion
and the identity
\(\tau_{\rm int}(Q^*Q)=\sum_v |Q_v|^2\) follow by continuity.
Left and right multiplication by unitaries act isometrically on
this coefficient space. The plane automorphism
\({\rm Ad}_{\mathcal U}\) maps this algebra to itself, and acts
there as the unitary coefficient transfer \(\mathcal V\).
It preserves \(\tau_{\rm int}\) by the same integral, since the
induced map of the base comb is a volume-preserving automorphism.

Use J3 in this algebra, replacing the zero-fibre \(D_b,K,U\)
by their plane versions (the last only in adjoint actions).
The product \(\boldsymbol B_{N,\ell}\) converges in this norm by
the same Duhamel estimate. Its scalar satisfies
\[
  c_{N,b}:=\Omega_b\,\tau_{\rm int}(\boldsymbol B_{N,\ell})
                            =\mu_b+O_b(N^{-3/5}).                   \tag{J18}
\]
For clarity, J4 holds for this product with the supremum over all
fibres of the normalized Hilbert--Schmidt errors. In J6 only
unit-modulus factors change; on the centered square the Weyls are
still orthonormal. The product, commutator and local Duhamel
estimates J7–J9 therefore hold with the same constants. Bare
conjugation is exact on integer symbols and carries one fibre to
the next, so the supremum norm errors telescope in J12. The
inequality \(\|Q\|_{\rm op}\le\sqrt N\|Q\|_\tau\) is used **in
each fibre** before taking the supremum in J7's product proof.
Thus the same J4 approximation on every fibre is valid with the
center-projected **integer** series. Its normalized trace is
\((-1)^{b_1 b_2}\mu_b\) on each one. The parity cancels on
multiplying by \(\Omega_b\); the remaining phase differs from one
by \(O_b(1/N)\). This proves J18.

## J11. Crossed truncation, common caps and the shifted row

Consider \(1\le j\le H_k\), initially including all roots and
the whole strip \(\mathcal W_j\) including zero. We also use the
same calculation for zero offset alone up to
\(j\le h-2R\), where \(R=200\lceil\log N\rceil\).
Write \([s]\) for the representative of s modulo k in
\(\{1,\ldots,k\}\). For each flight define the exact crossed
coefficient operator
\[
    \mathcal Q_{i,j}(Z)=D_{[i-j]}^{b'}\,
                   \mathcal T(Z)\,(D_i^b)^*,
           \qquad \mathcal T(E_v)=E_{Tv}.
\]
It is unitary on the coefficient Hilbert space, **without**
requiring the two translated kicks to agree. Write
\(\mathcal S_j=\mathcal Q_{j,j}\cdots\mathcal Q_{1,j}\) and
\(\mathcal B_j=\mathcal Q_{k,j}\cdots\mathcal Q_{j+1,j}\).
Apart from \(\overline{\Omega_b^{(k)}}\Omega_{b'}^{(k)}\),
for the two insertions \(E_{n'}\) on X and \(E_n\) on Y the
offset contribution is
\[
 \sum_a \epsilon(a,w)
    \langle e_{a+Nw},
      \mathscr R_{-n'}\,\mathcal B_j\,\mathscr L_n\,\mathcal S_j e_a
    \rangle .                                                     \tag{J19}
\]
The insertion coefficients are those of \(A_b^\#,A_{b'}^\#\)
in J16. To check the order, move the outer j flights of the Y
return on the rotated background to the right by cyclicity. They
now occupy the first j dates, followed by its insertion and
the first \(k-j\) Y flights. Move the X insertion to the left
before conjugating. This gives exactly \([i-j]\) on the left,
i on the right, with the X insertion at the end. Each flight
still transports the same central character by T on the comb.
Hence R3's background average and integer rebasing apply word by
word, without a change of the final \(\epsilon(a,w)\) or of the
sign of w. This is the transform of
\(\overline{\alpha_{b,X}}\alpha_{b',L^j(X+Z_w)}\).

We give the error details because replacing even a tiny translated
kick separately at each offset need not be legitimate. Truncate
each **joint** exponential following its bare step and seam Weyls
at total degree \(D=\lceil k/100\rceil\). Its generator is
\(iN\tau(\mathscr L_{g_l}-\mathscr R_{g_r})\) for two real translates
of g. Its norm is at most \(4N|\tau|\), also on every finite
fibre, and for \(D'\ge D\) the error is bounded by
\(\delta_{D'}=2\cdot10^{-75(D'+1)}\). Products of the truncations
have norm at most two. The shift at an ordinary flight is bounded
in r by \(9D'\); the two extra seam shifts have fixed radii
\(r(b),r(b')\). In R4's periodic forced recurrence they and the
two centered jumps therefore give
\(r(a-b_w)\le11D'+4N\) eventually. Here
\(b_w=(T^k-I)^{-1}Nw\). The near/far proof of R4 applies:
on \(r(a-b_w)\le100k\) use the \(O(k\delta_D)\) entry error;
beyond this choose \(D'=\lfloor r(a-b_w)/50\rfloor\) so both
truncated entries vanish. The resulting total error is exponentially
small even over all offsets and polynomial indices.

On retained paths, the same periodic bound holds at every date
after subtracting \(T^i b_w\). For \(j\le i\le k\) this homogeneous
part has both r-components bounded by \(5N\), by the stable-long
strip (or is zero at offset zero). Thus the **same** projection
\(P={\bf1}_{r\le100N}\) can be inserted at the two ends of the long
operator and at any selected gap endpoints inside it, without
changing the tested diagonals. The following row bound allows
changes to this compressed long operator in norm. For its endpoints
\(z,z'\) in P the short factor, up to exterior product phases,
equals
\[
 \sum_{w\in\mathcal W_j}\epsilon(z'-n',w)
           (\mathcal S_{j,D})_{z-n,\,z'-n'-Nw}.                     \tag{J20}
\]
The subscript D denotes the above joint truncation. For zero offset
alone this is bounded by two. The entire sum is \(O((1+k)^2)\)
by the H7 proof, as follows. Its relevant w lie in
\(|w|\le C\lambda^j\) by backward recurrence. On this range the
two strip predicates have a separated real Fourier expansion of
absolute coefficient sum \(O((1+k)^2)\), using the same quadratic
spacing and the same two smoothed intervals as in H7. For each
wave \(e(\zeta\cdot w)\), conjugate the sum and fold the modulated
row \(\mathfrak m_{\zeta/N}\mathcal S_{j,D}^* e_{z-n}\) against
\(W_{z'-n'}\) on the zero fibre, up to a common unit scalar.
Modulation \(E_v\mapsto e(\xi\cdot v)E_v\) moves through each
backward bare flight with parameter \(T^{-t}\xi\), and through
the inverse joint polynomial by translating **both** real
symbols. The same holds for any seam Weyls, up to unit scalars.
The resulting folded sequence consists of exact bare flights,
unitary multiplications and inverse joint polynomials with the
same \(1+\delta_D\) norm bound. It starts at one finite Weyl and
has norm at most two. This proves J20 with polynomial cost even
though the two flight lists are different. In particular any
\(O(N^{-100})\) long-operator error now costs \(O(N^{-90})\)
per lag: count \(O(N^4)\) endpoint pairs, strip Fourier cost
\(O(N^2)\), and \(O(N^2)\) for the insertion coefficient
\(\ell^1\) product. The common projection is kept until this
summation. No small norm error is multiplied by \(\lambda^j\).

## J12. The two central windows and the genuine deletions

Throughout this step \(1\le j\le h-2R\), which includes all
translated lags eventually. The crossed seam dates are h on the
right and \(h+j\) on the left. Both lie in the long word. Outside
radius R of each date, the respective shift of its own kick is
\(O_{b,b'}(\lambda^{-R})\) in operator norm by J2 and Duhamel.
In the long word restore exact flights and replace the two profiles
by the infinite profiles inside their own windows, zero outside.
The total norm cost is \(O_{b,b'}(k(\delta_D+\lambda^{-R}))\),
permitted by J20. Both outer gaps are at least \(R-1\).
For \(j\ge3R+1\) the intervening gap also has length at least R.
On any such gap
\[
      P\mathcal V^s P=P_{\rm int,0}+O_{\rm op}(N^{-100}).            \tag{J21}
\]
Indeed use the H5 argument with B9 parameter \(10\lceil\log N\rceil\);
the two cap lengths are at most \(2\lceil\log N\rceil\) each
eventually, the center has radius at most \(20\lceil\log N\rceil+1\)
at the cut points, and the weighted column gives exponent
\(-22(s-4\lceil\log N\rceil)+16(20\lceil\log N\rceil+1)\).
The relative truncation error is \(O(kN^{-180})\).

For \(j\ge3R+1\) use J21 on all three gaps. The two windows then
contribute their integer zero-to-zero matrix entries. For the left
window this is
\(\tau_{\rm int}(\boldsymbol B_{N,\ell'})+O_{b'}(\lambda^{-R})\).
Indeed the centered window word on the left is
\(\mathcal U^R \boldsymbol B_{[-R,R]}\mathcal U^{R+1}\) by J3;
the right word is \(\mathcal U^{2R+1}\).
Acting on identity and pairing against identity therefore gives
the trace of the truncated product by invariance of
\(\tau_{\rm int}\). The right window gives the conjugated expression
for b. The projections at the window **ends** act trivially on
\(e_0\); no projection inside a window is required. Restoring the
plane scalars, the total long coefficient is
\(\overline{c_{N,b}}c_{N,b'}+O_{b,b'}(N^{-100})\).
For \(1\le j\le3R\), put the entire span of the two windows in one
block and apply J21 just on its two sides. Its single zero-to-zero
coefficient has modulus at most one by unitarity, also for
overlapping windows. In both cases the remaining long operator is
a bounded scalar times \(P_{\rm int,0}\) to the indicated error.

For this surviving term \(z=z'=0\). Thus the short row is from
\(-n'-Nw\) to \(-n\), with the two exterior product phases equal
to one. The short word contains no seams, and the same R5 backward
bound puts every reachable offset in the strip. Hence the full
strip row is the unrestricted finite fold, by J20 at zero wave.
The short profiles have total perturbation
\(O_{b,b'}(k\lambda^{-R})\); remove them **after folding** on
the finite space, with the same polynomially small norm cost.
For offset zero alone remove them in the integer coefficient
space. Restore the exact short transfer in each case and replace
the two initial insertion vectors by a using J16 and Parseval.
The result for the full strip is R6's
\(1-|z_1|^2+O_{b,b'}(N^{-90})\), before multiplying by the
long coefficient. For zero offset alone it is bounded by
\(1+O_{b,b'}(N^{-90})\), and for \(j\ge3R+1\) is
\(O_{b,b'}(N^{-90})\) by J21 and the absence of the identity label
in a.

Consequently the forward lags in the translated family after removing
zero have total \(H_k(1-|z_1|^2)\overline{c_{N,b}}c_{N,b'}
+O_{b,b'}(\log N)\) before the combinatorial corrections. The
transposes give the same leading term by swapping the two modes
and conjugating. Since the root magnitudes have not changed at all,
R7–R8 remove collisions, imprimitive assignments and same-orbit
coincidences at exponential cost. For the ordinary rotations, use
the zero-offset calculation up to \(h-2R\) and reflect longer lags,
again swapping modes and conjugating. The \(O(R)\) remaining middle
lags and lag zero are bounded individually by Cauchy--Schwarz and
the unmarked Gram (C5), because \(|\alpha_{b,X}|=|\alpha_X|\).
The imprimitive correction here is exponentially small by R8 and
\(O(k\lambda^{k/2})\) such labels. This proves the last two lines
of J14 by J18.

Finally on unrestricted imprimitive shores use the signed (W17)
estimate. Each added endpoint character has bare Wiener norm one,
irrespective of \(h\); the inserted ratio has polynomial cost as
in (C10). The opposite full shore has modulus at most N in J17
by Hilbert--Schmidt Cauchy--Schwarz. Thus both imprimitive shores
are removed at exponential cost by inclusion-exclusion. The
remaining partition is exactly the same-orbit set, \(\mathcal R_k\)
and \(\mathcal C_k\). Apply J14 and
\(N^{-2}\sum_m w_*(m/N)2H_k=8\gamma+O(N^{-1})\), using
\(|z_1|=O(N^{-1})\). This proves J15 for the actual complement.
It does not replace the required unmarked trace law by any
midpoint-averaged assertion.

For any fixed finite list of modes the matrix of the left side in
J15 is Hermitian by symmetry of the geometric set. In operator norm
it is the positive Gram matrix of
\((\sqrt{w_*(m/N)}p_{m,b})_m\), minus the rank-at-most-one matrix
\(8\gamma(\overline{\mu_b}\mu_{b'})_{b,b'}\), plus
\(O(N^{-3/5})\). Thus at most one eigenvalue can lie below
\(-C N^{-3/5}\); on coefficients satisfying \(\sum_b d_b\mu_b=0\)
the signed quadratic form is bounded below by
\(-C N^{-3/5}\sum_b |d_b|^2\). This constrains the negative
directions of the actual complementary family, not the signs of
its individual pair terms or the size of its remaining scalar mode.
The [explicit first geometric mean](physical_native_holonomy_nonuniform_mean.md) shows that the direction here is not the uniform endpoint mean at the literal kick.
