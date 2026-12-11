# Nonliftable bare-difference shadow tubes require genuine Fourier aliasing

**BGS-TRACE-485 (scoped).**

Use the [deck and moving-frame theorem](physical_native_shadow_monodromy_gauge.md)
in dynamical edge order. Take the actual literal \(U_N\), \(\tau=10^{-80}\),
at odd \(N\), \(\delta=10^{-75}\). For each canonical centered modular force
word, \(\gamma\) records its exact values \(|r_j|\ge\delta N\) or a clean
symbol at each time. Write \(Z_{\kappa,\gamma}\) for the corresponding
original signed subtotal further restricted to the deck class (1) of
the companion; this definition uses only coordinate paths, not a Fourier
representation. For a fixed classical center \(q\in F_m\), let \(Z_q^0\)
denote its exact fully clean subtotal.

**Physical consequences.** Uniformly for \(m\ge1\),
\[
 \sum_{\kappa\ne0,\gamma}|Z_{\kappa,\gamma}|
 \le E_{N,m}:=N^2m e^{-2.39N}(1+2e^{-\delta N/50})^{m-1},\qquad
 \left(\sum_{q:\bar\kappa(q)\ne0}|Z_q^0|^2\right)^{1/2}\le E_{N,m}. \tag{1}
\]
If one keeps the obstruction alone, grouping *all* geometric force
profiles, then also
\(\sum_{\kappa\ne0}|Z_\kappa|\le N^2[(1+2 e^{-2.39N})^m-1]\).
At every polynomial clock the obstruction therefore disappears in absolute
unnormalized units. On top of this, throughout \(1\le m\le 2.7N\),
\[
                   \sum_{q:\bar\kappa(q)\ne0}|Z_q^0|=o(1).          \tag{2}
\]
For (2), there is **no cancellation between any two discarded classical
shadow tubes**. The first estimate of (1) alone would not have justified
this. For larger linear windows where the counting comparison fails, the
individual-tube \(\ell^2\) and obstruction/profile bounds still hold;
the corresponding \(\ell^1\) assertion is not made. These are restrictions
of the true unphased interference, not of its positive per-path mass.

Combining with uniform force screening, one may retain just the clean
centers admitting a genuinely periodic phase-space lift, with an \(o(1)\)
raw additive error at \(m\asymp N\). For these centers choose exact
periodic moving-frame lifts in the companion: there is no large diagonal
terminal character. The signed near-diagonal constrained echoes over the
retained liftable centers have not been evaluated. In particular (1)-(2)
are not a CUE, GUE or full BGS form-factor limit.

## 1. The source lattice and the compulsory wrapped jump

This algebra applies to the general fixed free cat. Put
\(h=\gcd(|b|,d^m-1)\) and \(v_j=d^{m-j}\pmod h\). On forward-in-time
edge \(j\) (row \(j+1\), column \(j\)), a single Weyl insertion \((k,l)\)
adds \(-l\) to time \(j\) and \(bk+dl\) to \(j+1\). Their \(v\)-weighted
sum is zero modulo \(h\), including the wrap from \(j=m\) to \(1\).
Thus the **integer** predicted combined source \(H_j=h_j^--h_j^+\)
of every pair of ordered insertion histories satisfies
\[
                        \sum_j v_j H_j=0\pmod h.                    \tag{3}
\]
This is the whole elementary lattice cokernel if arbitrary integer
Weyl indices are admitted: to realize an integer force \(H_j\) on one
color, solve \(l_j=d l_{j-1}-H_j\bmod |b|\) cyclically.
Solubility is equivalent to (3). The remaining discrepancies, divisible
by \(b\), determine the required \(k_{j-1}\). The native symbol has both
signs of each position and momentum unit Fourier generator, since its
pure position harmonic 1 and the constant-in-position coefficient of
its momentum cosine are nonzero. Thus these local integer generators
are formally available to its words. This does not imply the corresponding
summed analytic coefficients are nonzero.

The [single-bin identity](general_cat_exact_bin_ward_screening.md) for all
time positions says the true modular force of each fixed history is
\(H_j\bmod N\); a history contributes exclusively to its one modular
tuple. Define, only inside this expansion, the wrapped integer
\(w_j=(H_j-r_j)/N\). By (3) and the companion's deck identity,
\[
                 \bar\kappa=-\sum_j v_j w_j\pmod h.               \tag{4}
\]
In particular a nontrivial obstruction requires a raw jump of modulus
at least \(N/2\) somewhere. The geometric far threshold
\(\delta N\) is much smaller. Neither (4) nor a local raw jump is
asserted for an individual coordinate path outside the regrouped
Weyl-history expansion.

## 2. Local re-summation without an exponential volume penalty

A raw anomaly at time \(j\) means \(w_j\ne0\) **or** \(|r_j|\ge\delta N\).
Temporarily refine the profile by recording \(w_j\) and the censored
\(r_j\) at all anomalous times; leave a clean symbol otherwise.
Although this mark depends on the expansion, (4) and \(\gamma\) are
both determined by it, so its physical coarsening is unambiguous. For
each finite \(N,m\) the expansion is absolutely convergent. After
Möbius inversion of all other clean times, a term requires anomalies
only on some \(S\); all these predicates depend solely on the two
colored edges incident to each site of \(S\). Every other edge can be
re-summed to its actual unitary. By the same single-bin argument,
distinct required local records receive disjoint insertion histories.
Consequently the sum of norms over all their possible values, including
the unbounded integers \(w_j\), costs **no** multiplicity factor.

