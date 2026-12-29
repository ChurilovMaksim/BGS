# Critical square-root arithmetic subgroup: native unbalanced affine gap from an exact translated-kick quantum echo

**Registry:** BGS-TRACE-1986. Independent scoped mathematical review and finite controls are separate; mandatory integrated-head checks required.


**Native endpoint result, nonzero actual central charge only.** The previous subgroup theorem handles every h=o(√N), with balanced logarithmic gap and unbalanced strict gap. We reach the critical size h=O(√N) for the unbalanced representation by a different exact high-carrier commutator proof: even though the separate generic high-frequency Egorov error can now be of order one, a *relative translated-kick echo* has a fixed smooth principal phase and o(1) operator error. A further exact Weyl conjugation cancels its bare scalar while retaining a nonconstant nonlinear phase of arbitrarily small size. This gives charge support by the actual conditional pair Haar variance. There is deliberately **no balanced gap claim at the coherent square-root threshold**, where low-mode/ambiguity cap arguments cannot simply be continued.

## 1. Statement

Fix C_0>0 and nonnegative fixed actual tensor degrees p,q with p≠q. Keep the literal odd-dimensional native $U_N=K_N M_N$, $K_N=e^{iN\tau A_N}$, $\tau=10^{-80}$, and the actual primitive modulation Z=W_{v_0}, $v_0=(0,1)$, in the native ordinary-lift Weyl convention. For any positive divisor h of N with h≤C_0√N set K=N/h. On $R_{p,q}$use $V=R_{p,q}(U_N)$, $D_0=R_{p,q}(Z)$, and exact subgroup affine projectors
\[
 P_c^{[h]}=K^{-1}\sum_{m\bmod K}e_K(-cm)D_0^{hm} .
\]
For arbitrary affine residues c_j modulo K and arbitrary low coset representatives $b_j^0\in\{0,\ldots,h-1\}$,
\[
 \boxed{\|P_{c_2}^{[h]}V D_0^{b_1^0}P_{c_1}^{[h]}V D_0^{b_0^0}P_{c_0}^{[h]}\|
                       \le\rho_{p,q,C_0}<1}                        \tag{1}
\]
for all sufficiently large odd N, uniformly in h, residues and coset representatives. This extends the subsquare-root theorem for nonzero actual charge. The same strict bound holds with an arbitrary finite-dimensional spectator of the class of [native stable actual affine gap arbitrary bare spectator and joint decoupling](https://github.com/ChurilovMaksim/BGS/blob/main/mathematics/fixed-map/native_stable_actual_affine_gap_arbitrary_bare_spectator_and_joint_decoupling.md): replace V,D_0 by their tensor products with fixed unitaries $V_B,D_B$, $D_B^N=I$, such that the commutator of $D_B,V_B^{-1}D_BV_B$ is scalar. In particular arbitrary bare tensor degrees may be carried, with no bound on spectator dimension. This extension follows because the second commutator below is exactly identity on such a spectator; no spectator semiclassics enter.

## 2. Exact one-point critical echo estimate

We provide the high-frequency estimate in full at one physical endpoint; fixed-degree tensorization will then suffice. Write $a(z)$for the literal ordinary midpoint generator symbol of A_N, a real finite Fourier polynomial in the consistent phase coordinates used in the reviewed native exact Egorov. For the primitive direction $v_0$, let $e=Jv_0$ be its exact physical translation direction (the consistent globally reversed sign makes no difference to the following nonvanishing). For real s in a fixed bounded small interval set
\[
       A(s)=\operatorname{Op}_N(a(\cdot+s e)),\qquad
       K(s)=e^{iN\tau A(s)},\qquad E(s)=K(0)^*K(s).
\]
These are exact Hermitian generators and unitaries on the same quantum fibre. In particular at $\eta=h/N$, exact Weyl covariance says $K(\eta)=W_{h v_0}K(0)W_{-h v_0}$. This uses the ordinary integer-lift character product; as $v_0$ is primitive along a coordinate axis, its powers have no modular-half parity ambiguity. The full ordinary Weyl translation conjugation is independent of such scalar choices in any case.

Differentiating the exponential by Duhamel in the shift parameter s gives the **exact right-generator identity**
\[
     E'(s)=E(s)iN B(s),\qquad
     B(s)=\tau\int_0^1 e^{-iN\tau u A(s)} A'(s)e^{iN\tau u A(s)}\,du .   \tag{2}
\]
Here $A'(s)=\operatorname{Op}_N(\partial_e a(\cdot+s e))$exactly, B(s) is Hermitian, and its symbol has a smooth principal part $b_s(z)$ satisfying
\[
       \|B(s)-\operatorname{Op}_N(b_s)\|\le C N^{-2}                 \tag{3}
\]
uniformly for s in that fixed interval. Indeed apply the same literal fixed-time sine/Duhamel Egorov estimate used in TRACE1917/1932 to the fixed smooth uniformly translated symbol $\partial_e a$at times τu between 0 and τ. Its classical pullback under the translated kick has uniformly bounded smooth derivatives in z,s,u of every fixed order. The underlying quantum residual uses $N^{-2}\sum |k|^3|\hat f(k)|$and is uniform over this compact shift/time family. Integrating gives (3); explicitly $b_s$is τ times the integral of the corresponding classical pulled-back derivative. We require no derivative estimate on the quantum remainder. In particular $b_s$ and its first shift derivatives are fixed smooth real functions with uniform spatial derivatives (from the smooth parameter family of classical kick flows).

Pass to $\mathcal E(s)=M_N^* E(s)M_N$and $\widetilde B(s)=M_N^*B(s)M_N$; exact bare covariance transforms $b_s$to a fixed smoothly composed symbol $\tilde b_s$with Fourier labels transformed by the verified backward cat matrix. Equation (3) and the uniform smooth bounds are unchanged up to fixed constants. Put $A=W_{hv_0}$(this A denotes the Weyl unitary, not the generator), $\delta=h/N$, and $\mathcal E_\delta(s)=A\mathcal E(s)A^*$. Its exact right generator is $A\widetilde B(s)A^*$, whose principal symbol is the translated $\tilde b_s(z+\delta e)$, by the exact Weyl character covariance of each integer coefficient (ordinary integer lifts including aliases). Define the unitary quotient $F(s)=\mathcal E_\delta(s)\mathcal E(s)^*$. Its *exact* derivative is
\[
      F'(s)=F(s)iN\,\mathcal E(s)\big(A\widetilde B(s)A^*-\widetilde B(s)\big)\mathcal E(s)^* .    \tag{4}
\]
This follows by differentiating each factor with its right generator; no splitting approximation is made to the original kick. Taylor in the classical shift δ and parameter s, with (3), gives in operator norm for 0≤s≤η
\[
       A\widetilde B(s)A^*-\widetilde B(s)
                         =\delta\operatorname{Op}_N(g_*)
                                  +O(\delta s+\delta^2+N^{-2}),\qquad
                g_*:=\partial_e \tilde b_0 .                       \tag{5}
\]
Indeed the ordinary spatial Taylor remainder is bounded in any fixed C^j norm, and fixed sufficiently many Fourier derivatives bound the operator norm. The two quantum errors in (3) are bounded directly (no division by δ). The real symbol g_* is a fixed smooth periodic function, independent of h,N.

For **any fixed smooth symbol f**, uniformly with bounded fixed smooth norms,
\[
              \|\mathcal E(s)\operatorname{Op}_N(f)\mathcal E(s)^*
                            -\operatorname{Op}_N(f)\|\le C_f s .   \tag{6}
\]
To prove this, differentiate along its exact right-generator path; its derivative is $iN\mathcal E(s)[\widetilde B(s),\operatorname{Op}_N f]\mathcal E(s)^*$. The bare-transformed (3) and fixed smooth Weyl product imply $N\|[\operatorname{Op}_N(\tilde b_s),\operatorname{Op}_N(f)]\|\le C_f$uniformly (sum Fourier coefficient products using $N|\sin(\pi\omega(k,l)/N)|\le C|k||l|$); the quantum remainder O(N^-2) contributes O(N^-1). Thus ordinary integration proves (6). In particular we need not assert that the unitary $\mathcal E(s)$ itself is close to identity in operator norm at s∼N^-1/2.

Combining (5) with (6), the right generator in (4), after the N multiplier, differs from the constant $N\delta\operatorname{Op}_N(g_*)$by $O(N(\delta s+\delta^2+N^{-2}))$. Unitary Duhamel comparison on 0≤s≤η now yields
\[
             F(\eta)=\exp(iN\eta\delta\operatorname{Op}_N(g_*))
                      +O(N\eta\delta(\eta+\delta)+\eta/N).           \tag{7}
\]
For $h\le C_0√N$, $N\eta\delta=h^2/N=:\kappa_N\le C_0^2$, so the error is O_{C_0}(N^-1/2). The ordinary fixed-symbol product law also gives uniformly for bounded real κ,
\[
            \exp(i\kappa\operatorname{Op}_N(g_*))
                                     =\operatorname{Op}_N(e^{i\kappa g_*})+O(N^{-1}).     \tag{8}
\]
For completeness differentiate the quantized exponential symbol in κ; the difference from the exact right-generator equation is the ordinary fixed-smooth Weyl product residual O(N^-1) by absolute Fourier summation of its phase difference. Its fixed smooth seminorms are uniform in |κ|≤C_0². Duhamel on that bounded κ interval gives (8). No high-frequency calculus is invoked in (8).

Now set b=h w, w the exact backward Weyl image of v_0, so bare covariance gives $M_N^*W_{hv_0}M_N=W_b$up to an irrelevant scalar (exact in modular convention). The actual subgroup power $U_N^{-1} Z^h U_N$is therefore $\mathcal E(\eta) W_b$up to that scalar, since $K(0)^* W_{hv_0}K(0)=E(\eta)W_{hv_0}$. The one-point commutator
\[
          G_N=(U_N^{-1}Z^hU_N)^{-1}\, Z^h\,(U_N^{-1}Z^hU_N)\,Z^{-h}
\]
then has the exact product identity
\[
         G_N=\gamma_N W_{-b}[\mathcal E(\eta)^*\mathcal E_\delta(\eta)]W_b,
                       \qquad \gamma_N=e_N(\omega(hv_0,b)).          \tag{9}
\]
Indeed insert $\mathcal E(\eta)^*W_{hv_0}\mathcal E(\eta)W_{-hv_0}$in the commutator and use the exact scalar Weyl commutation of $W_{hv_0},W_b$. Also $\mathcal E^*\mathcal E_\delta=\mathcal E^* F\mathcal E$; by (6) at f=e^{iκ_N g_*}, (7)–(8) and the small Weyl translation by b/N, (9) yields the native **critical commutator estimate**
\[
              \boxed{G_N=\gamma_N\operatorname{Op}_N(e^{i\kappa_N g_*})
                                    +O_{C_0}(N^{-1/2}) .}           \tag{10}
\]
All errors are in ordinary one-point operator norm. The scalar γ_N is not approximated or dropped: below it cancels in a further exact commutator. Fixed tensor degree allows simple operator product telescoping of (10) across endpoints, with no loss polynomial in dimension. This solves the critical high-carrier issue by a relative echo, rather than applying a high-frequency Egorov estimate beyond its rate. 

The symbol g_* is nonconstant at the literal coupling. Indeed the integral defining b_0 gives $b_0=\tau\partial_e a+O_{C^1}(\tau^2)$, quantitatively with a fixed constant far smaller than τ^-1. To see the required margin explicitly, the native ordinary symbol has finite support of label length at most 10 and coefficient mass <2 (equivalently the first-jet bounds in TRACE1917). Its derivative norms through order three are bounded by $2(20\pi)^3$up to fixed two-dimensional norm factors, so even $10^8$is ample. Uniform C^1 deviation of its time-uτ Hamiltonian flow from identity is ≤$10^{11}\tau$by the integral and variational equations (including the harmless 2π normalization); applying the C^2 derivative bound of $\partial_e a$in the integral gives C^1 remainder ≤$10^{21}\tau^2$. The fixed backward cat derivative increases this by bounded factors; $10^{24}\tau^2$suffices for g_*'s uniform error after one derivative. Choose the literal nonzero coefficient at l=(1,−1), $|c_l|=1/400$, transformed to $k_*=(7,−5)$under backward bare covariance. The two nonzero directional pairings are $l\cdot e=-1$and $k_*\cdot e=-7$in the stated sign convention. Thus the leading coefficient of $g_*=\partial_e\tilde b_0$at k* has magnitude $28\pi^2\tau/400>.6\tau$, far greater than $10^{24}\tau^2$ for the named literal coupling. The scalar phases of the metaplectic matrix do not affect its exact covariance. This supplies a nonzero Fourier stripe of g_* using the same actual generator coefficient as the maintained affine charge derivative; there is no assumption that a generic perturbed cat has this coefficient.

## 3. Second commutator and charge balance at critical scale

Suppose (1) fails uniformly. Take unit near-survivors with L→0. By compactness, pass to a subsequence with $\kappa_N=h^2/N\to\kappa\in[0,C_0^2]$. If κ=0 the already proved subsquare-root subgroup unbalanced gap applies on this sequence (the envelope can be chosen to contain it), a contradiction. For arbitrary spectators in this branch, combine the actual-only modulus-one charge argument of TRACE1982 with the sharp one-point Fourier estimate of TRACE1981: the growing-carrier cost is $O(N^{-2}(1+h)^4)=o(1)$ when $h^2/N\to0$, and the rounding error $O(h^2/N)$ and Weyl product residual $O(h/N)$ still vanish. The bounded-$h$ argument is already spectator-stable. No balanced estimate is required in this branch. Thus κ>0.

The exact projective all-power fixing of the subgroup theorem (its equation (3)) holds without change for this near-survivor, because it is a finite projection identity. It applies to hth powers of D0 and of the conjugate observation $D'_{-1}$with coset translation $Z^{b^0_0}$. On one endpoint that conjugate power is $Z^{-b^0_0}(U^{-1}Z^hU) Z^{b^0_0}$; since Z powers commute, its commutator with $Z^h$is exactly $Z^{-b^0_0}G_N Z^{b^0_0}$. By (10) this has the same principal symbol and scalar, up to o(1) error uniformly because $b^0_0/N\le C_0/\sqrt N$ is a small smooth-symbol Weyl translation. Denote the coset-adjusted one-point commutator by G'_N.

Choose a fixed real v of sufficiently small nonzero size (specified below) and an integer m_N with $m_N/K\to v$. Form the **second** commutator
\[
        J_N(v)=(Z^h)^{m_N} G'_N (Z^h)^{-m_N}(G'_N)^{-1}.            \tag{11}
\]
The scalar γ_N in (10) cancels exactly in (11). The conjugating Weyl translation has parameter $hm_N/N=m_N/K\to v$. The fixed-symbol ordinary product estimate and Weyl covariance applied to (10) show
\[
          J_N(v)=\operatorname{Op}_N(e^{i\kappa F_v(z)})+o_{op}(1),
                         \qquad F_v(z)=g_*(z+v e)-g_*(z).             \tag{12}
\]
Indeed multiply the two bounded smooth-symbol quantizations and their conjugates; the O(N^-1/2), O(N^-1) and parameter convergence errors all vanish. All scalars cancel before any limit. The orientation choices reverse both shifts/signs at most, with no effect on the nonconstant derivative test.

