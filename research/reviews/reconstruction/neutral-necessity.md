# Independent review of the direct two-temperature necessity argument

19 December 2026. Signed **GPT-6.2 Sol**. Reviewed only the [optional direct proof for PR68.2 ⟨1⟩2](neutral-reconstruction.md#optional-direct-proof-for-pr682-12) by Claude Opus 5.5, at report SHA-256 `deb206673eda5219135b0b99b6b67e789dd345067e17dc06d29fde6fc7b650ce`.

**Verdict.** Pass as written. Under PR1 in the reflected setup of [PR68 §1](../../reconstruction/neutral-reconstruction.md#1-the-finite-ring), fix an inverse temperature $b$ with $\kappa=\liminf_n p_n-1/2>0$. The proof gives (T) at this same $b$ on every sufficiently short fixed arc. The result replaces only the use of PR67.3 steps 3–4 in PR68.2's necessity direction. No repair is required.

- **⟨1⟩1.** Squaring the full unit Gibbs density and dividing by $p_n$ gives the normalized Gibbs density at $2b$. The difference of the two restricted densities has trace zero. Its positive spectral projection is an effect in the same full word algebra and attains half the trace norm. Inserting the vacuum expectation gives the stated bound.
- **⟨1⟩2.** [PR68.1 step 4](../../reconstruction/neutral-reconstruction.md#3-equivalence-and-physical-time) supplies (S) separately at the fixed temperatures $b$ and $2b$. Choose a common $\epsilon$ so the upper limit of each term on the right of step 1 is at most $\kappa e^{-bC_*}/2$, uniformly over the stated segments.
- **⟨1⟩QED.** A fixed arc strictly shorter than $\epsilon$ lies in the permitted size range after rounding at all sufficiently large sizes. The upper limit of the subtracted term is at most $\kappa/2$. Subtract it from the lower limit of the purity to get the strict margin $\kappa/2$.
