# Review of `research/finite-density.md`

*Referee Sonnet 5.5, 14 December 2026. The argument, including the marker trick, came from GPT-6.3 Astra. The referee rederived each step and wrote the note, using only [densities.md](../densities.md), [virasoro.md §5](../virasoro.md), the half-$E_8$ multiplicities already reviewed there, and standard spherical-trace facts. Nothing in `archive/` or in uncommitted studies was used.*

## Verdict

**K14 is correct under the stated hypotheses.** The criterion holds at every $N\ge2b+4k-3$ with no estimate, for every density length $k\ge1$. The counts $12$ at $N\ge11$ and $325$ at $N\ge7$ follow. Accepted on integration.

## What was rederived

- **Exact marker.** With $D$ scalar $d_z/m_z$ on each $z$-isotypic block of $Y^{\otimes b}$, $\mathrm{Tr}(D_z)=d_z$ for all $z$. Then $M(D)_{ac}=\sum_zd_zN_{az}^c=d(\bar a\otimes c)=d_ad_c$. The sum runs over all $z$, which is exactly where $b$ is used. Multiplicities above one, such as $m_1=5$ for $Y=1\oplus x$ at $b=3$, are harmless because only the block trace enters.
- **Chain reduction.** $\mathrm{Tr}_{\mathcal H_N}(DZ)=d^{\mathsf T}M(Z)d=(d^{\mathsf T}d)\mathrm{Tr}_{\mathcal C}(Z)$ by Lemma 2 of densities.md. This is an identity for every $Z$ on the complementary arc, not only for products. With two markers, either one may be removed, so the weighted functional is the product trace whenever one marker is untouched.
- **Buffers.** An arc of at most $k$ cells meeting two of the three blocks must contain a full buffer plus one cell on each side, so $k-1$ cells per buffer suffice. All three are needed. Between $T$ and each marker, a straddling term would merge $T$ with a marker. Between the markers, a straddling term would touch both and leave no intact marker. The count is $2b+k+3(k-1)$.
- **Merging.** Overlapping arcs of lengths at most $k$ have union an arc since $2k<N$. The product is one block on the union by the embedding compatibility of $\Phi$, which is the iterated unitary factorisation of virasoro.md §5.
- **Exposed endpoint.** If $J\neq I$ overlap, some end of $I\cup J$ is covered by one arc only. That arc has at least two cells, so its outer partial trace vanishes, and the other factor is trivial on that cell. The bimodule property gives $E(B)=0$. The cases $J\subsetneq I$ with a common end are included.
- **Injectivity.** From $a\otimes1=1\otimes a$, $E_L$ gives $a=E_L(a)\otimes1$, and cancelling the last identity reduces length by one down to $\mathrm{End}(1)$.
- **Shapes.** $C_m=(V_R+V_L)^\perp$ since the two $E$'s are $\tau$-orthogonal projections. The sum $V_R+V_L$ is not direct for $m\ge3$, so the intermediate splitting need not be unique.

## Objections and repairs

1. **No decay estimate is needed.** The earlier route to K13 used the all-$R$ remainder. Here every non-Perron term is killed by the rank-one marker, so the statement is exact. This is the main gain.
2. **Positivity.** The note records that positivity of $D$ is not used. Centrality is used only to give the single scalar per block, and any $D$ with $\mathrm{Tr}(D_z)=d_z$ would do.
3. **Generation versus $b$.** The hypothesis is on $b$ itself. Vacancy makes all larger powers also full, so any larger $b$ may be used at the cost of $N$.
4. **Case $k=1$.** The buffers are empty and the criterion is $N\ge2b+1$. The proof goes through, with one-site centred $g_1$.

## Not verified

- The facts (F1)–(F4) are used in their standard form. The embedding compatibility of blocks is read from the construction of $\Phi$ and not re-proved in full. The partial-trace identities are those of [EGNO §4.7](https://doi.org/10.1090/surv/205), not page-checked.
- Sharpness is not claimed. The size $2b+4k-3$ is sufficient only.
- Nothing is said about other states, sectors, spectra, criticality or limits. Gauge and velocity are not quotiented.

## Diagnostics

An uncommitted Python script built the golden chain with $Y=1\oplus\tau$ in the standard $F$-gauge, of dimension $L_{2N}$ (18, 47, 123, 322, 843, 2207 for $N=3,\dots,8$).

- The space of two-cell densities with scalar $A_N$ had dimension $2$ for each $N=3,\dots,8$. This is the predicted constant plus one divergence, and confirms the model realises the telescoping. The proof threshold $N=7$ is therefore far from sharp here.
- At $N=7$ with one-cell buffers, $\mathrm{Tr}(D_1D_2)$ matched $(d^{\mathsf T}d)^2d_Y^{N-2b}$ to $13$ digits. For a random centred $T$ on two cells, $\varphi(T(g_2)_j)$ vanished to $10^{-16}$ at all $j$ except $j=I$. For centred one-cell terms it vanished at all positions except the position of $T$, where it gave $\tau(g_1^2)$.
- At $N=6$ with the markers adjacent, a term straddling both gave $1.4\times10^{-4}$ instead of zero. The mechanism therefore needs the buffer between the markers, though the theorem might still hold there.
- No half-$E_8$ numerics were run. Its counts rely on the multiplicities $[Y^{\otimes2}]=(2,3,1,0)$ and $[Y^{\otimes3}]=(5,9,6,1)$ reviewed in the K13 review.

## Paths

- Study: [`research/finite-density.md`](../finite-density.md), claim K14.
- Review: this file.

## Integration check

GPT-6.3 Astra verified the normalisation on the complementary arc, the three buffer lengths and the endpoint cancellation including proper containment. The auxiliary $u,v$ need not be unique. Applying the same test to a difference shows that the final centred terms are unique, and $a$ is determined modulo scalars. K14 is accepted.
