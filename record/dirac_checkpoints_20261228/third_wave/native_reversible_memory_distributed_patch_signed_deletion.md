# Reversible-memory exact signed deletion with many distributed short patches

**Candidate BGS-TRACE-2019.** The theorem concerns the original signed raw chronological trace with an explicit distributed word restriction. The readout is a reversible, finite register used to label terms of that exact trace; it is not an intervention in the physical dynamics. Unlike estimating a fixed low-degree graph of two exterior words, this allows an actual global occupation constraint with enormous permutation degree and adaptive calendar choices from stored exterior labels. Neither the unmarked trace nor its sign compensation follows.

## 1. Physical setup and matched-patch register conditions

In the notation of [TRACE-2007](native_blind_interval_signed_raw_graph_phase_loss.md), take the literal native map at $N=41^n$, $H$ its physical traceless HS space, $D=N^2-1$, $Q=\operatorname{Ad} U_N|_H$, and $P_x$ its projectors onto full offsets $x\bmod N$. Fold **two consecutive aligned arcs** of length $d$ of one chronological trace of length $m=2d+b_1+b_2$, with unmeasured free seams $b_1,b_2\ge0$. At each folded date the two full labels are $(x_t,y_t)$. On $\mathscr H=H\otimes H$ put $V=Q\otimes Q$, $J_{xy}=P_x\otimes P_y$ and
\[
 R_\alpha=\sum_{x-y=\alpha\bmod M}J_{xy}.
\]
Here $M=N$, or $M=41^{\lceil(\log N)^\gamma/\log41\rceil}$ with fixed $1/2<\gamma<1$ and $N$ sufficiently large. The mixed-sign three-column gap [TRACE-1964](native_uniform_mixed_sign_affine_collective_calendar_gap.md), [TRACE-2002](native_explicit_stretched_log_signed_row_raw_congruence_deletion.md), and the nested-refinement estimate of TRACE-2007 give
\[
 \left\|E_hV\cdots E_1V\right\|\le
 \epsilon_h=(1-\delta_N/6)^{\lfloor(h-1)/2\rfloor},\quad
 \delta_N=c/\log^2N\ (M=N),\quad
 \delta_N=cM^{-10}\ \text{otherwise},                                  \tag{1}
\]
for $h\ge3$ whenever each $E_t$ is a sum of the $J_{xy}$ under one prescribed $R_{\alpha_t}$. Take $c>0$ small enough, once. This is the row with physical signs $(+,-)$ but both shores evolve by $Q$, so on the traceless pair the sign classes are singletons and have no protected permutation.

Choose disjoint nonempty patches $I_1,\ldots,I_B$ of consecutive folded dates, of lengths $h_j\ge3$. At *every* date, including unobserved ones, carry a classical register with arbitrary finite state space $\mathcal K$ and fixed starting state $u_0$. An update $W_{t;xy}$ is a permutation on its basis (optionally with unit-modulus basis phases, in which case those phases are part of the specified score). It may change arbitrarily with the folded date and current pair; it may implement any reversible state-dependent function on that register. Thus its coherent controlled version
\[
 W_t=\sum_{x,y}J_{xy}\otimes W_{t;xy}
\]
is unitary on $\mathscr H\otimes\ell^2(\mathcal K)$. This register order is folded chronological time, not an assertion that the second arc is observed physically before the first ends.

For each patch $I_j$ fix a partition of the register basis into nonempty sectors $\mathcal K_{j,\eta}$, with projections $\Pi_{j,\eta}$. They can be different partitions in different patches. The following two conditions apply *only to accepted pairs* in each patch, not to ordinary unobserved updates:

* At $t\in I_j$, sector $\eta$ has a prescribed accept set $A_{t,j,\eta}$ of pairs $(x,y)$ with $x-y\equiv\alpha_{t,j,\eta}\pmod M$, possibly a smaller subset; put $E_{t,j,\eta}=\sum_{(x,y)\in A_{t,j,\eta}}J_{xy}$. The pair is accepted based on the register sector **before** its current update.
* For every accepted pair in that sector, the restriction of $W_{t;xy}$ to the whole sector is the **same** sector-preserving monomial unitary $L_{t,j,\eta}$. In particular, two different accepted pairs cannot drive different changes or different phases of the register within that sector on this date. If there are no accepted pairs we may choose $L$ arbitrarily. Sector-preserving common changes are allowed; identity is sufficient.

