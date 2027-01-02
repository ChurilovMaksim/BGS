# Exact invariant stable chirp and a direct native quantum return bridge at Planck scale

**Native companion** to 2f799d37 (weighted geometric cotangent law) and 20873fd1 (long classical leaf overlap). Keep their true corrected terminal marks and weighted nonidentity ordinary Weyl frame, with real smooth compactly supported `χ(ξ)` away from zero (w=χ²), h=N^-1/2, proportional clock m. Identify ordinary Weyl indices and Fourier indices through the actual matched Weyl symbol convention; let `Q_N=Ad(U_N)` on normalized Hilbert--Schmidt space (or its inverse, immaterial in a symmetric lag sum), and `C_{N,χ}` be the diagonal multiplier χ(hk). Then for every fixed L,
```
limsup_N N^-1/2 ||D_geo^w - C_{N,χ} (Σ_{|d|≤L} Q_N^d) C_{N,χ}||_HS
     ≤ Cχ λ_*^{-L/2}.                                   (1)
```
The norm is on the matched Weyl-index space, not between unitarily conjugated abstract spectra. In particular there exists one deterministic L_N→∞, L_N=o(log N), chosen sufficiently slowly and uniformly at all proportional clocks, for which the HS error is o(√N) and the trace-norm error is o(N). The Fejér variant with coefficients 1−|d|/(L_N+1) has the same two errors. These are native short-return statements: no bound for Q_N at proportional long lags, and no determination of the positive signed coherent mode, J₂ or Sine₂. The main new ingredient is the exact cotangent invariance of the *true* stable chirp, not just its approximate unitary synthesis.

## 1. Invariant tensor, with the correct cotangent side

Let F be the actual physical hyperbolic symplectic map, S(x)=P_s(x) its stable tangent projection along the unstable direction. For A=DF(x), exact invariance of the splitting gives S(Fx)=A S(x) A^-1. With the genuine symplectic J, A^-1J=J A^T; hence for the quadratic chirp tensor K=sym(S J) from c089dbcc,
```
K(Fx)=A K(x) A^T,
 (A^-T ξ)^T K(Fx) (A^-T ξ)=ξ^T K(x) ξ.                 (2)
```
This holds exactly, for every integer iterate, without a near-bare replacement of K. It proves that the chirp phase a(x,ξ)=exp(−iπ ξ^T K(x) ξ) is conserved by the cotangent lift. If T_d f=f∘F^d and A_d(x)=DF^d(x), we equivalently have
`a(F^d x,ξ)=a(x,A_d(x)^T ξ)`.
Both formulas are important: replacement by A_d ξ or by its opposite inverse transpose here would invalidate the bridge.

## 2. Fixed-lag commutation in the actual marked basis

Fix L first. Take the unit-modulus periodic ξ-extension of the real chirp used in e6254c3e, now on a sufficiently large box that it agrees with a(x,ξ) on the support of χ and on every A_d(x)^T ξ for |d|≤L there. This is possible by smoothly extending the real phase, preserving unit modulus. Write its absolutely summable ξ-translation series as in e625, `A_h=Σ_ell M_{a_ell(x)} T_{h ell/L_box}`, with summable (1+|ell|)^2 C¹ coefficient norms. The projection K is C¹, not assumed smooth. Prior synthesis yields ||A_h||op=O_L(1), ||A_h* A_h−I||op=O_L(h).

For each k with χ(hk)≠0 and d fixed, directly expand each translated pullback character. Taylor's estimate on the smooth map F^d, with the lifted periodic phase (or local torus lifts), gives
```
 e_k(F^d(x+h ell/L_box))
 =e_k(F^d x)exp(2πi hk·A_d(x)ell/L_box)+O_L(h |ell|²).
```
For large ell the same bound follows trivially when the right side exceeds 2; constants are uniform on the selected k. Summing absolutely over ell gives
```
 A_h T_d e_k = e_k(F^d x) a(x,A_d(x)^T hk)+O_L(h)
             = T_d A_h e_k+O_L(h)
```
in L² (indeed in uniform norm), the last step being exact (2). There are Oχ(N) selected columns. Thus ||[T_d,A_h]χ(hD)||_HS=O_{χ,L}(1). Multiplying the commutator by bounded A_h*, and using the prior norm of A_h*A_h−I times ||T_d χ(hD)||_HS=O(√N), yields
```
 ||χ(hD) A_h* T_d A_h χ(hD) − χ(hD) T_d χ(hD)||_HS
     = O_{χ,L}(1).                                  (3)
```
In the actual Gram convention one may take the transpose/conjugate Fourier identification consistently; a symmetric signed lag sum includes both orientations. No residual polar-factor conjugation of the comparison matrix is necessary.

