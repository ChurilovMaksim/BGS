# Collective-commutator improvement of the actual Heisenberg growing-degree/genus corridor

**Registry:** BGS-TRACE-1782. Scoped proof with independent mathematical review; finite controls and Lean kernels are separate; mandatory exact-head checks remain pending.

**Candidate exact quantitative theorem, requiring independent review before integration.** Same literal arithmetic map, full compatible deck law, weak triangular coupling and conventions as the proved adaptive kinetic block and strong Heisenberg growing-genus theorems. No assertion for infinite fixed physical tau or unaveraged pin. The improvement uses the collective Lie algebra, not cancellation between distinct native Fourier seeds.

Let N=41^n, r>=1, beta real, X=N beta^2. The uniform exponential compatible-deck moment error, ordinary trace-norm convergence and relative individual genus conclusions of the previous native theorem remain valid when
\[
 X\to\infty,\qquad Xr^7=o(\sqrt N),\qquad Xr^5(1+n)^2=o(\sqrt N).
\tag{1}
\]
At clocks m>=aN the entry/genus condition is still (r+G)log N=o(X). In particular r=G=floor(N^gamma), X=N^u is admissible whenever 0<gamma<u and u+7gamma<1/2, so every gamma<1/16 is allowed. Earlier sufficient gamma<1/18 is improved. This does not claim optimality or establish the fixed-tau limit.

## 1. Collective algebra: r cubed rather than r fourth

On the ordinary balanced degree-r internal Hilbert-Schmidt fibre write C_v=[sum_{i=1}^r W_v^[i], .]. Vectorization expresses it on 2r legs as a sum of r unit-norm left multiplication factors and r signed right multiplication factors (with transpose on the right, which preserves norms). Its adjoint is the corresponding adjoint sum. The exact bare conjugation D^j transports each slot by the same Weyl covariance. Thus for A,B chosen from any two of C_jv=D^j C_v D^-j and their adjoints, even with arbitrary j,k,v,w,
\[
 ||A||,||B||\le 2r,\qquad ||[A,B]||\le 4r.
\tag{2}
\]
Indeed different tensor legs commute identically; at most 2r same-leg commutators remain, each norm at most 2. This does not depend on dimension, arithmetic labels or clocks.

The earlier effective positive generator is G=sum_v c_v C_v^*C_v with fixed finite positive c_v. Set G_j=D^jGD^-j, so each G_j>=0, ||G_j||<= Cr^2. For factors A,B,C,D from the collective family the identity
\[
 [AB,CD]=A[B,C]D+AC[B,D]+[A,C]DB+C[A,D]B
\]
and (2) give ||[AB,CD]||<=64r^3. Summing the fixed coefficient weights yields uniformly
\[
 ||[G_j,G_k]||\le C r^3.                                      \tag{3}
\]
The global norm bound is Cr^2, so replacing (3) by the crude norm product would lose an entire r factor.

## 2. Contractive noncommutative block splitting

For positive semidefinite matrices A,B (or bounded positive operators on a Hilbert space), real s>=0,
\[
 ||e^{-s A}e^{-s B}-e^{-s(A+B)}||\le \tfrac12s^2||[A,B]||.     \tag{4}
\]
Proof: F(t)=e^{-(s-t)(A+B)}e^{-tA}e^{-tB} has derivative
e^{-(s-t)(A+B)}(Be^{-tA}-e^{-tA}B)e^{-tB}.
The commutator is bounded by t||[A,B]|| by integrating the derivative of e^{-(t-u)A}B e^{-uA}. All exponential factors are contractions, so integrate from 0 to s. No smallness of s||A+B|| is needed. By comparing recursively to the positive sum of previous matrices using (4) and telescoping against contractions, for any order of L positive G_j,
\[
 ||\prod_{j=1}^L e^{-sG_j}-e^{-s\sum_{j=1}^L G_j}||
 \le \tfrac12s^2\sum_{j<k}||[G_j,G_k]||
 \le C s^2 r^3 L^2 .                                         \tag{5}
\]
In particular s=beta^2. Apply it in the true ordered product, not to an independently conditioned law.

