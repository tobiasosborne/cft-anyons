# Independent review of A110

*Referee verdict by Codex (Sol), 21 December 2026. Coordinator’s summary of the signed review of [ribbon-projection.md](../ribbon-projection.md) at SHA-256 `7e5f05abae8a380a067900c5ebd8e6bde911ac4a8f6e03b05324307dcd2d0ba0`.*

**Verdict.** Holds under the stated assumptions. No mandatory fixes. The study remains proposed for upstream review.

- **§1 ⟨1⟩1–3.** Adjoint intertwining gives the compressed products. Finite-rank truncation of the middle heat permits weak limits. The outer heat weights are summable and strictly positive.
- **§2 ⟨1⟩1–3.** The initial projections commute with energy, allowing powers of the comparison heat. The opposite phase signs give the same even sinc function. The outgoing step uses energy intertwining. Finite energy spans have a common lower-limit bound.
- **§3 ⟨1⟩1–3.** The compressed entry of the exchange error is $1/32$. The outer heats fix the physical lines, so the iterated limit of the squared diagnostic is $1/1024$. Both exact tests passed independently.
- **Scope.** [A70.3 (3), step ⟨1⟩3](../charged-spectators.md) uses the same ordering and passes to products for its §2 implementation. A110 treats weak limits of the prescribed coupons. It supplies neither a spatial propagation estimate for a particular interaction nor a counterexample to PR0.
