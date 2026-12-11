# The nontrivial native Heisenberg return requires many integer-force discrepancies larger than 20,000

**BGS-TRACE-478 (scoped).**

Fix the original odd-dimensional \(U_N\) at physical \(\tau=10^{-80}\), ordinary unnormalized trace. For paired rooted coordinate histories \(x,y\) of common length \(m\), put \(d_i=x_i-y_i\bmod N\), \(r_i=d_{i-1}-6d_i+d_{i+1}\bmod N\), and let \(|\cdot|_N\) mean centered absolute residue. The *displacement-word subtotal* \(Z(d)\) is the coherent sum at this **one prescribed full difference sequence**, over all actual common position labels. We sum absolute values of these subtotals below, not absolute values of individual native path products.

Set \(H=10,000\), \(B=2H=20,000\). For every fixed positive Heisenberg band \(0<a\le m/N\le b<\infty\), there are \(c,\eta>0\) and a large-\(N\) threshold, depending only on the indicated fixed inputs, such that
\[
 \sum_{\#\{i:|r_i|_N>B\}\le\eta m/\log N}
              |Z(d)-\mathbf1_{d\equiv0}|\le C e^{-cm}.                              \tag{1}
\]
In particular the entire sharp bounded-force box \(|r_i|_N\le20,000\) for all \(i\) has actual signed subtotal \(1+O(e^{-cm})\). This is not a one-trajectory statement: the allowed branching at each good clock can be as large as 40,001, and the result includes an extensive number of allowed nonzero integer forces. It is also not a result about an externally randomized ensemble or the bare matrix. The startup dimension is not numerically bounded. The comparison with a bare map is made on fixed *classical* compact compressions after taking a verified operator-norm semiclassical limit, not between \(U_N\) and \(M_N\) in operator norm as \(N\to\infty\).

Combine (1) with the [sharp all-site Ward estimate](physical_native_uniform_force_shadowing.md), for example with its allowed fixed macroscopic radius \(10^{-30}\). In the unmodified trace square the identity contributes \(1+o(1)\). Apart from errors tending to zero, every other contribution to the **sum** can be restricted simultaneously to
\[
      \max_i |r_i|_N\le10^{-30}N,\qquad
      \#\{i: |r_i|_N>20,000\}>\eta m/\log N .                                          \tag{2}
\]
This is a nontrivial necessary region for the remaining coherent mass, not control of its value or a claim that an order-\(m\) return exists. Applying (1) inside the outer cutoff is legitimate because it is an absolute sum over complete \(d\)-word subtotals. Intersecting with an arbitrary individual-path or occupancy mark is **not** authorized by (1).

## Offset blocks and the exact universal line

Let \(T=\operatorname{Ad}(U_N)\) on Hilbert–Schmidt matrices and write \(P_c\) for the orthogonal projection onto the coordinate offset \(c\), i.e. units \(|j\rangle\langle j+c|\). Let \(B_N(c',c)=P_{c'}TP_c\) viewed as an \(N\)-square matrix between the offset fibers. The product trace on a prescribed cyclic offset word is exactly \(Z(d)\), with \(c=-d\) in this convention; time direction and sign do not affect any of the symmetric bounds below. The normalized identity vector \(u\) lies entirely in fiber 0. Both \(T\) and \(T^*\) fix it, and every \(P_c\) preserves \(\mathbb C u\) and its orthogonal complement. Writing \(\widetilde B_N\) for the compressions to this latter global reducing space (only in offset 0 does the fiber lose one dimension), the cyclic trace of its blocks is exactly \(Z(d)-\mathbf1_{d\equiv0}\). This subtraction remains exact in finite dimension, not just at leading order. In particular \(Z(0)=\operatorname{Tr}P^m\) for the positive native transition matrix \(P_{xy}=|U_{xy}|^2\).

All the blocks are contractions, and the actual [uniform two-offset bound](physical_sparse_displacement_clock_words.md) gives
\[
       \|B_N(c',c)\|\le C(1+\max(|c|_N,|c'|_N))^{-1/100} .                             \tag{3}
\]
The constant may be large at fixed \(\tau\). This rate alone, or a gap for one repeated offset, does not dominate the bounded branching near zero. We supply that step next.

