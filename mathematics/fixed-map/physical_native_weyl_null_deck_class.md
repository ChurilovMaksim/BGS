# The null deck class of the true Weyl–Lie return has exponentially small absolute nonidentity mass in every finite dimension

**BGS-TRACE-496 (scoped).**

Take the actual literal kicked cat, odd \(N\ge3\), and the **ordinary unnormalized** two-copy trace \(\operatorname{Tr}\operatorname{Ad}(U_N)^m=|\operatorname{Tr}U_N^m|^2\). Expand the adjoint, not an approximating canonical map, into ordered Fourier commutator insertions on each of its \(m\) bare flights. A history returning to its initial finite Weyl label has a lift-independent obstruction class
\[
              [w]\in\mathbb Z^2/(T^m-I)\mathbb Z^2,\qquad T=S^T.
\]
The zero class means exactly that some **integer** initial lift makes the full forced trajectory close over \(\mathbb Z^2\). Apart from the trivial identity history, the **sum of absolute magnitudes of individual histories** in that entire class is bounded by
\[
     A \exp[-(m-1)/25],\quad
     A=\sum_{v\in\mathbb Z^2\setminus\{0\}}e^{-\|v\|_\infty/25}
      =\frac{8e^{-1/25}}{(1-e^{-1/25})^2},                                          \tag{1}
\]
uniformly for every such \(N\) and every \(m\ge1\). Thus the original unmodified return is exactly 1 plus the signed subtotal of the nonzero Weyl deck classes up to the displayed error, at arbitrary growing clocks including Heisenberg. Arbitrary norm-at-most-one masks *inside this particular zero class* preserve its absolute bound. Nothing bounds the full subtotal over nonzero classes. The [December Bloch winding theorem](physical_logarithmic_blank_winding_suppression_2026-12-04.md) already gives a signed zero-displacement estimate in a Heisenberg band; the statement here is the stronger kind of **microscopic absolute control** in the explicitly defined Weyl–Lie expansion, not a claim that the earlier signed result is new. No identification of arbitrary masks between the two expansions is assumed.

## Exact periodic dictionary, signs and choice of lift

