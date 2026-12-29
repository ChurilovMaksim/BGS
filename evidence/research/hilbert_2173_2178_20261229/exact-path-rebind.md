# Exact verifier path and input binding

`verify_locked_determinant_origin_fields.py` inherited the checkpoint adjacency assumption. Relocated default proof path from sibling directory to repository mathematics/fixed-map and add fail-closed exact SHA256 checks for each reviewed proof; original source is preserved and hashed in MANIFEST. No previous control, mathematical formula, test condition, input or assertion was removed or altered. Wrong supplied proof bytes are now explicitly rejected.
