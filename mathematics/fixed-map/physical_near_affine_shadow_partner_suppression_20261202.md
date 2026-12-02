# Exponential suppression of almost-affine shadow partners with sparse arbitrary defects

2 December 2026. A fixed-coupling analytic sector bound; it does not evaluate the complete signed remainder.

Use the actual pinned sector weights \(\beta_{N,m}(x)\), \(L=S^{-1}\), \(G_m=\operatorname{Fix} L^m\) and \(\tau=10^{-80}\), with the conventions of the [companion physical affine normalizer proof](physical_affine_normalizer_partner_suppression_20261202.md). Write \(d_0\) for the flat torus metric induced by \(\ell^\infty\), and \(\nu\) for the physical area in conjugacy labels.

Let \(D,P\) be fixed nonsingular integer matrices, \(DL=LD\) and \(LP=PL^\sigma\) for \(\sigma\in\{1,-1\}\). Suppose \(D_*\nu\ne(T_v)_*P_*\nu\) for every torus translation \(T_v\). There exist \(\varepsilon,\delta,c,C>0\) and \(N_0\) such that, for every odd \(N\ge N_0\), every positive \(m\), and every \(v\in\mathbb T^2\),
\[
 \sum_{\substack{x,y\in G_m:\\ \#\{0\le j<m:\,
    d_0(DL^j y, PL^{\sigma j} x+L^jv)>\varepsilon\}\le\delta m}}
             |\beta_{N,m}(x)\beta_{N,m}(y)|\le C e^{-cm}.
\]
Thus comparison may fail arbitrarily at a sparse fraction of times. No condition on the denominator of \(v\), or even periodicity of \(v\), is needed. The inequality includes all rooted pairs in the relation, not merely one graph or one chosen pair per root.

In particular \(D=I\) and any integral normalizer element \(P=B\notin\langle L\rangle\) meet the hypothesis by the measured Fourier exclusions in the exact affine theorem. Constants in this integral case can be uniform in \(B\): reindex \(x\) by an iterate of \(L\) to retain only seven fixed representatives, using exact cyclic invariance. For \(D=dI\), the [finite-cover rigidity theorem](rational_correspondence_rigidity_20261202.md) supplies the mismatch for every fixed rational normalizer slope \(T=P/d\) outside \(\langle L\rangle\). It is not uniform as the degree of the two integer maps increases.

## 1. Uniform Gibbs separation for the open track

Compactness of the offset torus and Fourier uniqueness supply finitely many test frequencies \(k\) and a common \(\eta>0\) such that at each \(v'\) some gap \(z_{D^Tk}-e(-k\cdot v')z_{P^Tk}\) has modulus at least \(\eta\), where \(z\) denotes the Fourier coefficients of \(\nu\). For any \(v\) one frequency works on a positive fraction of times \(j\) for \(v'=L^jv\), by pigeonhole. Thin these times to \(q\ge a m\) indices separated by a sufficiently large fixed gap both before and after the index reversal \(j\mapsto-j\bmod m\), deleting first a bounded end gap if needed. Enlarge prefactors for the finitely many short periods. Define \(D_j=z_{D^Tk}-e(-k\cdot L^jv)z_{P^Tk}\) and
\[
 Y(y)=\Re\sum_j\overline{D_j}e(-k\cdot DL^j y),\qquad
 X(x)=\Re\sum_j\overline{D_j}e(-k\cdot L^jv)e(-P^Tk\cdot L^{\sigma j}x).
\]
The two Gibbs centers differ by \(T=\sum_j|D_j|^2\ge\eta^2q\). These observables belong to fixed bounded Lipschitz classes. The separated-time Gibbs estimate in the affine normalizer proof with threshold \(\eta^2q/4\) bounds the periodic \(\pi_m\)-mass of either atypical vertex set by \(C_0e^{-c_0q}\) for some \(c_0>0\), where \(\pi_m\) is the normalized inverse unstable-multiplier law. Choose the thinning gap first, so that \(a,c_0\) are independent of the later choice of \(\varepsilon,\delta\).

On any related pair, \(|Y(y)-X(x)|\le4\pi\|k\|_1\varepsilon q+4\delta m\), since \(|D_j|\le2\). Choose \(\varepsilon,\delta\) so this is strictly less than \(\eta^2q/2\) for every selected frequency. Then no related pair has both vertices typical: those vertices would have \(|Y-X|\ge T-\eta^2q/2\ge\eta^2q/2\).

## 2. Sparse-defect degree counting and weighted edge deletion

Fix \(x\). Encode each admissible \(y\) by its bad-time mask \(I\) and one fixed small partition cell containing \(DL^j y\) for each \(j\in I\). Choose a finite partition into \(K\) cells of diameter below an expansivity radius \(r_*\) of \(L\). Two candidates with the same code have image distances below \(r_*\) at all bad times; at other times both are within \(\varepsilon\) of the same reference point, so their images are within \(2\varepsilon<r_*\). Since both image orbits are \(m\)-periodic and \(D\) commutes with \(L\), expansivity forces equality of the initial images. Each fiber has at most \(|\det D|\) choices. The same estimate for the column uses bad-time cells of \(PL^{\sigma j}x=L^j Px\) and a fiber cost \(|\det P|\). Thus the degree on either side is at most a fixed constant times
\[
 D_m=\sum_{i\le\delta m}\binom mi K^i
 \le\exp\!\big(m[H(\delta)+\delta\log K]\big),
 \qquad 0<\delta<1/2,
\]
where \(H(\delta)=-\delta\log\delta-(1-\delta)\log(1-\delta)\). The inequality follows from the binary Hamming ball bound by exponential tilting and \(K^i\le K^{\delta m}\).

Let \(E_X,E_Y\) be the atypical sets. On the related edges with \(x\in E_X\), Cauchy–Schwarz bounds the sum of \(\sqrt{\pi_m(x)\pi_m(y)}\) by \(C D_m\sqrt{\pi_m(E_X)}\). The symmetric estimate for \(y\in E_Y\) covers all remaining edges. Choose \(\delta\) smaller so \(H(\delta)+\delta\log K<c_0a/4\). The all-period physical modulus bounds each absolute product by \(C e^{2C m/N^2}Z_m\sqrt{\pi_m(x)\pi_m(y)}\), where \(Z_m=O(1)\). For sufficiently large fixed-pin \(N\) this loss is absorbed in the remaining exponential. This proves the total-mass bound without assuming that any physical phases are independent.

Each bound is for a prescribed affine track. Unions of at most \(\exp(cm/2)\) prescribed tracks per period still have exponentially small total mass; overlaps need not be disjoint. A choice of arbitrary offset separately for every orbit pair is not covered. The closeness condition is in conjugacy labels. The theorem does not show that the full signed trace is concentrated on such pairs, nor does it cover a dense set of mismatches, the identity normalizer class or slopes chosen with parameters growing in \(m\).

## Finite reproducibility

The [companion exact-integer replay](../../computations/verification/replay_near_affine_shadow_20261202.py) checks that direct translated orbit mismatch agrees with the affine-track mismatch, and that both defect codes are injective in the enumerated integral examples where \(D=I\) and \(|\det P|=1\). It covers 243,240 mask identities, 150 row/column cases, 2,304 retained codes and 20 nonperiodic shifts for periods 1 through 5. The fixture uses explicitly chosen rational tolerances, not effective physical values of \(\varepsilon,\delta\), and does not check the Gibbs bounds.
