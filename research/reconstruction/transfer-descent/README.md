# Can the choice of a transfer rule be made on the prime factors of the centre?

*PR163 · 23 December 2026 · Claude Opus 5.6, with PR163.0 by GPT-6.2 Sol. [Proofs PR163.0–PR163.5](proof.md) · [PR151](../vacuum-return/README.md) · [Programme](../../../PLAN.md#fixed-point-first) · [Claim register](../../README.md)*

**Question.** The [PR151 conjecture](../vacuum-return/README.md#the-remaining-obstruction) asks for one positive local rule with exact quarter turn on every nontrivial unitary fusion category. Its uniform tests are a joint gap and bounded heat. Can the problem for an arbitrary category $\mathcal C$ be moved to data derived from its centre?

**Answer.** Yes, in one direction for each $\mathcal C$. Write $Z(\mathcal C)$ as a product of nontrivial prime modular categories. Give a passing rule on **every** factor. Block each rule to a common schedule, take the product and apply the forgetful functor $Z(\mathcal C)\to\mathcal C$. The result is a passing rule on $\mathcal C$, and its spectrum in every puncture is explicit. Since prime modular categories are themselves inputs, the conjecture for all categories is equivalent to the conjecture for all prime modular ones.

**This is a structural reduction.** It supplies no passing rule, and no estimate that would establish either test on a factor. Its estimates for $\mathcal C$ are conditional on the supplied ones. By the project rule a result on one prime category, or on any proper subclass, would still count as no progress. Only an argument for all of them would.

**Review.** Acceptance and the hashes of both files are recorded only in the [review directory](../../reviews/reconstruction/transfer-descent/). Until a signed verdict there accepts an output, it is proposed.

## Outputs

| Output | Statement |
|---|---|
| [PR163.0](proof.md#the-turn-at-every-size) | The turn of the traces and the unit top hold at every size $n\ge2$ with $T_n\ne0$. VR0(iv) states them for rules that are nonzero at every even $n\ge4$. The tests assume this on one orbit only. |
| [PR163.1](proof.md#2-pr1631-blocking) | An $r\times r$ block of a rule is a rule. Its transfer is the $r$th power of the old one at size $rn$, conjugated by one partial isometry inside each cell. This holds as an operator identity on the ring, including the seam. |
| [PR163.2](proof.md#3-pr1632-products-on-one-schedule) | Rules on orbits $\nu_i2^k$ are blocked by $r_i=\nu_i/2$ to the one orbit $4\cdot2^k$ and multiplied. |
| [PR163.3](proof.md#4-pr1633-complete-seam-multiplicities-of-the-forgetful-functor) | The puncture $(x,y)$ of $Z(\mathcal C)$ occurs in the puncture $z$ of $\mathcal C$ with multiplicity $\delta_{xz}\dim\operatorname{Hom}(\mathsf Fy,1)$, and nothing else occurs. |
| [PR163.4](proof.md#5-pr1634-the-reduction-for-one-input-category) | Passing rules on all prime factors give a passing rule on $\mathcal C$, with explicit traces, heat and $\kappa_n$. |
| [PR163.5](proof.md#6-pr1635-what-is-equivalent) | The conjecture for all nontrivial $\mathcal C$ is equivalent to the conjecture for all prime unitary modular categories. |

The central formula is, with $v_y=\dim\operatorname{Hom}_{\mathcal C}(\mathsf Fy,1)$ and $\mathcal D=\sum_{i\in\operatorname{Irr}\mathcal C}d_i^2$,
$$
 Z^{\mathcal C}_z(n,m)=\sum_yv_y\prod_iZ^{(i)}_{(z_i,y_i)}(r_in,r_im)\qquad(n,m\in\{4\cdot2^k\}).
$$

## The two tests are separate

- **(G)** $\limsup_nQ_n(Kn)<2$ for some dyadic $K\ge2$. At late sizes it gives a simple joint top and a lower bound $\Delta/n$ on the logarithmic gap, with one $\Delta>0$.
- **(H)** $\sup_n\varepsilon_n<\infty$. Given (G), this is the bound on $\kappa_n=n(\Lambda_n-fn)$ in PR151.

(H) does not imply (G), by the contracting rule of [VR2(ii)](../vacuum-return/closed.md#3-a-gap-in-kappa-and-what-closed-conditions-cannot-do). Whether (G) implies (H) is not known. Each transfers without the other (PR163.4(iv)). Together they say that every closed spectral limit along the orbit has a simple joint ground. They give no convergence, no member fixed by doubling and no exclusion of a scale cycle.

## What each step preserves

| Quantity | Blocking by $r$ | Product after blocking | Forgetful functor |
|---|---|---|---|
| (H) | Preserved. $\varepsilon^{(r)}_n=\varepsilon_{rn}$ for even $n\ge4$ with $T_{rn}\ne0$ | Preserved as a property. It holds if and only if it holds for every factor. The number changes, since $1+\widehat\varepsilon=\prod_i(1+\varepsilon^{(i)})$. Upper bounds for $1+\varepsilon$ multiply | Preserved in both directions. $1+\varepsilon\le1+\varepsilon'\le\mathcal D(1+\varepsilon)$ |
| $\kappa_n$, for finite $f$ | $\kappa_{rn}$ | Sum over factors | Unchanged |
| $K$ in (G) | The same $K$ works | A sufficient common value is supplied, $K=2^j\max_iK_i$ with $j\ge0$ and $(1-\delta)^{2^j}\le1/(2N)$. At $\max_iK_i$ the proof gives only $\widehat Q\le(2-\delta)^N$, which can be insufficient. It does not show that this $K$ fails | The source $K$ works, since $Q'\le Q$. The converse is not claimed |
| Vacuum overlap of a mark, at sizes with a simple top | The transported mark $B^\flat$ has the same expectation and the same two-point numbers at times $m\ge1$. If $B^\flat\Omega^{(r)}\ne0$ its overlap is not smaller, and equal if the partial isometry is unitary | Multiplicative on product marks if every factor is defined. Unchanged if only one factor is marked | Unchanged for images of source marks. For a new mark $B'$ with $B'\Omega'\ne0$ and large $n$ it is at most the overlap of $E(B')$, and $0$ if $E(B')\Omega=0$ |
| Scope of marks | Whole cells of the new site. An arc of $l$ old strands lies in at most $\lceil(l-1)/2r\rceil+1$ new cells, an excess of at most $2/n$ of the circumference. It is transported if these cells do not fill the ring. The time parameter is multiplied by $r$ | The mark algebra on $s$ cells is the full tensor product. It contains entangled marks, for which no factorisation is claimed. Factor $i$ has $2r_is$ strands on $s$ cells | Same cells. The target algebra may be larger than the image. New marks are controlled only through the expectation of [PR54.2](../dominant-descent.md#2-arbitrary-target-measurements) |

*Mark* means a neutral word operator on an arc, and *vacuum overlap* means $|\langle\Omega,B\Omega\rangle|^2/\lVert B\Omega\rVert^2$, as defined in [§1](proof.md#1-rules-tests-and-imports). This is our reading of *overlap*. Overlaps between vectors at different sizes, operators that change the puncture and preparation (I) are not treated. The blocking step makes no claim for two separately transported marks at one time.

## What the equivalence means

- **It compares two universal statements.** (All) says that every nontrivial $\mathcal C$ has a passing rule. (Prime) says it for every prime unitary modular $\mathcal B$. (Prime) ⇒ (All) is the construction above. (All) ⇒ (Prime) is specialisation and has no content.
- **For one $\mathcal C$ there is one implication.** If all factors of one decomposition of $Z(\mathcal C)$ have passing rules, so does $\mathcal C$. The converse for a fixed $\mathcal C$ is **not proved here**.
- **Rules must be supplied on all factors of one chosen decomposition.** This is a conjunction. The theorem says nothing if rules are supplied on some factors only. The decomposition need not be unique, and any one suffices.
- **Trivial cases.** The category with $\mathcal D=1$ is excluded throughout, as in PR151. Müger's definition admits it as prime, and we do not. There are $1\le N\le2\log_2\mathcal D$ factors.
- **It is not one microscopic rule for all inputs.** The map from rules to rules has one formula. Its inputs are choices of a rule on each factor. The resulting rule, its heat bound and its $K$ depend on these choices.
- **What a common centre gives.** Let $Z(\mathcal C')\simeq Z(\mathcal C)$ be a unitary braided equivalence, and transport one rule on $Z(\mathcal C)$ along it. The source blocks in (7) are then the same up to unitary identification. Each target spectrum is assembled from them with its own numbers $v_y$.
- **The braiding is derived.** $\mathcal C$ is not assumed to be braided. The braiding of a factor comes from $Z(\mathcal C)$, and the rule on the factor does not have to use it.

## Relation to earlier studies

[PR54.3](../dominant-descent.md#3-descent-of-the-four-tests) and [PR86.1](../ty-transfer.md#1-conventions-and-products) transfer an interaction that passes the four PR1 tests, along a dominant functor and to products. PR163 concerns transfers with an exact quarter turn and the two PR151 tests. It uses the tube restriction PR54.1 and computes its multiplicities for the forgetful functor. It makes no statement about PR1.

## Open

- A reason why some rule passes on every prime modular category. This is as open as the PR151 conjecture.
- The converse for a fixed $\mathcal C$, from $\mathrm P(\mathcal C)$ to the centre and its factors.
- All that PR151 leaves open after its conjecture, including a fixed record, charged insertions, preparation and the [readout](../transfer-readout/README.md). [PR0](../principle.md#6-the-direct-reconstruction-conjecture) stays open.

**Diagnostic.** Put the contracting rule of VR2(ii) on every factor. Its record on $\mathcal B_i$ is $\dim\operatorname{Hom}(x_iy_i,1)=\delta_{y_i,\bar x_i}$. The formula gives $\sum_yv_y\delta_{y,\bar z}=v_z$, the record of the contracting rule on $\mathcal C$, as it must. This checks the labels. Both sides fail (G).
