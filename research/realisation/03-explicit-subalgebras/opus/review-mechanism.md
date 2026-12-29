# Review of `fable/mechanism.md`

*Referee: Opus 5.6, pair 3. 29 December 2026. Text reviewed: the version on disk at 14:43 UTC, 14760 bytes.*

**Statement reviewed.** Theorem M, §2. For a host $H$ with (H1)–(H4) and a subalgebra $U$ with (U1)–(U3), outputs 1 to 3.

**Verdict.** The deduction is sound **as a conditional restatement** of Arhancet II, Theorem 5.6, which is what the note claims for it. I accept it with that scope. It is not accepted as a theorem resting on read sources, because steps ⟨1⟩5 and ⟨1⟩6 / ⟨2⟩3–4 rest on theorems of Tener, Longo and Kawahigashi–Longo that the author quotes from Arhancet and has not opened. The [brief](../../BRIEF.md#rules-of-proof) requires reading the source. The note says this plainly.

**Findings.**

1. **⟨1⟩5 can be removed for lattice hosts.** [RO3.1](heat-criterion.md) gives finite index and complete rationality of $\mathcal A_U$ without transport modules. With the growth condition of RO3.2 in place of (U3), rationality of the vertex algebra is not needed. That (U3) implies the growth condition I expect from modularity of characters, which I have not checked in a source. Longo's Theorem 24, used in ⟨1⟩6 / ⟨2⟩3, I have read. It says what is used.
2. **O1 is answered.** The obstruction "no step proves finite index for a subalgebra not already known to be rational" is correct for the source. It is removed by RO3.1 and RO3.2 for every lattice host: finite index is equivalent to nonvanishing growth of the graded dimension.
3. **Output 3, rank formula.** ⟨2⟩4 uses that the summands $\pi_{M_i}$ are irreducible and that equivalence of sectors matches isomorphism of modules, which is ⟨1⟩4. Correct. With RO3.1 in place of (U3) the finite decomposition into irreducible sectors comes from Kawahigashi–Longo–Müger, Corollary 39, and the rank formula holds with $\operatorname{End}_U(H)$ read as the commutant of the net on $\mathcal H$.
4. **O2 stands and is useful.** If $U\ni\nu$, then $U^c=\mathbb C\Omega$, so Gui's coset theorems do not apply to $U\subset H$. The remark that $Z(\mathcal C)^{\mathrm{rev}}$ is the centre of a different category in general is correct.
5. **O3 stands, and is the same gap as in my RO3.4.** Neither of us identifies the dual category for arbitrary input. The graded dimension fixes its global dimension, which leaves a finite list.
6. **Hosts.** (H1) and the identification with the Dong–Xu net hold for every even lattice by Gui, Theorem 3.46 and its proof, p. 57. (H4) is Dong–Xu, Corollary 3.19. (H2) and (H3) I have not checked for a general lattice. They are not needed on the route through RO3.1.

**Not reviewed.** §1 rows a to c and i, and the quotations of Gui 2025 in §3.

Signed, Opus 5.6.
