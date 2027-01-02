# Exponentially almost every genuine returning Bloch twist has a new transcendental kick channel: the shortest native winding moment

Fix \(N=41^n\), \(\tau=10^{-80}\), the original BGS-FM-001 raw dictionary, and ANY genuine macroscopic clock \(5N/4\le m\le7N/4\). Take the uniform counting law on **all twists invariant under the physical \(m\)-step bare base permutation**, including twists of proper periods dividing \(m\). At each such rational twist \(\chi\), observe just
\[
           h_\chi=\operatorname{Tr}\exp(i\tau N A_{N,\chi}).
\]
This is an actual unheated operator: equivalently take the trace of the true one-step map times its *bare* inverse from the same incoming fibre to the same outgoing fibre, indexed by the outgoing \(\chi\). The intervening bare map is known algebraic; the base permutation just permutes the uniform \(m\)-invariant twist set. This single kick gate is not the whole \(m\)-step Floquet return. Let \(\mathscr M_N\) be the field of all closed zero-twist standard-basis matrices \(U_N(q\tau)\), their entries and conjugates at all rational \(q\), even including all derivatives and **all algebraic numbers**.

**Theorem.** Uniformly in the full band, the fraction of these true twist scalars algebraic over \(\mathscr M_N\) is at most
\[
 \exp\left(-\left[\frac{m}{2N}\log(3+2\sqrt2)-g(1)+o(1)\right]N\right),
 \quad g(b)=(b+\tfrac19)\log(b+\tfrac19)-b\log b-\tfrac19\log(\tfrac19).
                                                                        \tag{1}
\]
In particular it is \(\le e^{-0.7N}\) for all sufficiently large \(N\). There is no height or degree restriction on the algebraic formulas excluded here. More generally, over the complete exponential-character library of ANY rational space of real algebraic frequencies of rank \(\le bN\), with all algebraic constants, the same upper bound holds with \(g(b)\), whenever the exponent is positive (fixed \(b>0\)). Its subspace may depend on the clock, the level and the actual observations.

Consequently, at every such physical clock the combined genuine kick frequencies on the invariant twist fibres have rational rank \(>512N\). Their raw single-time gate entries over all fibres, plus algebraic numbers, have transcendence degree \(>512N\), compared with at most \(N\) for the full single-level zero-twist observer. One can choose **512 different actual twist traces \(h_\chi\) at the one literal time** algebraically independent over the entire single-level closed observer. More precisely after any \(j\le511\) arbitrary previously read twists, even if all their eigenvalue-frequency characters at rational multiples are supplied, a fraction \(1-e^{-cN}\) of the physical twists still has a transcendental single-time trace over this enlarged field, for a uniform \(c>0\). No extrapolation to a library of arbitrary other quantum dimensions is made.

## 1. The very first possible flux harmonic is nonzero for the original rational-Gaussian kick

Write the actual raw Laurent symbol of BGS-FM-001 §1 in \(Z=e(q),Y=e(p)\), \(\operatorname{co}(Z)=(Z+Z^{-1})/2,\ \operatorname{si}(Z)=(Z-Z^{-1})/(2i)\):
\[
 R=(1-\operatorname{co}(Z^7))(1+\operatorname{co}(Z)),\quad
 G=\operatorname{co}(Z^7)+(R-1)/10+R\operatorname{si}(Z)/100
                  +R(-3\operatorname{co}(Y)+4\operatorname{si}(Y))/500 .
\]
It has \(|k|\le9,\ |l|\le1\) on \(Z^kY^l\); at the unique top term \((9,0)\) its coefficient is \(i/800\). The ordinary midpoint dictionary has the half-shift in the \(p\)-dependent term: its extra \((-1)^{kl}\) cancels the same factor converting the ordinary \(W_N(l,k)\) to the raw \(T_N(l,k)\). The *raw* coefficients above, not the midpoint symbolic polynomial used with raw matrices a second time, are the ones in this count.

Put \(r=\lceil N/9\rceil\) and parameterize a true rational twist by the position grid \((x+\delta)/N\) and boundary character \(\alpha\), as in BGS-TRACE-1242 §1. A raw mode translates by \(l\) and multiplies by its ordinary raw root-of-unity factor at \(x\), times \(e(k\delta/N)\), with a boundary character for wrapping. In the trace a word must have \(\sum l\equiv0\bmod N\); since \(r<N\), actually \(\sum l=0\). All boundary characters cancel (the signed number of total wraps is zero). The sum over the \(N\) starting positions similarly requires \(\sum k\equiv0\bmod N\). Since \(N\le9r<N+9<2N\) for this tower, only \(0,\pm N\) occur. The exact normalized trace is thus
\[
 N^{-1}\operatorname{Tr}A_{N,\chi}^{\,r}
      =c_0+a e(\delta)+\overline a e(-\delta),\qquad
                  c_0,a\in\mathbb Q(i,\zeta_N).                           \tag{2}
\]
Opposite sign conventions for \(\delta\) interchange the two coefficients. Hermiticity at every real twist gives the conjugate relationship. For \(j<r\) the same argument gives no twist dependence at all.