A patch succeeds if every date of that patch is accepted according to its actual register path. On a successful patch the sector is frozen, though the register may move within it according to the predetermined $L_{t,j,\eta}$. The initial sector of each new patch can be chosen by an arbitrary reversible record of previous exterior paths and previous unsuccessful patches. There is no independence between successes, and an unselected patch can update the register on all its labels. This differs from allowing an oracle to choose its current target after seeing the current pair, or allowing different successful pairs to imprint distinguishable history in the register inside a tested patch.

Let $F(z)$ be the set of successful patches of the complete pair word $z=((x_t,y_t))_{t=1}^d$, and $u(z)$ its final register state. The original signed amplitude on $H$ at this word will be denoted $a(z)$, including any optional prescribed unit-modulus register phase. Its only physical operator is the one cyclic chronological product (not a product of two traces), with the original free seams. For $1\le k\le B$ define the vector of final state scores after exactly the indicated Boolean threshold (each eligible word counted once)
\[
 \mathbf a_k(u)=\sum_{z:\ |F(z)|\ge k,\ u(z)=u}a(z).
\]
Its components are complex amplitudes, not positive probabilities.

## 2. Memory-uniform theorem, exact threshold and global trace closure

One has the simultaneous bound
\[
 \boxed{
 \|\mathbf a_k\|_{\ell^2(\mathcal K)}
 \le D^2
   \sum_{j=k}^B\binom{j-1}{k-1}
            \sum_{\substack{T\subset\{1,\ldots,B\}\\ |T|=j}}\prod_{i\in T}\epsilon_{h_i}.
 }                                                                        \tag{2}
\]
In particular, writing $\epsilon=\max_i\epsilon_{h_i}$,
\[
 \|\mathbf a_k\|_2
 \le D^2\binom{B}{k}\epsilon^k(1+\epsilon)^{B-k}.                         \tag{3}
\]
A specified final classical state, for instance a group return state, costs no register factor; more generally any complex final readout $f(u)$ is allowed with upper bound $\|f\|_{\ell^2}$ times the right side. Arbitrary unions of register states are not assigned norm one: choosing $s$ final states costs at most $\sqrt{s}$ by this estimate. A special Fourier improvement for additive histories, discussed below, does not require the square root of that number.

Here is the operator proof. For a fixed subset $T$ of patches force exactly the patches in $T$ to succeed in the sense that all their success predicates hold; leave every other date unrestricted (do not force the other patches to fail). On a selected date put
\[
 S_t=\sum_\eta E_{t,j,\eta}\otimes\Pi_{j,\eta};
\]
otherwise put $S_t=I$. Exact additional fixed coordinate predicates can be inserted at any date by replacing $S_t$ with its intersection with their coordinate projection tensored with identity. Every factor $W_t S_t(V\otimes I)$ has norm at most one. A selected patch is a contiguous product of such factors, and, by the success-neutrality assumption, on its sector $\eta$ the product is exactly the tensor product of its physical transfer $E_{t+h-1,j,\eta}V\cdots E_{t,j,\eta}V$ and $L_{t+h-1,j,\eta}\cdots L_{t,j,\eta}$. Different sectors remain orthogonal and do not mix throughout this product. Thus that whole patch has norm at most $\epsilon_{h_j}$ by (1), with the same bound after additional coordinate intersection. No estimate for a memory-dimension enlarged native dynamical system is used. Because the patches are disjoint, the total lifted transfer $X_T$ satisfies $\|X_T\|\le\prod_{i\in T}\epsilon_{h_i}$.

The original one-copy closure is the exact swap contraction: there is a fixed unitary $C=\mathrm{Swap}(Q^{b_1}\otimes Q^{b_2})$ in the folded physical space, with the appropriate cyclic order, such that $a(z)$ is the trace of $C$ against the two-shore chronology product for the full labels of $z$, multiplied by any specified register phase. In a physical orthonormal basis $e_\ell$ of $\mathscr H$ define its vector-valued partial trace acting on the fixed memory input by
\[
 \mathbf c_T=\sum_{\ell=1}^{D^2}
   (\langle e_\ell|\otimes I)(C\otimes I)X_T(e_\ell\otimes|u_0\rangle).
\]
Expanding each physical $J_{xy}$ in the chronology and using that each monomial update has a unique basis destination shows that $\mathbf c_T(u)$ equals the original sum of $a(z)$ over words ending at $u$ whose successes include $T$. Unobserved labels were summed once, not as probabilities of record observations. Each summand in the partial trace vector has norm at most $\|X_T\|$, giving $\|\mathbf c_T\|_2\le D^2\prod_{i\in T}\epsilon_{h_i}$ independently of the size of the register.

