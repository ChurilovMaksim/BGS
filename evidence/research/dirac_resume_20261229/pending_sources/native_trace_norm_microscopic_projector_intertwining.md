# Trace-norm spectral proximity implies physical microscopic projector proximity, with a native shifted-window consequence

For arbitrary unitaries A_N,B_N of dimension N let epsilon_N=||A_N-B_N||_1 be their ordinary, unnormalized trace-norm distance. Let X be the same uniform turn origin for both, and for fixed z>0 set
\[
 R_A(X,z)=[N(e^{-2\pi iX}A_N-I)-zI]^{-1}.
\]
Write R_B analogously. For a fixed compactly supported Lipschitz function f on the unfolded real line, define E_A(X;f)=f(N arg_T(e^{-2\pi iX}A_N)) by the actual spectral functional calculus, with principal turn coordinate in [-1/2,1/2). Define E_B analogously, and take sufficiently large N relative to the compact support. Then, with ordinary unnormalized Schatten norms,
\[
 \begin{split}
 \int\|R_B(X,z)-R_A(X,z)\|_1\,dX&\le C_z\epsilon_N,\\
 \int\|E_B(X;f)-E_A(X;f)\|_{HS}^2\,dX&\le C_f\epsilon_N,\\
 \int\|E_B(X;f)-E_A(X;f)\|_1\,dX&\le C_f\sqrt{\epsilon_N}.
 \end{split}                                                     \tag{1}
\]
For any fixed finite union I of bounded intervals (any open/closed endpoint convention), with actual spectral projectors P_A(X,I)=E_A(X;1_I), for 0<epsilon_N<=1,
\[
 \boxed{\int\|P_B(X,I)-P_A(X,I)\|_1\,dX
                   \le C_I\epsilon_N^{1/4}.}                   \tag{2}
\]
Zero distance gives equality everywhere. This lemma is dimension-uniform and assumes no spectral separation, smooth symbols, maximum local count, or dynamics. It is not a trace-norm statement at every fixed origin.

**Actual native consequence.** Suppose unitaries Q_N nearly realize integer self-translation of the unchanged native U_N in ordinary trace norm:
\[
 \epsilon_N=\|Q_N U_N Q_N^* -e^{2\pi i p/N}U_N\|_1\to0,
 \qquad p\in\mathbb Z\setminus\{0\}\text{ fixed}.
\]
Then for every fixed compact window I,
\[
 \int\|Q_NP_U(X,I)Q_N^* -P_U(X-p/N,I)\|_1\,dX
                    \le C_I\epsilon_N^{1/4}\to0.              \tag{3}
\]
In particular this is a physical (not only eigenvalue-rank) almost-intertwining of microscopic spectral subspaces, valid for *any* realizing Q, not just a selected permutation. It does not impose a physical smoothness class on Q. For every fixed mean-zero smooth physical symbol h (complex allowed), H_N=Op_N(h), and every fixed R>0, write U_N v_j=e^{2\pi i t_j} v_j and d_ij=N|t_i-t_j|_T. Then along such a sequence,
\[
 {1\over N}\sum_{d_{ij}\le R}
   |\langle v_i,(Q_N^*H_NQ_N-H_N)v_j\rangle|^2
       \le C_{h,R}\left((\log N)^{-1}+\epsilon_N^{1/4}\right)
       \longrightarrow0.                                      \tag{4}
\]
The actual physical two-Weyl gradient from the preceding coherent-scale Bott theorem therefore has asymptotically vanishing *normalized HS weight in every fixed microscopic spectral stripe*, but (4) gives neither a bound on off-stripe weight nor a full operator-norm gradient estimate. No exclusion of small unmarked self-translation cost, or proof of BGS, is implied.

## 1. Integrated trace norm resolvent identity

Put Delta=B_N-A_N. The spectra of both normal dissipative matrices N(e^{-2pi i X}A_N-I), N(e^{-2pi i X}B_N-I) lie in the closed left half-plane, so the two resolvents have op norm <=1/z. The resolvent difference is exactly
\[
 R_B-R_A=-N R_B e^{-2\pi i X}\Delta R_A .
\]
Take a polar decomposition Delta=S|Delta| with partial isometry S, and factor at the two square roots of |Delta|. Schatten Hölder and Cauchy–Schwarz in X give
\[
 \begin{split}
 \int\|R_B-R_A\|_1\,dX
 &\le N\left(\int\|R_B S|\Delta|^{1/2}\|_{HS}^2\,dX\right)^{1/2}
          \left(\int\||\Delta|^{1/2}R_A\|_{HS}^2\,dX\right)^{1/2}.
 \end{split}
\]
The scalar phase drops from the norms. The crucial point is that for every fixed unitary A_N,
\[
 \int R_A R_A^*\,dX=\int R_A^*R_A\,dX=c_{N,z} I,
 \quad
 c_{N,z}=\int_0^1|N(e^{2\pi it}-1)-z|^{-2}\,dt\le C_z/N.
\]
Indeed diagonalize the unitary and integrate each scalar eigenvalue over its same full angular period. The last bound follows from the dissipative chord estimate $|N(e^{2\pi it}-1)-z|^2\ge z^2+N^2|e^{2\pi it}-1|^2$ and $|e^{2\pi it}-1|\ge4|t|$ on the centered turns. The analogous identity holds for B with the very same scalar. Therefore the two square-integrals are respectively $c_{N,z}\operatorname{Tr}(|\Delta|^{1/2}S^*S|\Delta|^{1/2})\le c_{N,z}\epsilon_N$ and $c_{N,z}\epsilon_N$. Multiplying by N proves the first inequality of (1). In particular $\int\|R_B-R_A\|_{HS}^2\le (2/z)\int\|R_B-R_A\|_1\le C_z\epsilon_N$ by the uniform op bound. No relation of the two eigenbases was needed.

