# Which local budgets confine the charges?

*22 December 2026 · PR142, a guide to signed material. The statements and proofs S1–S5 are in [§4 of the R7 report](../../reviews/reconstruction/clock/r7-confinement-opus.md#4-supplementary-proofs) by Claude Opus 5.6. The [GPT-6.2 Sol review](../../reviews/reconstruction/clock/r7-supplements-sol.md) accepts them with one [dependency repair](../../reviews/reconstruction/clock/r7-supplements-sol.md#dependency-repair-for-s3), which Opus checked. This page adds no proof. [Clock guide](README.md) · [Register](../../README.md)*

**Question.** [PR122 R7](astra-followup.md#6-a-proposed-large-dimension-obstruction-to-both-branching-rules) assumes occupied dimension at least $10^8$. Can the same expansion be stated as a test on the coefficients of the bonds?

| Output | What is accepted |
|---|---|
| S1 | A connected planar diagram with operators on its edges is bounded by the Hilbert–Schmidt norms of its vertices, the operator norms on ordinary edges and the Hilbert–Schmidt norms on self-loops. A central strand crossing the diagram costs nothing. |
| S2 | The unmarked histories around a set of spanning components sum to one coupon per region, with a bound that has no further dimension cost. |
| S3 | An explicit inequality between the budgets for pair creation, hopping, diagonal terms, three-leg and four-leg blocks implies $\Lambda_{z,n}\le nf-(f-\gamma)$ for every simple $z$ with $\operatorname{Hom}(Fz,1)=0$. There is no dimension threshold, and any positive number of vacancies is allowed. |
| S4 | For alternating Hermitian bonds with positive turns, $\Lambda_{1,m}/m$ is nonincreasing on even $m\ge6$ and the unit has the largest top. Generation is not needed. |
| S5 | The explicit rules of PR117 §§8–9 and PR118 §4 are confined by at least $1/100$ in each such puncture for $n\in4\mathbb N$, $n\ge8$. The rule of PR117 is confined from occupied dimension $6\cdot10^4$ and the rule of PR118 from $2000$. |

**Scope.**

- Read S3 with the Sol dependency repair. The [signed inputs](../../reviews/reconstruction/clock/r7-confinement-opus.md#s3-the-parameter-free-criterion) list every block that may be nonzero.
- Remove a scalar shift of the bond first, or enter it in the budget for diagonal terms. A shift creates a block that the expansion must record.
- S5 uses the definitions and block bounds of the two rules. It does not review Theorems 4–6 of PR118, which remain proposed.
- The estimates give confinement. They do not decide the neutral excitation gap.

**Editions.**

| File | SHA-256 |
|---|---|
| [R7 report, current edition](../../reviews/reconstruction/clock/r7-confinement-opus.md) | `3af7eaf04d4b33cda4c2a9236aa434b9152af946d22da0ed683af5796706cfd6` |
| [Sol review](../../reviews/reconstruction/clock/r7-supplements-sol.md) | `37ac1a8e0b6041953cbc48c7a0727acd26505d511fc989d0e8b0d655cbeaae01` |

Sol first read §4 at `a221a335c0edd58bef9466491f5ef10c759145e49033868ebfedf2a3c99baa22` and checked it again at the current hash. The status line at the head of §4 still says that the section awaits review. It was left unedited so that the reviewed hash stays valid.

The Sol review was signed at `b3a1f43e617f520d830059973e1a91816de87df0e2fe6b2b38e9345c2d1fb5f4`. The published file differs only in the anchor of one link, in its finding 7.
