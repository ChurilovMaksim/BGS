# BGS-TRACE-2127: Signed two-positive return dephasing on actual compatible winding codes at one or two clocks

After fixing the suffix of a true compatible winding code of almost full exponential entropy, factored complex phases on the independent prefix give arbitrary inverse powers for signed two-positive return operators and their ordinary trace witnesses. Fully joint phase choices instead obey a fixed inverse-power operator bound by forward/backward density mixing; tracing can cost N^2. Neither result evaluates the single zero-twist return, asserts a balanced unitary two-design, nor proves the BGS limit.

The full independently reviewed source is preserved, rather than replaced by this registration anchor:

- [native_geometric_code_same_positive_signed_trace_dephasing.md](native_geometric_code_same_positive_signed_trace_dephasing.md), exact SHA-256 `ae93b1c76d04ccb4203d288151dc1ecf0e6f5a41139b8189a35927809cdd1cdf`.
- [native_geometric_code_joint_phase_two_positive_two_sided_purity_dephasing.md](native_geometric_code_joint_phase_two_positive_two_sided_purity_dephasing.md), exact SHA-256 `15909bbde6b44355f5d46ce8454732fd4f67a07c9ca48fa7a8e7e4ce27cddc0d`.

Dependencies and scope: TRACE2123 supplies true compatible winding chronology and suffix-conditional prefix control. The first source uses the TRACE2126 phase-uniform projective gap without its quantitative-margin supplement. The second uses the same-row first source and the actual TRACE2126 balanced polynomial-rank projection estimate. The two estimates have different allowed phases and rates.

The numerical controls and Lean files verify the finite identities specified in the evidence; the limiting and analytical arguments are not fully formalized.
