# Simple-spectrum Planck rounding preserves the static exterior reduction and repeated-label gap, but not the complete static trace

**Registry:** BGS-TRACE-1952. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Complement to the reviewed Planck rounding obstruction, at the actual deterministic static target.** This is a genuine unitary countermodel to an inference from robust native data. The model is not the literal kick-cat unitary. Indeed the exact generator-diagonal phase family is provably a distinguishing structural restriction, quantitatively at the Planck scale unless the native word is already resonant.

Use the actual literal odd-dimensional native \(U_N\), its exact generator eigenbasis used in TRACE1450/1451/1452/1918, and the same centered kick-diagonal decomposition \(P\oplus R\) of the traceless adjoint space, with \(\operatorname{rank}P=N-1\). Retain the actual physical coordinate phase \(Z_N\) and its coordinate/affine projectors as well. Choose \(d_N=\lfloor3N/2\rfloor\) and use the exact same spectral basis as \(U_N\):
\[
 U_N=S_N\operatorname{diag}(e^{i\theta_a})S_N^*,
 \qquad h_a\in\mathbb Z\text{ nearest to }d_N\theta_a/(2\pi)
         \pmod {d_N}.
\]
For \(t_N\in\{1,2\}\) to be selected below define
\[
 V_N=S_N\operatorname{diag}
                  (e^{2\pi i h_a/d_N+i t_N a/N^3})S_N^*,
                     \qquad 1\le a\le N.                       \tag{1}
\]
In this source \(V_N\) denotes the new **unitary**, not the canonical statistic. Denote the latter for a general unitary \(V\) by
\[
 \mathcal V_N(V)=N^{-2}\sum_{m\ge1}w(m/N)|\operatorname{Tr}V^m|^2,
              \qquad w(x)=16(1-4|x-3/2|)_+^2 .
\]

**Theorem.** For all sufficiently large odd N the choice (1) can be made so that the following hold.

* \(V_N\) has simple spectrum, commutes with the literal \(U_N\), and \(\|V_N-U_N\|\le\pi/d_N+2/N^2=O(N^{-1})\). Its single selected clock satisfies \(|\operatorname{Tr}V_N^{d_N}|/N\to1\), hence \(\liminf\mathcal V_N(V_N)\ge16\); the deterministic common-origin weak Sine₂ limit fails as in the previous rounded model. All previously established robust affine/marked/raw norm information survives.
* Write \(\widetilde Q=\operatorname{Ad}V_N|_{I^\perp}\), decomposed in the **unchanged literal generator basis**, with blocks \(\widetilde A,\widetilde B,\widetilde C,\widetilde D\). Its static exterior
\[
          \widetilde S_0=\widetilde D+
                            \widetilde C(I-\widetilde A)^{-1}\widetilde B
\]
is unitary, has stationary multiplicity exactly \(N-1\), and has the same unconditional signed canonical and uniform positive Abel comparison as TRACE1450, with \(\widetilde Q\) in place of the literal adjoint. The fixed finite-memory polar comparison of TRACE1451 also survives (full statistics, not an asserted exact polar stationary multiplicity). In particular
\[
 \boxed{\quad\liminf_N N^{-2}\sum_{m\ge1}w(m/N)
              \big(\operatorname{Tr}\widetilde S_0^m-(N-1)\big)
                  \ \ge\ 16-8/3=40/3.\quad}                    \tag{2}
\]
* The actual repeated static full-label deletion mechanism of TRACE1918 is stable: \(\|(\widetilde S_0^{\circ2})^2\|\le\widetilde\rho<1\) eventually, and the strict-middle entry upper bound still tends to zero. Consequently all the same specified fixed-order repeated-label signed macroblock subtotals are exponentially small even though the full normalized nonstationary static trace has (2).
* The model \(V_N\) lies outside the entire exact generator-phase family \(D_\omega U_N\), with \(D_\omega\) any diagonal unitary in the literal generator basis. Quantitatively, let \( \Delta_N=1-|\operatorname{Tr}U_N^{d_N}|/N\), let \(\rho<1\) be the actual centered stochastic singular gap in that basis, and use normalized matrix Hilbert--Schmidt norm \(\|M\|_{2,N}=N^{-1/2}\|M\|_{\rm HS}\). Then with the positive constant \(C_\rho=1+\sqrt{2/(1-\rho)}\),
\[
 \boxed{\quad
 \inf_{D_\omega}\|V_N-D_\omega U_N\|_{2,N}
   \ \ge\
   \frac{(\Delta_N-2d_N/N^2)_+}{\sqrt2\, C_\rho\,d_N}.
       \quad}                                                  \tag{3}
\]
Thus unless the actual literal map already has an almost maximal normalized trace at this clock, this rounded commutative perturbation cannot be reproduced by an exact generator-diagonal kick phase change even to normalized HS accuracy \(o(N^{-1})\). No claim that every nearby unitary in that phase family retains the same eigenvectors is made.

