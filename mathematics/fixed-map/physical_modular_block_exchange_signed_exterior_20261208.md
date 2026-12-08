# Opposite signed block-exchange sectors outside the Weyl ramp

For the fixed kicked cat at odd dimension \(N\), this note constructs two classes of modular Weyl word pairs, each counted once, whose signed masses at every Heisenberg clock \(N<m<2N\) exceed \(\exp(bN^{1/4})\) in magnitude and have opposite signs. The two classes can be put in a prescribed part of the expansion whose **combined** signed mass is exponentially small. These are statements about subsums of an exact expansion, not about the size of the physical trace. They do not determine the full pair law.

## Assumptions and exact signed functional

Write \(K=\sum_{w\in G}\alpha_w W_w\), \(G=(\mathbb Z/N)^2\), \(p_w=|\alpha_w|^2\), \(F_w=W_w M\), and \(U=KM\). Unitarity gives \(\sum p_w=1\). This notation absorbs the fixed Weyl gauge into the coefficients. For an event \(E\) on two length-\(m\) words, let \(\nu(E)\) be its unnormalized signed contribution to \(|\operatorname{Tr}U^m|^2\). Thus each coefficient is \(\prod_t \alpha_{x_t}\overline{\alpha_{y_t}}\), multiplied by the product of the two bare word traces, the second conjugated. An event invariant under interchanging the words has real signed mass.

We use two inputs from the [physical full-deck Weyl estimate](physical_full_deck_weyl_matrix_20261208.md):
\[
 p_{\max}\le C_\tau N^{-c},\quad c=1/21;\qquad
 D=\sum_w p_w F_w\otimes\overline{F_w},\quad
 \|D^a-J\|\le q_\tau^a,\quad 0<q_\tau<1 .
\]
Here \(J\) is the rank-one orthogonal projection onto the normalized scalar matrix under vectorization. The estimates are uniform for all sufficiently large odd \(N\) at the literal fixed coupling. Let \(F_j\) be the event of at most \(\delta m\) unequal labels at ordinary relative shift \(j\), with \(\delta=\delta_\tau<1/88\) from the [modular near-match theorem](physical_weyl_dihedral_ramp_20261208.md), and \(F=\bigcup_j F_j\). That theorem gives \(\nu(F)=m+O_\tau(e^{-a_\tau m})\); its one-root version holds with an arbitrary bounded test on the exact binary match pattern supported in the same Hamming ball.

## Theorem

There are constants \(a,b>0\) such that, for every sufficiently large odd \(N\) and every \(N<m<2N\):

1. **Four blocks.** There is an explicit symmetric event \(H_4\subset F^c\) with \(\nu(H_4)=M_4/N^2+o(1)\), where \(M_4=\Theta_\tau(m^5)\). Its complement in \(F^c\) has signed mass \(-M_4/N^2+O(N^2)\).
2. **Localized growing family.** There is a specified integer \(P=(.97+o(1))m\). Let \(B=\{x_t=y_t:0\le t<P\}\), at one prescribed relative rooting. Then
\[
 |\nu(B\setminus F)|\le e^{-a m}.
\]
Inside \(B\setminus F\) there is an explicit symmetric event \(H\) such that
\[
  \nu(H)>\exp(bN^{1/4}),\qquad
  \nu\big((B\setminus F)\setminus H\big)<-\exp(bN^{1/4}).
\]
Constants and onset need not be numerically useful at \(\tau=10^{-80}\).

### The contraction for exchanging long blocks

For a clock permutation \(\psi\), put \(E_\psi=\{y_{\psi(t)}=x_t\ \forall t\}\). On this event the coefficient weights are \(\prod_t p_{x_t}\): the \(x_t\) can be drawn independently with law \(p\). In particular all absolute estimates below cost at most an additional \(N^2\) for the two bare traces. Suppose \(\psi\) rearranges \(h\) contiguous blocks but keeps the forward order within each. Recuts at independent input and output clocks are harmless by cyclicity. The independent random block unitaries \(V_i\), of lengths \(a_i\), have exact paired moments \(\mathbb E(V_i\otimes\overline V_i)=D^{a_i}\).

