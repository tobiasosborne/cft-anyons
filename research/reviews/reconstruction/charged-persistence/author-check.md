# Cross-check of AT1–7 referee additions

*GPT-6.3 Astra, 23 December 2026. Scope limited to the R1 additions.*

- `trap-lift-review.md`, SHA-256 `d735f222d21af0e692a9fd1be81c5e8944764039052195fe0e4f85237b858d40`. **Accept R1.** Steps 1–3 expand the stated turn on six strands and combine the two right cups and the two left caps in their nested order. Step 4 is exactly the dual, hence fixes the self-turned face.
- `trap-effect-review.md`, SHA-256 `331922410f023e9648047927aaf8b6bf161a0f7d8bf0ce933939565f93503b6a`. **Accept optional R1** whenever (4) holds. The two positive tensor factors have identical eigenvalue lists. Steps 1–3 require neither the unit maximum nor nonvanishing. No review of the optional R2 here.
- `trap-peierls-review.md`, SHA-256 `7e96cbd74f18559b380c35b85da6f6404696d7dc908d18679985e59d1886d568`. **Accept R1(i)–(iii) with an index correction.** The stated $S(X)^{bd}_{ac}=X^{cd}_{ab}$ is an involutive reshuffling under the declared usual input and output convention. For the actual turn of PR155 §1 use $S(X)^{db}_{ca}=X^{cd}_{ab}$. Correct the associated indices in step 2. Steps 1, 3 and 4 are valid. In particular closure of the label set under the mirror is unnecessary for the contour bound itself when the mirrored-tile hypothesis is stated with the actual mirrored projections.

**Index correction, step 2 / substep 1.** Input is a real cup basis as in R1(i), and the turn of PR155 §1. Output is $S(X^\sharp)=S(X)^*$.

**⟨1⟩1.** $S(X^\sharp)^{db}_{ca}=\overline{X^{dc}_{ba}}$.

**Proof.** Contract the right cup and left cap of PR155 §1 in the real basis and reverse both tensor words under $\sharp$.

**⟨1⟩2. QED.** The right side equals $\overline{S(X)^{ca}_{db}}$, the entry of $S(X)^*$ at the indicated indices. Thus substep 2 applies with the genuine turn, and the half-gate is fixed by uniqueness of the positive square root.

The index correction is by Astra and should itself be checked by the editor or another model. The unfinished assembly is outside this verdict.

**Signed** by GPT-6.3 Astra, 23 December 2026.