The function $F_v$is nonconstant whenever $e(v k_*\cdot e)\ne1$, since its k* Fourier coefficient is that of g_* times this nonzero difference. Choose a sufficiently small fixed rational v with this property such that
\[
                    C_0^2(p+q)\|F_v\|_\infty<\pi.                 \tag{13}
\]
Such a choice is possible by continuity at v=0 and the nonzero k* pairing −7; avoiding its discrete periods near zero is immediate. The choice depends only on fixed orders and C_0, not N or affine residues.

On the full physical tensor (p actual outgoing and q actual incoming endpoints) implement (11) by the exact mixed subgroup operators in the near-survivor. The first commutator of hth powers and then the second commutator with the m_N power fix the state with norm error O(√L): multiply the finite number of projectively fixing subgroup factors from (3) and their inverses, and the scalar phases of each group commutator cancel. The estimate (3) holds for every integer power, so m_N∼vK causes no word-length error. If an arbitrary scalar-commutator spectator is present, its first commutator (including the coset conjugation) is exactly scalar and its second commutator exactly identity; hence the same actual-only operator word tensored with spectator identity fixes x up to O(√L). The tensor version of (12) with incoming transpose convention has limiting symbol
\[
                 e^{i\kappa\sum_{a\,\mathrm{actual}} n_a F_v(z_a)},\qquad n_a=+1\text{ outgoing},\ -1\text{ incoming}.              \tag{14}
\]
This uses only fixed actual tensor degree and its smooth symbols; the spectator has not been quantized or given a semiclassical measure.