Write \(\sigma,\eta\) for cyclic successors of the block names in the two words. The joint trace is the trace of the tensor product of the \(h\) moment operators against the permutations connecting the two sets of trace indices in their prescribed cyclic orders. Replacing the moments by \(J\) costs at most \(hN^{2h}q_\tau^{\min a_i}\): permuting the wires is unitary, tensor products have norm at most one, and the total dimension is \(N^{2h}\). In indices, \(J_{(u,u'),(v,v')}=N^{-1}\delta_{u,u'}\delta_{v,v'}\). The free indices satisfy \(i_{\sigma(t)}=i_{\eta(t)}\) for each block \(t\), giving the formula
\[
 \nu(E_\psi)=N^{\#\mathrm{cycles}(\eta\sigma^{-1})-h}
                 +O\!\left(hN^{2h}q_\tau^{\min a_i}\right).             \tag{1}
\]
This is a contraction of the actual block moments. It assumes neither independence of the two words nor any Haar-distributed physical propagator.

### Four blocks and the cost of ambiguity

Choose an integer \(L>100/c\). Take the input cyclic order \(\sigma=(1234)\) and output cyclic order \(\eta=(1432)\). The quotient has two two-cycles, so the main term in (1) is \(N^{-2}\). For each of the first three lengths choose an independent multiple of \(L\) in \([m/4,m/4+m/64]\); the fourth length is the remainder and lies in \([13m/64,m/4]\). Independently choose input and output starts \(x_0,y_0\) in \(L\mathbb Z\cap[m/40,m/32]\). Start the input list at 1 and the output list at 3, so both *end* with 4. Every actual input and output cut is now an interior multiple of \(L\), at least \(L\) from either endpoint in the chart \([0,m]\), even if \(L\nmid m\). The possible off-grid length is traversed last.

The displacement \(\psi(t)-t\pmod m\) jumps at every input cut: no input adjacency is an output adjacency. Its jumps recover the lengths and the labeling up to four possible starts; the image of the start of the first output block then recovers \(y_0\). There are thus \(\Theta_L(m^5)\) distinct maps. Add their inverses and discard duplicates. The count \(M_4\) has the same order, and the union of their \(E_\psi\) is symmetric. Two distinct maps differ on at least \(L\) positions: their step functions are constant on the same refinement of an interior \(L\)-grid, with the wraparound interval also of length at least \(L\).

Under \(E_\psi\), a second exact relation \(E_\phi\) makes the independent letters constant on cycles of \(\psi^{-1}\phi\). A cycle of \(s\) costs \(\sum p_w^s\le p_{\max}^{s-1}\), giving
\[
 |\nu| (E_\psi\cap E_\phi)\le N^2 p_{\max}^{d_H(\psi,\phi)/2}.       \tag{2}
\]
Here \(|\nu|\) means total variation in the original word expansion. For near rather than exact agreement with a rotation \(R_j\), the non-loop equalities form a graph of maximum degree two, allowing parallel edges. Its paths with \(e\) edges have rank \(e\), its non-loop cycles rank \(e-1\ge e/2\). Omitting at most \(\delta m\) edges therefore leaves rank at least \((d_H(\psi,R_j)-\delta m)/2\). Since adjacent blocks have different offsets, no rotation agrees with \(\psi\) on more than two blocks, totaling at most \(17m/32\) positions. The same holds for inverses. Thus (2), and its deletion variant summed over at most \(m2^m\) choices, bound the absolute overlap with other permutations and with **actual accidental** near matches to \(F\), not just clock-level coincidences.

Eventually \(p_{\max}\le N^{-c/2}\). The sum of pairwise absolute overlaps in (2) is \(O(M_4^2 N^2N^{-cL/4})=o(1)\), while the cost of excluding \(F\) is \(O(M_4m N^22^m p_{\max}^{(15/32-\delta)m/2})=o(1)\). Pointwise, the excess of the sum of event indicators over the indicator of their union is bounded by the sum of their pairwise-intersection indicators. Applying (1) and this inequality gives \(\nu(H_4)=M_4/N^2+o(1)\) for \(H_4=(\bigcup E_\psi)\setminus F\). The first conclusion now follows from \(|\operatorname{Tr}U^m|^2\le N^2\) and the near-match theorem. In particular it says nothing about the sign of the **whole** \(F^c\).

### The localized region has an exponentially small net

Take \(k\) divisible by four, eventually a sufficiently small fixed multiple of \(N^{1/4}\) rounded down to a multiple of four. Set
\[
 L=\lceil 40(k+1)/c\rceil,\qquad
 r=L\lfloor .03m/L\rfloor,\qquad P=m-r .
\]
Here \(\nu(B)=\operatorname{Tr}[D^P\operatorname{Ad}(U^{m-P})]=1+O(N^2q_\tau^P)\). At shift zero the protected prefix simply restricts the allowed binary patterns in \(F_0\) and retains the all-match pattern, hence \(\nu(B\cap F_0)=1+O_\tau(e^{-a_\tau m})\).

For a nonzero shift \(j\), overlay its full matching with the \(P\) protected edges. After collapsing the full matching, the latter form \(P\) non-loop edges of a cyclic permutation, of rank at least \(P/2\). Removing up to \(\delta m\) edges of the full matching therefore leaves at most \(C=m-P/2+\delta m\) components on the original \(2m\) letters, including \(I\le 2\delta m\) singletons. Each singleton costs \(\sum\sqrt{p_w}\le N\); a non-singleton component of \(s\) vertices costs at most \(p_{\max}^{s/2-1}\). For any deletion set the resulting absolute weight is at most
\[
  N^2N^I p_{\max}^{m-C+I/2}
  \le N^2N^{\,2\delta m-c'P/2},\qquad c'<c,
\]
for all sufficiently large \(N\). Choose \(c'\) sufficiently close to \(1/21\): \(.97c/2>2/88\). The bound remains \(O(e^{-a'm\log N})\) after summing over \(m2^m\) shifts and deletion sets. This proves the claimed exponentially small signed net of \(B\setminus F\).

