# Negative signed interference of ramp size in the native recurrence-residual detector

**BGS-TRACE-473 (scoped).**

Use the unaveraged, unnormalized trace square of the [specified odd-dimensional native operator](fixed_map_path_model.md) at the literal \(\tau=10^{-80}\). On two rooted length-\(m\) cycles set \(d_i=x_i-y_i\bmod N\), \(r_i=d_{i-1}-6d_i+d_{i+1}\bmod N\) and \(|\cdot|_N\) the least absolute residue. The detector depends on the matched time origins; the site occupations \(n(x)\), \(n(y)\) have no time-origin dependence. For real bounded \(H(d)\), let \(Z(H)=\sum_{x,y}H(d)a(x)\overline{a(y)}\), and restrict the same physical summands by a subscript when indicated. The chosen \(H\)'s are real, even under \(d\mapsto-d\); their signed totals are real. No external phase average is in the defined observable.

1. Fix \(\delta=10^{-30}\), and let \(H_{\rm ext}=\mathbf1_{\{\sum_i|r_i|_N\ge \delta mN\}}\). Uniformly for growing odd \(N\) and \(m\to\infty\), including all true Heisenberg windows \(m\asymp N\),
\[
        Z(H_{\rm ext})=O(e^{-c mN}),\qquad
        Z_{\rm cyclic\ partners}(H_{\rm ext})=m-1+o(1),\qquad
        Z_{\rm not\ cyclic\ partners}(H_{\rm ext})=-(m-1)+o(1).                   \tag{1}
\]
Here a cyclic partner means \(y_i=x_{i+k}\) for at least one shift; numerical pairs are counted only once, including periodic words. This is a genuine extensive signed cancellation, not a bound on each off-diagonal path. The nonpartner family **can contain equal-occupation pairs**.
2. A related smoother detector separates **unequal occupations**, at polynomial clocks. Let \(m\to\infty\), \(m=o(N^{1/12})\). For definiteness take a continuous even periodic function \(0\le f\le1\), with \(f=1\) on \(\|u\|\le\delta\), \(f=0\) on \(\|u\|\ge2\delta\), and linear interpolation in between. Its Fourier series is absolutely summable (piecewise linear with finitely many derivative jumps). Let
\[
    k=\max\{1,\lfloor\sqrt{\min\{m,\max(0,\log(N/m^{12}))\}}\rfloor\},\qquad
    H=1-\prod_{i=0}^{k-1}f(r_i/N).                                                     \tag{2}
\]
Then the **actual** signed subtotals satisfy
\[
             Z(H)=o(1),\qquad Z_{n(x)=n(y)}(H)=m+o(m),\qquad
                            Z_{n(x)\ne n(y)}(H)=-m+o(m).                               \tag{3}
\]
In fact the first is \(O(e^{-c'N})\) for sufficiently large \(N\). Consequently \(|\operatorname{Tr}U^m|^2=Z(1-H)+o(1)\), whereas \(Z_{n(x)=n(y)}(1-H)=o(m)\). Any order-\(m\) native return in this window must therefore come, to leading order, from unequal occupations in the complementary detector \(1-H\). We do **not** prove that an order-\(m\) return exists. Nor does this imply any cancellation statement for all unequal occupations without the detector, or specifically for maximal simple-disjoint paths.

## Ward bounds, including the clock-uniform local version

Under the independent simultaneous translations \(x_i,y_i\mapsto x_i+4u_i,y_i+4u_i\) for all \(i\), the paired bare quadratic action changes by \(\sum_i u_i r_i\); the pure \(u\) quadratic terms cancel exactly. A symbol insertion of Weyl label \((l,k')\) on an edge \(i\to i+1\) adds frequencies \(4k'-3l\) at that edge's source and \(l\) at its target, up to reversing both signs for a conjugate edge. Their lifted absolute sum is at most 36 for the actual symbol. This follows from the native modular-midpoint calculation in the [common-translation proof](physical_native_common_dipole_ward_tail.md), not from an unverified ordinary-symbol approximation. In every fiber of a fixed vector \(d\), the common label variables run independently over all \(N^m\) choices. Hence each surviving Taylor term from all \(2m\) kicks has at least \(\lceil\sum_i|r_i|_N/36\rceil\) total insertions. With \(W=79/50\) the symbol Wiener bound, and \(\alpha=N\tau\), the total of the absolute **fiber sums** over \(\sum|r_i|_N\ge\delta mN\) is at most
\[
          N^m\sum_{j\ge\lceil\delta mN/36\rceil}(2mW|\alpha|)^j/j!.
\]
Each term has bare prefactor \(N^{-m}\); count all \(N^{2m}\) original pairs after the exact fiber vanishing. Since \(e(2mW|\alpha|)/(\delta mN/36)<10^{-46}\), the bound is \(e^{-c mN}\) for all sufficiently large odd \(N\), uniformly in \(m\). Constants may depend on the displayed fixed \(\delta,\tau\). This is an unrestricted-pair estimate; distinctness in the whole maximal sector is not invariant under these translations.

The local version is stronger than using this global tail for a single large residual. Prescribe any tuple \(b=(r_i)_{i\in I}\), and suppose some named \(i\in I\) has \(|b_i|_N\ge\delta N\). At \(m\ge5\) keep every edge of both matrix products at its exact physical kick **except** the two edges incident to time \(i\) in each product; expand those four kicks in a separate real parameter at zero. In the site expansion, translating only \(x_i,y_i\) together by \(4u\) leaves every \(d_j\), all other edges, and this bin unchanged. The two pairs of incident bare kernels contribute precisely \(u r_i\). Each of the four adjacent kick insertions can supply at most 36 in its one affected frequency. Thus all coefficients of degree below \(\lceil\delta N/36\rceil\) vanish. To bound remaining coefficients **without** \(N^m\), impose all the prescribed linear residuals by Fourier characters: each character of \(b\) becomes a product of time-dependent unitary diagonal twists at the native slots, with conjugate phases on the other cycle. The two ordinary traces have modulus at most \(N\) times the product of matrix norms; all unexpanded factors including physical kicks are unitary. By finite Fourier inversion and the multinomial theorem, each bin is therefore bounded in absolute value by
\[
            N^2\sum_{j\ge\lceil\delta N/36\rceil}(4W|\alpha|)^j/j!\le e^{-c_0 N},       \tag{4}
\]
for large \(N\), **independent of** \(I,b,m\). The proof is at the physical value of the four expanded factors; it does not switch the other factors off. For (2) a nonzero detector value needs at least one prescribed residual outside \(\|r_i/N\|\le\delta\). There are at most \(N^k\) bins and \(k\le1+\sqrt{\log N}\), so (4) proves \(|Z(H)|\le e^{-c'N}\).

## Positive rotations populate the discarded bins

Write \(P_{ab}=|U_{ab}|^2\). It is doubly stochastic, the [native one-step flatness](fixed_power_plane_comb_flatness.md) gives \(P_{ab}\le C_0/N\) with \(C_0=200^2\) for all large \(N\), and [position-chain mixing](position_chain_mixing.md) implies \(\operatorname{Tr}P^m=1+O(\rho^m)\) for \(m\ge2\) with \(\rho<1\) after allowing a constant. For the latter use \(P J=JP=J\) and uniformly bounded Frobenius norm of \(P-J\), so no factor of \(N\) is required. For \(s\ne0\bmod m\) the positive weight of the pair \(y_i=x_{i+s}\) is \(p(x)=\prod_iP_{x_i,x_{i+1}}\). At every center \(i\) the quantity
\[
 r_i=x_{i-1}-6x_i+x_{i+1}-x_{i+s-1}+6x_{i+s}-x_{i+s+1}
\]
has coefficient \(+1\) at a single slot \(z_i\): use \(i-1\) unless \(s=-1,-2\), when use \(i+1\). This is valid for \(m\ge5\), including small-lag overlaps. Enlarge the support to \(J_i=i+\{-2,\ldots,2\}\cup(i+s+\{-1,0,1\})\). The difference set of this fixed shape is contained in \([-4,4]\cup(s+[-3,3])\cup(-s+[-3,3])\), so any selection of \(l\) centers admits at least \(l/23\) with pairwise disjoint \(J_i\)'s. In particular their chosen \(z_i\)'s are nonadjacent, no incident edges are shared, and none enters any other selected residual.

For any such disjoint selected centers, the positive weight of all \(|r_i|_N\le2\delta N\) is at most \(q_N^{\#I}\), \(q_N=C_0^2(4\delta+1/N)\). Indeed after conditioning on the other slot values each \(z_i\) has at most \(4\delta N+1\) possibilities. Its two incident \(P\) factors sum over these possibilities to at most \(q_N/N\). Replace that pair by \(q_N J\), \(J_{ab}=1/N\), on the two newly neighboring labels. The reduced cyclic product has trace 1 after removing the factors \(q_N\): it contains a \(J\), and \(PJ=JP=J^2=J\). This proves the claimed bound without any lower bound on transition weights. For all sufficiently large \(N\), \(q_N\le2^{-60}\).

If \(H_{\rm ext}=0\), at least half the residuals obey this local inequality. Greedy selection yields at least \(m/46\) disjoint centers. A union bound over the at most \(2^m\) possible selections costs \(2^m q_N^{m/46}=O(e^{-c_1m})\). Thus every nontrivial positive rotation contributes \(\operatorname{Tr}P^m+O(e^{-c_1m})\) in the extensive high detector. Shift zero contributes exactly zero. The overcount from nontrivial stabilizers in once-counting rotations is at most \(m^2 C_0^m N^{-m/2}\): a proper period divides \(m\) with length at most \(m/2\), leaving at most \(mN^{m/2}\) words, each positive weight at most \((C_0/N)^m\), with an overcount at most \(m\). This proves (1), including its additive \(o(1)\). For (2), a missed positive mass is bounded by the mass with all of the first \(k\) residuals in \(\|r_i\|_N\le2\delta N\); a fixed disjoint subset bounds it by \(q_N^{k/23}=o(1)\) per nontrivial rotation. No union bound is needed there.

## Temporal twists in the genuine equal-occupation estimate

For a time frequency vector \(\theta\in(\mathbb Z/N)^m\), let \(T_n(\theta)=\sum_{x:n(x)=n}a(x)e_N(\sum_i\theta_ix_i)\). Then the \(\theta\)-twisted once-counted equal-occupation subtotal is \(\sum_n|T_n(\theta)|^2\). Its factorially weighted version \(G_\theta=\sum_n(\prod n_z!)|T_n(\theta)|^2\) differs by at most the positive repeated-pair marker \(R_\theta=\sum_n(\prod n_z!)\sum_z\binom{n_z}2|T_n(\theta)|^2\). This positivity is why one first treats matching Fourier characters, and not an arbitrary time-dependent path cutoff as if it were positive in these diagrams.

Uniformly in \(\theta\), the [verified twelve-color estimates](physical_native_first_unequal_shell.md) (their equation (4) and its proof), derived by the [native exclusive-edge saddle](physical_native_equal_occupation_ramp.md), give
\[
 \left|\sum_n|T_n(\theta)|^2-
       \sum_{s\bmod m}\sum_x p(x)e_N\!\left(\sum_i\theta_i(x_i-x_{i+s})\right)\right|
           \le C m\bigl((Cm)^{12}/N+\rho_1^{m-2}\bigr)                                \tag{5}
\]
when \((Cm)^{12}/N\le1/2\), for a fixed \(0<\rho_1<1\). Here is why the extension to *different* time twists has the same constants. Expanding \(G_\theta\) over labeled matching permutations and \(R_\theta\) over a permutation with a forced equality gives exactly the same geometry and factorial multiplicities as the cited proof. In an induced unmatched-edge integration each extra character after relabeling is a linear function of the selected grid variables with arbitrary finite frequencies: in the Poisson estimate this changes only its linear modulation, not its stationary Hessian, stationary-center counts or uniform Gaussian bounds. All other characters have absolute value 1 in the exterior common-corridor bounds. Thus summing positive-defect permutations costs at most \(O(m(Cm)^{12}/N)\), and \(R_\theta\le C(Cm)^7/N\), just as for (4) of the cited proof. For the zero-defect reversed permutations insert diagonal unitary phases between the \(m\) copies of the [actual reversal contraction](physical_reverse_coordinate_copy_gap.md) \(B_{ab}=U_{ab}\overline{U_{ba}}\). With two factors in Hilbert–Schmidt norm and all the rest in operator norm the trace is at most \(\|B\|_F^2\|B\|^{m-2}\) per permutation, unaffected by any intermediate phase and exponentially small at the fixed kick. Zero-defect forward permutations are exactly the explicitly retained positive-rotation sum with its twists. This proves (5); it does not claim that a general rough cutoff is uniform in the same bound.

The Fourier series of \(f\) in (2) has \(\ell^1\) norm \(A<\infty\), independent of \(N,m\). Every character of \(r_i\) is a character of the vector \(d\); the discrete sampled \(H\) therefore has an absolutely summable character representation on \(d\) with total norm at most \(1+A^k\) (aliasing only reduces this upper bound). Apply (5) termwise. By the definition of \(k\), \((1+A^k)m^{12}/N\to0\) and \((1+A^k)\rho_1^{m-2}\to0\). The equal-occupation \(H\)-subtotal thus differs by \(o(m)\) from the sum of its weighted rotations, which the previous section proved is \(m+o(m)\). The almost-zero full subtotal from (4) now gives the negative unequal subtotal in (3). Finally the [unweighted equal-occupation ramp](physical_native_high_charge_fourier_power.md) is \(m+o(m)\) on the same polynomial window, proving the complementary low-detector statement. Nothing in this conclusion estimates that remaining unequal-occupation subtotal on its own.
