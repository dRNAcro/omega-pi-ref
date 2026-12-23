# Ω-Π/REF v1.0 RELEASE ACCEPTANCE CRITERIA
Rev B | PROPOSED / NON-CANONICAL
REF v0.9.7 ostaje jedini kanon. AR225 PAUSED, AR230 IMPLEMENTATION HOLD, REPLAY NOT_AUTHORIZED.

Statusi: PASS, FAIL, BLOCKED, INCONCLUSIVE, NOT_EVALUATED. BLOCKED/INCONCLUSIVE nikada automatski PASS.

- G0 Canonical Integrity: 100% podudaranje hashova i referenci. Dokaz validation/reports/G0_CANONICAL_INTEGRITY.yaml. Status PARTIAL.
- G1 Repository Census: C_inv=1. Dokaz G1_REPOSITORY_CENSUS.yaml. OPEN.
- G2 Operator Binding: B_coverage=1, neprazan zaključan skup. UNVERIFIED.
- G3 Reproducibility: D_max ≤ ε_locked, tolerancije prije izvedbe. BLOCKED.
- G4 CT-16: IUT-TOST, −δj < Δj < δj za sve dimenzije. BLOCKED.
- G5 Identity/Causal: PASS moguć za kontrolu tvrdnji bez dokazanog invarijanta. OPEN.
- G6 Cross-AI Audit: nula neriješenih kritičnih nalaza. OPEN.
- G7 Release: svi gateovi PASS + Danijelovo odobrenje. BLOCKED.

Blokatori: NO_SOURCE_BINDING, UNLOCKED_TOLERANCES, MISSING_PROVENANCE, UNRESOLVED_CRITICAL_AUDIT, NO_DANIJEL_APPROVAL.

REF v1.0 RELEASE: BLOCKED. REF v0.9.7: SOLE CANON.