### The growing exchange family inside the protected region

Keep block 0, of length \(P\), common to both words at the beginning. On the remaining \(r\) clocks use \(k\) blocks. Take \(\sigma=(0,1,\dots,k)\); let \(\pi\) fix 0 and, in each consecutive group of four from 1 to \(k\), pair the first with the third and the second with the fourth. Then \(\eta=\sigma\pi\) is one cycle, traversed as \((0,1,4,3,2,5,8,7,6,\dots)\), and \(\eta\sigma^{-1}\) has one fixed point and \(k/2\) transpositions. The main term in (1) is \(N^{-k/2}\).

To choose the lengths, write
\[
 \ell=L\lfloor r/(kL)\rfloor,\qquad h_0=\lfloor r/(100kL)\rfloor.
\]
Let \(a_i=\ell+L v_i\), \(1\le i<k\), with integer \(v_i\in[-h_0,h_0]\); keep tuples with \(|\sum v_i|\le h_0\), and let \(a_k\) be the remainder. At least \(c_0(2h_0+1)^{k-1}/\sqrt k\) tuples survive. Indeed the sum of independent discrete uniforms is symmetric unimodal: convolving a symmetric unimodal mass \(p\) with the integer interval gives an adjacent difference on the positive side proportional to \(p(s+h_0+1)-p(s-h_0)\le0\). Chebyshev puts at least half the mass in \(|s|\le2h_0\sqrt k\); covering that interval by \(O(\sqrt k)\) translates of the central interval proves the bound. Since \(kL=o(r/k)\), all free lengths lie between \(.97r/k\) and \(1.03r/k\) for large \(N\).