The following threshold identity is an equality on each original path with its full register evolution:
\[
 {\bf1}_{|F|\ge k}=\sum_{j=k}^B(-1)^{j-k}\binom{j-1}{k-1}
       \sum_{|T|=j}{\bf1}_{T\subset F}.                                  \tag{4}
\]
If $|F|<k$ both sides vanish. Otherwise put $f=|F|$, so the right side is
$\sum_{j=k}^f(-1)^{j-k}\binom fj\binom{j-1}{k-1}$.
Using $\binom{j-1}{k-1}=\frac{k}{j}\binom jk$, the latter equals
$k\binom fk\int_0^1 x^{k-1}(1-x)^{f-k}\,dx=1$, where the integral evaluates by repeated elementary integration by parts. The same deterministic register path applies to each term, because stopping the sum when a predicate fails does not modify the ordinary update rule. Taking the vector sum of $\mathbf c_T$ with the coefficients in (4), followed by the triangle inequality, proves (2). For (3) use $\binom{j-1}{k-1}\le\binom jk$ and $\binom Bj\binom jk=\binom Bk\binom{B-k}{j-k}$.

This proof works unchanged for every specified subset of the full block nonzero and sign-distinct events. To select both full words nonzero and distinct up to sign, apply the exact 16-term inclusion--exclusion on four entirety-of-word exclusions (first zero, second zero, equality, negative equality). Each intersection inserts fixed coordinate projections at every folded date, so the selected-patch transfer stays within (1). The bound incurs at most factor 16. The scalar invariant line of the full End trace is supported only on the unique full identically zero record (including free seams). It is therefore absent after this exact selection. Without this selection its contribution must not be silently deleted.

For a fixed $0<\beta\le1$, choose $h_j$ all at least $h=\lceil C_\beta/\delta_N\rceil$ with $C_\beta$ sufficiently large depending only on $\beta$. Then $\epsilon\le2^{-4/\beta}$ for sufficiently large $N$. With $k=\lceil\beta B\rceil$ the factor in (3) is at most $2^B 2^{-4B}(1+\epsilon)^B\le2^{-2B}$. In particular along a positive compact Heisenberg band with $d\asymp N$ one can place $B\asymp d\delta_N$ disjoint length-$h$ patches, so all these bounded-norm signed scores are superpolynomially small. At full resolution the tested patch length is $O_\beta(\log^2N)$, not $\gg\log^3N$. Arbitrarily many defects, no intervening matched stretch, and no single longer run are all permitted. At stretched-log resolution the length budget is $O_\beta(M^{10})=N^{o(1)}$. This is an exact once-counted threshold on many *prescribed disjoint* patches; arbitrary overlapping placements or union over all possible layouts need additional work.

## 3. Global occupation relation and eliminating register-dependent Fourier costs

As a concrete large-degree application, use fixed pair predicates and a pure additive history, taking the starting register state $u_0=0$ in the finite abelian group
\[
 G=(\mathbb Z/(2d+1)\mathbb Z)^M.
\]
At each folded date both labels are reduced modulo $M$, possibly with arbitrary deterministic time-dependent common permutations $\pi_t$ of that alphabet, and set
\[
 W_{t;xy} |u\rangle
   =|u+e_{\pi_t(x\bmod M)}-e_{\pi_t(y\bmod M)}\rangle .
\]
On zero-difference accepted pairs this update is the identity. Take all selected-patch target residues zero and allow any further fixed coordinate refinements. Choose the entire group as the one sector; no adaptive choice of the targets based on the group state is made in this example. The signed score at final state zero is exactly the one native raw signed subtotal whose two **time-relabelled** reduced half-word histograms (the records $\pi_t(x_t\bmod M)$ and $\pi_t(y_t\bmod M)$) coincide, **and** at least $k$ disjoint designated patches succeed. For $\pi_t$ the identity or one fixed common permutation this is exactly ordinary reduced histogram equality; for varying permutations it is a different, explicitly recoded occupation constraint. Indeed every count difference lies in $[-d,d]$, so group equality is ordinary histogram equality, not merely an unresolved concentration modulo some smaller base. The use of reduced records retains every full-residue lift satisfying that equality and every chronological phase of the original path. Histograms with repeated values allow entire permutation families of exterior words; the earlier bounded-Schur-degree criterion of TRACE-2007 alone does not give a dimension-free estimate for this relation. A nonzero group target costs exactly the same bound. At full resolution one may additionally impose the preceding sign-distinct exclusion.