Write \(v=(k,c)\), \(\sigma(v,v')=k c'-c k'\), and use the exact native ordinary-half-shift Weyl unitary
\((W_v h)_j=e(k(j+c/2)/N)h_{j+c}\). On all integer labels
\[
 W_vW_b=e^{-\pi i\sigma(v,b)/N}W_{v+b},\quad
 W_{v+Nn}=(-1)^{k n_2+c n_1+Nn_1n_2}W_v.                                         \tag{2}
\]
The bare matrix satisfies \(M_N W_v M_N^*=W_{Tv}\). For example modular Weyl covariance follows by substituting the specified quadratic kernel; on writing \(T(k,c)=(k',c')\) the required linear equations are \(c'=4k+3c, k'=3k+2c\). The ordinary-half-shift signs agree since \(T\equiv I\pmod2\). For any centered representatives the \(N^2\) normalized Weyl matrices form an orthonormal basis of Hilbert–Schmidt space. Only returning finite labels occur in the trace and their final identification may carry the sign in (2). The scalar trace-zero projection removes only the class of initial label zero; a nonzero commutator path cannot land in \(N\mathbb Z^2\), because its last jump would then have \(\sigma(n,v)=0\pmod N\), so the sine below vanishes. The bare matrix also preserves the identity class in both directions. Starting on zero, all nonzero insertions vanish and the identity contributes exactly one.

At a bare flight from an integer lift \(v\), first set \(b=Tv\). In the subsequent kick \(\exp(iNt\,\operatorname{ad} A_N)\), an insertion of symbol frequency \(n\) increments the current integer label by \(n\). Apart from its coefficient \(\widehat g_n\), its infinitesimal factor has modulus
\[
                2N|\sin(\pi\sigma(n,b)/N)|\le2\pi|\sigma(n,b)|.                      \tag{3}
\]
Use the Taylor denominator \(t^{j}/j!\) for \(j\) ordered insertions in this kick. The full finite-\(N,m\) sum is absolutely summable even without (3), since one can bound each infinitesimal factor by \(2N|\widehat g_n|\), sum the finite generator and multiply the finitely many convergent exponential series. Thus regrouping and nonnegative majorants below are legal without interchanging an unregulated infinite-time sum.

Fix the initial finite label and an ordered insertion list at every clock. Lifting its initial value to \(v_0\) determines every \(v_j\) uniquely by the above integer updates. If it returns mod \(N\), let \(w=(v_m-v_0)/N\). Replacing \(v_0\) by \(v_0+Nn\) changes \(v_j\) at the \(j\)-th completed step by \(N T^j n\), hence changes \(w\) by \((T^m-I)n\). Each sine modulus in (3) is invariant under this rebasing; signs of actual amplitudes belong to the unchanged native history when (2) is included, not to an independently modified map. Since no eigenvalue of \(T^m\) is one, a closed integer lift exists if and only if \([w]=0\) and is then unique. Therefore every nontrivial null-class history can be counted once by its unique integer periodic lift \(v_m=v_0\ne0\). It is neither correct to restrict to the originally centered lift nor necessary for the intermediate labels to remain in a fundamental domain.

## Weighted absolute histories on the full integer cover

Reuse the positive weight \(h(v)=\exp((|s|-|u|)/16)\), \(u=k+c/\sqrt2\), \(s=k-c/\sqrt2\), and the [weighted Lie bound](physical_native_anisotropic_force_floor.md). There was no cancellation between individual ordered insertions in that bound: it used only \(2\pi |\sigma(n,v)|\,|\widehat g_n|\), maximum frequency step 9, \(W=2\pi\sum |\widehat g_n|(|n_1|+|n_2|)<50\), and the exact cat expansion/contraction. By (3) each exact native insertion on an arbitrary integer lift satisfies the same estimate, independent of how large its representative is. Thus for \(v\ne0\), and for \(P_N(b\leftarrow v)\) defined as the sum of absolute magnitudes of **all** one-step ordered lists ending at lift \(b\),
\[
       \sum_b P_N(b\leftarrow v)\frac{h(b)}{h(v)}
                 \le e^{-\|v\|_\infty/25} .                                          \tag{4}
\]
Here it is enough that \(|t|\le10^{-6}\), much larger than the literal value. Nonidentity native paths stay off the zero residue as observed above, so every later step has the uniform factor at most \(e^{-1/25}\). For a closed lift the product of the weight ratios telescopes to one. Keeping the stronger initial factor in (4), summing all futures with the column bound, and then summing the initial lift gives
\[
 \sum_{v_0\notin N\mathbb Z^2}
 \sum_{v_m=v_0}\ \sum_{\rm ordered\ insertions}\ |\text{amplitude}|
          \le \left(\sum_{v_0\ne0} e^{-\|v_0\|_\infty/25}\right)e^{-(m-1)/25}.
\]
This is (1), with the shell count \(\#\{v:\|v\|_\infty=j\}=8j\). A nontrivial null-class term is not identically zero at fixed kick: for example at \(m=1\), \(v_0=(-1,1)\) goes to \(Tv_0=(-1,-1)\), then two physical \((0,1)\) insertions return it exactly, with both sine factors of nonzero modulus for every odd \(N\ge3\). The theorem controls their total absolute mass, not algebraic omission of such histories.

For clarity a relative version holds for any chosen representative \(w\) of any deck class: use the unique lift with endpoint \(v_m=v_0+Nw\), which exists for all paths in this class and for this representative. The same bound gains at most \(\exp(N(|w_1-w_2/\sqrt2|+|w_1+w_2/\sqrt2|)/16)\), by Lipschitz continuity of \(\log h\). This can be minimized over representatives; it need not be useful for large classes. The zero-class conclusion is dimension-free.

[Exact finite replay](../../computations/verification/replay_native_weyl_deck_obstruction.py): modular covariance and rebasing, uniqueness of the periodic lift, and small finite ordered-history/phase comparisons. The all-clock summability and exponential bound are proved above, not inferred from a finite scan.