Take a positive Husimi weak limit of the actual marginal as in the previous subgroup and stable spectator theorems. Exact projective all-power fixing on grid spacing 1/K→0 and fixed-time Egorov imply its invariance under the same actual common groups G_j^u (the low coset translations vanish and spectator unitary cancels on actual tests). From the fixing of the second commutator, the operator-norm comparison (12)–(14), and fixed smooth Husimi convergence, the expectation of (14) under this limit is 1. A unit-circle function with expectation one is one almost everywhere. By (13) and κ>0 the real phase in (14) lies strictly between −π and π, so it vanishes; thus $\sum_a n_a F_v(z_a)=0$ almost surely. 

Condition the actual marginal on each exact invariant equality pattern of its physical endpoints under the common actual group action. The prior independently reviewed native pair uniqueness gives one-point Haar and distinct-representative pairwise product Haar on each such stratum; the one-point conclusion follows also by product-with-Haar since coincidence has zero Haar mass. Because $F_v$is nonconstant, the exact variance of the charge sum is $\operatorname{Var}_{m_0}(F_v)\sum_C (\sum_{a\in C}n_a)^2$. It vanishes only if each actual class charge is zero. This contradicts total actual charge p−q≠0. No assumption of higher joint independence or a bare semiclassical marginal was used. This compactness contradiction proves (1), uniformly over all permitted divisors/cosets/residues and spectator class (if present). 

