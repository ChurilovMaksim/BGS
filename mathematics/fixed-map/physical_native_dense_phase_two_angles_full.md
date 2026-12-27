# Two freely prescribed individual phases at the full support exponent

**BGS-TRACE-639**. Independently reviewed analytic source.

> Independent 27 December audit restoration: the missing historical input has been replaced by a [complete reconstruction](physical_native_dense_phase_arbitrary_angle_reconstruction.md), independently reviewed in the [second proof audit](../../record/audits/legacy_batch95_20261227/trace639-second-review.md). The earlier [partial disposition](../../record/audits/legacy_batch36_20261227/trace634640.md) is preserved for provenance. The proof is restored only in its registered scope; the canonical unmarked statistic remains open.

12 December 2026. **Working strengthening for independent audit** of the two-angle phase-bank argument in **bgs_20261212_dense_phase_two_angles.md**. Use the hypotheses, notation and actual physical weights of [physical_native_dense_phase_joint_reconstruction.md](physical_native_dense_phase_joint_reconstruction.md) (J), the one-module shifter and relay construction in [physical_native_dense_phase_arbitrary_angle_reconstruction.md](physical_native_dense_phase_arbitrary_angle_reconstruction.md) (P; sections B–E replace the absent original source), and the local action formulas (D6)–(D7) of **bgs_20261212_dense_phase_hidden_area_block.md** (D). The additive-basis argument below is elementary. No assumption of random or uniformly distributed sector phases is made.

## 1. Statement

For every pair of centers \(\theta_1,\theta_2\) and \(0<\varepsilon\le1\) with
\(\log(1/\varepsilon)\le m^{G_*+o(1)}\), let \(\psi(x)=\arg\beta(x)\) and \(d_{\mathbb T}\) denote circular distance in radians. Then
\[
 \boxed{
 \mathsf P\{\mathcal J\cap\mathcal M,\
     d_{\mathbb T}(\psi(x),\theta_1)\le\varepsilon,\
     d_{\mathbb T}(\psi(y),\theta_2)\le\varepsilon\}
       =\exp[-m^{G_*+o(1)}].}
 \tag{R1}
\]
One can require distinct primitive orbits. The exponent is that of the negative logarithm, with arbitrary fixed exponent slack as in J and P. The pair may be selected by a Boolean function of the labelled binary matrix alone because the fibre defining \(\mathcal J\) is a singleton. For any nonzero integer vector \((k,l)\) with \(\log(2+|k|+|l|)\le m^{G_*+o(1)}\), one can select the harmonic \(\zeta(x)^k\zeta(y)^l\) in an arbitrary prescribed sector of half-width \(\varepsilon\) at this same mass scale: use preimage centers and replace the individual radii by \(\varepsilon/(2+|k|+|l|)\). This does not assert angular equidistribution on all matches or a bound on the unmasked coherent total.

The issue in moving a phase by changing a long symbolic module is its **unknown baseline phase**. We retain that shift, the same on both coordinates, and let two independent switches alter only the two relative phases. An additive basis on a finite two-torus then needs only \(O(\log m)\) modules, not one for each binary digit of the desired angle.

## 2. An elementary finite additive basis

Take
\[
 K=\lceil m^3/\varepsilon\rceil,\qquad
 G=(\mathbb Z/K\mathbb Z)^2.
\]
For **arbitrary** \(a_j\in\mathbb Z/K\mathbb Z\), \(0\le j<K\), form
\[
 A=\{(a_j+u j,a_j+v j):0\le j<K,\ u,v\in\{0,1\}\},
 \qquad B=A+A.
\]
The difference set \(A-A\) contains both coordinate axes. Hence \(B-B=G\). For any nonempty \(C\subset G\), fix a representation \(d=x_d-y_d\) with \(x_d,y_d\in B\) for each \(d\in G\). Then
\[
 (d,c)\longmapsto(x_d+c,y_d+c)
\]
is an injection \(G\times C\to(B+C)^2\): the difference reads d, after which the first entry reads c. It follows that
\[
 |B+C|^2\ge |G|\,|C|,\qquad
 \log(|G|/|kB|)\le 2^{-k}\log|G|
\]
by starting with \(C=\{0\}\). Sums here allow repetitions. Take
\[
 k=\left\lceil\log_2(2\log_2 |G|)\right\rceil,\qquad r=4k=O(\log m).
\]
Then \(|kB|>|G|/2\), so \(kB+kB=G\) by intersection with every translate of its negative. Thus \(rA=G\), irrespective of the baseline choices. This is the elementary injection behind the Ruzsa triangle inequality, included to avoid any additive-combinatorics prerequisite.