Here is a short *exact* noncancellation of \(a\), uniform at arbitrarily large dimension, including alias and midpoint signs. All raw word-products contributing to \(a\) have coefficients in \(\mathbb Z[1/10,i,\zeta_N]\); their scalar phase factors are powers of \(\zeta_N\) by the odd raw Weyl law (the factor \(N\) from summing positions was already removed). Reduce at the prime \(41\) by \(i\mapsto9,\ \zeta_N\mapsto1\), a well-defined ring map: \(9^2\equiv-1\) and \(\Phi_{41^n}(1)=41\). Raw word phases become one. Put \(s=9r-N\in\{1,2,4,5,7,8\}\), let \(r_0\in[0,40]\) represent \(s/9\) modulo 41, and set
\[
    P(X,Y)=X^9G(X^{-1},Y)\pmod {41},\qquad P(0,Y)=18 .
\]
The desired reduction is \([X^sY^0]P^r=18^{r-r_0}[X^sY^0]P^{r_0}\). This follows from the Frobenius identity \(P^{41}=18^{41}\bmod X^{s+1}\) and \(r\equiv r_0\bmod41\). The complete small table \((s,r_0,[X^sY^0]P^{r_0})\) is
\[
            (1,32,33),\ (2,23,6),\ (4,5,28),\
            (5,37,13),\ (7,19,17),\ (8,10,39).
\]
For a direct reproducible integer recursion start at \(T(0,0)=1\) and convolve \(r_0\) times with \(([Z^{9-u}Y^j]G\bmod41)_{0\le u\le s,\ -1\le j\le1}\), discarding deficits \(>s\); the requested entry is \(T(s,0)\). Every table value is nonzero, proving \(a\ne0\) in (2). The alternative residue \(i\mapsto-9\) has a zero in one row and cannot by itself certify all cases. For the smallest \(N\) the possible \(r_0>r\) cannot occur since \(r\) is a nonnegative integer in this congruence class.

## 2. A prime-to-\(82\) grid of full exponential size in the genuine twist group

Set \(\lambda=3+2\sqrt2,\ \mu=1+\sqrt2,\ \mu^m=u+v\sqrt2\); \(u,v\) are coprime, \(u\) is odd, and \(u^2-2v^2=(-1)^m\). The physical twist return uses \(L^{-Tm}\) (equivalently the transpose of \(S^m\) up to inverse); with \(a_m+b_m\sqrt2=\lambda^m\), its integer matrix has diagonal \(a_m\), off-diagonals \(b_m,2b_m\) up to signs/permutation. Define \(q_m=2u\) for \(m\) odd, \(q_m=2v\) for \(m\) even. In the odd case \(a_m-1=2u^2,\ b_m=2uv\); in the even case \(a_m-1=4v^2,\ b_m=2uv\). Hence the gcd of entries of the return matrix minus the identity equals \(q_m\), and its determinant in absolute value is respectively \(q_m^2\) or \(2q_m^2\). Its two invariant factors are \(q_m,q_m\) or \(q_m,2q_m\). In particular the entire Cartesian \(q_m\)-grid is drawn from the actual invariant group, and every coordinate of every invariant twist has denominator dividing \(2q_m\).

Remove the powers of 2 and 41 from \(q_m\), obtaining \(Q\). Uniformly \(\log Q=\tfrac m2\log\lambda+O(\log m)\). Indeed for odd \(m\), \(v_2(q_m)=1\); for \(m=2k\), \(v\) is the \(\sqrt2\)-coefficient \(b_k\) of \(\lambda^k\), with \(v_2(b_k)=1+v_2(k)\) by the doubling identity \(b_{2k}=2a_k b_k\), \(a_k\) always odd, and \(b_k/2\equiv k\bmod2\) directly from the binomial formula at odd \(k\). At 41, \(S\bmod41\) has order five with no nontrivial fixed vector at the other four powers, and \(S^5=I+41B\) with \(\det B=-4\); binomial expansion gives \(v_{41}(q_m)=1+v_{41}(m/5)\) if \(5\mid m\), zero otherwise. The real growth of \(u,v\) follows directly from \(\mu^m\) and its real conjugate. These are size bounds, not coprimality assumptions on the full invariant group.

