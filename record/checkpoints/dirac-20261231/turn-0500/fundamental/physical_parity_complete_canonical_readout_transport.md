# The parity upgrade: the entire literal Heisenberg angular readout collapses on the 32-level certificate

Use the physical 32-level transport theorem's notation \(N=41^n\), \(T=5N/41\), \(r=(N-1)/2\), \(J\), \(s_1\le\cdots\le s_r\), \(\delta=T W_1(\mu_U,\mu_M)<d_n\). Its earlier geometry discards the possibility of one unmatched good label per bare tooth. On this *actual* model TRACE-807/2543 gives more: the bare multiset is a singleton plus eight copies of each whole clock of length \(5\cdot41^{j-1}\), \(1\le j\le n\), up to a common rotation. Consequently **all tooth multiplicities are even except one**. For every choice of the same normalized positive row weights, preserving the original shortest-edge greedy matching, this yields
\[
 \frac1r\sum_{j=1}^r s_j(J)<202d_n,\qquad
 \frac1r\sum_{j=1}^r s_j(J)^2<404 d_n .                      \tag{1}
\]
The first is a normalized nuclear bound for the **complete** square readout, not a trimmed submatrix claim. More precisely \(H=r-\lfloor 4Nd_n\rfloor>0.999r\) and
\[
 \frac1H\sum_{j=1}^H s_j(J)<186d_n,\quad
 \frac1r\sum_{j=1}^r s_j(J)^{-p}>.999(186d_n)^{-p}\quad(p>0).
 \tag{2}
\]
Thus at all 32 literal levels the normalized inverse **cubic** is \(>1.5\cdot10^{53}\), \(>7\cdot10^{26}\), \(>1.7\cdot10^5\) for \(n\le24,\ 25\le n\le29,\ 30\le n\le32\), respectively. These statements concern the normalized true projective angular Jacobian at the *specified* map, not an operator-norm bound, a sampler at late arbitrary powers, or an asymptotic sine theorem.

**Proof.** Choose an actual optimal matching of the \(N\) true labels to the \(N\) *counted* bare labels. Such a permutation exists because a doubly stochastic coupling is a convex combination of permutations; ties cause no difficulty. Write \(a_i\) for the displacement in turns of the true label \(i\) from its assigned, not necessarily nearest, bare tooth. Then \(\sum_i a_i=N\delta/T\). Call a label bad if \(a_i\ge1/(4T)\); their number is \(B\le4N\delta\). Run the physical greedy up to gap \(1/(2T)\) as before. Good labels on the same assigned tooth are mutually closer than \(1/(2T)\); good labels on different teeth are further apart than \(1/(2T)\). The latter follows since distinct bare teeth are at least \(1/T\) apart. Hence every accepted good--good edge lies within one assigned tooth.

Remove the \(B\) bad labels and the \(e\) good partners of accepted bad--good edges. The number of odd residual tooth multiplicities is at most \(1+B+e\), because deleting one label flips one parity. All accepted edges on these remaining good labels are internal to teeth. Maximality leaves at most one unmatched residual good label per tooth; it must then be an odd tooth. If \(u\) bad labels remain unmatched, \(e+u\le B\), so the total unmatched count is at most \(1+B+e+u\le1+2B\). Thus at most \(B\) columns of the final \(r\)-pair greedy lie after the threshold. For every pre-threshold edge of length \(\ell_{ij}\), the geometric inequality \(\ell_{ij}\le a_i+a_j\) from the transport theorem still holds **without** a nearest-tooth assignment: for different assigned teeth use \(a_i+a_j\ge1/T-\ell_{ij}\). Their total column norm is at most \(7\pi N^2\delta/(2T)\) as before. Each remaining column has norm at most two because each unit-circle pair difference has modulus at most two and the row weights are square-normalized. Hence the sum of *all* column norms is at most \((7\pi N^2/(2T)+8N)\delta\), bounding the entire nuclear norm. The sum of squared column norms is at most twice their sum, giving the second part of (1). For (2) restrict to any \(H\) pre-threshold columns and apply the same nuclear min--max estimate. Since \(N/r\le41/20\), \(T=5N/41,\ d_n<10^{-4}\), use \(\pi<22/7\) to get the constants 202 and 186 and \(H/r>.999\). Jensen proves the inverse bound; all three resulting rational cubic constants are verified separately.

**Direct all-singular-values bound at the earliest levels.** For \(1\le n\le24\) each and every true matched edge has chord length \(\le4N10^{-80}\). In this range the entire matrix admits
\[
 \left(\frac1r\sum_j s_j(J)^2\right)^{1/2}\le 7N^2\,10^{-80},
 \qquad \|J\|_{\rm op}\le 7\sqrt r\,N^2\,10^{-80}.
 \tag{3}
\]
In particular at \(N=41\) **all twenty** genuine, positive singular values lie below \(5.263\cdot10^{-76}\), and their normalized inverse cubic is greater than \(6\cdot10^{227}\). Equations (1) and (3) have different strengths over the finite range; neither implies smallness at arbitrary large \(n\).

Indeed the continuous path \(e^{itN10^{-80}A_N}M_N\), \(0\le t\le1\), is at operator distance \(\le R=2N10^{-80}\) from the bare normal unitary, since \(\|A_N\|<2\). All its eigenvalues lie in the radius-\(R\) chord disks about the bare teeth. Neighboring bare chord centers have spacing \(\ge4/T>4R\) throughout \(n\le24\), since \(N^2 10^{-80}<.003\) there. The spectral multiplicity in each separated disk is preserved by continuity of its Riesz projection (equivalently of the eigenvalue multiset); hence the original odd-one, even-elsewhere multiplicities persist after clustering. All within-tooth chords are \(\le2R\), while every inter-tooth chord is \(>2R\). Greedy must finish all internal pairs and leave only the one global singleton, so *every* final pair is internal. Each column norm is then at most \((7N/4)2R=7N^2 10^{-80}\), proving (3). Jensen on the mean square gives the explicit inverse-cubic bound. This requires actual multiplicity parity, not merely the set of occupied tooth locations.
