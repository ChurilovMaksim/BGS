# Intrinsic commutator gap on good blocks of an exact multiplicity algebra from the genuine Hellinger core

**Conditional exact-algebra result, extending the ragged proof.** Assume an endogenous Hermitian Lie covariance has already been identified with the full globally traceless matrix multiplicity algebra, or with all its independent traceless factor spaces inside that algebra. Its genuine soft winding Hellinger rate and hard/soft spectral core then imply a subpower intrinsic commutator gap on all operators supported in a set of good central blocks of physical rank 1−o(1), even with different internal dimensions and multiplicities. This is the intrinsic gap needed by the weighted Stinespring router; a weighted routed error must still charge bad-central-block rank directly rather than divide it by κ. The actual extraction of such an exact algebra from the native approximate Lie packet is not proved.

## 1. Data

Fix an orthogonal decomposition H=⊕_i(C^{a_i}⊗C^{b_i}), dimensions a_i,b_i≥1, n_i=a_i b_i, Σ n_i=N, with central projections P_i. Let
 A=⊕_i(M_{a_i}⊗I_{b_i}),    A'=⊕_i(I_{a_i}⊗M_{b_i}).
Here A' is the exact commutant; distinct central summands cannot intertwine because their identities P_i are in A.

Assume V is the full real Hermitian A (possibly with only its single global identity removed). More generally assume V lies in Herm A and contains every independent traceless internal block Herm_0(M_{a_i})⊗I; for internal rank-one blocks either their physical rank fraction is negligible as specified below or V is the full/global-traceless case. Put d=dim V>0, d≤N^(1+β+o(1)), fixed 0≤β<1. No balance hypothesis is needed for the intrinsic statement. A balanced center n_i/N≤1−ε is the case directly contradicted by TRACE2135 after the weighted router; a dominant center needs the separate dominant-source argument. A single block full factor is also covered by the intrinsic estimates (except the vacuous scalar algebra).

Take the same genuine Hellinger-rate covariance Q and hard covariance Q_h with exact support V, as in the direct ragged source SHA58d2eada:
 λ_min(Q_h|V)≥e^(−w)/d, E_{Q_h} A²≤e^(o(w))I,
 λ_max(Q)≤e^(2w)/d,
 Q≥(e^(−C_B w)/d)P_E, dim V−dim E≤d exp(−(B−1−o(1))w),
 where w=(log N)^.9 and B is an arbitrarily large fixed constant (take B>50 here). The physical Hellinger mean for the genuine broad one-copy law is H_N≤N^(−1+o(1)) and that law contains a genuine one-copy HS gap with fixed weight, uniformly bounded below. For a coordinate of a split joint covariance, the same statement applies after normalizing if its original mass is bounded below, since the partial square-root modulus argument can be applied to projected purification and the physical action preserves the coordinate.