All statements hold in particular along the original \(41\)-power tower. The conclusion is an obstruction showing that high-rank microscopic diffusion, static reduction, and selected repeated-mask gap estimates, even in conjunction with the robust phase-marked design, cannot by themselves prove the native deterministic nonstationary static trace cancellation. Exact additional native phase structure is necessary.

## 1. Simple spectrum and a robust resonant clock

For fixed t=1 or 2, the phase perturbation from the rounded root is at most \(2/N^2\). If two rounded roots coincide, their distinct indices receive distinct shifts. If their roots differ, their circular root separation is at least \(2\pi/d_N\), greater than \(2/N^2\) for large N. Thus (1) has simple spectrum including the modular seam, and spectral rounding plus the additional small phase gives the bound on \(\|V_N-U_N\|\). At clock \(d_N\) the rounded roots disappear; consequently
\[
 \|V_N^{d_N}-I\|\le 2d_N/N^2=o(1),\qquad
 \left|\operatorname{Tr}V_N^{d_N}/N-1\right|\le 2d_N/N^2 .
\]
The same nonnegative single-clock lower bound proves \(\liminf\mathcal V_N(V_N)\ge16\). In unfolded units the eigenangles differ from the rounded lattice by at most \(1/(\pi N)\); the forbidden pair distance interval \((1/4,5/12)\) used in the reviewed rounded source remains separated from every perturbed lattice difference for large N. Thus the same bounded continuous common-origin two-window test excludes weak Sine₂ without any moment integrability hypothesis.

The norm change is still O(N^-1). The previously reviewed rounded-model proof of stability of the affine two-step gaps, balanced/unbalanced/sparse marked moments, opposite-sign representation total-hop gaps, actual equal-offset \(P_-\) endpoint \(N^{-2/3}\) pair gap on two traceless factors, and raw \(\kappa\) block bounds uses only this norm scale, the unchanged projectors, fixed tensor degrees and exact unitary reductions. It applies unchanged to this simple-spectrum decoration.

## 2. Microscopic diagonal diffusion is itself Planck-norm stable

Write \(Q=\operatorname{Ad}U_N|_{I^\perp}\). The actual TRACE1450 high-rank microscopic overlap hypothesis states that there exist projections \(H_N\le P\), with \(\operatorname{rank}(P-H_N)=o(N)\), for every fixed \(C>0\) satisfying
\[
 \sup_{|\zeta|=1}
        \|H_N {\bf1}_{|\lambda-\zeta|\le C/N}(Q)\|
                      \longrightarrow0.                        \tag{4}
\]
This is the actual regular-energy microscopic diffusion theorem used in that source (ordinary operator norm of the product of two projections). Since \(\|\widetilde Q-Q\|\le 2\|V_N-U_N\|\le K/N\) with fixed K, the **same H_N** has (4) for \(\widetilde Q\). Indeed, for any unit vector x in
\(\operatorname{ran}\widetilde\Pi=\operatorname{ran}{\bf1}_{|\lambda-\zeta|\le L/N}(\widetilde Q)\),
\[
          \|(Q-\zeta)x\|\le(L+K)/N .
\]
For any fixed \(R_0>0\) let \(\Pi={\bf1}_{|\lambda-\zeta|\le R_0/N}(Q)\). By the unitary spectral theorem
\[
 \|(I-\Pi)x\|\le(L+K)/R_0,\qquad
 \|H_Nx\|\le\|H_N\Pi\|+(L+K)/R_0 .
\]
Taking the supremum over x and \(\zeta\), letting N→∞ and then \(R_0\to\infty\), proves the stated uniform diffusion. This argument does not bound the full microscopic spectral count, and is valid even for intervals containing degenerate eigenvalues of the adjoint.

