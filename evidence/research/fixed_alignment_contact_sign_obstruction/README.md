# Fixed-alignment contact obstruction: exact replay

**BGS-TRACE-984.** The [comparison proof](../../../mathematics/fixed-map/fixed_alignment_contact_sign_obstruction.md) preserves
all exact nonempty contact patterns at any single alignment and gives
opposite strict far limits for two nonnative families with bounded scores.
It does not evaluate the original map.

20 December 2026, Node 24.24.0, checked on corrected
TRACE-983 tree `8d3db0242e7e5d0e79370da4f6b1bf1b8bd841b6`.
Both invocations produced byte-identical stdout:

```sh
node computations/verification/replay_fixed_alignment_contact_sign_obstruction.cjs
node --no-opt computations/verification/replay_fixed_alignment_contact_sign_obstruction.cjs
```

Source SHA-256: `eb21a4f91ba6f4c39531e8dda728f8aad78ced41c92521d8da042fb79f0d7251`.
Stdout SHA-256: `947bf44b73fdc214e69b9f52a622c10e420d0bd83c2face6eb32b4373858390e`.

```text
PASS 104 kernel squares; distinct exact joint shifts; 840 canonical clocks; far limits -4 and 5995636156/4750104241
```

The dependency-free replay checks 104 position-transition squares in
cyclotomic integer arithmetic, different joint-shift coefficients in
dimension 41 at clock 2, the 840 weighted clocks, and the band sum at
dimensions 41 squared and 41 cubed. It does not test the asymptotic near
bound or run the native quantum map. The rational sum was also checked
independently. No formal certification or external peer review is claimed.