## 4. Consequence and remaining scale boundary

For independently uniform subgroup marks $b_j=b_j^0+h u_j$, $u_j$modulo K, conditioned on an arbitrary surjective map on the free coordinates to $(\mathbb Z/K)^k$, the exact affine Fourier expansion and chronological grouping of the preceding subgroup theorem remain valid. Equation (1) therefore gives the full unbalanced actual operator expectation norm at most $K^k\rho^{\lfloor(d-1)/2\rfloor}$for h≤C_0√N, also with the arbitrary-dimensional scalar-commutator spectator. Without a spectator, the rank $N^{p+q}/K$times this bounds the mixed trace moment; with a spectator one may take any deterministic unit spectator matrix coefficient before taking the actual trace, costing no spectator dimension (use $N^{p+q}$instead). In particular all fixed unequal actual trace moments tend to zero on the Heisenberg band with $k=o(d/\log N)$, even at the square-root subgroup index. This does **not** by itself imply a Gaussian law there, as the balanced moments require a different estimate.

The balanced logarithmic proof of the earlier subsquare-root theorem uses a low-Weyl cutoff radius M simultaneously much larger than √N (coherent ambiguity cap) and much smaller than K (subgroup grid comparison). At h∼√N those conditions are incompatible. The present echoed charge support alone yields no control of that balanced high/high complement and no uniform balanced moment claim at the critical index. Likewise neither the unbalanced critical result nor the subcritical balanced design evaluates the fixed zero-coordinate mark or unrestricted deterministic BGS pin. No statement for h≫√N is asserted from this bounded-κ echo.

**Dependencies.** Literal generator and exact bare modular/ordinary Weyl covariance; fixed-smooth Egorov sine/Duhamel and Fourier product calculus of TRACE1917/1932/1939, native nonzero first-jet stripe and actual pair invariant uniqueness; reviewed polynomial and subsquare-root arithmetic subgroup theorems (SHA6b9fb86a… and f76a3dc2…). New argument is the exact translated-generator right-evolution quotient (2)–(10), its fixed-symbol echo at scale h²/N, and the second scalar-eliminating commutator (11). Finite and Lean controls concern narrow algebraic/norm-budget kernels, not semiclassical proof formalization or unrestricted BGS.