The centered compression \(\widetilde A\) obeys \(\|\widetilde A-A\|\le K/N\), hence it retains a fixed strict singular gap. The unitary graph identity, scattering derivative, determinant elimination, count squeeze and sharp local determinant logarithm of TRACE1450 apply on this same fixed P/R decomposition: their only structural inputs are a unitary on the centered space, \(\operatorname{rank}P=N-1\), the strict gap for A, and the high-rank overlap (4). In particular the weighted microscopic mass bound
\(\operatorname{Tr}(P\widetilde\Pi)=o(N)\)
follows exactly as in TRACE1450, since the rank-H_N part contributes at most \(N\|H_N\widetilde\Pi\|^2=o(N)\) and the complement rank is o(N). There is no assumption on total spectral projection ranks. The exact generator left-phase factorization section of TRACE1450 is **not** used and is not preserved. More explicitly, its unconditional determinant transfer uses just the graph relations and the weighted microscopic mass, proving
\[
 N^{-2}\sum_m w(m/N)(\operatorname{Tr}\widetilde Q^m-
                              \operatorname{Tr}\widetilde S_0^m)=o(1)
\]
for the present continuous compact window with finite second distributional derivative of \(t w(t)\); it also proves the same uniform o(1) normalized Poisson trace difference for radii \(e^{-a/N}\), \(a\in[a_0,a_1]\subset(0,\infty)\), \(|\theta|\le L/N\). The determinant proof needs no simple spectrum; the simplicity introduced here is to fix the stationary pedestal.

In this fixed generator basis the full stochastic matrix is \((|V_N(i,j)|^2)\), still doubly stochastic, and its maximum entry is bounded by \(2\max |U_N(i,j)|^2+2\|V_N-U_N\|^2\), retaining a fixed polynomial decay. Thus the SVD argument of TRACE1451 also applies: centered A has HS norm square at most N times this maximum, has a fixed singular gap, and a fixed power admits rank-o(N) plus O(N^-3) norm splitting. Its fixed finite-memory polar comparison uses these inputs and the same full signed and positive transfer. The exact left phase factorization of the resulting polar matrix, not its transfer, is the part not asserted for this model.

## 3. Exact stationary removal and the nonstationary static contradiction

Unitarity and the graph equation \(\widetilde Q(Xy,y)=(Xy,\widetilde S_0y)\), \(X=(I-\widetilde A)^{-1}\widetilde B\), show \(\widetilde S_0\) is unitary and identify its fixed space bijectively with the fixed space of \(\widetilde Q\). As \(V_N\) has simple spectrum, the full adjoint fixed space consists of its diagonal operators in its eigenbasis and has dimension N; after removing the single scalar matrix its fixed multiplicity is N−1. Thus the exact stationary pedestal in the static exterior is N−1, not a possibly large accidental eigenphase multiplicity from undecorated root rounding. Also all relevant static traces are real: the adjoint antiunitary involution \(X\mapsto X^*\) commutes with the full adjoint, preserves the centered generator-diagonal and exterior spaces, and commutes with the Schur formula and its inverse; hence static eigenvalues occur in conjugate pairs with equal multiplicity.

The scalar trace difference between \(\operatorname{Tr}\widetilde Q^m\) and \(|\operatorname{Tr}V_N^m|^2\) is exactly one, costing O(N^-1) in the normalized weighted sum. The static fixed-space contribution is
\[
        (N-1)N^{-2}\sum_m w(m/N)\longrightarrow
                             \int_0^\infty w(t)\,dt=8/3 .
\]
Combining the signed transfer and single-clock lower bound proves (2). The same scalar and stationary subtraction can be made on both sides of the uniform positive Abel transfer; no total positivity count criterion is inferred.

## 4. Static complex-square gaps and repeated full-label deletion also survive

Let \(S_0=D+C(I-A)^{-1}B\) be the literal static exterior. Each perturbed block differs in norm by O(N^-1), and both centered interior resolvents \((I-A)^{-1},(I-\widetilde A)^{-1}\) are uniformly bounded. Their difference obeys the resolvent identity with middle factor \(\widetilde A-A\). Subtracting the Schur formulas therefore gives
\[
                     \|\widetilde S_0-S_0\|=O(N^{-1}).           \tag{5}
\]
In the fixed exterior coordinate labels let \(J:e_a\mapsto e_a\otimes e_a\) be the diagonal inclusion isometry. For every matrix T on that space,
\( T^{\circ2}=J^*(T\otimes T)J\), the complex entrywise square. Therefore
\[
 \|\widetilde S_0^{\circ2}-S_0^{\circ2}\|
                     \le2\|\widetilde S_0-S_0\| .
\]
Both complex squares are contractions; their squared powers differ by at most another factor two. Hence the true uniform two-step same-label bound of TRACE1918 remains strict. Since the literal maximum entry of S0 tends to zero by TRACE1452/1918, (5) transfers this to \(\widetilde S_0\) too. Exact signed wire tensor/record grouping and finite Möbius coarsening of TRACE1918 now apply to the rounded exterior without geometric reproof, deleting the same specified repeated full-label macroblock patterns at fixed positive Heisenberg bands. At any fixed number of disjoint equal-length macroscopic ordered blocks, their exact repeated-pattern subtotal is o(1) after canonical normalization, while the full exterior weighted trace retains (2) after subtracting its exact stationary pedestal. Thus the remaining all-distinct sector really can carry an anomalous deterministic nonstationary value under all these stable estimates.

