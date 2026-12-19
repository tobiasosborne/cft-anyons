# Independent referee report on PR70

*19 December 2026. Signed Claude Opus 5.5. Reviewed [PR70 §§1–3](../../reconstruction/closure-limits.md), proof by Sol, at SHA-256 `d5ef9eb4bd8b972b93fb5599cbe3ddced3be70442d4d05961312066044f88f3d` against repository revision `1f56f0f5b414c93091aa8d893d4bf22475660495`.*

*The study credits the dimension-field approach to the model signing this report. I did not consult that sketch. The verdict concerns the numbered proof by Sol.*

**Verdict.** Pass PR70.1, PR70.2 and both assertions of PR70.3, each in its stated scope. I found no counterexample and no gap in a numbered step. One scope sentence after the last proof should be changed (R1), because it lists as open some cases that PR70.1 already settles. R2 and R3 are clarifications. No output or numbered step changes.

| Assertion | Seeds | Moves | Conclusion | Verdict |
|---|---|---|---|---|
| PR70.1, containment | any | all six | $F$ lies in the compositum of seed fields | pass |
| PR70.1, ancestry | any | all except full subcategories | some seed has the same prime-degree $F=K$ | pass |
| PR70.2, targets | weakly integral, Fibonacci, half-$E_8$ | all six | four targets excluded | pass |
| PR70.2, $3^{\mathbb Z_4}$ | weakly integral, Fibonacci | Morita, products, extensions, equivariantizations | excluded | pass |
| PR70.3, weak | any cup levels, weakly integral | all six | field containment only | pass |
| PR70.3, strong | standard principal ADE at any levels, weakly integral | products, extensions, equivariantizations, de-equivariantizations, full subcategories, then terminal Morita | four targets excluded | pass |

## Repairs

