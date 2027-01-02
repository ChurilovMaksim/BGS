# The first physical marked stationary correction is an exact associativity cocycle on continued path segments

**Native local formal mechanism, with the exact ordinary stationary geometry and corrected amplitudes.** This strengthens the interpretation of the signed first-correction bounds 5c880cf6/7ad83984. It concerns the first *formal physical* 1/N coefficient after the exact stationary critical amplitude normalization, with true vertical reset feedback and ordinary cocycle. It does not show that this coefficient vanishes pointwise, that a bounded global physical primitive is available, or that its scalar exceptional signed projection cancels.

## 1. Two-source stationary concatenation with a nonzero closing label

Let A,B denote adjacent actual physical chronological path segments, including any fixed interior guiding translations in their genuine order. Fix their cumulative closing covector xi_ell, which need not vanish. The ordinary finite Weyl sewing with a prescribed final mark is

    Tr(W_ell U_B U_A)
      = N^-1 Σ_(k_1+k_2=ell) exp(i pi sigma(k_1,k_2)/N)
                              Tr(W_(k_1) U_A) Tr(W_(k_2) U_B).

This is the actual reverse-product ordinary matrix equality, with continued integer labels and their exact compensating deck signs. The local real stationary action in the independent xi_1, with xi_2=xi_ell-xi_1, is

    S_1(xi_1)+S_2(xi_ell-xi_1)+(1/2) sigma(xi_1,xi_ell-xi_1).

By the exact midpoint envelope derivative its derivative in xi_1 equals

    x_1+v_1/2-x_2-v_2/2+(1/2)J xi_ell = x_1+v_1-x_2,

where v_i=J xi_i and v_1+v_2=J xi_ell. Thus the stationary condition is the actual concatenation of the first physical segment endpoint with the second segment start. The final physical segment closes by the remaining translation -J xi_ell; that prescribed marked target is not replaced by an ordinary unmarked cycle unless xi_ell=0.

The exact stationary pure phase is the phase of this genuinely closure-translated combined path: the two separate closure transports and the ordinary reverse-product cocycle combine to the single remaining closure, by the same exact prequantum translation composition law as in c700a384/17fc293a. It is not necessary to impose sum v_i=0 on the intermediate two-source join. The derivative of the final closure translation is identity, hence the actual segment Hessian and determinant identities are

    H_AB = [I+(A_lin-I)^-1+(B_lin-I)^-1] J,
    |det H_AB| = |det(B_lin A_lin-I)| /
                              (|det(A_lin-I)| |det(B_lin-I)|).

Here the segment linearizations are those of the actual translated interior paths. The actual near-bare symplectic cone makes the Hessian invertible and split-signature, as before. This holds uniformly on the fixed local continued branch and small perturbations of the remaining covector: the exact relative Green inverse supplies the two source branches from the true closure-marked combined reference, with the same relative phase/amplitude/vertical reset construction. Centering at the actual critical displacement depends analytically on the remaining local parameter by the nondegenerate implicit equation. Fixed chart masks are assumed one near the stationary point; no actual nonstationary cutoff boundary is used in the formal identity below.

## 2. Definition of the first physical coefficient

Use h=1/N as formal stationary parameter, with the fixed physical map and path reference data retained. Write the actual corrected ordinary per-path amplitude in its genuine convention as positive stability half-density times exp(h B_path), where B_path is the true bounded-per-date cyclic scalar feedback; the pure action and common scalar calibration are separate. At the stationary concatenation, exact stability cancellation gives principal coefficient one relative to the combined path, with feedback exp[h(B_A+B_B-B_AB)]. The standard physical first stationary correction from the action and *zero-order* positive stability amplitude is denoted L_1^0(A,B); this is the usual derivative Gaussian polynomial described in 5c880cf6, evaluated with the amplitude at h=0 after the exact critical normalization. Define

    F(A,B)=B_A+B_B-B_AB+L_1^0(A,B).                              (1)

Thus the genuine formal stationary coefficient of concatenating A and B, relative to their actual closure-translated combined path coefficient, is 1+h F(A,B)+O(h²). Equivalently, if one retains the entire N-dependent analytic feedback when evaluating the first derivative correction as in 5c880cf6, that coefficient is F(A,B)+O_A(h) on the maintained proportional corridor, since the *relative* feedback reset and its fixed derivatives are bounded in the fixed algebra. This is a fixed formal physical coefficient, not an artificial contact-strength correction; all such artificial terms are removed only by the separate complete stationary Ward identity.

