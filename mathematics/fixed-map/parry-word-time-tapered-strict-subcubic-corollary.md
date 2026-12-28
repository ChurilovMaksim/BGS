# A strictly subcubic squared-logarithmic rank for the actual Parry future-word transfer

**Companion to BGS-TRACE-1833.** Fixed chosen logarithmic-memory Parry word transfer; the upper singular comparison uses a one-time additional \(2b_N\) iterations. The optional lower pressure count uses the other comparison direction at the unshifted clock. No separate claim ID and no matching eigenvalue law.

**Companion to the time-tapered hard-monitor rank.** We transfer a fixed-threshold logarithmic-block estimate to the *actual* finite future transfer, not by identifying the spectra, and not by rechoosing symbolic memory at every error order or power. This gives bounds for the true finite word arrays in their stationary Parry \(L^2\) norm. It implies nothing by itself about the infinite-memory transfer, unmonitored form factor or a gap at the largest singular value.

Use precisely the fixed-coupling tower, normalized conditional predecessor probabilities and genuine unitary cylinder representatives of TRACE-1603 and TRACE-1309. Let the finite word memory be \(v(N)=\lceil C_v\log N\rceil\), and denote its transfer by \(L_{N,v}\). The constant \(C_v\) is fixed once; the integer memory is not constant across levels \(N\). Choose \(C_v\) and logarithmic burn \(b_N=\lceil C_b\log N\rceil\) from TRACE-1603 with comparison accuracy \(A=1\) and clock exponent \(M=1\). These choices are retained at every subsequent power and nuclear-accuracy exponent. Work on the full physical/word spaces or on the same reducing collective isotypic summand on both sides. The hard upper singular count passes to such a reducing restriction by the singular variational principle; this does not transfer a matching lower count to arbitrary summands. If the fibre permutation-trivial summand is excluded, this means the *matching fibre block at every word state* on the word side, not deleting only two arbitrary word vectors.