Partition the full invariant twist group into cosets of the Cartesian \(Q\)-grid. On any such coset the entries of the boundary character do not occur in (2), and after reindexing the fast coordinate on \(\mathbb Z/Q\) its phase variable is \(\epsilon\zeta_Q^s\), where \(\epsilon\) has order dividing \(M=2q_m/Q\), a 2,41-smooth integer coprime to \(Q\). This reindexing is CRT on the coordinate denominators dividing \(MQ\), and each value occurs the same number of times in that coset. The auxiliary field \(C=\mathbb Q(i,\zeta_N,\zeta_M)\) is cyclotomic of 2,41-smooth conductor and thus linearly disjoint from \(\mathbb Q(\zeta_Q)\). This holds uniformly on *each* coset, not just the zero coset. Write \(z_s=a\epsilon\zeta_Q^s+\overline{a\epsilon}\zeta_Q^{-s}\) for the centered (2).

## 3. A cyclotomic frame, the cost of the shortest moment, and actual single-time independence

For each \(s\), put \(V_s=(\rho z_s)_\rho\) over all \(\rho\in\operatorname{Gal}(C(\zeta_Q)/C)\), identified with \((\mathbb Z/Q)^\times\). The two frequency rows per coordinate are ordinary \(Q\)-Fourier characters. Consequently
\[
 \left\|\sum_s V_s V_s^*\right\|_{\rm op}\le4Q|a|^2,\qquad
 \|V_s\|^2\ge |a|^2\varphi(Q)\quad (s\ne0).                              \tag{3}
\]
For the first inequality the full row-restricted unnormalized Fourier matrix has norm \(\sqrt Q\); the second matrix permutes the rows by \(-1\), with scalar coefficients of common modulus \(|a|\). For the second, the diagonal gives \(2|a|^2\varphi(Q)\); the cross term is \(2\Re[(a\epsilon)^2 c_Q(2s)]\). The Ramanujan sum has ratio \(c_Q(2s)/\varphi(Q)=\mu(D)/\varphi(D)\) for \(D=Q/\gcd(Q,2s)\), by inclusion-exclusion or multiplication over prime powers. \(Q\) is odd, so \(s\ne0\) gives \(D\ge3,\ \varphi(D)\ge2\). Neither bound deteriorates when \(a\) is exponentially small.

Now fix a rational frequency space \(W\) of dimension \(d\le bN\). By the exact criterion (1) of 4032e053, \(h_\chi\) can be algebraic over its complete character field only when **every** \(N\lambda_j(A_{N,\chi})\in W\): like frequencies in the trace coalesce with strictly positive multiplicities, so there is no cancellation. As \(W\) is rational the same holds for the unscaled eigenvalues. In that case the centered (2) belongs to a common \(C\)-linear space \(D_W\) of dimension
\[
      L\le 1+\binom{d+r-1}{r},
\]
spanned by the degree-\(r\) products of a basis of \(W\) and the constants. The good \(z_s\)'s lie in \(D_W\cap C(\zeta_Q)\). Their embedding vectors lie in a **complex** subspace of dimension at most \(L\), by taking the images of a \(C\)-basis; this step would fail with arbitrary weights varying separately at each conjugate. The trace of its orthogonal projection against (3) bounds the number of good \(s\)'s by
\[
                         1+\frac{4QL}{\varphi(Q)}.                         \tag{4}
\]
Sum the normalized bound over the genuine grid cosets. Since \(\varphi(Q)=\exp(\log Q-o(\log Q))\) (split the prime product for \(\varphi(Q)/Q\) at a large fixed threshold) and \(r/N\to1/9\), Stirling gives (1) with \(g(b)\). Numerically \(g(1)<0.362\), while \((5/8)\log\lambda>1.10\). Also \(g(512)<1.05\), still strictly below the same band minimum. All errors are uniform in the indicated band and in \(W\). For \(d=0\) the product dimension is zero and the same one-dimensional bound is enough.

Finally if the aggregate true frequency span had rank \(\le512N\), (4) applied to that very space would exclude almost all the twists from it, a contradiction. At one time, algebraic projectors of the known algebraic Hermitian generators extract each distinct eigenvalue phase from its kick matrix, by tracing against that projector. Phases of a rationally independent frequency basis are algebraically independent at the literal coupling by Lindemann–Weierstrass; rational relations merely introduce roots, which do not change transcendence degree. This gives the raw matrix assertion. For single scalar traces use a greedy choice: the closed library has at most \(N\) independent frequencies, and the full library at each newly observed twist adds at most \(N\). Through \(511\) choices the ambient rank is at most \(512N\), so (1) still gives a genuine next trace transcendental even over all earlier full rational-time kick fields, hence over their single traces. This proves the claimed algebraic independence.

**Boundary.** The genuine channel is a twist-resolved *single kick* on rational fibres that return at the physical clock. The theorem is not a transplant of these frequencies to the \(m\)-fold Floquet trace, to an unmarked critical pair sector, or to the closed zero-twist spectral statistics. Those sums can experience actual cancellations. No power-size estimate for the transcendental channel, branch-reset, probabilistic model for the phases, nor proof of cold BGS is used or inferred.