## Why every sufficiently long bounded-offset block is small on the trace-zero sector

For each pair of **fixed integers** \(c',c\), the standard step-function isometries of the offset fibers have the following operator-norm limit:
\[
             B_N(c',c)\longrightarrow K^\tau_{c'c}=i_{c'}^*C_G i_c,\qquad
             (i_c f)(q,p)=f(q)e^{2\pi i c p},\quad C_G F=F\circ G .                     \tag{4}
\]
We spell out the two-offset extension of [the established one-offset proof, §§A5–A6](all_coordinate_translation.md#a5-fixed-c-operator-norm-limit-including-possible-escaping-aliases). Use the same native finite four-branch expansion for the two factors, with output translated by \(c'/N\), input by \(c/N\). For unequal branches, their normalized phases converge to the nonzero mixed phase difference at zero displacement; §1 of the [two-offset proof](physical_sparse_displacement_clock_words.md) gives vanishing operator norm, including possible escaping grid aliases. For equal branches the phase difference multiplied by \(N\) converges uniformly to \(-c'\partial_x S_j-c\partial_y S_j\) with error \(O_{c,c'}(1/N)\), by Taylor expansion on the same lifted chart, and leading amplitudes converge to \(|a_{j,0}|^2\). Their sampled integral kernels therefore converge in Hilbert–Schmidt norm as in §A5, giving compact operator-norm convergence of the whole block. To identify the limit, use a smooth test \(i_{c'}f\) on the left and \(i_c g\) on the right in §A6's normalized-Hilbert–Schmidt one-step Egorov pairing. The fixed ordinary-half-shift Weyl midpoint samples converge to the original functions in their respective fibers. Smooth functions are dense. This proves (4), not just matrix-element convergence. On \(|c|,|c'|\le H\) there are finitely many pairs, so convergence is uniform on this fixed list, with no claimed practical rate. The constant vector is exactly preserved by the fixed step embedding in offset 0, so convergence also holds for the trace-zero compressions.

Next compare the **classical** \(G=S\circ\Phi_g^{\tau/(2\pi)}\), \(S=\left(\begin{smallmatrix}3&4\\2&3\end{smallmatrix}\right)\), with \(S\) itself. The [native bounds](fixed_map_path_model.md) \(\|X_g\|\le400,\ \|DX_g\|\le3000\) and \(\|S\|<7\) give lifted \(\|G-S\|_\infty<500|\tau|\), \(\|DG-S\|_\infty<7000|\tau|\) at the literal coupling, by flow integration and Grönwall. For each fixed \(q\), \(p\mapsto G_q(q,p)\) is a monotone degree-four cover. In the integral formula for \(i_{c'}^*C_G i_c\) change variables from \(p\) to \(q'=G_q(q,p)\). Its kernel sums four terms
\[
          \frac{\exp(2\pi i[cG_p(q,p_j)-c'p_j])}{\partial_pG_q(q,p_j)}
\]
over its four preimages. Pair the lifts with \(p_j^0=(q'-3q+j)/4\); each displacement in \(p_j\) is at most \(125|\tau|\), the second component shift from \(2q+3p_j^0\) is at most \(875|\tau|\), and each reciprocal Jacobian differs from \(1/4\) by at most \(600|\tau|\). Periodic gluing of integer harmonics removes any representative choice. The uniform kernel bound and hence the operator norm bound are
\[
              \|K^\tau_{c'c}-K^0_{c'c}\|\le10^4(1+H)|\tau|\quad(|c|,|c'|\le H).        \tag{5}
\]
Use (4) at sufficiently large \(N\) to double the right side for comparison of the embedded native block with \(K^0\). This argument does not assert norm convergence to the **finite** unperturbed quantum block; their escaping aliases must not be reintroduced.

At zero classical kick the transition maps an integral character \((k,c)\) to \((3k+2c,4k+3c)\); the specified next fiber keeps it only if its second component is exactly the prescribed \(c'\). Any surviving chain of such characters thus has successive second components satisfying \(c_{j+1}=6c_j-c_{j-1}\) **over the integers**, not mod \(N\). If two adjacent components are zero the whole character is zero and is deleted on the trace-zero sector. Otherwise at an interior adjacent pair with maximal absolute value at least one, in at least one outward direction the absolute values grow by a factor at least five at each further step (start from the larger component and subtract the smaller). Taking a middle pair proves that every word of
\[
               L=2\lceil\log_5(H+1)\rceil+2=14
\]
bounded-offset edges has zero classical block product on that sector. Telescoping the native-to-classical difference over the \(L\) contractions, each such native fixed-word product has norm at most \(\varepsilon=2L\,10^4(1+H)10^{-80}\). Here (4)'s extensions are by zero off the step spaces, so multiplication and this operator-norm comparison occur in common Hilbert spaces, not between samples of individual vectors. The exact numerical inequality \((2H+1)^L\varepsilon<10^{-10}\) leaves ample room. Define \(\rho=(2H+1)\varepsilon^{1/L}<1\). For a string of \(l\) edges all of whose endpoints have centered magnitude at most \(H\), summing the norms of its trace-zero products over **all** such words, with endpoints also summed, costs at most
\[
                         C_H\rho^l .                                                     \tag{6}
\]
Indeed divide into consecutive packets of \(L\) edges, leaving fewer than \(L\) contractions of norm at most 1; count at most \((2H+1)^{l+1}\) assignments. In particular (6) holds for every subset of bounded words. Merely summing a gap \(\rho_0<1\) per step over \(2H+1\) choices would not establish (6).

## Open small-force intervals: incomplete ends and complete excursions

For an open offset word \(c_0,\ldots,c_l\), constrain only its **internal** forces, \(|c_{j-1}-6c_j+c_{j+1}|_N\le B\) for \(1\le j<l\). We claim, uniformly for \(1\le l\le bN\),
\[
  \sum_{\text{all eligible }c_0,\ldots,c_l}
       \|\widetilde B_N(c_l,c_{l-1})\cdots\widetilde B_N(c_1,c_0)\|
                      \le N^{C_B}\rho^l.                                                \tag{7}
\]
The constants and the eventual dimension threshold may depend on fixed \(B,H,b,\tau\) but not on \(l\). Reversing the traversal gives the same estimate, since the argument applies to consecutive products in the actual propagation direction and the force condition is reflection-invariant.

Use centered absolute positions \(a_j=|c_j|_N\), and **pair-state heights** \(h_j=\max(a_j,a_{j+1})\) indexed by edges. A low segment has \(h_j\le H\) and is summed by (6). A string of nonbase edges, \(h_j>H\), is a complete excursion if bracketed by low edge states, and otherwise can occur at an open end only. Do not define excursions by single nonzero coordinates: e.g. alternating zeros and large three-torsion values would invalidate a claimed minimum single-site excursion length.

Set \(R=N^{1/20}\), so \(8R+B<N\) eventually. If consecutive pair states lie in \(H<h_j\le R\), their mutual triples have no wrapping. Whenever \(a_j>H\) and dominates a neighbor, it grows by at least three in multiplicative factor in the opposite direction: \(a_{j+1}\ge6a_j-a_{j-1}-B\ge5a_j-B\ge3a_j\), or the reverse inequality. Starting from the larger member of a middle adjacent pair in such a stretch proves its length is at most \(2\log_3 R+4\le(\log N)/8\) for all large \(N\). The extra four edges allow both open endpoints. Every maximal high stretch \(h_j>R\) bracketed by \(h\le R\) must attain a site maximum \(M\ge(N-B)/8\): at its maximum the integer curvature has modulus at least \(4M>B\); a wrap therefore occurs, with \(N-B\le8M\). A maximum is an interior coordinate when the high stretch is bracketed (both labels of each neighboring edge state are small). From \(h\le R\) to this maximum, \(h_{j+1}\le7 h_j+B\) implies at least \((\log N)/4\) consecutive high edges, for all large \(N\) (the first height is at most \(7R+B\), and the factor thereafter is at most 9). Every complete excursion contains at least one such high stretch: if none, apply the same local-maximum argument to its nonbase maximum. Its intervening intermediate edge stretches are at most one more in number than its high stretches. Consequently at least half the edges of a complete excursion are high, and its length is at least \((\log N)/4\).

For an incomplete end excursion of length \(v\), a high stretch touching either boundary of the whole open interval need not have crossed the full range. At most two high stretches are thus incomplete. Writing \(n_+\) for the total number of high edges, the number of intermediate stretches is at most \(4n_+/\log N+3\), by the same count of complete high stretches. Therefore \(v-n_+\le n_+/2+(3/8)\log N\). In particular if \(v\ge2\log N\) then \(n_+\ge v/4\). This includes an interval with no low edge at either end (one single incomplete excursion).

By (3) a high edge costs \(\theta_N=C(1+R)^{-1/100}\), and every other edge costs at most 1. An excursion of length \(v\) has at most \(N^2(2B+1)^v\) allowed assignments: overcount its first two coordinates freely and extend using the small integer forces. For a complete excursion, after reserving a factor \(\rho^v\), summing all lengths and their word bounds costs at most
\[
              w_N=N^2\sum_{v\ge(\log N)/4}
                   [(2B+1)\sqrt{\theta_N}/\rho]^v
                    =O(e^{-c_1(\log N)^2}).                                            \tag{8}
\]
For either incomplete end, the same count with \(\theta_N^{v/4}\) if \(v\ge2\log N\) costs at most \(N^2\rho^v\) at large \(N\). If \(v<2\log N\), its trivial count is at most \(N^{C'_B}\rho^v\). Summing over the at most \((l+1)^2\) choices of the two incomplete end lengths costs only another fixed power of \(N\). For a given set of starting times of complete excursions, sum their lengths independently using (8), dropping compatibility for a nonnegative upper bound. Each remaining low segment costs \(C_H\rho^{\text{length}}\); there are at most the number of complete excursions plus three. Summing over their starts costs at most \((1+C_H w_N)^l=O(1)\) for \(l\le bN\). All reserved factors \(\rho\) together give \(\rho^l\). Endpoint compatibility when concatenating words may be dropped because norms are nonnegative and matrix multiplication is submultiplicative. This establishes (7); in particular it applies when a good interval begins or ends at an arbitrary large displacement.

## Cut at the rare bad sites

Fix \(q\ge1\) prescribed bad-force times. Cut the cycle at these **vertices**; the \(q\) intervening open arcs comprise exactly \(m\) edges and only their endpoints need exceptions to the small-force condition. For the empty list, make one artificial cut. By (7), submultiplicativity, and the trace bound by \(N\) times operator norm, the trace-zero absolute-word subtotal for those allowed exceptions is at most \(N(N^{C_B})^{\max(1,q)}\rho^m\). Adjacent cuts give an arc of one edge, also covered. Coupled endpoint choices across two arcs may again be overcounted independently. Sum the nonnegative estimates over at most \(\binom mq\le m^q\) lists. Taking \(q\le\eta m/\log N\) with sufficiently small \(\eta>0\) absorbs every polynomial entropy factor into the fixed strictly negative exponent \(m\log\rho\) on \(aN\le m\le bN\). The remaining polynomial number of \(q\)'s also fits the exponential margin. This proves (1).

For comparison, displacements with all forces \(\le4\) have only three globally bounded small states at the cell \(|c|\le1\). In a periodic word wholly in that cell, any interior \(\pm1\) forces both neighbors equal, so only the three constants are possible. At threshold 5 even this cell already admits exponentially many words: on even clocks every cyclic concatenation of the blocks 00 and 11 works. Thus an excursion proof based just on zero entropy of the smallest cell does not extend to threshold 5. The small classical fixed-harmonic estimate (4)–(6) is the tool that allows the much larger cutoff here. It proves no uniform claim when the chosen alphabet grows without regard to the literal coupling.