Keep the already proved translated arithmetic bounds at every L<=P_n=5N/41:
\[
 A_N(L)=O(L^{-1/5}+(1+n)^2\sqrt N/L),\qquad
 B_N(L)=O((N/L^2+(1+n)/L)^{1/4}),
\]
and ||L^-1 sum G_j-bar G||<=Cr^2(A_N+B_N). Contractive Duhamel for the positive summed generators then bounds the homogenization error of one full block by C(beta^4 r^3 L^2+beta^2 L r^2(A_N+B_N)). A short end block costs at most C beta^2 r^2 L by telescoping each contraction against identity, plus its homogeneous exponential. The earlier uniform renewal estimate
||x_j-(e^{-beta^2G}D)^j||<=C(r^2 beta^2+j r^3|beta|^3)
holds without a total-kinetic-time assumption on the same full cover. Therefore for all j>=1,
\[
 ||x_j-e^{-j\beta^2\bar G}D^j||
 \le C[r^2\beta^2+jr^3|\beta|^3+j\beta^4r^3 L
       +j\beta^2 r^2(A_N(L)+B_N(L))+\beta^2 r^2L].             \tag{6}
\]
No estimate of a product of conditionally averaged maps is used.

## 3. Adaptive length and kinetic time

Define H=sqrt(N) max(r^4,r^2(1+n)^2), U=N/(Xr^3), and L=ceil(sqrt(HU)). Then H/U=max(Xr^7/sqrt(N),Xr^5(1+n)^2/sqrt(N))->0 by (1), H->infty and U/N=1/(Xr^3)->0, hence H<<L<<U and eventually L<=P_n. Consequently beta^2 r^3 L=L/U->0, and beta^2 r^2 L->0. Also (1) implies r=o(N^(1/14)). The translated arithmetic error tends to zero:
- r^2(1+n)^2 sqrt(N)/L <= H/L ->0;
- r^2 L^(-1/5) <= N^(-1/10) r^(6/5)=o(N^(-1/70));
- r^8 N/L^2 <=(H/L)^2 ->0;
- r^8(1+n)/L <= r^4(1+n)/sqrt(N) ->0 because r=o(N^(1/14)) and n=log_41 N.

Thus r^2(A_N+B_N)->0. Also r^2 beta^2->0 and r^6 beta^2=Xr^6/N->0 from (1), so r|beta| and r^3|beta| vanish. The inherited gap lambda_(N,r)>=lambda_*-Cr^2N^-1/6 is uniformly positive eventually because 2/14<1/6. At j0=ceil(C_*/beta^2), fixed large C_*, every term in (6) vanishes. The previously proved unchanged four P/Q block bounds and actual-power tiling now give the identical dimension-independent exponential error C exp(-c beta^2(m-1)) on each true compatible deck. This is precisely the finite-kinetic-time premise of the prior strong theorem: the weighted trace-class fibre return comparison, Haar ordinary trace-norm factor N^(2r), and relative genus error after subtracting known lower terms apply verbatim.

The independent Nissim positive adjacent-genus recurrence and its relative Haar tail are unchanged. For r=G=floor(N^gamma), X=N^u choose gamma<u<1/2-7gamma; exists iff gamma<1/16. Then (1) and (r+G)log N=o(X) hold. Exact numerical example gamma=1/17, u=1/16: u+7gamma=129/272<1/2.

## Scope and dependencies

The earlier native arithmetic block comparison and actual weak-strength weighted renewal are essential hypotheses, already proved in the adaptive and strong Heisenberg sources; this note introduces an independent elementary contractive splitting improvement, not a new verification of those native inputs. The result is a genuine larger weak-strength conditional Heisenberg degree/genus corridor, not an unrestricted-strength or pin theorem. It does not claim that 1/16 is sharp. Independently validate the collective commutator identity, exact contractive splitting, adaptive exponents, and numerical examples before integration; Lean can certify the finite arithmetic inequalities, not the unformalized analytic proof.
