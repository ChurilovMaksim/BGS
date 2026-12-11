# Exponentially many nonzero Weyl deck classes are negligible in the physical Heisenberg return

**BGS-TRACE-500 (scoped).**

Let \(U_N\) be the actual native map at literal \(t=10^{-80}\), \(N\ge3\) odd, \(m\ge N\), and \(T=S^T\). Use the exact Weyl–Lie deck class of [the null-class theorem](physical_native_weyl_null_deck_class.md), namely \([w]\in\mathcal D_m=\mathbb Z^2/(T^m-I)\mathbb Z^2\). Write \(u(k,c)=k+c/\sqrt2\), \(s(k,c)=k-c/\sqrt2\), \(r=\max(|u|,|s|)=|k|+|c|/\sqrt2\) and \(\lambda=3+2\sqrt2\). Call a class small here if it has a representative with
\[
                      r(Nw)\le D_m=\exp(m/1000).                                       \tag{1}
\]
For all large \(m\) these short representatives are unique. The sum over all such classes of the absolute magnitudes of their native **carrier-resolved coherent returns**, excluding the identity carrier, is \(O(e^{-m/200})\), uniformly for \(m\ge N\). In particular all their nonidentity contributions may be removed from the unmodified \(|\operatorname{Tr}U_N^m|^2\) with this error, even with arbitrary bounded multipliers on the class and initial *integer* carrier. The number of distinct classes controlled is \(\asymp e^{m/500}/N^2\), exponentially large on each such band; the full deck group has size \(\lambda^m+\lambda^{-m}-2\), vastly larger. This is a genuine bound on a sum over nonzero classes at Heisenberg time. It does **not** solve the full signed return.

The histories for each initial and final lifted carrier are summed coherently before their absolute value. The statement does not permit arbitrary selectors on the individual positions or all intervening Weyl terms: two endpoint intervals are summed by unitarity. For the zero class only, the companion theorem already gives absolute estimates even before summing individual insertions. The prior [Bloch-winding analysis](physical_logarithmic_blank_winding_suppression_2026-12-04.md) gives exponential-in-\(m/\log N\) control of individual signed winding correlations on the comparator window; no equality of arbitrary masks in the two dictionaries is used.

## The exact unitary on the integer Fourier cover

On \(\ell^2(\mathbb Z^2)\) let \(\mathcal T e_v=e_{Tv}\). The lifted kick generator is
\[
  \mathcal L_N e_v=\sum_n 2N\widehat g_n \sin(\pi\sigma(n,v)/N)e_{v+n},
       \qquad \sigma((k,c),(h,b))=kb-ch.                                              \tag{2}
\]
Indeed \(iN[W_n,W_v]\) gives the displayed sine sign in the chosen ordinary-half-shift convention. It is skew-adjoint: the reverse shift coefficient at \(-n,v+n\) is the negative conjugate of the original since \(\widehat g_{-n}=\overline{\widehat g_n}\). It is bounded with \(\|\mathcal L_N\|\le 2N\sum|\widehat g_n|\le104N\) by the finite sum of shifts and diagonal sine multipliers. Thus \(\mathcal V=e^{t\mathcal L_N}\mathcal T\) is genuinely unitary on this infinite space, not merely an entrywise estimate. Every mode in \(N\mathbb Z^2\) is decoupled from its complement; restrict operators below to the latter. The exact ordered expansion plus modular alias calculation in the companion proof identifies the contribution of a class represented by \(w\) with
\[
   \sum_{\alpha\notin N\mathbb Z^2}\epsilon_N(\alpha,w)
                    (\mathcal V^m)_{\alpha+Nw,\alpha},
 \qquad \epsilon_N((k,c),w)=(-1)^{kw_2+cw_1+Nw_1w_2}.                               \tag{3}
\]
Specifically every closing history of that class has exactly one starting lift with endpoint difference equal to this chosen \(Nw\). Matrix multiplication of the lifted propagator sums all ordered insertions and intermediate lifts at that starting index. At fixed finite \(N,m,w\) regrouping is legitimate: absolute convergence follows, for example, from the weighted absolute bound for this representative in the companion theorem. The quantity bounded here is the sum of absolute values of the matrix entries in (3), summed over the classes in (1). Apart from the first and last carrier indices it is a signed sum of actual histories.

