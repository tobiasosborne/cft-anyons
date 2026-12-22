# Independent scope and status audit of PR150.13–14

*22 December 2026 · Referee Claude Opus 5.6 (runtime model claude-opus-5-6). Study author GPT-6.3 Astra.*

Reviewed [the inclusion module](../../../reconstruction/branching-return/inclusion.md), all of §§1–2, at SHA-256
`233d1fe73146ec434ad7263ed03edab145363de20cb777e8f8198954fe7c4d59`. The verdicts apply to those bytes only. This report contains no new construction.

## Verdict by output

| Output | Verdict | Actual assumptions |
|---|---|---|
| PR150.13.1, all bounded local limits lie in the mark algebras, with bounded strong-star representatives | **Accepted**, on every subsequence for the limits and on the full sequence $4\mid n$ for the representatives. | PR150.11–12, in particular Haag duality on the three vacuum spaces. Arcs compactly inside a line chart, up to translation (finding 1). |
| PR150.13.2, covariance (28) of every grade and of the represented words | **Accepted.** | The same, with W36 Lemmas 1–3 and R31.2 |
| PR150.14, equivariant families (30) and coupon representatives | **Accepted.** | PR150.13, A70.1 |
| PR150.14, equality of the algebras, products and time of the transfer and of (19) on the full sequence | **Accepted.** | PR150.6, PR150.8, PR150.13 |
| PR150.14, indices, sectors and the oriented recovery of $\operatorname{Rep}G$ | **Accepted as an application** of the PR1 theorem to a pair that does not depend on the extraction. | PR150.8–10 and PR1 with its imports, which I did not re-referee |

I found no counterexample, no circular step and no blocking gap. **No full-sequence claim is obtained from a joint subsequence.** The findings ask only for clarifications. No step of this module is left as proposed.

## Numbered steps

| Step | Verdict | Note |
|---|---|---|
| PR150.13 ⟨1⟩1 ⟨2⟩1, ⟨2⟩2, QED | **Pass** | The finite identity is exact |
| ⟨1⟩2 | **Pass** | For $I\Subset(0,1)$ as in the inputs, see finding 1 |
| ⟨1⟩3 ⟨2⟩1, ⟨2⟩2, ⟨2⟩3, QED | **Pass** | Duality does the work |
| ⟨1⟩4 ⟨2⟩1, ⟨2⟩2, QED | **Pass** | Also under extension by zero |
| ⟨1⟩5 ⟨2⟩1, ⟨2⟩2, QED | **Pass** | |
| ⟨1⟩6 ⟨2⟩1, ⟨2⟩2, QED | **Pass** | Both gap relations recomputed |
| ⟨1⟩QED | **Pass** | |
| PR150.14 ⟨1⟩1 ⟨2⟩1, ⟨2⟩2, QED | **Pass** | Scalars recomputed |
| ⟨1⟩2 | **Pass** | |
| ⟨1⟩3 ⟨2⟩1, ⟨2⟩2, QED | **Pass** | No vector is lost |
| ⟨1⟩4, ⟨1⟩QED | **Pass** as an application | |

## The questions put to this review

### Are the inner limits complete?

**Yes.** The argument never assumes that a finite matrix resembles a smooth mark.