We will show there is a union P_g of central blocks, Tr(P_b)/N=1−Tr(P_g)/N tends to zero faster than any inverse fixed power of log N, and
 E_Q ||[A,X]||²_{2,N} ≥ κ ||X−E_{A'_g}X||²_{2,N},
   κ=exp(−O_B(w)), X=P_g X P_g,                             (1)
where A'_g is the exact block commutant restricted to P_g H. For arbitrary intermediate centers in V, require the original internal a_i=1 blocks have total physical rank fraction smaller than every inverse fixed power of log N, or that their scalar center directions are sufficiently independently supplied. In the pure direct sum traceless case S vanishes on all such blocks so the first condition is automatic. We do not claim (1) for correlated one-dimensional internal centers with a positive mass and no separation; they can create additional intertwiners.

## 2. Nearly flat S1, internal-to-multiplicity ratio, discarded rank

Define S=E_Q A²=⊕_i S_i⊗I_{b_i}. The same row-stack square-root modulus and true one-copy gap as SHA58d2eada §2 give
 ||sqrt S−I||²_{2,N}≤C H_N=N^(−1+o(1)).                       (2)
This uses normalized tr_N S=1; no local approximate product law is assumed. The bad S1 eigenvalues outside [1/2,2] have total multiplicity at most N^o(1). Since each such eigenvalue on internal block i has physical multiplicity b_i, discarding all central blocks with any bad S_i eigenvalue costs physical rank at most (max_i a_i) N^o(1).

In the full/global-traceless case the ambient normalized-HS real ON basis of full A has on block i Casimir sum (N a_i/b_i) I_{n_i}; deleting the one global I subtracts I. For a_i≥2 the latter leaves at least three quarters of N a_i/b_i, since N a_i²/n_i≥4. For a_i=1 with n_i≤3N/4 it leaves at least one quarter. The only possible exception is a *dominant scalar internal block* a_i=1,n_i=pN>3N/4 when V is globally traceless. This is impossible here: each A has scalar value c on that block and trace zero, so p² |c|²≤(1−p) tr_N(A_rest²). After averaging and using tr_N S=1, p E|c|²≤1−p, hence S_i≤(1−p)/p<1/3. Its multiplicity b_i=pN contradicts (2). For the nontraceless full algebra there is no omission. By the hard lower spectral bound and hard S upper,
                       a_i/b_i ≤ e^(3w) d/N.
In the intermediate case for a_i≥2 the independent traceless basis has Casimir (N/b_i)(a_i−1/a_i), comparable to N a_i/b_i; the same bound holds. In that case put all a_i=1 into the discarded set under the stated negligible-rank hypothesis. For the all-traceless direct-sum case this costs only the S-bad rank since S_i=0 on such blocks.

On every S-good block use Q≤e^(2w)P_V/d≤e^(2w)P_A/d, yielding S_i≤e^(2w)N a_i/(b_i d). As S_i≥I/2 on these blocks, put R=d/N and obtain
                         e^(−3w)R ≤ a_i/b_i ≤ e^(3w)R.       (3)
This works also when R tends to zero. Since d≥a_i²−1 for each i, max_i a_i≤sqrt(d+1)≤N^((1+β)/2+o(1)). Thus the initially discarded S-bad physical rank fraction is N^(−(1−β)/2+o(1)); we may add the negligible rank fraction of a_i=1 blocks in the intermediate case.

Take an orthonormal real basis F_α of V⊖E, let m_i=Σ_α||P_i F_α P_i||²_{2,N}, so Σ m_i=dim V−dim E=m. Further discard blocks with m_i>e^(−40w) a_i². By (3) their total physical rank
 Σ_bad a_i b_i ≤(e^(3w)/R) Σ_bad a_i² ≤e^(43w)m/R
                ≤N exp(−(B−44−o(1))w).
We may take B>55. Good blocks thus retain norm-one S_i, bounded ratio (3), and m_i≤e^(−40w) a_i²; their discarded rank fraction is
 p_b≤N^(−(1−β)/2+o(1))+exp(−c w)+p_rankone.                  (4)
Keep Q unchanged. In particular do not lose p_b/κ in a compression of the covariance.

## 3. Reduction to internal matrix entries: correct normalizations

Write A|_i=C_i⊗I_{b_i}. On physical block pair (i,j), for each fixed input/output multiplicity basis index, X gives one internal matrix x∈M_{a_i,a_j}. Then [A,X] gives corresponding C_i x−x C_j, with no sums mixing multiplicity entries. Ordinary Frobenius squared energies add exactly over all such entries (normalized physical factor 1/N); norms and conditional expectations onto A'_g likewise split. For i=j the commutant removes precisely the scalar mean of each internal matrix, even if the full physical block is Hermitian and the internal matrix is complex. Hermitian/anti-Hermitian parts can be tested separately because C_i Hermitian and ordinary HS squared norms add.

For all internal unit vectors u,v in block i,
 E|<u,C_i v>|² ≤(N/b_i) λ_max(Q) ≤e^(5w)/a_i.                 (5)
Indeed the N-normalized Hermitian basis projection and its complexification bound the variance of the matrix functional corresponding to (u v*)⊗I_{b_i}, whose dual normalized-HS norm gives the factor N/b_i. Equation (3) gives the final inequality. The sum over any orthonormal internal v basis is <u,S_i u>∈[1/2,2]. For a two-block internal basis in C^{a_i}⊕C^{a_j}, its entry weights E|<u,(C_i⊕C_j)v>|² are symmetric, row sums in [1/2,2], and cap ≤2e^(5w)/min(a_i,a_j)≤e^(6w)/min(a_i,a_j): split by the two components and apply ordinary squared triangle to (5). Correlations between C_i,C_j are allowed.

## 4. Comparable pair and diagonal spectral-cut conductance

For a single block test Hermitian z subtract a median; its nonempty positive/negative spectral level sets have s≤a_i/2. For a pair i≠j let z=[[0,x],[x*,0]] on the internal two-block space. Every positive/negative nonzero level cut has s≤min(a_i,a_j), and its spectral projection P has internal trace contributions t_i=t_j=s/2. This follows from singular value decomposition: the positive/negative eigenvectors are (u_k,±v_k)/sqrt2. Suppose for this subsection a_max/a_min≤e^(12w); the diagonal case is analogous with a_min=a_max=a_i.

For any cut in its chosen internal eigenbasis put w_uv=E|<e_u,C e_v>|² as in §3. Small cuts s≤a_min e^(−8w) have outgoing Ω≥s/4 by row lower bound and entry cap. For other cuts s>a_min e^(−8w) use the exact full-block ON-basis commutator sum tested on the internal P:
 (1/N) Σ_{F∈ON(Herm A)} ||[F^{int},P]||_F²
                   =2Σ_{k in test blocks} b_k^(−1)(a_k t_k−t_k²).       (6)
Here F^{int} denotes its internal matrices on the chosen one or two blocks, NOT all b physical copies. The 1/N factor is deliberate. To derive (6), the ON basis on a block has internal entries scaled by sqrt(N/b_k). The two Casimir contractions are (N/b_k)a_k I and (N/b_k)Tr(P_kk)I, respectively. If the single global I is omitted, its internal commutator on P vanishes, so (6) is unchanged. For the all-independent-traceless intermediate case, omit its separate scalar vectors sqrt(N/(a_k b_k))I_{a_k}; on a diagonal cut their commutators vanish, on an equal-weight two-block cut the omission costs s/(2a_i b_i)+s/(2a_j b_j). If both a_i,a_j≥2, this subtracts at most a fixed fraction of (6); for example the kth leading term in (6) equals (s/b_k)(a_k−s/2)≥s a_k/(2 b_k), and omitted term s/(2a_k b_k) is at most 1/a_k² times it. In the intermediate case a_i=1 blocks were discarded.

Thus for the stipulated full or traceless-inclusive good blocks the full V sum is ≥c e^(−3w)R s by (3). The projection missing from E costs at most 4 Σ_k m_k/b_k: the commutator with P of op norm one is bounded by twice the internal Frobenius norm, and ||P_k F P_k||²_{2,N}=(b_k/N)||F_k^{int}||_F². For good comparable blocks this cost is ≤C e^(−40w+3w+12w)R a_min, negligible against R s e^(−3w) ≥R a_min e^(−11w). Hence the original soft Q core lower bound gives
 (2/N) Ω = (1/N) E||[C,P]||_F²
        ≥(e^(−C_B w)/d) c e^(−3w)R s.
As R=d/N the outgoing weight is at least exp(−O_B(w)) s. Combining with small-cut estimates supplies a uniform h=exp(−O_B(w)) conductance on every one-block median level cut and every comparable two-block nonzero positive/negative level cut.

The elementary spectral layer-cake Cheeger proof from SHA58d2eada §6 applies verbatim (now on internal eigenvalue lists): integrate outgoing over levels of squared positive part, then Cauchy with row upper 2 gives Dirichlet ≥(h²/4) sum of squared positive part, and similarly negative. Add them and subtract the mean on diagonal blocks. Consequently each one-block test has
 E||[C_i,z]||_F² ≥ c h² ||z−tr_{a_i}(z)I||_F².
For the off-diagonal z built from x, both the energy and norm equal twice the energy/norm of the directed block x, so
 E||C_i x−x C_j||_F² ≥ c h² ||x||_F²                         (7)
for comparable internal dimensions.

## 5. Disparate internal sizes: direct cross-term bound, no missing-space amplification

For i≠j with a_max/a_min>e^(12w), use arbitrary SVD x=Σ_{k=1}^s σ_k u_k v_k*, s≤a_min. Expanding the ordinary squared error,
 E||C_i x−x C_j||_F²
 =Tr(x* S_i x)+Tr(x S_j x*)−2 Re ETr(x* C_i x C_j).
The first two sum ≥||x||_F². In SVD coordinates, the absolute cross sum is bounded by Cauchy:
 |ETr(x* C_i x C_j)|
 ≤ [Σ_{p,q}σ_pσ_q E|C_i(p,q)|²]^(1/2)
   [Σ_{p,q}σ_pσ_q E|C_j(q,p)|²]^(1/2).
On the small side this squared factor ≤2Σ σ² by row/column S1 upper bound and 2σ_pσ_q≤σ_p²+σ_q². On the large side (5) gives ≤(e^(5w)/a_max)(Σσ)^2≤ e^(5w) (a_min/a_max) Σσ². Thus |cross|≤sqrt(2)e^(−3.5w)||x||_F². For large N this yields a fixed gap ≥1/2 without requiring comparable m_i or a separate one-dimensional test. The argument uses no independence of the two internal block fields.

Combining §4, §5, and the exact multiplicity-entry orthogonal splitting §3 proves (1).

## 6. Consequence and boundary of the proof

When all good physical multiplicity blocks have the verified intrinsic gap, (1) supplies the central input to the weighted Stinespring normalizer/router on true Hellinger covariance (separate horizontal-index proof). In passing from (1) to the native two-sided Gini lower-bound contradiction, good-block estimates apply only to matrix components supported in P_g H. The rank fraction (4) must be charged directly as a loss of physical transition mass, not divided by κ. Our source proves the intrinsic spectral gap and its precise good-block scope; it does not assert an unproved Stinespring router bad-block handling. In the no-multiplicity case direct physical projection compression SHA58d2eada §7 already supplies that final step. For arbitrary exact multiplicities the weighted router must use its appropriate rectangular trace weights, not the no-multiplicity projection formula.

Even with that router step, the central exact algebra hypothesis is a major remaining condition: genuine approximate V with weighted near-Lie closure, hard/soft covariance and Hellinger rate has not been rounded to this matrix algebra. Simple nonstandard irreducible compact Lie spaces are outside this statement. No actual BGS degree-two or full universality proof follows without the missing native identifications.
