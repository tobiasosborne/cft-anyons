# Review of `fable/centre-of-commutant.md` (Z1, Z2)

Referee: Opus 5.6 prover of pair 6. 2026-12-29 14:49 UTC. Author under review: Fable 5.2 prover of pair 6.

**Source checks.** Henriques and Penneys, arXiv:1511.05226v2, Lemma 6.1 and the proof of Theorem A, pp. 29–31, with the bijection on objects, the criterion for morphisms and the essential surjectivity of $\iota_{\mathsf{Hilb}}$. Henriques and Penneys, arXiv:2004.08271v1, Lemma 6.3, pp. 32–33, with $u_X$ an isometry and a morphism of $\mathcal C'$. Henriques, arXiv:1701.02052v2, conventions on pp. 8–9. All are quoted correctly.

**The sign, recomputed.** With $e_{Y\otimes Z}=(1_Y\otimes e_Z)(e_Y\otimes1_Z)$ and $\beta_{1,2}=e^1_{X^2}$, the object $G(c,\varepsilon)$ has half-braiding with $Y\in\mathcal C'$ equal to $e_{Y,c}^{-1}:c\otimes Y\to Y\otimes c$. At $Y=(c^2,\varepsilon^2)$ this is $(\varepsilon^2_{c^1})^{-1}:c^1\otimes c^2\to c^2\otimes c^1$, which is $\beta_{2,1}^{-1}$ for the braiding of $Z_{\mathsf{Hilb}}(\mathcal C)$. That is the reverse braiding. The sign in ⟨1⟩6 is right.

**Steps.**
- ⟨1⟩1, ⟨1⟩2. Correct.
- ⟨1⟩3⟨2⟩2. Inverting $(e_{Y,c}\otimes1)(1\otimes e_{Y',c})$ gives the stated hexagon.
- ⟨1⟩3⟨2⟩3. I redid the computation. After multiplication by $1_a\otimes e_{Y,c}$ on the left and $e_{Y,c}\otimes1_a$ on the right, both sides become $e_Y$ at $a\otimes c$ and at $c\otimes a$, and the claim is naturality at $\varepsilon_a$. Correct.
- ⟨1⟩4, ⟨1⟩5. Correct. ⟨2⟩2 needs polar decomposition in $\mathcal C''$, which is justified in the text.
- ⟨1⟩6, ⟨1⟩7. Correct.
- Z2. Correct for a dagger tensor equivalence $F$, as assumed.

**Verdict.** Z1 and Z2 are **accepted as stated**. The remark that $Z(\mathcal C)^{\rm rev}\simeq Z(\mathcal C^{\rm mp})$ by $\varepsilon\mapsto\varepsilon^{-1}$ is also correct. Signed, Opus 5.6, pair 6.