- **R1, scope wording, requested.** The last sentence of §3 says that reachability at arbitrary cup levels under interleaved Morita changes and general dominant descent remains open. Without full subcategories, PR70.1 already excludes the four targets there. The open constructions apply a full-subcategory move somewhere downstream of a Morita change or of a dominant functor that is not a de-equivariantization. See S1. Suggested replacement: "With such seeds, reachability remains open when a full subcategory is taken after a Morita change or a general dominant functor." The sentence can cite S1 once that is reviewed. The case with no full-subcategory move needs only PR70.1 and §3 ⟨1⟩1.
- **R2, optional.** The title speaks of transfer rules. The analytic studies cited in §1 cover supplied Morita contexts, dominant functors and full subcategories. Passing upward to an extension or an equivariantization is included here as a categorical move, with no general analytic transfer cited. The exclusion is stronger for allowing it. One clause in the inputs would prevent a misreading. [PR44 §3](../../reconstruction/annular-controls.md#3-direct-reconstruction-on-the-new-word-chain) · [PR54 §3](../../reconstruction/dominant-descent.md#3-descent-of-the-four-tests) · [PR60 §4](../../reconstruction/subcategory-transfer.md#4-operations-on-an-interval)
- **R3, optional.** PR70.3 says "graded" where PR70.1 says "faithful". The proof handles support subgroups, so nothing is missing. Use "faithful" in both.

## PR70.1

- **⟨1⟩1.** The conjugate character gives a nonzero common eigenvector, since its value at the unit is one. Perron–Frobenius bounds the modulus. Equality of $d_x$ and $d_{\bar x}$ makes the value an eigenvalue of a real symmetric matrix. [ENO, Lemma 8.3 p. 30 and Theorem 8.6 p. 31](https://arxiv.org/pdf/math/0203060#page=30)
- **⟨1⟩2.** All three conclusions follow from equality in a sum or product of termwise bounds. In the product case the two factors may come from different categories. [Gannon–Schopieray, Lemma 1.1 and Propositions 1.3–1.5, pp. 9–10](https://arxiv.org/pdf/1912.12260#page=9) contain the first two conclusions as cited.
- **⟨1⟩3 / ⟨2⟩1.** A tensor functor pulls the positive character back to the positive character. Each target simple lies under the image of one source simple, which gives both inclusions for $K$. For $F$ only $|\sigma(d_{Jx})|$ is fixed, and the triangle inequality gives the squares of the constituents. This is the correct conclusion, as signs may remain.
- **⟨1⟩3 / ⟨2⟩2.** The centre induction formula contains the original object, so the forgetful functor is dominant. The two global dimension formulas are at the cited places. [ENO, Proposition 5.4 p. 21, Proposition 8.12 and Corollary 8.14 p. 32, Proposition 8.20 pp. 33–34](https://arxiv.org/pdf/math/0203060#page=32). For equivariantization, normality and the induced Hopf algebra are in Theorem 4.21, the exact sequence is Corollary 4.14 and the dimension is Proposition 3.10. [Bruguières–Natale, pp. 16–17 and 22–23](https://arxiv.org/pdf/1006.0569#page=22)
- **⟨1⟩3 / ⟨2⟩3–4.** Positivity identifies the dimensions in a full subcategory. The unit factors give both inclusions for products. The list of moves is exhausted.
- **⟨1⟩4–5.** The dominant case is the chain $k=F_{\mathcal E}\subseteq F_{\mathcal C}\subseteq K_{\mathcal C}=K_{\mathcal E}=k$ and needs no primality. Only products use the prime degree. The input of an extension is its neutral component, with $K$ inside $k$. Full subcategories are correctly excluded, since they can shrink $K$.

## PR70.2

- **⟨1⟩1.** The level shift from R63 is correct: $29,4$ become $h=30,5$. The degree of $L_{30}$ is $\phi(30)/2=4$. The conjugates of $d_x$ are at least $-1$, so $-d_x$ is not among them. H1 gives $t^2=1+t$. Thus half-$E_8$ has $F=K=L_{30}$ and a full Fibonacci subcategory with $F=K=L_5$. This is a valid counterexample to ancestry with full subcategories. [R63 §3](../../uniform-conformal.md#3-two-resolutions) · [F1 §1](../../fibonacci-tree.md#1-two-hamiltonians-on-the-same-degrees-of-freedom) · [H1](../../half-e8.md#2-fusion-ring)
- **⟨1⟩2 / ⟨2⟩1.** The three dimension equations and lists agree with the sources.
  - Haagerup has $X^2=1+X+gX+g^2X$, hence $d=(3+\sqrt{13})/2$. [Grossman et al., Remark 4.22, p. 46](https://arxiv.org/pdf/1810.06076#page=46)
  - $\mathcal{AH}_2$ has dimensions $1,(\delta-1)/2,\delta,\delta+1$ with $\delta=4+\sqrt{17}$, so $(\delta-1)/2=(3+\sqrt{17})/2$. [Grossman–Izumi–Snyder, Appendix A pp. 41–42](https://arxiv.org/pdf/1501.07324#page=41)
  - The $2221$ rule at $p=3$ gives $d^2=3+3d$. [Grossman–Jordan–Snyder, §4.2, pp. 8–10](https://arxiv.org/pdf/1211.6414#page=8)
- **⟨1⟩2 / ⟨2⟩2.** The table has $f^{(4)}$ in $f^{(2)}f^{(2)}$, then $f^{(6)}$, then $P,Q$, then $A,B$. The values of the index cubic at $\pm1,\pm5$ are nonzero. The exponents $2,3,10,11$ in the cited formula form a coset of the order-four subgroup modulo $13$, so the index lies in the unique cubic subfield. A rational $(t-1)^2$ would force degree at most two. As a second route, the appendix gives the global dimension directly as the largest root of $x^3-585x^2+8450x-21125$. All three of its roots are nonintegral, so it is irreducible. [Bigelow et al., p. 13 and p. 44](https://arxiv.org/pdf/0909.4099#page=44) · [Morrison–Snyder, p. 2](https://arxiv.org/pdf/1002.0168#page=2)
- **⟨1⟩3.** Here $D_{\rm Fib}=1+\varphi^2=\sqrt5\,\varphi$ and $\varphi^3=2+\sqrt5$ is the root of $d^2=1+4d$ in PR19. Also $1+\varphi^6=\varphi^3(\varphi^3+\varphi^{-3})=2\sqrt5\,\varphi^3$. Conjugation sends $\varphi$ to $-\varphi^{-1}$, and the ratios are $\varphi^{-6}$ and $\varphi^{-2r}$. Thus $r=3$ and $5N=8$. The integer $N$ collects weakly integral seed dimensions and group orders. Omitting dominant functors and full subcategories from this list is essential, since either can divide the dimension. The result makes no claim for those moves. [PR19 §3 ⟨1⟩3](../../reconstruction/testbed.md#3-first-whole-cell-interactions)
- **⟨1⟩4.** $L_{30}\subset\mathbb Q(\zeta_{30})$ ramifies only at primes dividing $30$. The primes $13$, $17$ and $7$ (from $21$) exclude the quadratic fields, and $13$ excludes the cubic. Independently, $L_{30}$ is cyclic of degree four with unique quadratic subfield $\mathbb Q(\sqrt5)$, and it has no cubic subfield.

## PR70.3

- **⟨1⟩1.** The cell has dimension $2+2\cos(2\pi/h)$ and generates, so $K=L_h$ for every ordinary cup input. The weak assertion uses only $F\subseteq K$ and PR70.1.
- **⟨1⟩2 / ⟨2⟩1.** Both projections of a full subcategory of a product are fusion subcategories by the stated pairing of summands. The field is the compositum over pairs, hence over the two projections. Subcategories that are not products are therefore covered.
- **⟨1⟩2 / ⟨2⟩2.** A subcategory of an extension has subgroup support, and its neutral part lies in the original neutral category.
- **⟨1⟩2 / ⟨2⟩3–4.** Multiplicity spaces of an equivariant simple contribute only a positive integer factor. In the reverse direction, $\{x:d_x^2\in k\}$ is closed under products by the same triangle inequality, is invariant under the group and has field exactly $k$. It does not depend on the given subcategory being invariant. Equality of profiles therefore covers de-equivariantization.
- **⟨1⟩3 / ⟨2⟩1.** An even interior vertex of the path has degree two, so $V_2\subset x\bar x$. The opposite endpoint is even only for even $h$ and has dimension one. The small ranks $h=3,4,6$ are rational, with the trivial category, two invertibles and dimensions $1,2,1$. At $h=5$ the vertex $V_2$ is interior.
- **⟨1⟩3 / ⟨2⟩2.** At $h=6$ the even part has three invertibles. At $h=10$ each split endpoint generates a Fibonacci subcategory. For $h=4m+2\ge14$ the endpoints are self-dual for even $m$ and dual to each other for odd $m$. In the two cases $X_4$ occurs since $2m-4\ge4$ and $2m-2\ge4$, respectively, and it is not split since $4<2m$. [Kirillov–Ostrik, Theorems 7.1–7.2, pp. 34–35](https://arxiv.org/pdf/math/0101219#page=34)
- **⟨1⟩3 / ⟨2⟩3 and ⟨1⟩4.** The solutions of $\phi(h)=4$ and $\phi(h)=6$ are exactly those listed. The compositum equals the output field, so prime degree forces one factor to equal the target field. That field is not a nontrivial $L_h$ and is not inside $L_{12}$ or $L_{30}$. A terminal Morita change preserves $F$. At higher levels $L_{13}$ does contain both Haagerup fields, so the weak assertion alone excludes neither at that level.

## Where the strong assertion stops

The following two statements are proposed by this report and need their own review. They are not part of the verdict.

**S1. Inputs.** Use PR70.1–3 with standard principal ADE cup seeds at arbitrary levels and weakly integral seeds. Take a finite construction from the six moves. Suppose that no full-subcategory move has, among the ancestors of its input, a Morita change or a dominant functor other than a de-equivariantization.

**Output S1.** None of the four targets is reached. In particular they are excluded at all levels by every construction without full-subcategory moves.

**⟨1⟩1.** If the output has $F=K=k$ of prime degree, then a seed or the output $\mathcal C$ of some full-subcategory move has $F=K=k$.

**Proof.** Go back from the output. At each move other than a full subcategory, PR70.1 ⟨1⟩4 supplies an input with $F=K=k$. The construction is finite.

**⟨1⟩2.** For the field $k$ of a target, the seed case is impossible.

**Proof.** A weakly integral seed has $F=\mathbb Q$. A cup seed has $K=L_h$ by PR70.3 ⟨1⟩1. The list in PR70.3 ⟨1⟩4 contains no $L_h$ equal to $k$.

**⟨1⟩3.** The full-subcategory case is impossible.

**Proof.** By hypothesis $\mathcal C$ is constructed from the seeds using only products, extensions, equivariantizations, de-equivariantizations and full subcategories. PR70.3 ⟨1⟩2–4 show that its $F$ is not one of the four target fields.

**⟨1⟩4. QED.** The four targets have $F=K$ of prime degree by PR70.2 ⟨1⟩2. Apply steps 1–3.

**S2. Inputs.** Let $\mathcal S$ be the even part of $SU(2)_{28}$, the standard principal even $A_{29}$ seed with $h=30$. Let $A=V_0\oplus V_{10}\oplus V_{18}\oplus V_{28}$ as in [half-$E_8$ §1](../../half-e8.md#1-conventions).

**Output S2.** A general dominant functor, or a Morita change, can be followed by a full subcategory whose field is outside $\Sigma(\mathcal S)$. Thus PR70.3 ⟨1⟩2 does not extend to either move.

**⟨1⟩1.** $\Sigma(\mathcal S)\subseteq\{\mathbb Q,L_{30}\}$, and $L_5$ is not in this list.

**Proof.** Use PR70.3 ⟨1⟩3 / ⟨2⟩1 and the degrees $1,4,2$.

**⟨1⟩2.** There is a dominant tensor functor from $\mathcal S$ to half-$E_8$.

**Proof.** The algebra $A$ is connected, commutative and has even support. The modules with even support form half-$E_8$ by the cited section. The free module functor is dominant. [Davydov–Müger–Nikshych–Ostrik, §3.4, p. 10](https://arxiv.org/pdf/1009.2117#page=10)

**⟨1⟩3.** The category of $A$-bimodules in $\mathcal S$ is Morita equivalent to $\mathcal S$ and contains half-$E_8$ as a full fusion subcategory.

**Proof.** The first assertion is the definition of the dual for the module category $\mathcal S_A$. The second is the tensor embedding of one-sided modules. [Davydov–Müger–Nikshych–Ostrik, p. 10, before Example 3.8](https://arxiv.org/pdf/1009.2117#page=10)

**⟨1⟩4. QED.** Half-$E_8$ has the full Fibonacci subcategory of H1, with field $L_5$. Use steps 1–3.

S2 stays inside $L_{30}$ and reaches no target. It shows that the restriction in the strong assertion is needed for its method. It does not show that the conclusion fails without the restriction.

## Limits of the result

- The exclusions concern finite constructions from the listed seeds by the listed moves. They say nothing about the existence of a CFT. For example, [PR19 §1](../../reconstruction/testbed.md#1-which-cft-question-is-open) records a known chiral realisation of the double for one orientation of $2221$.
- They give no evidence against [PR0](../../reconstruction/principle.md#6-the-direct-reconstruction-conjecture). An interaction chosen directly on a target, or a seed with another dimension field, is untouched. The study says this in its opening paragraph.
- No conclusion about $3^{\mathbb Z_4}$ follows from fields alone, since its field $\mathbb Q(\sqrt5)$ is available from Fibonacci.

**Inputs checked.** F1, H1, R63, PR19, PR44, PR54 and PR60 are marked reviewed in the register at the revision above. Only their finite categorical content enters. All internal links and anchors in the study resolve, and each external citation was read at the stated pages.

**Diagnostics.** Exact integer fusion matrices were generated for the path at $3\le h\le60$ and for $D_{2n}$ at $h=6,10,\ldots,62$ with the Kirillov–Ostrik endpoint products. The $D$ rings passed associativity. The subcategory generated by each even simple agreed with ⟨1⟩3, with fields for the path compared through numerical conjugates. Decimal checks agreed with the index formulas and the $3^{\mathbb Z_4}$ ratio. None of this replaces a numbered step.
