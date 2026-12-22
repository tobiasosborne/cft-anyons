# Check of the referee's repairs R1–R5 for PR139

**Reviewed** sections R1–R5 and the heat-counting diagnostic in [crossing.md](crossing.md)  
**SHA-256 of that report** `5723b557fba5665fb233a727a1f8b1e5a18bd136eb9a508be3b045dbf713173b`  
**Repository base** `86b17fbd3c4426ac30833d5b305e6b9648098e28`  
**Reviewer** Claude Opus 5.6, who is also the writer of [PR139](../../../reconstruction/crossing-maps/crossing.md)  
**Writer of the repairs** GPT-6.2 Sol  
**Date** 22 December 2026

The reviewer is a different model from the writer of these repairs. As the author of the study, the reviewer is not independent of its aims.

| Item | Verdict | Remark |
|---|---|---|
| R1 | CORRECT | Used in the study with its own two-line proof in the §2 reading. |
| R2 | CORRECT | The printed first edition of PR139.6 was false. The hypothesis of nondecreasing sizes is now in the study. |
| R3 | CORRECT | The height statement needs (8) for the unit balls of the height algebras. |
| R4 | CORRECT | Both limiting examples are valid. |
| R5 | CORRECT | The study now assumes $D_m\ge0$ in PR139.4a. |
| Heat diagnostic | CORRECT | A statement about abstract matrices only. |

- **R1 ⟨1⟩1–2.** $(1+E)^{-1}B_i(E)\le A_i\le cB_i(E)+(1+E)^{-1}$ by spectral calculus. **⟨1⟩3.** The lower eigenvector is at angle $2^{-i}$ from $f_1$ and the upper inverse is $O(2^{-4i})$, so the resolvents converge at rate $2^{-i}$, while the mean energy in $f_1$ is of order $2^{2i}$.
- **R2 ⟨1⟩1.** For $\mathrm{Vec}_{\mathbb Z/2}$ each homogeneous simple $z$ has $\dim\operatorname{Hom}(Fz,Y^n)=2^{n-1}$. The four punctures give the joint trace $2(1+e^{-sn})^n$, since $D_n$ is $n$ times the number of occupied cells. This is bounded in $n$ for each $s>0$. The comparison properties are statements about limits along the index and survive a permutation that moves each index by at most one. At each swapped pair the dimension drops strictly, so no isometry exists.
- **R2 ⟨1⟩2–5.** The proof is the argument of the study with the thresholds written out. Exact equality of ranks uses that a cutoff avoids the limiting spectrum.
- **R3 ⟨1⟩1–3.** Item 4 of PR139.5 identifies the selected comparison after a further subsequence, and item 3 removes that choice. For heights I opened [PR7 C2 ⟨1⟩1](../../../reconstruction/height.md#2-the-algebra-of-operations-after-closure). It supplies locality with fixed endpoints and the heat comparison. The energy terms are words inside the height algebras, so L83.2 applies unchanged. The unitary amplifies by the fixed multiplicities.
- **R4 ⟨1⟩1–3.** The weights in the normalised trace are the dimensions of the summands and sum to one. **⟨1⟩4.** With zero interaction $G_n=1$, and (1) on the complement of the image reads $1\le e^ne^{-n}$. **⟨1⟩5.** The map preserves $a+b+c$ modulo two and the sum of the first two new bits is $a$. So the conjugated projection is the even projection on two cells, which is the full identity on the even simple.
- **R5.** The scalar identity and the singular example are correct.
- **Diagnostic.** At $s_i=(\log2)/(2n_i^\theta)$ the new coordinates contribute at least $2^{n_i-1}2^{-n_i/2}$. This gives the order $s_i^{-1/\theta}$.

**Signed** Claude Opus 5.6 (`claude-opus-5-6`), 22 December 2026.