## 5. Exact generator phase family rigidity and its quantitative distinction

Let \(P_{\rm st}=(|U_N(i,j)|^2)\) in the literal generator basis; this is the native stochastic matrix of TRACE1363/1366 with centered singular gap \(\rho<1\), also the gap used for A in TRACE1450. For any diagonal generator unitary \(D=\operatorname{diag}(d_i)\), with \(d=(d_i)\) and \(\bar d=N^{-1}\sum_i d_i\), direct entry expansion gives
\[
 \|[D,U_N]\|_{2,N}^2
  =N^{-1}\sum_{i,j}|d_i-d_j|^2(P_{\rm st})_{ij}
  =2N^{-1}(\|d\|_2^2-\operatorname{Re}\langle d,P_{\rm st}d\rangle)
  \ge 2(1-\rho)\|D-\bar d I\|_{2,N}^2 .                         \tag{6}
\]
The stochastic matrix fixes constants on either side, and its centered singular bound holds also on complex vectors by complexification; hence Cauchy--Schwarz proves the last inequality. Thus if a commuting unitary \(V\) lies in the same exact left generator-phase family \(D U_N\), its ratio H=VU_N^*=D commutes with \(U_N\), and (6) makes D scalar. This is a rigidity statement specifically for perturbations with the common exact spectral basis. For our two choices (1), the ratio \(V_{t=2}V_{t=1}^*\) has eigenphases \(a/N^3\), non-scalar. The two ratios to \(U_N\) cannot both be scalar, so select t_N with non-scalar ratio, proving that it lies outside the entire exact native generator left-phase family.

For the quantitative assertion let \(H=V_NU_N^*\) (unitary and commuting with \(U_N\)). For every diagonal generator unitary D,
\(\|[D,U_N]\|_{2,N}\le2\|D-H\|_{2,N}\).
By (6) and triangle,
\[
   \inf_{c\in\mathbb C}\|H-cI\|_{2,N}
       \le C_\rho\|H-D\|_{2,N},
                    \qquad C_\rho=1+\sqrt{2/(1-\rho)} .
\]
For any unitary H the normalized HS distance to the circle of scalar unitaries is at most \(\sqrt2\) times the distance to the complex scalar line: put \(b=|\operatorname{Tr}H|/N\in[0,1]\), then the two squared distances are \(2(1-b)\) and \(1-b^2\), respectively. Since H commutes with \(U_N\), \(V_N^{d_N}=H^{d_N}U_N^{d_N}\). For every \(|\lambda|=1\),
\[
 \begin{split}
 \Delta_N
   &=1-|\operatorname{Tr}U_N^{d_N}|/N\\
   &\le |1-\operatorname{Tr}V_N^{d_N}/N|
      +|\operatorname{Tr}(V_N^{d_N}-\lambda^{d_N}U_N^{d_N})|/N\\
   &\le 2d_N/N^2+d_N\|H-\lambda I\|_{2,N}.
 \end{split}
\]
Here normalized trace is bounded by normalized HS norm, and unitary telescoping gives the last bound. Infimizing over \(\lambda\), then using (6)'s consequence and \(\|H-D\|_{2,N}=\|V_N-DU_N\|_{2,N}\), proves (3). The scale in (3) is the same Planck scale as the upper operator-norm rounding change if the native trace deficit is bounded away from zero.

In the actual native model, varying diagonal kick phases in the same generator basis leaves A,B bare and multiplies C,D on the left by the exact diagonal exterior pair phase \(\Omega_\omega\), giving the special identity \(S_0(\omega)=\Omega_\omega S_{0,\mathrm b}\) of TRACE1450. Our rounded model explicitly departs from that underlying full-unitary family, despite retaining all the preceding robust static consequences. This is a precise restriction relevant to any future literal phase-cancellation proof; the rigidity does not itself evaluate those coherent signed sums, establish spectral perturbation rigidity with varying eigenvectors, or prove unmarked BGS.
