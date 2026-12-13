# Near-synchronized chord histories in the unmodified fourth moment

12 December 2026. Working proof for independent review. Use G = **raw_uniform_chord_gap** (G1), and write \(Q={\rm Ad}(U_N)\) in its full centered Weyl basis, \({\cal P}_{r,s}=|Q_{r,s}|^2\). The phase convention of individual basis vectors is immaterial. The following statements use the **original unmasked unitary, zero character and fixed literal kick**. There is no integration over Weyl labels, over time or over the map. This is a selected-sector theorem in its exact unweighted fourth moment, not a theorem about all sectors.

## Y1. Laws

Put \(D_N=(\mathbb Z/N)^2\setminus\{0\},\ n=N^2-1\). A chord history is a cyclic word of length m in \(D_N\); roots are kept. Set
\[
       A(u)=\prod_{j\bmod m} Q_{u_{j+1},u_j},\qquad
       d_\ell(u,v)=\#\{j:u_j\ne v_{j+\ell}\},\quad d_*=\min_\ell d_\ell .
\]
Indeed \(Q\) splits exactly as 1 on the isolated zero and a unitary \(Q'\) on \(D_N\); mixed zero/nonzero loops have amplitude zero. Thus
\[
 |\operatorname{Tr}U_N^m|^4
  =\left|1+\sum_{u\in D_N^m}A(u)\right|^2,\qquad
 \sum_{u,v\in D_N^m} A(u)\overline{A(v)}
      =\big(|\operatorname{Tr}U_N^m|^2-1\big)^2 .
\]
Let \(m\asymp N\), N odd sufficiently large. There are fixed \(\epsilon,a,c>0\) such that uniformly in offsets and the indicated integer cutoffs,
\[
 \begin{split}
 \sum_{d_\ell(u,v)\le k} A(u)\overline{A(v)}
       &=1+O(e^{-cm}) &&(0\le k\le\epsilon m),\\
 \sum_{d_*(u,v)\le k} A(u)\overline{A(v)}
       &=m+O(e^{-cm}) &&(0\le k\le a m/\log N).                 \tag{Y1}
 \end{split}
\]
These formulas are on the **nonzero sector**. In the complete expansion including the all-zero loop pair their respective leading terms are 2 and \(1+m\), since this pair occurs once in either selection and a single zero loop against a nonzero loop cannot qualify. No multiplicity weighting over shifts is used in the second line.

The mismatch-positive subtotal in either line has signed size \(O(e^{-cm})\), by subtracting the \(k=0\) case. One may prescribe any set of positive mismatch counts within these ranges, at the cost of reducing c slightly by differencing and union over counts. The synchronized contribution at k=0 is not negligible. Neither assertion controls the complementary sector, which can be much larger.

## Y2. Exact equality patterns

On the space with basis \((r,s)\in D_N^2\), let \(T=Q'\otimes\overline{Q'}\), and J be the orthogonal projection onto indices \(r=s\). By unitarity \(u_*=n^{-1/2}\sum_r e_{(r,r)}\) is fixed by T and J. Both operators preserve its orthogonal complement. The compression JTJ in J's range is exactly the nonzero restriction of \({\cal P}\). Put \(\delta=1-c_G\in(0,1)\) for an upper bound from G1 on its norm on the complement of the uniform vector.