The exact same-geometric weighted Gram of 2f799d37 differs from the fixed-lag area Gram in normalized HS by at most Cχ λ_*^{-L/2} in limsup. That proof uses the real stability-weighted cyclic library, restores the full corrected mark with weighted positive Gram comparisons and takes all discarded middle offsets into account. Applying (3) at each fixed offset replaces the finite area Gram by the **direct** Fourier compression of Σ_{|d|≤L} T_d, with O_L(1) total HS error.

Finally, match the exact normalized-HS quantum Weyl basis to the finite Fourier labels. The actual fixed-time Egorov estimate for a single e_k, |k|≤C√N, of native_physical_coherent_planck_mask_signed_primitive_complement_deletion, follows from the literal finite Hamiltonian sine remainder:
`||Q_N^d W_k−Op_N(e_k∘F^d)||_{2,N}≤C_d N^-2 |k|³ (1+(|k|/N)^r)=O_d(h)`.
The chosen orientation may replace d by −d. Smooth alias bounds for the fixed pullback in the principal Fourier classes are O_{d,r}((|k|/N)^r), r>1, hence also O_d(h). Summing over the O(N) selected columns and applying the bounded χ on both sides gives O_{χ,L}(1) HS error between the matched classical and quantum compressed symmetric sums. This proves (1).

## 3. Slowly divergent cutoff and positive Fejér version

For each integer L the fixed-L limsup (1) is uniform in proportional m, by the already uniform periodic controls and fixed actual map estimates. Choose deterministic thresholds N_L increasing sufficiently fast, including N_L≥exp(L²), so for N≥N_L the normalized HS comparison is at most 2Cχ λ_*^{-L/2}+1/L. The resulting L_N grows to infinity but is o(log N). All compared matrices act on a coordinate space of dimension Oχ(N), so their trace-norm difference divided by N is bounded by the normalized HS difference times Cχ and tends to zero.

For a fixed Fejér cutoff L, replace each Dirichlet coefficient by 1−|d|/(L+1). The difference from the weighted geometric comparator is bounded, in normalized HS limsup, by its previously controlled tail and
`Cχ Σ_{1≤|d|≤L} (|d|/(L+1)) λ_*^{-|d|/2}`
using the fixed-d leaf-overlap bound 20873fd1 on the leading area Gram after (3); the terms N^1/4+1 in that bound vanish after division by √N at fixed L. The latter series is O(1/L). Thus another common diagonal choice of L_N gives the two asserted Fejér errors. The positive convolution Fejér operator is genuine in the quantum Hilbert space; this does not assert an operator-norm bound, a long-time Fejér estimate, or that its normalized trace determines the amplitude of one exceptional direction.

## 4. Consequence and exact remaining gap

This places the actual geometric negative spectral law of 2f799d37 in the genuine native quantum return algebra at a diverging short clock, with no arbitrary conjugation or rotated marked direction. It also shows precisely why this theorem alone cannot prove microscopic spectral universality. If v_m=U_N^m has normalized HS norm one, Q_N v_m=v_m. Thus for `J_T=Σ_{|d|≤T}(1−|d|/(T+1))Q_N^d`, positivity implies
```
 (T+1)||C_{N,χ}v_m||² ≤ ||C_{N,χ} J_T C_{N,χ}||op.
```
A centered coherent Weyl energy at its natural scale requires the size of this quadratic form at T~N or an independent phase-selection argument. The short comparison in (1) is in normalized HS/trace norm at L_N=o(logN), not a control of that positive possible exceptional mode. No extrapolation of the short-clock geometry to linear-time quantum Egorov has been made. In particular this source neither assumes nor establishes equality of every older bare-strip corrected convention at finite N: it compares the present actual terminal geometric comparator directly to the matched native Q in the stated normalized ideals.