## Finite propagation and the central region

Set \(J=\lceil m/10000\rceil\) and \(\mathcal V_J=(\sum_{j=0}^J(t\mathcal L_N)^j/j!)\mathcal T\). For every integer \(K\ge J\), since \(m\ge N\), the elementary Taylor tail satisfies
\[
 \delta_K:=\|\mathcal V-\mathcal V_K\|
 \le 2\left(\frac{e\,104N|t|}{K+1}\right)^{K+1}
 \le 2\,10^{-73(K+1)} .                                                               \tag{4}
\]
Use the first omitted factorial bound and the geometric tail ratio \(104N|t|/(K+2)<1/2\). The true norm is one and \(\|\mathcal V_K\|\le1+\delta_K\); hence the difference of the \(m\)-th powers is at most \(2m\delta_K\) for all sufficiently large \(m\). In particular \(\delta_J\le e^{-m/70}\).

Each nonzero matrix step in the truncated transfer has the form \(\alpha_{j+1}=T\alpha_j+e_j\), \(r(e_j)\le10J\), since each elementary insertion has \(r(n)<10\). For a trajectory with endpoint \(\alpha_m=\alpha_0+d\), put \(b=(T^m-I)^{-1}d\). The sequence \(\zeta_j=\alpha_j-T^j b\) is a periodic forced solution of the same recurrence. Solving once around the cycle, forward in the stable coordinate and backward in the unstable one, gives
\[
      \max_j |s(\zeta_j)|\le 10J/(1-\lambda^{-1})<13J, \qquad
      \max_j |u(\zeta_j)|\le 10J/(\lambda-1)<3J .
\]
The homogeneous endpoint part has \(r(T^j b)\le 2 r(d)\max(\lambda^{-j},\lambda^{-(m-j)})\) because \((1-\lambda^{-m})^{-1}<2\). Therefore
\[
            r(\alpha_j)\le13J+2r(d)\max(\lambda^{-j},\lambda^{-(m-j)}).                 \tag{5}
\]
In particular for \(r(d)\le D=D_m\), \(q=\lceil\log_\lambda(2+2D)\rceil\), every such truncated path lies in the central radius \(R=13J+1\) at both clocks \(q,m-q\). Their separation \(k=m-2q\) is positive and \(k\ge0.998m\) for sufficiently large \(m\).

## Use unitarity in the two caps, absolute transfer in the center

Let \(P_R\) project onto the finitely many allowed nonidentity integer labels of radius at most \(R\). For the truncated operator, inserting it exactly at these two clocks changes no diagonal matrix entry with endpoint shift \(d\): every contributing path is accounted for by (5), and for finite propagation the number from a fixed input is finite. Thus for any diagonal multipliers \(|f_\alpha|\le1\), with \(S_{-d}e_v=e_{v-d}\), the corresponding sum equals
\[
 \operatorname{Tr}\big[D_f S_{-d}\mathcal V_J^q P_R
                           \mathcal V_J^k P_R\mathcal V_J^q\big] .
\]
This expression is trace class since \(P_R\) is finite rank. The unprojected shifted diagonal on the left has finite support by (5) at \(j=0\); no trace-class property of the entire unprojected \(\mathcal V^m\) is being presumed. The alias phase in (3) can be included in \(f\); choosing the phases separately gives the sum of the **absolute** entries for this representative.

The [absolute weighted column estimate](physical_native_weyl_null_deck_class.md) applies to \(\mathcal V_J\) at every intermediate lift, since deleting ordered insertions above degree \(J\) only decreases its positive majorant. For initial and final \(r\le R\), the ratio of endpoint weights \(h(v)=\exp((|s|-|u|)/16)\) is at most \(e^{R/8}\). Bounding trace norm by the sum of absolute matrix entries and summing the first source column using its extra \(e^{-\|\alpha\|_\infty/25}\) factor gives
\[
       \|P_R\mathcal V_J^kP_R\|_1\le A\,e^{R/8-(k-1)/25},
\]
with \(A=\sum_{\alpha\ne0} e^{-\|\alpha\|_\infty/25}<\infty\). Both caps cost only \((1+\delta_J)^{2q}\le 2\) in operator norm. Crucially this does not charge an \(N\)-dependent path entropy separately at every cap clock. We have obtained at most \(2A e^{R/8-(k-1)/25}\) for the truncated class.