Let \(A_s=\sum|c_{kl}|\exp[s(|bk+dl|+|l|)]\). For any
\(s_A,s_B>0,\ s_A\ge s_B\), define
\(p_A=\exp[-N(s_A/2-4|\tau|A_{s_A})]\) and
\(p_B=\exp[-N(s_B\delta-4|\tau|A_{s_B})]\).
For a required \(S\) of size \(j\) with one specified wrapped time
\(i\), its raw source magnitude is \(\ge N/2\); at the other \(j-1\)
anomalies it is \(\ge\delta N\). Attach tilt \(s_A\) to \(i\) and \(s_B\)
to the others. On each edge the tilted total cost is bounded by the
larger of its endpoint tilts times \(|bk+dl|+|l|\), not their sum:
the two contributions use complementary parts of that cost. At most
four colored edges touch \(i\), and at most \(4(j-1)\) further ones
touch the rest. The absolute coefficient bound of the required
histories is at most \(p_A p_B^{j-1}\). All untouched factors are
unitary: the closed trace-product bound is \(N^2\), with no factor
per untouched edge.

For an exact nonempty active set \(T\subset S\) with at least one wrap,
sum over its full local records, charging one of its \(|T|\) possible
distinguished wrapped times. Over all \(T\subset S\) this counts at
most \(j2^{j-1}\). The binomial sum yields
\[
       N^2 \sum_{j=1}^m \binom mj j 2^{j-1}p_Ap_B^{j-1}
                    =N^2 m p_A(1+2p_B)^{m-1}.                     \tag{5}
\]
It bounds the absolute sum of all refined profiles having at least
one wrap, hence all the \(\kappa\ne0\) physical profiles. Ignoring
geometric far marks entirely, one can instead use the ordinary
single-bin budget for just wrapped times, using \(p_A\) at every
such site. For the native model \(H(k,l)\le36,\ \sum|c_{kl}|\le52\).
Take \(s_B=1/36,\ s_A=24/5\). Then \(s_B\delta-4|\tau|A_{s_B}>
\delta/50\) using \(e<3\). Also
\(\exp(172.8)<(68/25)^{173}<2\cdot10^{75}\)
(using \(e<68/25\)), so \(s_A/2-4|\tau|A_{s_A}>2.39\).
The replay checks these strict last rational comparisons. This proves
the profile estimate in (1).

## 3. Character tests of *individual* shadows and the counting threshold

Every character of \(F_m\) is \(q\mapsto e(n\cdot q)\) for some
\(n\in\mathbb Z^m\): in Smith coordinates this is the usual duality
of a finite grid, equivalently \(\widehat F_m=\mathbb Z^m/L_t^T\mathbb Z^m\).
Let \(\theta=L_t^{-T}n\). With the fixed integer source history above,
\[
 e(n\cdot q)= e_N(n\cdot D)\,
            \exp[-2\pi i\,\theta\cdot H/N]\,
            e(\theta\cdot w).                                     \tag{6}
\]
The three factors play different roles. The first is a product of
unitary site characters on the positive and negative words; joint
translations leave it unchanged, and the unrestricted trace bound is
unaffected. After these characters are inserted, the single-bin identity
for a fixed history still holds, because they only test the differences.
The middle factor is a product over individual insertions, multiplying
each symbol coefficient by a unit-modulus phase **linear in**
\((k,l)\), with possibly different times and colors. At an untouched
edge its full sum is therefore the exact exponential of a **real
translated symbol** and remains unitary. Here we use termwise Fourier
reality \(c_{-k,-l}=\overline{c_{kl}}\), valid for the literal model;
Hermiticity only after finite-grid alias cancellation would not suffice
for this step. The analytic coefficient norms are unchanged uniformly
in \(n,\theta\). The last factor in (6) is supported only at the
wrapped times and is a known unit scalar on each refined record.
Thus (5) holds uniformly for the original signed physical sum tested
by **any** \(F_m\)-character, including after isolating the fully clean
\(\gamma\) and nonzero \(\kappa\).

In particular \(\big|\sum_{q:\bar\kappa(q)\ne0} Z_q^0 e(n\cdot q)\big|
\le E_{N,m}\) for every \(n\). Normalized finite-group Parseval proves
the second bound in (1). Cauchy–Schwarz gives (2) with the explicit
upper bound \(G^{1/2}E_{N,m}\). For the native map
\(G=\lambda^m+\lambda^{-m}-2\le\lambda^m,\ \lambda=3+\sqrt8<e^{1.77}\).
For \(m\le 2.7N\) this loses at most \(e^{2.3895N}\);
the remaining strict exponential margin dominates the polynomial factor
and \((1+2e^{-\delta N/50})^{m-1}\to1\).
This counting threshold is conservative, not presented as a sharp transition.
