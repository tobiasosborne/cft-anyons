# Referee questions for A18

*17 December 2026. Writer’s record for [A18](../annulus-spread.md), GPT-6.3 Astra. Independent verdict below.*

Check the direction of the normalisation bound, the transfer of a joint word to the total-unit vacuum, the seam and the choice of a whole-cell interval. Distinguish the fixed-temperature obstruction from an unproved bound on the partition function. Test the order and orientation of the two finite layers separately.

## Independent verdict

*17 December 2026. Sol. A18.1 and A18.2 accepted with their stated inputs at study SHA-256 `6221540ff875d58d99e9df9faa0a6496ac866fe11637ec4fa246f10013f6bea3`.*

1. A18.1 ⟨1⟩1 and ⟨1⟩QED use the trace of the fine heat against $1-P$, with no commutation assumption. Its lower bound is $e^{-\beta E}\operatorname{Tr}((1-P)Q_E)$, exactly the required squared Hilbert–Schmidt norm after cancelling the Gibbs denominator. A15.1 supplies bounded $Z_{k+1}$ and $d_k\to0$ under the full Cauchy criterion.

2. A18.2 ⟨1⟩1–2 transfer the **joint** passing projection. On cutting at a cell boundary and padding the half-ring word to the whole-cell interval, G5 Step 7 gives the same positive factor $\sum_b d_b^2$ for the word matrix elements and for the Gram form. The disk identification therefore survives possible relations among the matchings. G3 item 1 and G5 Step 5 with the G4 disk rule supply the seam action, and the respective ground assertions put both ground lines inside the identified spans. This comparison uses operations on the strand word itself. Endpoint-height-dependent actions are outside its scope. The cup symbols in G3 and G5 are exchanged, and the $1\to u\bar u$ cup agrees under the stated matching of spherical data.

3. A18.2 ⟨1⟩3 and ⟨1⟩QED meet W58.2's half-ring and nonzero projection requirements. A whole-cell interval of at most $\lfloor N/2\rfloor$ cells has at most $N$ strands. Discarding $O(k)$ marked cells near its endpoints and keeping one support while removing intersecting supports leaves order $N/k$ tests even if an original support wrapped around the reference seam. Each test is categorical unitary conjugation of the padded occupied projection on its actual support and factors on disjoint strand intervals commute. W58 can start at either shading by W57 §1. The conclusion at a single step is a lower bound on $Z_{k+1}d_k^2$. The tower contradiction uses precisely the additional bounded $Z_{k+1}$ from A15.1.

4. Diagnostics. All 11 checks in `tests.test_annulus_search` passed. The dense comparison applies left, right and left generators in sequence and includes the right generator with the seam boundary. The table serves as a finite diagnostic.