The two words both start with block 0. Only its adjacency to 1 is shared. Thus the lengths are recovered from the jumps and the known end \(P\) of the common prefix. On the **free circle alone**, even its wraparound adjacency differs: the input ends at \(k\), the output at \(k-2\). Any offset occurs on at most \(k/2\) free blocks. In particular \(d_H(\psi,R_j)\ge .485r>.014m\) for all rotations, despite the long ordinary agreement. After adding inverses (and removing duplicates), any two distinct maps differ at \(\ge L\) clocks since all free lengths are multiples of \(L\), and every map is the identity on the common prefix. The number \(M\) of distinct maps satisfies
\[
 \frac{c_0(2h_0+1)^{k-1}}{k\sqrt k}\le M\le 2m^{k+1}.
\]
The extra factor \(k\) in the denominator is harmless. These conclusions also follow for the inverse family by reversing the roles of the two words.

Let \(H=(\bigcup_\psi E_\psi)\setminus F\), so \(H\subset B\setminus F\). Applying (1), (2) and the degree-two deletion estimate gives
\[
\begin{split}
 \big|\nu(H)-M N^{-k/2}\big|
 &\le M(k+1)N^{2k+2}q_\tau^{.97r/k}
       +M^2N^2N^{-cL/4} \\
 &\quad +M m2^mN^2 p_{\max}^{(.014-\delta)m/2}=o(1).
\end{split}
\]
The first term tends to zero because \(k^2\log N=o(N)\); the second because \(cL/4\ge10(k+1)\); the third because \(.014>1/88\) and \(k=o(N)\). With \(k=4\lfloor\varepsilon N^{1/4}/4\rfloor\) and a sufficiently small fixed \(\varepsilon>0\), we have \(2h_0+1\ge4\sqrt N\) throughout the band, eventually. Thus \(M N^{-k/2}\ge c_0 4^{k-1}/(\sqrt N\,k^{3/2})\), proving the positive lower bound. Conjugation symmetry makes the signed mass real. Subtracting from the exponentially small signed net on \(B\setminus F\) proves the negative bound, reducing \(b\) if necessary.

The negative subtotal is inferred by subtraction **inside a localized region with an independently controlled net**; it is not a term-by-term identification of negative phases. Nothing in this argument estimates the untreated words where the protected alignment is absent, nor the net at order \(N\) needed for the pair law.

### The cancellation within a fixed total Weyl charge

The localized conclusion still holds with the extra condition
\(\sum_{t=P}^{m-1}x_t=\sum_{t=P}^{m-1}y_t\) in \(G\).
Conjugate the kick on the free tail by the same discrete Weyl
\(W_h\) at every one of those clocks and average over \(h\in G\).
Character orthogonality imposes exactly this tail-charge condition on
the original signed expansion; it does not replace the target map by
a randomly perturbed map. The matched-label channel and the modulus
weights \(p_w\) are unchanged by this
conjugation. Thus the proof of \(\nu(B)=1+O(N^2q_\tau^P)\) and the
binary-pattern proof of \(\nu(B\cap F_0)=1+O(e^{-a m})\) apply
uniformly to the phase-modified coefficients. The absolute bounds
for \(B\cap F_j\) at nonzero shifts are also unchanged. Hence the
charge-neutral part of \(B\setminus F\) has net
\(O(e^{-a m})\). The positive event \(H\) belongs to this part
exactly because its exchanges permute only the free-tail letters.
Subtracting it shows that the negative event can be chosen **inside
the same charge-neutral part**. This additional restriction likewise
does not determine the unlocalized pair law.

The [finite block and wire replay](../../computations/verification/physical_modular_block_exchange_replay.py)
checks selected exact permutations and combinatorics. It does not
test the physical amplitude estimates or the asymptotic signed sums.