## 3. A library of equal-length modules with a common exterior

Put \(M=\lceil C_0((\log m)^2+\log(1/\varepsilon))\rceil\) as in P, increasing the constant \(C_0\) as needed. Give each of r identical slots a fixed length W, with \(rW\le m^{G_*+o(1)}\). A slot can carry **one** of the following K words \(U_j\); no catalogue is required to contain all K choices simultaneously. The same word is used in the two lists in each slot, before any switch.

* For j use P §§B–C's calibrated auxiliary block, with its A–C phase exactly \(2\pi j/K\bmod2\pi\), nominal B–D factor one, and four radius-\(4M\) cut words. The spacings and the intervening constant pads are those of P.
* In the **same slot**, outside the auxiliary block, include the entire collection of P §D's relay-node templates for this j, including their contiguous-subword copies. All these are ordinary short templates. No long auxiliary word is subject to subword closure. Use the canonical connectors and pads from J. Keep the switch sites at least \(20M\) from these templates and from other slots, by additional constant padding.
* Use at least \(4M\) constant symbols at each outer edge of the slot and complete to a common W by constant padding. Use long fixed constant pads outside the union of the slots too. All unused filler is prescribed. The number of relay nodes per word is at most \(C(M+(\log m)(1+1/(\sqrt N\delta)))\), uniformly in j by P. Thus W can be chosen at most this bound times \(C(\log m)^4\), with uniform constants, justifying the budget above by \(\alpha<.501,\ G_*>1-10^{-55}\).

The rest is J's ordinary main catalogue (including all universal words, the product witnesses, the affine discriminator pairs, the heavy centers and the end copies), and the single long free word. For each fixed \(0<\eta<(1-G_*)/4\) the whole prescribed portion fits J's budget \(M_{\rm cat}=\lceil m^{G_*+\eta}\rceil\). Fix the layout and free length first, then fix the two short ends by J §6's avoidance and pigeonhole procedure, using excess budget as constant padding. The same set of avoiding free words works for **every** choice of the slot words. The choice \(U_0\) in all slots, with no switches, gives the initial family \(\mathcal Q_0\) with
\[
 w(\mathcal Q_0)\ge \exp(-C m^{G_*+\eta}).
 \tag{R2}
\]
Take one code for each selected initial root. All subsequent word changes leave the free word and exterior layout untouched. In particular the initial mass lower bound need not be made simultaneous over the \(K^r\) possible choices by a union bound.

## 4. Exact phase localization and the unknown common shift

Write \(\mathbf j=(j_1,\ldots,j_r)\), and \(x[\mathbf j]\) for the unswitched root obtained by replacing the slot words of the chosen initial code of x. There are angles \(b_j\) independent of x, the slot index and the choices at the other slots such that
\[
 \psi(x[\mathbf j])=\psi(x)+\sum_{i=1}^r b_{j_i}
                   +O(m^{C'}e^{-c'M})\pmod{2\pi}.
 \tag{R3}
\]
Here and below c′ may decrease a fixed number of times. To verify this use D (D6)–(D7) with harmonic one, keeping the real-\(h\) scalar phase. The local angle observable reads
\(2\pi N\mathfrak a+\theta_h\) modulo \(2\pi\), where \(\mathfrak a\) contains the comb parity. It varies by at most \(C(N+1)5^{-q/2}\) on a common symbolic radius q. For each \(U_j\) extend the slot by constant symbols on the entire line; sum this observable over its W dates and subtract the analogous sum for \(U_0\). This defines \(b_j\), with \(b_0=0\). On the first and last M dates the actual change and this ideal change are each exponentially small since the slot collars are common and at least \(4M\) long. At the remaining slot dates compare each true term to its corresponding ideal one by the common radius M. Outside all slots the before and after words agree to radius at least M. Summing these bounds, using the same overall unit phase and retaining D7's exponentially small transverse error, gives (R3). No real-valued lift of the whole action is needed.

For a pattern \(\mathbf u\in\{0,1\}^r\) let \(x[\mathbf j,\mathbf u]\) be the genuine periodic shadow obtained by simultaneously switching exactly the slots with \(u_i=1\). Then
\[
 \psi(x[\mathbf j,\mathbf u])
   =\psi(x)+\sum_{i=1}^r(b_{j_i}+u_i\,2\pi j_i/K)
           +O(m^{C'}e^{-c'M})\pmod{2\pi}.
 \tag{R4}
\]
Indeed the disjoint permutations reorder subintervals of the same cyclic list, and the P §C collar proof applies to all the active joins at once. Direct chords cancel within each transposition. The number of scalar, ribbon and endpoint terms is polynomial in m; the log modulus of the whole switch product is \(O(r(N^{-1/2}+N^{-2}\log m))=o(1)\), so angular errors are controlled. This is not successive switching of increasingly inaccurate shadows. The same argument applies in the other list, with its independent pattern \(\mathbf v\). With \(C_0\) sufficiently large, each total angular error in (R4) is \(<\varepsilon/20\).