## 2. Spectral effect and projection transfer

The common resolvent coordinate $r_N(t)=[N(e^{2\pi it/N}-1)-z]^{-1}$ is injective on the unfolded fundamental turn. For f supported in [-K,K], the induced scalar function F_N(r_N(t))=f(t) is uniformly Lipschitz on this common circular image, with constant at most $C_{K,z}(\|f\|_\infty+\operatorname{Lip} f)$. Indeed direct subtraction and chord lower bound give
\[
 |r_N(t)-r_N(u)|\ge c_z d_N(t,u)/[(1+|t|)(1+|u|)].
\]
If both unfolded t,u are in a fixed bounded enlargement of the support, the geodesic distance is their absolute difference for large N. If one is in support and the other has |u|>2K+2, the triangle bound d_N(t,u)>=|u|-K gives a fixed positive lower bound on the resolvent difference. If neither is in support the f difference is zero. This also handles the seam.

For normal matrices M,L with spectra in that same image, expanding in their two orthonormal eigenbases gives the exact identity
\[
 \|F_N(M)-F_N(L)\|_{HS}^2
    =\sum_{i,j}|F_N(m_i)-F_N(l_j)|^2
                           |\langle v_i,w_j\rangle|^2
    \le \operatorname{Lip}(F_N)^2\|M-L\|_{HS}^2.
\]
Thus the preceding integrated resolvent HS estimate yields the second line of (1), including complex f. The rank of the local-effect difference is bounded by the sum of the actual numbers of A and B spectral labels in [-K,K]. Its origin average is at most 4K, exactly by unit intensity (even with multiplicities). Apply $\|Z\|_1\le\sqrt{\operatorname{rank}Z}\|Z\|_{HS}$ and Cauchy over X, giving the last line of (1) with dependence linear in $\|f\|_\infty+\operatorname{Lip}f$ for fixed support. To get (2), take a Lipschitz approximation f_eta to the interval indicator equal except in eta-neighborhoods of its finitely many endpoints, with sup <=1 and Lip <=C/eta. For either matrix separately the integrated trace norm between the exact local projection and this smoothed effect is at most C_I eta by spectral expansion and exact intensity; individual endpoints are null for the origin. The last line of (1) gives total $C_I(\eta+\sqrt{\epsilon_N}/\eta)$, minimized by $\eta=\epsilon_N^{1/4}$. This proves (2) without a discontinuous operator-Lipschitz assertion and without any local occupancy hypothesis.

## 3. Native microlocal interpretation of self-translation

Apply (2) to A=e^{2pi i p/N} U_N and B=Q_N U_N Q_N^*. Their local projections are exactly P_U(X-p/N,I) and Q_N P_U(X,I) Q_N^*, respectively, giving (3). For (4), fix I=[-R,R] (R>0). The actual native log-time centered observable estimate of TRACE1096 (Q2), as used in the recently proved native microscopic subspace/resolvent stability, gives normalized HS squared mass of H_N in the adjoint spectral stripe of turn-gap <=c/logN bounded by C_h/logN. This follows from the true logarithmic Egorov and summable smooth correlations via the Cesaro multiplier, not a local count bound. In particular for the smaller fixed unfolded stripe |d_ij|<=2R, the same bound holds eventually. Directly expand
\[
 \int\|P_U(X,I)H_NP_U(X,I)\|_{HS}^2dX
      \le {2R\over N}\sum_{d_{ij}\le2R}|(H_N)_{ij}|^2
      \le C_{h,R}/\log N
\]
using periodic interval overlap. It also holds with the translated origin, exactly by Haar.

Put P'=Q_N P_U(X,I)Q_N^*, P_0=P_U(X-p/N,I). Projection compression differences obey
\[
 \|P'H_NP'-P_0H_NP_0\|_{HS}
             \le 2\|H_N\|_{\rm op}\|P'-P_0\|_{HS},
 \quad\|P'-P_0\|_{HS}^2\le\|P'-P_0\|_1 ,
\]
the last inequality since two orthogonal projections differ in op norm at most one. Integrating with (3), and noting that P'H_NP' is unitarily conjugate to P_U Q_N^*H_NQ_N P_U, gives
\[
 \int\|P_U(X,I)(Q_N^*H_NQ_N-H_N)P_U(X,I)\|_{HS}^2dX
                \le C_{h,R}((\log N)^{-1}+\epsilon_N^{1/4}).
\]
For each pair with unfolded shortest gap d_ij<=R, the two-label overlap of this window under the uniform origin has measure at least R/N (since N>4R eventually). Expanding the last expectation exactly in the actual eigenbasis then gives (4). All constants are for fixed R,h. The actual lower bound on a nonzero-index near-commutant's physical operator gradients from the coherent-scale Bott obstruction does not become an upper bound merely from this microscopic stripe result. Off-window transitions, which are not controlled by local QE, remain essential.
