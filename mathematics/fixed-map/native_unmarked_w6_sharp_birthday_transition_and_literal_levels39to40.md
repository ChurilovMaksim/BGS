# A sharp threshold for the actual W6 excitation list, and its literal transition from level 39 to 40

Keep the original chirp-removed unmarked Born law \(B\), the intrinsic shortest dated-type multiset and the *unchanged* independent quadratic-intensity Poisson experiment of 48e55606. No new marks or noise are inserted. On \(N=41^n,\ 5N/4\le m\le7N/4,\ s=N\tau_N\) there is the following sharp result:

* The TV distance between the actual shortest list and the entire independent marked-Poisson list tends to zero **if and only if** \(m s^4\to0\) (equivalently \(Ns^2=o(\sqrt N)\)). If \(m s^4\to\infty\) the distance tends to one. Necessity here is for the full marked multiset, not asserted for its many-to-one net-charge projection.
* At \(\tau=10^{-80}\), the actual full-history TV is \(<0.00035\) at \(n=39\) (mean \(>2.56\cdot10^{28}\)); at **every** \(n\ge40\) it exceeds \(1-9.5\cdot10^{-9}\), at all tested clocks. At \(n=38\) the refined upper is \(2.5\cdot10^{-8}\). These are direct uniform finite original-map bounds across the adjacent literal transition, not an extrapolation from small matrix experiments.

The upper bound uses a connected fourth-order Wiener cumulant of the *actual* trace and the genuine perturbative rate geometry. The lower needs only the algebraic fact that shortest lists never contain a cancelling pair; it holds independently of the precise quantum masses.

## 1. An exact connected quartic estimate on the entire displacement group

