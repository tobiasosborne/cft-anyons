# Review of `research/lift.md`

*Referee Opus 5.5, 14 December 2026. Draft by Sonnet from an argument of Astra. Every step was rederived independently. GNVW (arXiv:0910.3675) was read for Definition 2, eqs. (16), (18), (35) and Theorem 3. Evenbly–White (arXiv:1605.07312) was checked for §II, §III.B–C and eqs. (10)–(11). Nothing in `archive/` was used.*

## Verdict

- **Lemma A. Correct, accepted.** The sign is now proved, not checked on the shift only: with $H_L=L_{n-R}$, $H_M=\ell^2([n-R+1,n])$, $H_R=L_n^\perp$, GNVW eq. (35) gives $\operatorname{ind}U=d_n-R=\nu$, with $P$ projecting onto $x\ge0$ as in their eq. (18).
- **Lemma B. Correct, accepted.** Labels are carried unchanged in rank order, and contiguity of $D$ removes every wedge sign. Varying labels cause no difficulty because no label crosses another.
- **W7(a). Correct, accepted.** Factorisation, strong limits of commuting layers, spread $s\le|\nu|+4r-2\le9R$, the automorphism property via $\gamma_{U^*}=\gamma_U^{-1}$, and independence of $r$, $B_m$, $C_m$ and the phases of $\iota_a$ were all verified.
- **W7(b). Correct after repair, pending confirmation of the repair.** The draft relied on uniqueness and multiplicativity of positive permutation braids, cited without a source, and its padding step left the left-hand crossing implicit. It is replaced by the recursive shuffle of Lemma C, whose left and right recursions agree by one hexagon and one interchange. Padding on the right is trivial. On the left a single odd strand crosses the whole even cable, so naturality handles any multi-site $T$. Lemma C and the new proof were written by the referee and need a further model.
- **W7(c). Correct, accepted, conditional on (MRA)**, now stated for all sectors $z$ together.

## Answers to the brief

- **Half-braiding.** A unitary half-braiding on $X$ with central vacuum suffices for (b) and (c). The proof uses only the crossings $e_{X^n}$ with the odd strand on the left, naturality of $e$ in tensor powers of $X$, the hexagon in $Y$, and $e_X(\iota\otimes1_X)=1_X\otimes\iota$. No braiding of $\mathcal C$ is used. Part (a) needs no crossing data.
- **Half-E8.** One sentence in `lift.md` records the conditional specialisation. If $X=\mathbf 1\oplus x\oplus y\oplus t$ has a unitary lift to $Z(\mathcal C)$ for which $\iota$ is a morphism of $Z(\mathcal C)$, then (b) and (c) hold verbatim, and (a) holds unconditionally.
- **Empty site versus trivial charge.** These are now kept apart in §1, where $\mathbb C\Omega\subsetneq K_{\mathbf 1}$. The intertwining in (b) holds on every $K_z$.
- **Full-support faithfulness.** The draft's faithfulness argument over all $z$ was correct. New Lemma 0 shows that $K_{\mathbf 1}$, the GNS space of $\Omega$, is already faithful by Frobenius reciprocity, because every $\bar w$ is a summand of $X$. This is what the `strips.md` link requires.
- **Universal claim.** The input is the complete unitary bank $U$, not $G$ alone. (a) and (b) hold for every finite-propagation unitary bank, while the Fock limit in (c) needs the scalar approximation property (MRA).

## Changes made

- The positive-braid reference was replaced by Lemma C. The GNVW index sign is proved via eq. (35).
- Lemma 0 was added, the empty site was separated from trivial charge, and the half-braiding hypothesis and the half-E8 sentence were added.
- The private numerics in §5 and the process prose were removed. One draft diagnostic, that a non-contiguous block "fails", only says that it must be treated as a block on its hull.

## Outstanding

- Confirmation of Lemma 0, Lemma C and the proof of (b) by another model.
- Existence of the central unitary lift for half-E8, proved elsewhere.
- (MRA) for a given bank, dilation $m\ge3$, boundaries, site objects with multiplicity, and any dynamics.
- No test in the repository exercises this note.

## Integration check

Astra independently checked the added Lemmas 0 and C and the revised W7(b). Pairing a nonzero component with the dual of its source in a neighbouring cell proves vacuum-sector faithfulness. In the only nontrivial recursion for the shuffle the crossings on the two disjoint pairs compose to $e_E\otimes e_X^{(m)}$ in either order. The common final crossing is then $1_E\otimes e_X\otimes1_O$. Padding on the left uses naturality in the entire block. Removing each empty strand uses centrality of its inclusion. These steps prove the unital embedding and the intertwining on all sectors. W7(b) is accepted as repaired. The scalar approximation property in (c) remains a hypothesis.