## Remove the truncation before summing classes

For \(r(\alpha)\le4D+100J\) there are at most \(C(1+D+J)^2\) possible initial integer labels; for each the true-minus-truncated entry costs at most \(2m\delta_J\) by (4). For larger \(r=r(\alpha)\), choose the separate integer \(K=\lfloor r/50\rfloor\), which is at least \(J\) for large \(m\). The version of (5) with \(K\) in place of \(J\) makes the truncated entry **zero** since \(13K+2D<r\). The full entry is at most \(2m\delta_K\le4m e^{-3r}\) since \(K+1>r/50\) and \(73\log(10)/50>3\). Summing those labels costs \(O(m\exp[-2(4D+100J)])\) (the number of integer labels in each unit-radius shell is \(O((1+r)^2)\), more than sufficient).

Finally there are at most \(C(1+D)^2\) short representatives. Multiply this count by the three preceding bounds. For \(D=e^{m/1000}\), \(J=m/10000+O(1)\), and \(k\ge0.998m\), the first exponent is at most \(0.002m+(13J+1)/8-(k-1)/25<-0.03m\) eventually. The near truncation error exponent is at most \((0.004-1/70+o(1))m<-m/200\); the remaining far error is smaller. This proves the claimed total estimate before summing initial carrier phases.

## Nonempty sectors and the bare obstruction at still larger exponential scales

The controls address exponentially many *distinct* classes. In fact for \(Q(v)=u(v)s(v)=v_1^2-v_2^2/2\),
\[
 Q((T^m-I)n)=-(\lambda^m+\lambda^{-m}-2)Q(n).
\]
Every nonzero integral \(n\) has \(|Q(n)|\ge1/2\), and \(r(v)\ge\sqrt{|Q(v)|}\). Therefore the shortest nonzero lattice vector of \((T^m-I)\mathbb Z^2\) has radius at least \(\sqrt{(\lambda^m+\lambda^{-m}-2)/2}\), much greater than \(2D/N\). All integer representatives in (1) are distinct. Their count \(\asymp(D/N)^2\) follows by elementary lattice bounds for the diamond norm \(r\). This counts the classes covered, not a lower bound on each native finite-\(t\) amplitude.

At zero kick a nonidentity returning path has \(Nw=(T^m-I)\alpha_0\) for its chosen lift. Thus every representative of its class has \(|Q(w)|\ge(\lambda^m+\lambda^{-m}-2)/(2N^2)\). This lower bound is attained for infinitely many Heisenberg examples: for odd prime \(N=p\), let \(m=p-(2/p)\), with the Legendre symbol \((2/p)\). In the split case the two reciprocal eigenvalues \(3\pm2\sqrt2\) lie in \(\mathbb F_p^\times\); in the inert case Frobenius interchanges the pair, hence the eigenvalues have order dividing \(p+1\). They are distinct in either case for odd \(p\), so \(T^m=I\pmod p\). Take \(\alpha_0=(0,1)\), with \(|Q|=1/2\). This bare history has unit modulus. After rotating the root by a suitable power of \(T\), its relative class has a representative of radius comparable to \(\lambda^{m/2}/N\) (balance \(|u|/|s|\) to between \(\lambda^{-1}\) and \(\lambda\)). Consequently suppressing *all* native histories up to arbitrarily large exponential radii cannot automatically be inherited from the bare dynamics; (1) only uses the much smaller specified rate. No lower bound on this class at the literal kick follows from the example.

[Finite replay](../../computations/verification/replay_native_weyl_deck_cap.py): exact hyperbolic/endpoint constraints, projected-cap identity on finite kernels, and bare prime examples. The uniform exponential theorem is proved above, not inferred from these checks.