## 3. Exact first-order associativity

Consider three adjacent true physical path segments A,B,C on one fixed continued joined reference (possibly with a prescribed remaining total closure covector). The exact ordinary Weyl sewing is associative. In covector variables, making the first inner joining label k_AB=k_A+k_B leaves the exact same total cocycle: the terms crossing the two groups combine bilinearly to the cocycle of k_AB and k_C, while the internal sigma(k_A,k_B) remains the genuine two-source cocycle. The same holds for grouping B,C. The local stationary critical tuple is the exact chronological concatenation in either order. The intermediate closure translates by the sum of its adjacent displacements, so section 1 applies to each partial stationary join.

The partial stationary Hessian for the inner two-source translation is nondegenerate by the actual determinant quotient in section 1. The reduced outer critical phase is exactly the corresponding actual closure-translated combined action by the exact critical magnetic identity, as a function of its remaining covector. Differentiating that local stationary relation gives the usual Hessian Schur complement for the outer phase. Thus both the inner and outer Gaussian integrals are nondegenerate in either parenthesization.

The formal stationary expansion of a joint nondegenerate local integral equals its iterated stationary expansion in this situation. One direct finite-jet proof is to center the inner variables at their analytic partial stationary point as a function of the outer variables. This coordinate change is triangular with Jacobian one, and its quadratic part block-diagonalizes the joint Hessian into the actual inner Hessian and the reduced outer Schur complement. All higher coefficients are ordinary polynomials after stationary rescaling. The Gaussian generating function of a block diagonal quadratic form is the product of those of the two blocks; hence the polynomial Wick functional is their exact iterated functional coefficient by coefficient. The formal Jacobian/Taylor expansions of the analytic change are merely the usual substitution of finite jets. This is a local formal statement, not an exchange of conditionally convergent physical integrals over unbounded domains. The actual signed quantitative stationary theorem pays the finite-order remainders separately when using this equality in a rooted sum.

Under first grouping A,B, their leading relative coefficient is one. The first h-order coefficient F(A,B) is now a local analytic marker on the actual intermediate closure-translated path; in the outer stationary evaluation its leading value is simply evaluated at the outer critical parameter. Any genuine derivative stationary correction to that already-h-weighted marker has order h² or higher. Thus at the final matched actual path the total first coefficient is

    F(A,B)+F(AB,C).

Grouping B,C instead yields F(B,C)+F(A,BC) at the same actual matched paths. The formal iterated stationary identity therefore gives the exact physical associativity cocycle

    F(A,B)+F(AB,C)=F(B,C)+F(A,BC).                               (2)

The vertical reset part in (1) is itself an exact coboundary on these closure-translated paths, since the intermediate B_AB or B_BC cancels algebraically. Consequently the pure stationary correction L_1^0 satisfies the same local cocycle identity. This is a genuine relation between its actual physical phase/amplitude derivative coefficients on different joined paths, not a phase-averaging heuristic or a consequence of positive measure alone.

## 4. A formal path coboundary and its important limitation

On a fixed chronological path category with chosen actual elementary segment cuts, the cocycle (2) admits a formal primitive: choose a value G for each one-step segment and extend recursively by

    G(AB)=G(A)+G(B)-F(A,B).

The identity (2) makes the result independent of the binary parenthesization of that elementary concatenation (any two parenthesizations are related by associativity moves). Thus F(A,B)=G(A)+G(B)-G(AB) along that continued path construction.

This algebraic primitive may grow with the number of segments, or depend on the chosen elementary closure normalization. No uniform bounded A norm, locality of that primitive, or equality to a fixed physical per-step scalar rate follows from associativity alone. For long proportional segments the already proved F(A,B) is a bounded analytic relative marker localized at the seams; this does not by itself imply a globally bounded primitive or a zero value. Establishing an intrinsic local per-step subprincipal comparison (e.g. from the actual corrected packet one-step composition), and testing it against the actual cyclic history weights, is an additional physical problem.

The signed bounded trace consequences 5c880cf6/7ad83984 remain valid for the actual complete corrected sewing in their stated quantitative hypotheses. Relation (2) provides a pointwise actual formal structure for the first physical correction, but not a reason to identify the exceptional independent scalar projection with that completed sewing. No native J2 or weak Sine2 follows.