We also have the uniform lower weight comparison
\[
 w(x[\mathbf j,\mathbf u])\ge e^{-C rW}w(x).
 \tag{R5}
\]
Before switching, use the periodic modulus in equation (12) of the physical four-switch action source (TRACE-599): changing \(rW\) letters costs at most \(C rW\) on the bounded potential, and changes the exterior sum by \(O(m\,5^{-M/2})\) by the collars and uniform Hölder bound. After switching apply the modulus estimate just given. For fixed indices and pattern the multiplicity of this map on the chosen initial family is uniformly bounded: the fixed permutation shadow is injective on roots by P3 and expansivity, and a new unswitched root has at most four codes by D §5's Markov rectangle argument. Each such code specifies the exterior, which restores the entire initial code by putting \(U_0\) in all slots. A bounded multiplicity is sufficient; alternatively one can omit the finitely many ambiguous boundary roots at exponentially small cost.

## 5. Choosing the words **after** the phase class, and matching

Group the initial roots by individual phase arcs of width at most \(\varepsilon/10\) and by the histogram used in J §7 but **omitting every date of every slot**, including the templates and padding internal to the slots. The number of classes is at most
\[
 \exp\{O(m^{G_*+\eta}\log m+\log(1/\varepsilon))\}
\]
by J §7. Select a heaviest class C, and let \(\psi_C\) be its angular midpoint. This is a single class chosen before any changes. Round every \(K b_j/(2\pi)\) to a nearest integer residue \(a_j\). Round the two desired shifts \(\theta_i-\psi_C\) to the same mesh. By §2 the resulting pair of residues is the sum of exactly r menu entries, choosing a common \(\mathbf j\) and independent \(\mathbf u,\mathbf v\). The total rounding error per coordinate is at most \((r+1)\pi/K=o(\varepsilon)\). By (R4), for **every** ordered pair \(x,y\in C\), both final angles of
\[
            (x[\mathbf j,\mathbf u],y[\mathbf j,\mathbf v])
\]
are within \(\varepsilon\) of their requested centers. Only this one fixed triple of menu and pattern choices is needed.

We spell out why the same pairs retain both geometric conclusions.

1. On the exterior of the slots, word replacements move the unswitched positions by \(O(5^{-M})\), and the true switches change them by \(O(e^{-c'M})\), uniformly \(o(\delta)\). Thus the initial equal exterior histograms give a within-cell matching there. Within each slot the two unswitched codes agree on all its dates and well beyond its ends through the prescribed exterior collars. Hence all corresponding unswitched positions there are \(o(\delta)\) apart. Match all nonauxiliary dates within each slot identically, except for the designated relay nodes. In its auxiliary interval B from P §D, equal switch choices use direct corresponding matches and identical node matches; unequal choices use P's relay in the orientation from the unswitched side to the switched side. The true shifts from other slots are exponentially small there. Every removed date is used exactly once.
2. For the selected fixed menu, the main catalogue **including each slot's short templates** is exactly of J's form, with the interposed long auxiliary intervals treated as in P §D. The links and discriminators outside those intervals have their original slack; the only changes from the corresponding unswitched codes are exponentially small there. The copied short words and constant-pad dates are pinned by the same links, and every auxiliary date on each side hits its switched or unswitched endpoint in the opposite list. The free interiors still satisfy the heavy-center avoidance prescription. Therefore J's pinning argument and expansivity give singleton fibres among all physical roots. No alternative root is assumed to share any word constraint.

By (R2), (R5), the class count and the bounded multiplicity in each coordinate, the product mass of the final pairs is at least
\[
 \exp\{-O(m^{G_*+\eta}\log m+\log(1/\varepsilon)+rW)\}
             \ \ge\ \exp(-m^{G_*+2\eta})
\]
eventually. The exponentially small final mass of imprimitive and same-orbit pairs may be removed. With arbitrarily small \(\eta\) and J1's upper bound this proves (R1). Neither the astronomical size of the formal library nor the determination of exact phases is being charged as computationally efficient.