Let \(D=PQP\) be the actual hard compression, \(L=\log N\), \(m_*=\lceil C_* L^2\rceil\) from the time-tapered theorem, and \(d_*=4-(1/2+10^{-160})D_2<3-10^{-161}\). Then with
\[
             b'_N=m_*+2b_N=\Theta((\log N)^2)
\]
there is an integer \(q_N=O(N^{d_*})\) such that, for large \(N\),
\[
 \sigma_{q_N+1}(L_{N,v}^{\,b'_N})<2/3,\qquad
 \sigma_{2q_N}(L_{N,v}^{\,t})\le (2/3)^{\lfloor t/b'_N\rfloor/2}
 \quad(t\ge0).                                                     \tag{1}
\]
For a small fixed \(c_0>0\), the algebraic count of \(|z|\ge1-c_0/(\log N)^2\) for the actual word transfer is strictly less than \(2q_N\). For any fixed \(A'>0\), after all \(t\ge C_{A'}(\log N)^3\), the rank-\(<2q_N\) truncated SVD has nuclear remainder \(O_{A'}(N^{-A'})\). On a positive Heisenberg band this remainder is at most \(N^{C_{\rm word}}\exp[-cN/(\log N)^2]\), with \(C_{\rm word}\) fixed by the one chosen memory. The word trace is bounded for all \(t\ge1\) by \(2q_N+N^{C_{\rm word}}\exp[-c_0t/(\log N)^2]\). These are upper bounds and approximations; they do not supply a matching resonance count or signed cancellation of the retained component.

**Proof.** By the hard theorem, take \(q_N=\max(1,\#\{j:\sigma_j(D^{m_*})\ge1/2\})\), within the stated bound. TRACE-1603 gives the indexwise comparison on the chosen summand
\[
 \sigma_j(L_{N,v}^{\,m+2b_N})\le \sigma_j(D^m)+O(N^{-1}),\qquad
 \sigma_j(D^m)\le\sigma_j(L_{N,v}^{\,m})+O(N^{-1}),               \tag{2}
\]
uniformly \(0\le m\le N\) and in \(j\). In the **first** inequality put \(m=m_*\le N\), \(j=q_N+1\); for large \(N\), \(1/2+O(N^{-1})<2/3\). This is an upper bound only at the shifted word block; the \(2b_N\) burn is not dropped. It is the only use of comparison error for the upper results. The actual Parry transfer is a contraction (the cylinder conditional expectation of an array weighted by the native unitaries; probabilities are the stationary normalization). Thus all its block singular values are at most one, and those after index \(q_N\) are strictly below \(2/3\). For \(2q_N\) within the dimension the exterior block norm is at most \((2/3)^{q_N}\); use multiplicativity of exterior powers and submultiplicativity of their norms on identical blocks and a residual contraction, and use \(\sigma_{2q_N}^{2q_N}\le\|\bigwedge^{2q_N}\cdot\|\) to obtain the second bound of (1). When \(2q_N\) exceeds the dimension, take the conventional zero padding and the corresponding trivial count.

By Schur triangularization the top \(2q_N\) algebraic eigenvalues, if all with \(|z|\ge\exp[-c_1/b'_N]\), would give exterior spectral radius for the word block at least \(\exp[-2c_1 q_N]\). Choose \(2c_1<\log(3/2)\) to contradict the bound \((2/3)^{q_N}\). Since \(b'_N\le C L^2\), the asserted annulus follows by taking \(c_0\) smaller, uniformly in \(N\); for example \(1-c_0/L^2\ge\exp[-2c_0/L^2]\) for large \(N\). The word Hilbert dimension is at most \(N^4 |\mathcal A|^{v-1}\), where the coding alphabet \(\mathcal A\) is fixed and only admissible words actually occur. Thus it is \(O(N^{C_{\rm word}})\), for instance with fixed \(C_{\rm word}=4+C_v\log|\mathcal A|+1\). Multiplying by the first omitted singular value bounds the nuclear remainder; choose \(C_{A'}\) after this ambient exponent. Summing algebraic eigenvalue powers in this same finite word space gives the trace estimate. No dimensional loss enters the comparison (2) itself, and no direct comparison at a whole Heisenberg clock is needed.

**Optional earlier-time lower, at the opposite comparison direction.** On the full matched permutation complement or full spaces where the hard lower pressure law is available, (2)'s second inequality gives at the *unshifted* clock \(m=2h\), uniformly for integers \(0\le h\le\alpha\log_\lambda N\) with fixed \(0<\alpha<1/D_2\), the lower count
\[
  \#\{j:\sigma_j(L_{N,v}^{\,2h})^2\ge1-N^{-\gamma}\}
   \ \ge\ c N^4\lambda^{-hD_2},\qquad 0<\gamma<1 .
\]
Indeed use the hard estimate at a squared loss \(N^{-2}\) and subtract \(O(N^{-1})\) from its singular values; \(N^{-\gamma}\gg N^{-1}\) and all norms are at most one. For any separately prescribed larger fixed \(\gamma\), first set the one-time comparison accuracy \(A>\gamma+1\), choose the correspondingly larger fixed memory coefficient, and take sufficiently high hard accuracy. Do not silently give this latter conclusion on the previously fixed \(A=1\) word sequence. No matching same-clock word upper pressure law is inferred: (2)'s two directions have different time offsets. This optional lower is not asserted on every individual nontrivial collective irreducible summand.

**Dependencies and boundaries.** Canonical TRACE-1309 (actual normalized word dynamics), TRACE-1603 exact comparison source SHA-256 `88696368fa843dd518c466bb158b373e71899882158fc95f0be5baa510b6dd30`; time-tapered physical result `4567150e65f3e792a42e0fcb7bd1321a346b6c0ecc2f66e52b58de9cc05358dc`; optional physical lower from capped-pressure source `6226f3d5690a2dd67909aa387e1a40a11b1688ec643042b0615ea4b66142096c`. No new externally cited load-bearing theorem. Unlike a comparison redone separately at every \(A'\), the fixed block threshold here succeeds for all later nuclear accuracies with the same genuine logarithmic-memory word matrices. No infinite-memory stability, spectral pin or lower count of word eigenvalues follows.
