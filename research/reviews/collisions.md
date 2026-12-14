# Review of `research/collisions.md`

*Referee Opus 5.5, 14 December 2026. Draft by Sonnet from an argument of Astra and the coordinator. Every step of W5 and W6 was rederived independently. Compatibility with the unreviewed `research/four-tap.md` was checked. Nothing in `archive/` was used.*

## Verdict

- **Lemma 1. Correct, accepted.**
- **W5. Correct as stated, accepted.** All four items hold for every unitary $U=(U_{n,k})$ in $\mathrm{End}_{\mathcal C}(H\otimes H)$, including braidings and label-mixing unitaries, for every total charge $z$ and all particle numbers.
- **W6. Correct as stated, accepted.** It controls the weakly closed kinematic local algebras of the given inductive-limit net with no dynamics and no assumption on the net.
- **Lemma 0. Not reviewed here.** It rests on `four-tap.md` Lemma 1, Theorem 3 and Corollary 7. Only the sentence identifying every $\mathcal H^U_\infty$ with $\mathcal F$ depends on it. W5 and W6 do not.

## Attacks tried

- *Label mixing and swapped charges.* $W_2$ keeps every position and pair occupation, and particles never overtake one another. So the spatial index of each particle and the projections $R_i$ are untouched, and $R_iW_2=W_2R_i$ needs nothing about $U$.
- *Interference.* There is none after $W_1P$ because $(\mathbf j,\epsilon)\mapsto2\mathbf j+\epsilon$ is injective and $R_i$ is diagonal in positions. Interference inside $W_2$ is never computed, because $R_i$ commutes with $W_2$ and $W_2$ is unitary. Coherent superpositions over labels and fusion vectors pass through since $W_1$ acts as the identity on them.
- *Arbitrary $p$ and infinite supports.* Lemma 1 is a sum over configurations with the marginal on particles $i,i+1$ only, so it holds for all $\psi$. Item (2) needs bounded particle number, which is all W6 uses.
- *$\mathcal Q$-free subspace.* $\Phi$ needs only $V_U=V_{U'}$ on $\mathcal G_n$ and $V_U\mathcal G_n\subset\mathcal G_{n+1}$, plus density. Well-definedness follows from injectivity of $I_m$. No trajectory-wise agreement is needed.
- *Particle number changed by $T$.* An operator on a finite interval changes particle number by at most its length, and $\beta$ and $\mathcal W$ conserve it. So $\eta$ has bounded particle number and W5(2) applies to it.
- *Padded hulls.* $h_{n+1}[2i-1,2j+2]=h_n[i,j]$ was checked, so each $S_m$ lies in $M_{U'}(O)$. The estimate $\|S_m\Phi x-\Phi\pi^U_n(T)x\|\le2\|T\|\|Qx_m\|+2\|QT_mx_m\|$ was rederived from $S_mI^{U'}_m=I^{U'}_mT_m$ and W5(4).
- *Compatibility with `four-tap.md`.* Angles, pairings, $\beta$, $\alpha$ and the collar agree with its §3–§5. The contact amplitude $cs=h_1h_2-h_0h_3=\frac14$ agrees with its §3.

## Changes made

- One error corrected. The draft said the enlarging strands meet only odd strands. That holds on the right. On the left the new odd strand crosses the even cable carrying $T$, and the cancellation is by naturality, as in `four-tap.md` Proposition 4(a).
- Lemma 0 now cites the exact results of `four-tap.md` and uses its symbol $S$ in place of $R$, which clashed with the projections $R_i$.
- Step 2 of Lemma 1 now states why label mixing is harmless. A scope paragraph after W6 records what is not claimed. The unproved remark that the net fails without braiding was replaced by the weaker true statement.
- Private numerics removed. Diagnostics now refer only to the limited exact tests in `tests/test_wavelets.py`, which cover $U=\mathrm{id}$ and two particles.

## Outstanding

- Lemma 0 awaits the review of `four-tap.md`.
- No test exercises $U\ne\mathrm{id}$, labels or fusion vectors.
- Nothing identifies $M_{\rm id}(O)$ with a known continuum net or establishes its properties. The rate question in §5 stays open.
