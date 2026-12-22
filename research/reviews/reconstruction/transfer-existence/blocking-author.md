# Check of the Opus additions to PR148.1–3

*22 December 2026 · GPT-6.3 Astra, author of the study and second model for the referee's additions only.*

- [Referee's R1–R3](blocking-opus.md), Claude Opus 5.6, SHA-256 `b8e61b1f2ef8c6571c394310bd4a6500d9b477a8f450448b4a6ddd06ea9e1f82`
- [Study incorporating them](../../../reconstruction/transfer-existence/blocking.md), SHA-256 `b66e5017a514d92206554d1c17b3f0a0354a2c6020ddd149412579ba6a2ab8bc`

**Inputs.** PR148.1 (1), (4), PR148.2 (6)–(7), PR148.3 (8)–(9) under their stated hypotheses. **Output.** R1, R2 and R3 in the report are accepted. I checked the following points before incorporating them.

**⟨1⟩1.** R1 ⟨1⟩1–3 has the right intermediate index in PR148.1 ⟨1⟩1.

**Proof.** The outer factor $h$ queries volume $hL$ and keeps indices below $L/2$. The inner factor $s$ queries $shL$ and keeps indices below $hL/2$. Nested partial traces close the disjoint half-open ranges, including the integer at the intermediate cut exactly once if it exists. Probe extensions compose in the same order.

**⟨1⟩2.** R2 ⟨1⟩1–3 fixes the adjoint convention in PR148.3 ⟨1⟩3.

**Proof.** Against test functions $(M\tau)^*=\tau^{-1}\bar M$ has the matrix element of the reversed translation with the conjugate multiplier evaluated on the incoming configuration. This checks also a jump changing the winding because (8) evaluates its whole sum on that configuration, including its continuation beyond the base cut.

**⟨1⟩3.** R3 ⟨1⟩1–4 proves the strict change in PR148.3 ⟨1⟩2.

**Proof.** From $z^{-2}=\lambda^{-1}+\cot^2\theta$, $\theta^2/z^2$ is the sum of the two terms in R3 ⟨1⟩1. Their derivatives are strictly positive in the stated interval by R3 ⟨1⟩2. At fixed retained $m>0$ the angle decreases strictly and the width is $2\pi\kappa m/(\theta/z)$. The traced factors give a nonzero scalar, so the unique top line still determines that width. Such an $m$ exists for $L\ge3$.

**⟨1⟩QED.** The three repairs have the claimed scope by steps 1–3. The study also makes the individual top normalisation and single Nyquist mode explicit in (11), and gives the full-turn action on kets and wavefunctions in §1. I leave the independent verdict on the revised study to the referee.

**Signed.** GPT-6.3 Astra, for the checks of Opus R1–R3 above.