For an exact pattern of mismatches \(B\subset\mathbb Z/m\), its signed total is the trace of the cyclic product of \(T J_j\), where \(J_j=I-J\) on B and J elsewhere. This follows by inserting the basis, with the second loop first cyclically rotated by the chosen offset. The scalar line contributes one if B is empty and zero otherwise. On its complement the trace is at most
\[
        n^2\delta^{\#\{j:j,j+1\notin B\}} .                    \tag{Y2}
\]
In fact cyclically duplicate each projection at the seam \(J_j^2=J_j\); every \(J_{j+1}T J_j\) is a contraction and every JJ pair has norm \(\le\delta\). This also controls any subfamily with a fixed positive fraction of adjacent equalities and only \(e^{o(m)}\) possible patterns, for instance a positive fraction of equality dates and \(o(m)\) runs. The empty-pattern trace is more precisely \(1+O(n\delta^m)\), by \({\rm Tr}({\cal P}|_{D_N})^m\) interpreted as the trace of the mth power.

For \(|B|\le\epsilon m\) the exponent in (Y2) is \(\ge(1-2\epsilon)m\). Choose \(0<\epsilon<1/2\) with
\(H(\epsilon)<-(1-2\epsilon)\log\delta\), where \(H(x)=-x\log x-(1-x)\log(1-x)\). The standard binomial estimate gives the first line of (Y1).

## Y3. Absolute intersections and the cyclic union

Each nonzero column of \({\cal P}\) on \(D_N\) has squared norm \(\le n^{-1}+(1-n^{-1})\delta^2\), by splitting off the constant direction. Thus every entry there is at most \(\gamma=\sqrt{(1+\delta^2)/2}<1\) for \(n\ge2\). For every nonzero shift \(d\bmod m\),
\[
  \sum_{u:d_d(u,u)\le 2k} |A(u)|^2
       \le n\,\gamma^{m/2-2k}
                     \sum_{i\le 2k}\binom mi.                   \tag{Y3}
\]
To see this, first choose at most \(2k\) exceptional indices where the equalities \(u_j=u_{j+d}\) are not required. The undirected equality graph has at most \(\gcd(m,d)+2k\le m/2+2k\) components: deleting one edge increases the number of components by at most one. Generate \(u_0,\ldots,u_{m-1}\) in this order. Pay n for the initial choice. At each first visit to any further component, the transition probabilities sum to 1; otherwise a specified earlier letter must be repeated, costing at most \(\gamma\). The closing transition also costs at most \(\gamma\). Successive conditional mass bounds, without any assumption of independence of the forced values, give (Y3).

For \(\ell\ne\ell'\), the intersection \(d_\ell,d_{\ell'}\le k\) forces both individual words to have self-distance \(\le2k\) at offset \(\ell-\ell'\). For either fixed word there are at most
\(M_k=\sum_{i\le k}\binom mi n^i\)
possibilities for the other from the first alignment alone. Hence by \(2|A(u)A(v)|\le |A(u)|^2+|A(v)|^2\) the absolute mass of the intersection is bounded by \(M_k\) times the right side of (Y3). At \(k\le a m/\log N\) both binomial sums without \(n^i\) are \(e^{o(m)}\), and \(n^k\le e^{2am}\). Take \(0<a<-\frac14\log\gamma\); every intersection then costs \(O(e^{-cm})\) in **absolute** mass. The pointwise excess of the sum of indicators over the union indicator is at most the sum of the pairwise products of the indicators. Thus the sum of the m shifted first-line formulas differs from the union by \(O(m^2e^{-cm})\), proving the second line after reducing c. The proof covers repeated subperiods and highly overlapping paths without dividing by an assumed orbit size.

## Y4. Individual signed two-lag intersections admit a larger cutoff

For completeness each fixed pair \(\ell\ne\ell'\) has **signed** intersection \(O(e^{-cm})\) also for \(k\le\epsilon' m\) with sufficiently small fixed \(\epsilon'>0\). This conclusion alone does not control the full many-lag union. Expand the two cutoff indicators by their mismatch sets, using equality indicators \(e_{j,h}=\mathbf1_{u_j=v_{j+h}}\) on the complements and \(1-e_{j,h}\) on the mismatch sets. The number of signed terms is at most
\(\left(\sum_{i\le k}2^i\binom mi\right)^2\).
Every term requires only mandatory equalities, with at least \(m-k\) in each alignment.

Identify the letter variables imposed equal. Every class involved in any comparison has dates in **both** loops. The number v of these classes is \(\le m/2+2k\), because on the u dates the two alignments imply the self-shift equalities except at most \(2k\) dates, and each class meets u. Eliminate every unconstrained singleton path segment in each cycle exactly by matrix multiplication, leaving one factor \((Q')^l\) between successive constrained dates at distance l. Each of the two quotient cycles visits all v classes and thus contains a spanning tree of \(v-1\) edge occurrences (ignore directions, loops and repetitions when selecting it). At least \(m-2k\) uneliminated unit edges remain per cycle: only edges incident to an unconstrained date can be lost. Each unused such edge is bounded by \(\sqrt\gamma\), and every other unused edge by one. In total at least \(m-8k\) unit edges are unused. For the two trees use Cauchy–Schwarz on the assignments to all v classes. The squared tree weight on each side sums to n, by removing leaves and using bistochasticity of the squared entries of every unitary power, independent of directions. Thus each signed term costs at most \(n \gamma^{(m-8k)/2}\). Choose \(\epsilon'<1/8\) with
\(2(H(\epsilon')+\epsilon'\log2)<-\tfrac12(1-8\epsilon')\log\gamma\).
This proves the claim. Eliminating the singletons before taking absolute values is essential for this strengthened intersection estimate.
