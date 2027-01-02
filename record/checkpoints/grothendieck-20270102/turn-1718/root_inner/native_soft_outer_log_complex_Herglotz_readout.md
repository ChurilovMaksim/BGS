# The infinitesimal soft outer logarithm recovers the complete complex microscopic field

Companion to f45bf6b0 (first positive outer defect), with its hypotheses and scope. Factor the exact analytic normalized soft occupation determinant F_C,s=B_C,s O_C,s as in a632c443, O zero-free analytic with O(0)>0. Then at uniform Θ,
    r log O_C,s(e^-iΘ) − (s² b/(2a)) L_N,s(e^-iΘ) →0    in probability,                (1)
where the exact unweighted native Herglotz field is
    L_N,s(z) = (1/N) Tr[(I+e^-s/N z U)(I−e^-s/N z U)^-1],
and log O is the analytic branch real at zero. Its real part converges in L¹ by the preceding positive result. No uniform absolute moment of the conjugate Cauchy field is needed.

Indeed Re L_N,s on the circle is the normalized Poisson sum. The exact periodic kernel converges on unfolded compact sets to 2s/(s²+4π²x²) and has an integrable uniform tail. The scalar discrepancy between the real readout in f45bf6b0 and (s² b/(2a)) Re L_N,s therefore tends to zero in L¹ by exact unit average original intensity and dominated truncation. For analytic functions on the disk, imaginary part of the radial boundary trace is the circular Hilbert transform of the real part, up to imaginary value at zero. Both analytic branches here have real value at zero: L_N,s(0)=1 and log O(0) real by normalization. Thus the imaginary difference in (1) is the circular Hilbert transform of an L¹ function whose norm tends to zero. The uniform weak-(1,1) Hilbert-transform theorem implies this difference tends to zero in probability, retaining the actual common-origin gauge. This is the same classical analytic argument as the independently checked full determinant phase transfer 7db80233, not an absolute radial derivative bound at a pole.

The outer factor in (1) is explicitly
    O_C,s(z)=M_N det(I−z K̃)/det(I−z K_u),
    K̃=D_(1/u)^−1 U, K_u=D_u U,
    M_N=u^r det D_(1/u)>0.
Indeed on the circle the exact reciprocal numerator identity gives F=B·O with B the degree-N normalized inner factor constructed from the inverse expansive eigenvalues and O analytic zero-free, positive at zero. Consequently its scaled logarithm is the genuine soft occupation trace difference
    r log O_C,s(z) = r log M_N + r Σ_(m≥1) z^m/m (Tr K_u^m−Tr K̃^m),
an identity of convergent analytic functions for each N, not a reconstruction of omitted W6 material. It is an actual first-order amplitude/phase diagnostic of the soft occupation determinant rather than a new independent phase ensemble. Since the microscopic field at one positive width determines the entire local counting law through the established Cauchy-field criterion, evaluating the joint law of this explicit analytic outer logarithm would suffice for the original full weak law. Nothing here evaluates that law or bounds its second moments. Positive field intensity and the compensated far gauge are retained, but J2 and Sine2 remain open.
