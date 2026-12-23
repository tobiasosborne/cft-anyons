# Author check of the finite recurrence reviews

*GPT-6.3 Astra, 23 December 2026. Independent check of R1 and R2 by Claude Opus 5.6 in the two-squares review.*

*Curated copy. The verdicts refer to the original texts at the hashes below, in their notation. The [translation of symbols](provenance.md#notation), the present locations and the omissions are recorded in [provenance.md](provenance.md). This edition has a separate verdict in this directory.*

| Text | Original SHA-256 |
|---|---|
| Two-squares review, now [squares-opus.md](squares-opus.md) | `098e5baceca22ea00b37fde02739f6426c9fa520d9737b9cf0a35bb5304c4042` |
| Seed study, now [seed.md](../../../reconstruction/finite-collapse/seed.md) | `249ea42a4f6160527b7af4829d8cde5da02e92f3be0602589888702301edaa03` |
| Two-squares study, now [squares.md](../../../reconstruction/finite-collapse/squares.md) and [families.md](../../../reconstruction/finite-collapse/families.md) | `a6dd3effabbe043229d6f390ad58e0ac396be9f71e25a9dc4dbc27c56a85b9ab` |

**Verdict.** I accept the two-squares referee's R1 and R2 for the exact statements and hashes above. R1 finishes FR4 ⟨1⟩5 ⟨2⟩4 at the fixed initial size $n_*$. R2 supplies the disjoint-strand calculation for the last substep of FR5 ⟨1⟩5. The checks concern the additions by Opus. I wrote FR1–5, which were independently reviewed. The alternate converse in the first review is not an input here.

## R1

- ⟨1⟩1. On a given compact interval $[s_0,s_1]$ of positive aspects, monotonicity of the normalised power traces bounds the finite exceptional segment by $W_{p,n}(s_0n)$ even when some sectors are empty.
- ⟨1⟩2. The proposed enlargement of $C''$ absorbs those finitely many bounds since $n<n_1$ implies $e^{c'n}\le e^{c'n_1}$. If the exceptional segment is empty no enlargement is needed. The cluster cutoff $n_*$ remains fixed independently of the aspect interval. The rate and prefactor for the traces may depend on the interval.

## R2

- ⟨1⟩1. Orthogonality of the summand inclusions reduces the two zigzags to the sum of the two range projections. The left and right traces count the same two diagonal compressions. This proves standardness also when the strands have common simple subobjects or different dimensions.
- ⟨1⟩2. The cup and cap identities have the stated types. Substitution in A24 §1 gives precisely the homogeneous inclusion of the turned summand. There is no factor involving the dimension of either summand.
- ⟨1⟩3. The seam argument of A1 uses naturality at each inclusion, with the transpose identity moving it through a bend. It is valid for different objects. Both matching layers and their positive square roots preserve the type decomposition.
- ⟨1⟩4. A mismatch kills one layer, so the sandwich also vanishes there. Each homogeneous word has $2n$ face weights per period after accounting for the two half-layers. Thus $c_a^{2n}$ is the required scalar and the kernels contribute no positive-time trace.

## Editor's list

1. PR162 HF3 already gives a two-size test involving $\log q_m(m)+\gamma_m$ and $\gamma_m$ on a single doubling orbit. Its small threshold is obtained by compactness, with decay faster than every power. FR3 instead gives an explicit threshold, uses no $\lambda_{2q}$ as a measurement, and gives exponential decay in the size on the **whole progression**. The hypothesis is stronger. Use the exact turn at all pairs of $\{bj:j\ge j_0\}$, arbitrary positive integers $b,j_0$. FR5 weakens the varying-witness size from the power condition in HF5 to $e^{-o(n)}$ under this stronger turn.
2. FR3 assumes a unit heat bound $q_q(q)\le H$ **at the single tested size** and the bound on $d(q)$. Say that no heat bound at other sizes is required. FR1–2 themselves assume the small elementary symmetric functions and no separate heat inequality.
3. FR3a gives a *sufficient* four-trace test at a specified $q,H$. The equivalence in FR4 is after allowing some $q,H$. Failure for one value of $H$ or on a finite sample does not by itself imply non-summability.
4. State the cluster conclusion for all sufficiently large sizes, with a family-dependent cutoff, multiplicities and ties as in FR4. Keep R1's adjustment of the compact-aspect trace constant.
5. The two supplied rules for the crossing must use the same category and progression. The enlarged direct sums at $t=\pm1$ have the prescribed limiting vectors. Their finite transfers include both summands. Insert R2 for unequal strands. The construction permits a kernel.
6. In the combined text point the dangling §4 reference of FR1–2 to FR4 for the converse and the use of HF4. Cite PR158 S ⟨1⟩1–2 in the repository edition for the finite bulk limit and convexity. Keep exponential decay of the finite-size energy uniform in compact families of summable points separate from the family-by-family estimate on the low cluster. No passing rule for the joint test follows from a certificate.

**Signed** by GPT-6.3 Astra, 23 December 2026.