Use \(C=e^{L}+r_0\) in the full averaged Fourier norm, \(L(0)=L'(0)=0\), \(\|r_0\|\le\epsilon=8000(.92)^{m-1}\) on \(|s|\le1/200\), from 6abe5f99. Write \(C_j=[s^j]C\) and \(L_j=[s^j]L\). At each date the weighted native two-sided kick before the bare flight is the exponential of the sum of commuting opposite-side generators, equivalently in their exact chronological product the date step is \(\exp(sK_j)\widehat{\mathcal T}\), \(K_j=i(\mathscr L_A-\mathscr R_{A_j})\) with the weight conjugation understood. Here \(A_j=A_{L^{j+1}v}\) is the true field for the displacement \(v\), not a sampled independent variable. Each raw generator letter shifts the integer coefficient by its raw index \(p\); its phase on a basis label is a unit scalar times a single unit character of \(v\) (the latter constant on the left). Complex analytic continuation uses the inverse-sign right exponential, not an adjoint at complex \(s\). The trace identity of 88a31de5 and 6abe5f99 applies to each fixed Taylor coefficient: along a closed word its deformation factors cancel, while the integer recurrence has at most one possible initial state. Thus a particular ordered raw label word has Fourier norm bounded by the product of its raw absolute coefficients; summing the left and right choices for each raw label costs at most \(2|a_p|\). A date with \(t\) letters has its actual \(1/t!\) Taylor weight, not a resampling multiplicity.

For a zero-to-zero excursion of at most \(k\) raw letters let \(M_k=9k/(1-\Lambda^{-1}),\ \Lambda=3+2\sqrt2\). The separate stable-past and unstable-future bounded convolution estimates (48e55606 §1) give \(r(y)\le M_k\), both on the entire cycle and on each excursion. On a nonzero blank flight of length \(h\) the half-integer norm gives
\[
  1/2\le |(y_1+y_2/\sqrt2)(y_1-y_2/\sqrt2)|\le M_k^2\Lambda^{-h}.
\]
Since \(2M_4^2<\Lambda^5,\ 2M_2^2<\Lambda^4\), the gaps between consecutive raw letters in the same excursion (including zero for coincident dates) are at most 5 with four letters and at most 4 with two. The possible flight of \(h\) blank steps between two activated dates gives a date difference \(h+1\), already included here. For \(m>112\) every two-/four-letter closed path has a zero state by the \(\ell^1\) budget of 48e55606 (at most \(18k\) states are nonzero). We split at all returns to zero across full dates; a zero-to-zero transition with letters is an active excursion of length one. No one-letter excursion exists because the raw symbol is centered with no zero mode.

It follows that \(C_2\) is exactly the sum of all placed two-letter vacuum excursions. A term of \(C_4\) is either one four-letter excursion or precisely two two-letter excursions whose occupied calendar intervals (from first to last activated transition, inclusive) are disjoint. In the latter case the intermediate state is zero, so the two actual coefficients, including their full \(v\)-characters and chronological phases, multiply exactly. Conversely each unordered disjoint pair gives precisely its original two-excursion word with the same Taylor factorials. Endpoints equal as states at a cut cause no conflict provided no transition is shared. In \(\frac12 C_2^2\) all ordered pairs occur, so
\[
 C_4-\tfrac12 C_2^2
   = \sum_{\text{one four-letter excursion}}\operatorname{amp}
        -\tfrac12\sum_{\text{intersecting ordered two-excursion intervals}}
                                      \operatorname{amp}_1\operatorname{amp}_2 .
 \tag{1}
\]
Repeated pairs are included on the right, and distinct letters on the same transition are never artificially partitioned as disjoint. The decomposition is at the level of the cyclic trace, not preemptive multiplication of scalar errors. Even without raw enumeration it yields a bound \((6^3+9\cdot5^2/2)(2.302)^4m<9225m\) in Fourier norm by counting first dates, subsequent gaps and the start displacement of an intersecting pair.

Here are explicit small raw sums giving the much better
\[
                    \|C_4-C_2^2/2\|_{\mathcal A}<.551m.                  \tag{2}
\]
Let \(w_p=2\cdot4000(|\operatorname{Re}a_p|+|\operatorname{Im}a_p|)\) using the raw table in 48e55606 §3, and \(w_x=0\) off that table. All the following weights are nonnegative integers before the Taylor factors. For a pair gap \(h=0,\ldots,4\), set \(B_h=\sum_p w_p w_{-T^hp}/(1+{\bf1}_{h=0})\); its values are \(13258056,1568,0,0,0\). There are at most \(1+h+h'\) possible starts of a second interval with gap \(h'\) intersecting a given first interval, no cyclic ambiguity at these small gaps. The bound for the second term per first date, in units of \(4000^{-4}\), is exactly
\[
 \tfrac12\sum_{h,h'=0}^4(1+h+h') B_h B_{h'} =87929605401120 .
\]

For each \(h,j,l=0,\dots,5\) take the nondecreasing four dates \(0,h,h+j,h+j+l\). Let \(D\) be the product of the factorials of their multiplicities. For every three ordered raw labels \(p,q,r\) form
\[
 z=T^h p+q,\qquad v=T^j z+r,\qquad u=-T^l v .
\]
Skip \(z=0\) if \(j>0\): in this case there is a genuine zero state between the second and third activated letters so it cannot be one excursion. Add \(w_pw_qw_rw_u/D\), including zero if \(u\) is not raw. This sums over every allowed first-date word, with its exact same-date ordering multiplicity, at most overcounting the absolute contribution of the irreducible excursions. The 216 gap shapes yield 12,910 nonzero ordered raw completions in 15 nonempty shapes, total \(159057267802136/3\). Adding the two rational budgets and dividing by \(4000^4\) gives \(52855760500687/96000000000000<.551\), proving (2). All indexing is integral before the norm estimate; no phase cancellation at any \(v\) was assumed except the exact disjoint pair cancellation (1).

## 2. Analytic remainder and the level-39 upper

Exactly \(C_2=L_2+[s^2]r_0,\ C_4=L_4+L_2^2/2+[s^4]r_0\). Since \(\|L_2\|\le2\nu m\), the disk coefficient bounds give
\[
 \|L_4\|\le .551m+ (200)^4\epsilon
        +2\nu m(200)^2\epsilon +\tfrac12((200)^2\epsilon)^2 =: H_4 .
 \tag{3}
\]
Keep the original *positive* date-specific cubic compensation \(J_3\) of 48e55606; \(\|L_3-J_3\|\le2(200)^3\epsilon\). For \(|s|\le1/400\) the tail starting at fifth degree in \(L\) costs at most \(.16(200)^5m|s|^5\) by full-group Fourier-algebra Cauchy. Accordingly 48e55606 (1)–(2) hold with their former \(D\) replaced by
\[
             D_*=2(200)^3\epsilon |s|^3+H_4s^4+.16(200)^5m|s|^5 .        \tag{4}
\]
The unchanged full Poisson law still enters through the earlier Hellinger term \(\sqrt{.0131\,m s^4}\), and the independent collision budget remains \(36\nu s^2+(161/2)\nu^2 m s^4\). Normalization is by the actual mass \(C(s,0)\), and a TV bound for net charges alone does not itself justify extracting a list without that collision budget.

At \(n=39\), \(m s^4<5.444\cdot10^{-6}\), \(|s|<7.918\cdot10^{-18}\), \(\epsilon<10^{-100}\), and \(m\epsilon<10^{-50}\) directly from exponential decay and \(m>10^{61}\). Equation (4) gives \(D_*<3.01\cdot10^{-6}\); the Hellinger term is \(<.000268\) and the collision term \(<.000075\). Thus (using \(e^D-1\le D/(1-D)\)) the entire multiset TV is \(<.00035\). The mean is \(\nu m s^2\ge(5/4)\nu 41^{117}/10^{160}>2.56\cdot10^{28}\). The same calculation with \(m s^4<4.699\cdot10^{-14}\), \(|s|<1.932\cdot10^{-19}\) proves the stated level-38 refinement.

## 3. Sharp lower bound on the actual multiset, no quantum surrogate

Use the paired representative convention \(d_{-O}=-d_O\) of 6abe5f99. At each date, the two types \(O,-O\) always cancel exactly. No shortest multiset, however ties are resolved and *whatever* the underlying charge, contains such a pair with both counts positive. A failure symbol off the generated subgroup is also not a multiset witnessing this event. Under the independent quadratic Poisson experiment, the distinct date/type counts are independent Poisson variables of rates \(s^2c_O\). By testing just the forbidden event in total variation one obtains
\[
 \operatorname{TV}(\text{true shortest list},\text{Poisson list})
 \ge 1-\prod_{O/\pm}\big[1-(1-e^{-s^2 c_O})^2\big]^m .                 \tag{5}
\]
All 30 nonzero raw types form distinct opposite pairs: \(T\) has strictly positive real eigenvalues, so \(T^q d=-d\) has no nonzero integer solution. If \(m s^4\to a\in(0,\infty)\), then \(s\to0\) and the right side tends to \(1-\exp[-a\sum_{O/\pm}c_O^2]>0\) by scalar Taylor expansion. If \(m s^4\to\infty\), even one type pair makes (5) tend to one, since \(1-e^{-x}\ge x/(1+x)\), including when \(|s|\) is not small. Subsequence extraction together with 48e55606 proves the if-and-only-if criterion; (5) does *not* yield a matching necessary test for net-charge alone.

At \(n=40\) take only the unpaired-in-its-integer-orbit raw mode \((7,0)\) and its negative, \(c=(1800/4000)^2=.2025\). For all allowed clocks
\[
 m(1-e^{-cs^2})^2
 \ge (5/4)\,41^{200}10^{-320} \, c^2/(1+c\,41^{80}10^{-160})^2 >18.4727 .
\]
In fact the resulting upper on its complement is \(9.493\cdot10^{-9}\), and certainly \(<9.5\cdot10^{-9}\). All larger literal levels have larger \(m\) lower endpoint and larger \(|s|\), so the probability of this event only increases. The positive obstruction describes the advertised list law; it is not the microscopic repulsion law or a negative conclusion about the true eigenphases.

**Direct sources.** 48e55606 full-group cubic correction and Hellinger geometry; 6abe5f99 native winding charge/chronology and Fourier-graph analytic bounds; 88a31de5 real two-shore trace/weighted reduction; 358497db and TRACE980 native raw letter integrality and orbit census. No new external scientific theorem or changed dynamics is required.