The vector estimate proves simultaneous $\ell^2$ deletion on all histogram differences. It is also possible here to test the signed score with arbitrary functions $f:G\to\mathbb C$ of small normalized Fourier-Wiener norm, even though their support may be the entire register. For each character $\chi$ the scalar insertion at folded date $t$ is $\chi(e_{\pi_t(x\bmod M)}-e_{\pi_t(y\bmod M)})$, a unitary diagonal modification of the unrestricted physical step and exactly one on accepted pairs. As the success masks are fixed independently of the group register, the selected patches still factor as in (1). On summing the original threshold by (4) it follows that every signed character score is bounded by the right side of (2) (or (3)). For
$\widehat f(\chi)=|G|^{-1}\sum_{u\in G}f(u)\overline{\chi(u)}$ and $f=\sum_\chi\widehat f(\chi)\chi$ this gives
\[
 \left|\sum_u f(u)\mathbf a_k(u)\right|
 \le \left(\sum_\chi|\widehat f(\chi)|\right)
     D^2\binom Bk\epsilon^k(1+\epsilon)^{B-k}.                          \tag{5}
\]
Exactly the same argument applies to an arbitrary finite abelian register with increments depending deterministically on the current two labels, provided the increment is constant over all accepted pairs at each date. For example its target can be equality of any selected joint low-dimensional linear functions of the two occupation vectors. The indicator of a single group target has Fourier-Wiener norm one; the indicator of any coset of a subgroup also has Fourier-Wiener norm one, by the annihilator character sum. The constant function one likewise has norm one in (5), not in counting $\ell^2$. No selected patch may make its masks depend on the histogram state in this Fourier argument. Memory-dependent predictors of §1 remain valid for (2) but need not have this Fourier property.

## 4. A sharp logical obstruction to unrestricted successful recording

Neutrality on accepted labels is not merely cosmetic in deriving (1) on an enlarged register. Even scalar label-dependent phases at the successful dates can undo a triple gap that comes from interference. Here is a finite abstract example of the underlying projection-unitary geometry (not a counterexample to the native theorem under its stated restrictions). In three dimensions with basis $e_1,e_2,e_3$ let $R$ be the plane spanned by $e_1,e_2$, and write $u=(e_1+e_2)/\sqrt2$, $v=(e_1-e_2)/\sqrt2$. Take the real unitary $U$ which cyclically maps $v\mapsto u$, $u\mapsto e_3$, $e_3\mapsto v$. Then $RUR=|u\rangle\langle v|$ has norm one but $(RUR)^2=0$, so $RURUR=0$. Insert the diagonal label phase $D_0=\operatorname{diag}(1,-1,1)$ at each successfully retained output. Now $D_0RUR=|v\rangle\langle v|$ and its arbitrary positive powers have norm one. The support predicate is unchanged. Therefore a triple-gap input alone cannot cover even arbitrary phase updates on accepted labels. Similarly one cannot choose a target after the current pair has updated the register, then label every pair successful. A coherent quantum register with general superpositions cannot automatically identify success as a Boolean path event either; the deterministic monomial-path condition was used in (4).

Finally, an $\ell^2$ vector bound does not give an $\ell^1$ bound on a huge register: even a uniform vector with counting $\ell^2$ norm one can have total coordinate sum $\sqrt{|\mathcal K|}$. Arbitrary terminal nonlinear masks of huge support are not granted the Wiener bound (5). The actual dense occupation relinking complement *without* the distributed short-match condition, the full unmarked signed scalar, its $-4/3$ compensation, and the original universality problem remain open.

**Dependencies and verification scope.** Main analytic inputs TRACE-1964, TRACE-2002 and the nested/refined folding kernel TRACE-2007. Compare their existing soft-Hamming calendar deletion with the new register-neutral high-entropy global relation and exact many-short-patch threshold. The new argument attaches a finite operator and Boolean kernel without introducing a physical noise source. Finite tests must independently enumerate full chronological words and deterministic register histories versus the folded marginal vectors, verify the threshold coefficient, neutrality and obstruction, and test finite algebra in Lean. The finite controls alone cannot prove the maintained native gaps or the asymptotic theorem.