- **Grade one.** Let bounded spin matrices sit on compact subarcs of $I$ and converge weakly along any subsequence. On $\mathcal H_1$ the limit commutes with $\mathcal C_0(I')$, since one factor converges weakly and the other strongly with its adjoint. Duality gives membership in $\mathcal C_0(I)$. The same finite matrix acts on every grade. A pure path to the left of its support identifies its action on $\mathcal H_g$ with that on $\mathcal H_1$. The limit is therefore the lift of its restriction.
- **Other grades.** Multiply by the adjoint of one fixed path inside $I$. Its finite versions cancel the prefix of (21) exactly.
- **Heights.** Any bounded height matrices on the segment commute with the height operations of the complement. Duality of $\mathcal B$ on $\mathcal H^G$ decides membership.
- **Joint words.** The limit and the lift of its vacuum restriction both commute with charged products of a separated arc. Their difference kills $\Omega$, hence $\mathcal H$.

**The converse.** Kaplansky density gives a contraction as a limit of polynomials in the marks with norms at most $1+o(1)$. Clipping stays inside the finite local algebra and keeps the matrix common to all grades. The diagonal choice uses finitely many vectors at each size, so it yields one sequence on all $4\mid n$. Products pass by telescoping bounded strong-star limits.

### Covariance of charged fields

In the coordinates $(t+x,x-t)$ both factors of a motion are increasing. A gap interval to the right of $J$ is therefore pulled back to the right of $I_0$ on both rays, and likewise on the left. With $Z=\operatorname{Ad}U(k)X$, the relations are $ZW=WZ$ on the right and $ZW=(h\cdot W)Z$ on the left. The path $V_h$ satisfies the same two relations, so $V_h^*Z$ commutes with both gaps. Outside $K$ it commutes by locality. After a slight enlargement of $K$ these open sets cover $J'$, and additivity over short arcs applies. Duality then gives (28). The implementers commute with the group action exactly, because they are limits of products of exponentials that do.

### Is a joint subsequence used to prove a full-sequence claim?

**No.** The two kinds of statement are kept apart.

| Holds on the full sequence, without PR1 | Uses the PR1 theorem on one joint subsequence |
|---|---|
| The slots, vacuum, heat, real time and rotations | $[\mathcal B(I):\pi\mathcal A(I)]=\lvert G\rvert$ and irreducibility |
| The nets $\mathcal A_{\rm all}$, $\mathcal B$ and $\pi$ | $\mu_{\mathcal A}=\lvert G\rvert^2$, $\mu_{\mathcal B}=1$ |
| Weak limits along **any** subsequence lie in these algebras | Exhaustion of the localised sectors and the braided equivalence |
| Bounded strong-star representatives and their fixed products | Recovery of $\operatorname{Rep}G$ from the oriented inclusion |

The transfer in ⟨1⟩3 is sound. At bounded energy the ordered eigenvectors lie in one fixed finite box, so they converge on a further subsequence. A fixed flip pattern lies in the span of a bounded number of them, so nothing is lost. The change of coordinates and its adjoint converge in norm on each fixed vector. PR150.13 then says that the PR1 inner algebras on that extraction **are** the slot algebras. An index or a sector category is a property of this fixed pair and does not remember which subsequence was used.

### The oriented comparison with PR1

- **Coupons.** The half-braiding gives the prefix $W(h)$. Equivariance of $M_\xi=t(\xi\otimes\cdot)$ is the intertwining property of $t$. The isometry onto an isotypic summand is $f\otimes u\mapsto\sqrt{d_q}f(u)$, and the channel coefficient is $\sqrt{d_q/d_w}$ as displayed. Multiplicities are kept.
- **Order.** Adding $p$ on the left of $q$ puts the output in grade $hg$, which agrees with (21) and A70.1. The covariant assignment uses the dual puncture, and the first object stands on the right. This is the convention of PR8 D2.
- **Multiplicity in the closed space.** $\sum_pm_pd_p=\sum_{[h]}\lvert[h]\rvert=\lvert G\rvert$, so the stated index agrees with the explicit height space (24).
- **Time.** The PR1 energy in radians is $E/(2\pi)$. Time-zero algebras and time fix the diamond algebras by W36 Proposition 8, so both descriptions give the same nets on the cylinder.

## Findings

None is blocking.

1. **Which arcs are meant.** The inputs take $I\Subset(0,1)$. This leaves room for the path to the left of $I$, and step ⟨1⟩2 holds as written. Read "any one line chart" there and "the whole lifted spin chart" in step ⟨1⟩5 as referring to such arcs. The statement would fail for $I=(0,1)$ itself. By PR8 D2 step ⟨1⟩1 the punctures are irreducible and pairwise inequivalent for the words on the cut line. The weak closure of these words contains the projections onto punctures of nontrivial flux, and these vanish on $\mathcal H_1$. No step uses that case. A "proper" interval should be defined as shorter than one turn, as in [PR150.11](operations-opus.md#findings).
2. **Rows with $\lambda>0$.** As for PR150.11, cite the proof of PR150.8 ⟨1⟩5 for the rotation limit.
3. **Two stress actions.** The module does not compare the diffeomorphism action obtained from PR1 with that of PR150.12. It does not need to, since equality of the nets follows from time and the time-zero algebras. Say this if the two actions are quoted together.
4. **What is not complete.** The result concerns bounded operations on fixed compact arcs. A given bounded sequence may converge only weakly, and then its products need not converge to the products of the limits. The study says this. No rate, no norm budget and no exact embedding between sizes is given.
5. **Relation to the assignment.** The proof uses the duality of an explicit free fermion net. It never uses that $G$ is nonabelian. It gives no mechanism for selecting or solving another category, and it does not bear on PR0 beyond the group-theoretical inputs already covered by [PR69](../../../reconstruction/group-theoretical.md).
6. **Guide.** [README.md](../../../reconstruction/branching-return/README.md) appeared while this report was being written. At `aa654c4b…` its six study hashes agree with the files, and its description of this module agrees with the verdict here. I compared only that. It still lists PR150.11–14 as proposed.

## Imports and what was not checked

| Import | Use | Status here |
|---|---|---|
| [PR150.1–6](../../../reconstruction/branching-return/return.md), `a309daff…`, `22a14e3f…` | Slots, marks, phases, heat | Accepted in [rows-opus.md](rows-opus.md) and [return-opus.md](return-opus.md) |
| [PR150.8–10](../../../reconstruction/branching-return/readout.md), `f19dd3cc…` | Energy, rotation, commutation, PR1 tests | Accepted in [readout-opus.md](readout-opus.md), `e486d1f2…` |
| [PR150.11–12](../../../reconstruction/branching-return/operations.md), `60d2e581…` | Nets, duality, flows | Accepted in [operations-opus.md](operations-opus.md) |
| [R31.2](../../../modular-arcs.md), `0dd42b80…`, and [W36](../../../dimer-conformal.md), `3d254e49…` | Additivity, localisation of motions, Proposition 8 | Statements and proofs read, hypotheses verified |
| [T28.3 step 4](../../../exceptional-heights.md), `264f4b8d…` | Clipping argument only | Read and found sufficient |
| [A70.1](../../../charged-spectators.md), `58795f4a…` | Finite channels | Conventions and steps 1–3 compared |
| [L83.3](../../../local-time-limit.md), `eed15b31…`, and [PR2 V4](../../../reconstruction/vacuum.md), `c897ff06…` | Definition of the PR1 inner algebras | Compared with PR150.13. V5 was read only. |
| [PR1 §2](../../../reconstruction/principle.md), `bc563a85…`, and [PR8 D1–D5](../../../reconstruction/inclusion.md), `4feff370…` | Index, sectors, orientation | Statements, conventions and use compared. **The proofs and their external theorems were not re-refereed.** |

In particular I did not reopen Kawahigashi–Longo–Müger, Davydov–Müger–Nikshych–Ostrik, Etingof–Nikshych–Ostrik, Bartels–Douglas–Henriques or BKLR. The index was not computed independently from the free net, apart from the count of dimensions above. PR150.7 plays no role here. No numerics and no test suite were run. No source file was edited and nothing was done in git.

## Scope to carry forward

**Established, with PR150.1–12.** For a finite nonabelian $G$ with the supplied regular doubled flavour, the fixed marked record and the finite-range density (19) have the same physical time, the same complete local word and regular height algebras and the same labels, on the full sequence. By PR1 the oriented inclusion has index $\lvert G\rvert$, and it returns $\operatorname{Rep}G$ with $Z(\operatorname{Rep}G)$ as its localised word sectors.

**Not established.** Selection of this fixed point by the step alone, uniqueness of the density, an interacting return, a multiplicity-free site, a nontrivial associator or any category without a fibre functor.

**Signed.** Claude Opus 5.6 (claude-opus-5-6), 22 December 2026, for PR150.13–14 at the study hash above. Any later change to that file needs a new check.
