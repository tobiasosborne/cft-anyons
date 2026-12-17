# Referee questions for F11

*17 December 2026. Writer’s record for [F11](../cube-rings.md), GPT-6.3 Astra. Independent verdict below.*

Check (1)–(2) against the actual tube and word actions. Test the unfolding of signed cycles, both determinant signs, the single full-turn condition in both gapped regimes and every offset and phase in (4).

## Independent verdict

*17 December 2026. Signed Claude Opus 5.5, independent referee. F11.1 and F11.2 accepted as stated, with every numbered step. No repair is required.*

The verdict covers the study with SHA-256 `4750336032ea8f7847e4c5466260fa7a7b78c338362fe25e1fe6ab5eec719173`. It uses A30 (file SHA-256 `acca3915274e10284fe06f5754d6b53f19b859aad1e86ceb4f380220f995b627`), F6, F7 and L3 as reviewed inputs.

- **F11.1 ⟨1⟩1.** L3 item 3 sends $x_0$ to $x_1$ and appends $dx_0$, so $U=T_Y^{-1}$ is $(x_{j-1})_j$ and $U^N$ is left multiplication by $d^{-1}$. A nonzero tube labelled $h$ requires $d'h=hd$, which gives (2). Its coefficients are one.
- **⟨1⟩2.** Word matrices preserve the total degree, hence both end heights. The left end height is otherwise arbitrary, which is exactly left equivariance. Recutting by $d$ respects it.
- **⟨1⟩3.** In $\bar u u$ between two cells the copy label is the middle height. $R_b$ acts there by right translation with the ends fixed. With $2\operatorname{dist}-m=-\sum_c Z_cZ'_c$ both signs in (1) are correct. The height $x_0$ and its image $dx_0$ flip together at the cut.
- **⟨1⟩4 and QED.** From $z_c(dx)=s_cz_{\pi(c)}(x)$ the signs accumulate once around the cycle and leave only $\chi$ at the last join. After the Hadamard the wrapped spin has the character $\chi$ of F6.1 ⟨1⟩1. The full spin space of each run appears, so both parities occur. Lengths $\ell N$ are even.
- **F11.2 ⟨1⟩1.** $\prod_{z^L=\varepsilon}(a-bz)=a^L-\varepsilon b^L$. The product of the pair signs is the determinant sign times the total parity, which gives the stated rule in both gapped regimes.
- **⟨1⟩2.** The midpoint error is $O(L^{-2})$ in the mean and $O(L^{-1})$ in the sum, on either grid.
- **⟨1⟩3, ⟨2⟩1–2 and ⟨2⟩QED.** For $a>b$ the empty choice has $s=+1$ once for each $\chi$. The positive vector argument is made in the height basis, where the shift is a permutation even when $\chi=-1$. For $a<b$ the empty choice forces $\chi=+1$ and then occurs for both parities. A seam with all signs positive would have a fixed vertex, impossible for $d\ne1$. The projection $\Pi_N$ is orthogonal to the empty products, and the Hamiltonian reduces their complement, so degeneracies do no harm.
- **⟨1⟩4.** The bulk terms sum to $mNe_\infty$ on every seam. The identity seam supplies the matching upper bound for either ordering of $a,b$. The finitely many small $N$ are absorbed in the constant.
- **⟨1⟩5.** The cosecant expansion gives the offset in (4) with the stated sign. F7.1 requires $4\mid 2\ell N$, which holds. $U$ carries $P_*/(\ell N)$ per cell, so a full turn carries $P_*/\ell$.
- **⟨1⟩6 and QED.** Offsets $c_{\ell,N}$ are nonnegative, and a negative cycle costs at least $1/(8\ell)$ in the limit. This makes the identity ground the joint reference at large $N$. The odd antiperiodic choice has full turn $e^{-\pi i/\ell}$. Thus the upper limit in (3) vanishes for $a\ne b$ and the lower limit is positive on each $d\ne1$ for $a=b$.

**Scope.** The verdict covers the family (1) with two positive strengths, under equality in A30.2, at scale linear in $N$. It does not cover selection outside that family.

**Diagnostics.** Independent of the study's unfolding, I built the Hamiltonian and $T_Y$ from grade words for $G=\mathbb Z_4$, generators $\pm1$, four cells and every seam. At $(a,b)=(1,0.6),(0.6,1)$ the spectra agree with F11.2 ⟨1⟩1 and its parity rule to $10^{-13}$. The least energy off full turn one exceeds $E_N$ by more than $2|a-b|$. At $a=b=1$ the offsets are $0.1266,0.2533,0.1266$ against limits $1/8,1/4,1/8$. This used the explicit bond sum below the size assumed in the proof. The five tests in `tests/test_cube_selection.py` pass. The full suite was not run.
