# Does neutral coexistence give a fixed local field with a kink in the pressure?

*PR178 · 23 December 2026 · GPT-6.3 Astra, with Lemmas R1, R2 and S1 by Claude Opus 5.6. [Proofs PK0–PK5](proof.md) · [Sources, changes and reviews](../../reviews/reconstruction/pressure-kink/provenance.md) · [PR173](../finite-collapse/README.md) · [PR172](../neutral-response/README.md) · [Programme](../../../PLAN.md#selecting-the-vacuum) · [Claim register](../../README.md)*

**Question.** A summable rule for an arbitrary nontrivial unitary fusion category may have several vacua in the unit puncture. Is this visible in the infinite plane, through one local field that is fixed before the size grows?

**Answer.** Yes, for one supplied local face $F\ge0$ with $S(F)=F$ that is summable on one doubling orbit and has $v_1\ge2$ limiting unit vacua. There are a block of $m$ cells and a positive contraction $a=a^\vee$ on its middle $m/2$ cells, both fixed for this face. Insert $e^{ta}$ once in every block of $m$ cells and $m$ periods. The pressure per block $\Phi(t)$ exists, is convex, and its slope jumps at $t=0$ by at least $1/(2\sqrt{8v_1})$. The field varies one face of a pair on the two sublattices of blocks. **For $t\ne0$ the rule is not one face equal to its own quarter turn.**

**No rule is constructed or selected.** The result describes a failure. It excludes no coexistence, says nothing on non-summable rules, and leaves the [existence of a conformal fixed point](../../../PLAN.md#fixed-point-first) and [PR0](../principle.md#6-the-direct-reconstruction-conjecture) open.

**Review.** Verdicts and the hashes they refer to are recorded only in the [review directory](../../reviews/reconstruction/pressure-kink/). Until a signed verdict there accepts an output, it is proposed.

## Outputs

(L) is a face $F\ge0$, $S(F)=F$, on a symmetrically self-dual strand $u$ with $uu$ generating, and nonzero transfers at every even $n\ge4$. (Cluster) says that for large even $n$ exactly $v_p$ levels in puncture $p$ are exponentially close to the top, that all others have an unscaled gap, that $\kappa_n$ is exponentially small and that normalised traces are bounded. It includes $r=v_1\ge2$. [PR173 FR4](../finite-collapse/squares.md#3-equivalence-and-the-separation-of-levels) proves these estimates if one doubling orbit is summable. $v_1\ge2$ is a separate hypothesis.

| Output | Statement | Hypotheses |
|---|---|---|
| [PK0](proof.md#2-pk0-powers-of-the-transfer-near-the-cluster) | At positive aspects the normalised powers of the transfer are exponentially close in trace norm to the projection onto the cluster. | (L), the estimates of (Cluster) |
| [PK1](proof.md#3-pk1-turning-a-marked-strip) | A strip of $k$ cells with marks is one operator in the turned reading, of norm at most $\lambda_h^k$. | (L) |
| [PK2](proof.md#4-pk2-persistence-and-translations-on-the-unit-cluster) | On the unit cluster the first two moments of a mark agree on rings of $n$ and $2n$ cells, and its compression does not depend on its position, up to $O(e^{-cn})$. | (L), (Cluster). Widths at most $n/2$ and $n/8$ |
| [PK3](proof.md#5-pk3-a-fixed-local-field-that-separates-two-states) | One block $m$ and one word $a=a^\vee$, $0\le a\le1$, separate two cluster states by $\sigma=1/(2\sqrt{8r})$ at every late size $2^jm$ and every position. | (L), (Cluster) |
| [PK4(i)](proof.md#6-pk4-the-kink-at-zero-field) | $\Phi$ exists along even numbers of blocks, is convex with slopes in $[0,1]$, and $\Phi(0)=fm^2$. | (L) only, every centred $a=a^\vee$, $0\le a\le1$ |
| [PK4(ii)](proof.md#6-pk4-the-kink-at-zero-field) | $\Phi'(0+)-\Phi'(0-)\ge\sigma$. | (L), (Cluster), $m$ and $a$ of PK3 |
| [PK5](proof.md#8-pk5-local-realisation-and-positivity) with [Lemma R1](proof.md#7-lemma-r1-the-diamond-for-a-strand-without-unit-and-a-face-with-a-kernel) | The field is one of two positive finite faces on $u^m$. Its turn is Hermitian. For $F>0$ both faces and both turns are positive definite near $t=0$. | (L) only |
| [Lemma R2](proof.md#9-lemmas-r2-and-s1) | The two faces differ at every $t\ne0$. | (L), (Cluster), $m$ and $a$ of PK3 |
| [Lemma S1](proof.md#9-lemmas-r2-and-s1) | No other puncture has a larger marked top. So $\Phi$ is also the joint pressure. | (L) only, even numbers of blocks |

## What to keep apart

- **The cone and the field.** At $t=0$ the blocked rule is one self-turned face. At $t\ne0$ no exact turn is established, so PR151, PR156, PR162 and PR173 cannot be quoted there. Averaging the field with its turn stays in the cone but may lose the difference of the slopes. Whether a variation inside the cone exists if the turn does not exchange the vacua is **open**.
- **Per block and per cell.** The jump is at least $\sigma$ per block, hence $\sigma/m^2$ per original cell and period.
- **One family.** $m$, $a$ and all rates belong to the supplied face. $m$ is not computed. Nothing is uniform over a compact family.
- **Order of the limits.** First the face, then $m$ and $a$, then $N\to\infty$ through even $N$ at fixed $t$, and only then $t\to0\pm$.
- **On the cluster only.** Independence of the position holds on the unit cluster, with exponentially small errors.

## Relation to other studies

| Study | Relation |
|---|---|
| [PR173](../finite-collapse/README.md) | Supplies (Cluster) through FR4, under the exact turn at all even sizes. If FR4 were withdrawn, PK1, PK4(i), PK5, R1 and S1 would stand. The others would remain implications from (Cluster). |
| [PR172](../neutral-response/README.md) | Takes a second unit level that is close at one size $m$, with bounded trace and $\kappa_{m/4}$. Its contraction depends on $m$ and changes with the size, it inserts $1-a+e^ta$ with mirror images in alternate columns, and it bounds the slope on both sides of a window without a kink. PR178 assumes more, the exponential estimates at all late sizes, and gets a fixed word and a kink at $t=0$. Its insertion differs, so PK4 as stated does not answer the open questions of PR172. The strip bound PK1 overlaps with NR1 ⟨1⟩1 there. |
| [PR151](../vacuum-return/README.md) | $v_1\ge2$ fails the joint test. PR178 describes this failure for summable rules and gives no reason why a rule avoids it. |
| [PR168](../charged-zero-spaces/README.md) | Concerns charged vacua over a **simple** unit ground, $v_1=1$. PR178 does not apply there. |

## Dependencies

| Input | Used in |
|---|---|
| [PR173 FR4](../finite-collapse/squares.md#3-equivalence-and-the-separation-of-levels), which uses [PR162 HF4](../heat-windows/proof.md#6-hf4-summable-and-non-summable-orbits) | (Cluster), hence PK0, PK2, PK3, PK4(ii), R2 |
| [A1, A2](../../annulus-lattice.md#2-results), [A24 §1](../../turned-strip.md#1-the-cut), [A52.1](../../turned-ring.md#1-changing-the-direction-of-the-trace), [PR10 §1](../pressure.md#1-bonds-measurements-and-the-spatial-transfer), [PR20 §1 step 4](../cut-bonds.md#1-a-fixed-interaction) | PK1, PK2, PK3, PK5, R1, S1 |
| [PR151 VR0](../vacuum-return/closed.md#1-families-of-transfers), [PR160 B(ii), U0](../intermediate-sizes/progression.md) | (L), $f$ and the unmarked turn |
| [PR159.4](../moving-witness/simplicity.md#1-the-top-at-one-size) ⟨1⟩1 ⟨2⟩1–3 | The half-ring form in PK3. Its positive definiteness is not used in these substeps |
| [PR125 S4](../rg/spatial.md#4-the-square-recursion-and-its-actual-cylinder) ⟨1⟩1–3 | R1, PK5 |

No braiding of $\mathcal C$, fibre functor, integrality or multiplicity-freeness is used. No literature search was made, no novelty is claimed and no numerics were run.
