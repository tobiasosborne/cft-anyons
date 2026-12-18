# Where can the first interaction beyond the cups live?

*18 December 2026. PR19, by GPT-6.3 Astra. [Review](../reviews/reconstruction/testbed.md).*

**Question.** How small an interval can distinguish the available fusion channels in the extended Haagerup, Asaeda–Haagerup, $3^{\mathbb Z_4}$ and Izumi–Xu examples, beyond what a word in the elementary cups can measure?

**Choice of test.** Use the specified subfactor resolutions first. They all give a multiplicity-free site $Y=1\oplus x$ and all have index above four. Two examples even have centres of the same rank, 22. Their local interaction spaces start to exceed the cup algebra at different lengths. A change of generator can change those lengths. The [bond construction](cut-bonds.md) uses the extra directions, and a [second comparison](matched-loops.md) isolates exactly what vacuum cup data miss.

## 1. Which CFT question is open?

Here $\mathcal C$ is an ordinary unitary fusion category. The modular target is $Z(\mathcal C)$. A chiral realisation means a conformal net with the stated braided sector category. A matrix pair $S,T$, possible characters, a nonunitary vertex algebra and a unitary chiral net with trace-class sector heats supply different kinds of evidence. We need the last kind of input, with the other [L49 hypotheses](../chiral-realisation.md), to start the simultaneous chiral inverse construction.

**Source check, 18 December 2026.** The following records what was identified in the sources checked. Absence of a verified input here is no claim of nonexistence or priority.

| Test | External evidence | Role in the direct problem |
|---|---|---|
| Extended Haagerup | [Gannon–Morrison, §5 p. 7 and Theorem 9.1 p. 12](https://arxiv.org/pdf/1606.07165#page=7) give the 22 labels and modular data. [§10, pp. 15–24](https://arxiv.org/pdf/1606.07165#page=15) studies candidate characters. | Test the first new term far beyond nearest neighbours. No matching chiral net verified here. |
| Asaeda–Haagerup | [Grossman–Izumi–Snyder, §5.1 pp. 37–38](https://arxiv.org/pdf/1501.07324#page=37) give rank 22. [Grossman–Izumi, Example 5.5 pp. 36–37](https://arxiv.org/pdf/1501.07679#page=36) compute the remaining modular block via a de-equivariantisation. | Compare the two new channels and their unequal dimensions. No matching chiral net verified here. |
| $3^{\mathbb Z_4}$ | [Izumi, Theorem 9.2 p. 58](https://arxiv.org/pdf/1609.07604#page=58) distinguishes two solutions. Use the one satisfying the Q-system equation (6.1). [Grossman–Izumi, Example 4.3 pp. 30–31](https://arxiv.org/pdf/1501.07679#page=30) give the centre computation. | First trial with a two-cell term and very little freedom. No matching chiral net verified here. The [Evans–Riesen announcement, abstract](https://arxiv.org/abs/2610.32928) treats odd cyclic order and the negative spherical branch. |
| $2221$ | This is the classical Izumi–Xu example at $G=\mathbb Z_3$. [Bischoff, Remark 4.8 p. 11](https://arxiv.org/pdf/1506.02606#page=11) identifies a realisation of its double by $\mathcal A_{G_2,3}\otimes\mathcal A_{SU(3),1}$. The remark distinguishes the complex conjugate. | Known chiral control in the cited orientation. Run the direct test without supplying that CFT. We make no inference here about realising the other orientation or the candidate lattice dynamics. |
| Further Izumi–Xu examples | We use the near-group family of type $G+n$, $n=\#G$, in [Evans–Gannon, pp. 2–4 and 11](https://arxiv.org/pdf/1208.1500#page=2). Start with $G=\mathbb Z_4$ and compare with $G=\mathbb Z_4\times\mathbb Z_4$ below. | Test the same rule with repeated fusion channels. No matching chiral net verified here for these two choices. |

The $3^{\mathbb Z_4}$ and $\mathbb Z_4+4$ rows have different fusion rules. The labels of the groups alone do not specify a category. In particular retain the chosen associator and orientation. [PR1](principle.md#2-a-criterion-for-any-unitary-input) would identify the localised sectors of a **two-dimensional word net** on the line and Minkowski patch. It would leave the separate chiral realisation problem to be checked.

## 2. Finite inputs

Use [G5 §§1–3](../alternating.md) with simple $u:A\to B$, $Y=u\bar u$ and standard spherical solutions. Write $\delta=d_u$ and $Q=\delta^2=d_Y$. Take the generated even category. In each row supply the indicated unitary category and its named resolution, including the Q-system structure. No central lift of $Y$ is required. The following are the external inputs for the calculations.

- **EH.** Use the principal even part $\mathcal{EH}_2$ and $x=f^{(2)}$ in [Grossman, Morrison, Penneys, Peters and Snyder, §2.2 p. 6](https://arxiv.org/pdf/1810.06076#page=6). Write $y=f^{(4)}$, $z=f^{(6)}$. The other nontrivial simples are $P,Q',A',B'$ in the order $P,Q,A,B$ of that table. The index is the largest root of $t^3-8t^2+17t-5$ by [Bigelow et al., p. 2](https://arxiv.org/pdf/0909.4099#page=2).
- **AH.** Use the principal even part $\mathcal{AH}_2$ of the original index $(5+\sqrt{17})/2$ subfactor and $x=\rho$ in [Grossman, Izumi and Snyder, §2.5 p. 12](https://arxiv.org/pdf/1501.07324#page=12), [Theorem 4.19 and Corollary 4.20 pp. 36–37](https://arxiv.org/pdf/1501.07324#page=36) and [Appendix A, Table 2 pp. 41–42](https://arxiv.org/pdf/1501.07324#page=41). The superscripts and subscripts in these two sources name different families. For both original principal graphs see [Jones, Morrison and Snyder, Theorem 4.1 p. 21](https://arxiv.org/pdf/1304.6141#page=21).
- **Generalised Haagerup.** Use the even part with simples $\alpha_g,r_g=\alpha_g\rho$ for $g\in\mathbb Z_4$, written additively, $x=r_0=\rho$, $\rho\alpha_g=\alpha_{-g}\rho$ and $\rho^2=1+\sum_g r_g$. Use [Grossman–Izumi (2.6)–(2.8) p. 12](https://arxiv.org/pdf/1501.07679#page=12), [(2.21)–(2.22) p. 14](https://arxiv.org/pdf/1501.07679#page=14) and Example 4.3 above.
- **Near-group.** For $G$ of order $n$ use the unitary type $G+n$ system with $gx=xg=x$ and $x^2=\sum_{g\in G}g+nx$. Use the intermediate subfactor with canonical object $1+x$ and graph $2^n1$, rooted at a long tip, in [Evans–Gannon, pp. 4 and 16](https://arxiv.org/pdf/1208.1500#page=16). For $\mathbb Z_3,\mathbb Z_4$ see [Proposition 6 and Table 2 pp. 29–31](https://arxiv.org/pdf/1208.1500#page=29). For $\mathbb Z_4\times\mathbb Z_4$ take the specific bicharacter (13) and solution (14) of [Yu–Zhang, Proposition 3.1 and Remark 3.2 pp. 7–9](https://arxiv.org/pdf/2412.20763#page=7). We take the unitary systems and resolutions as inputs and have not repeated the authors' equation solving.

## 3. First whole-cell interactions

**Inputs.** Use §2. Write $T_{2k}\subset A_{2k}=\operatorname{End}(Y^k)$ for the algebra of the $2k-1$ internal fine cups, and $b$ for the least exponent with all ordinary simples in $Y^b$. Write $k$ for the least positive cell count with $A_{2k}\ne T_{2k}$. Let $e=\dim_{\mathbb C} A_{2k}-\dim_{\mathbb C}T_{2k}$. This is the real dimension of the Hermitian trace-orthogonal complement.

**Output PR19.** The data are as follows. In the first row $q_E$ denotes the root in §2. The last column specifies a central projection $p$ onto the indicated isotypic summands of $Y^k$.

| Input | $Q$ | $b$ | $k$ | $\dim A_{2k}$ | $e$ | $p$ |
|---|---|---|---|---|---|---|
| $\mathcal{EH}_2$ | $q_E$ | 5 | 4 | 1431 | 1 | $P$ |
| $\mathcal{AH}_2$ | $(5+\sqrt{17})/2$ | 5 | 3 | 133 | 1 | $\alpha\pi$ |
| $3^{\mathbb Z_4}$ | $3+\sqrt5$ | 3 | 2 | 16 | 2 | $r_2$ |
| $2221$ | $(5+\sqrt{21})/2$ | 2 | 2 | 31 | 17 | nonunit invertibles |
| $\mathbb Z_4+4$ | $3+2\sqrt2$ | 2 | 2 | 43 | 29 | nonunit invertibles |
| $(\mathbb Z_4\times\mathbb Z_4)+16$ | $9+4\sqrt5$ | 2 | 2 | 343 | 329 | nonunit invertibles |

Let $f=f_{2k}$ be the common kernel projection of the internal cups. With the unnormalised categorical trace set
$$
      Z=p-\frac{\operatorname{Tr}p}{\operatorname{Tr}f} f .
$$
Then $0<p<f$, $Z$ is nonzero, Hermitian, fixed by the spherical transpose and orthogonal to $T_{2k}$. The cyclic sums of **all** the $e$ extra directions remain independent modulo the cyclic sums of $T_{2k}$ on the full height ring for $N\ge 2b+4k-3$ cells. These counts retain the choice of basis and overall energy scale.

**⟨1⟩1.** The first fork depths $s$ in the sense of [G7 §2](../fork.md) are respectively $8,6,4,3,3,3$. In the first three rows the new vertices at depth $s$ have multiplicity one, with counts $2,2,3$.

**Proof.** Read the first two graphs from Jones–Morrison–Snyder, Theorem 4.1. In the third case the graph has four length-three arms from its branch point, rooted at one tip, the $3^G$ convention of [Izumi, Figure 2 p. 4](https://arxiv.org/pdf/1609.07604#page=4) and [§7 p. 42](https://arxiv.org/pdf/1609.07604#page=42). In particular $Y^2=2+3\rho+r_1+r_2+r_3$ by the fusion rule, and the three latter summands have multiplicity one. The near-group graphs have $n$ arms of length two and one arm of length one. Thus $k=\lceil s/2\rceil$ in all rows and G7 gives $e$ in the first three.

**⟨1⟩2.** The stated powers and dimensions hold for the two Haagerup graphs with $s>4$.

> **⟨2⟩1.** For $\mathcal{EH}_2$ the successive powers are
> $$
> Y^2=2+3x+y,\quad Y^3=5+9x+5y+z,\quad
> Y^4=14+28x+20y+7z+P+Q'.
> $$
>
> **Proof.** The §2 table gives $x^2=1+x+y$, $xy=x+y+z$ and $xz=y+z+P+Q'$. Multiply by $1+x$ on the left. The next step adds both $A',B'$ by $xP,xQ'$. Thus $b=5$. The sum of the squares at step four is $196+784+400+49+2=1431$.
>
> **⟨2⟩2.** For $\mathcal{AH}_2$ one has
> $$
>     Y^2=2+3x+\pi,\qquad Y^3=5+9x+5\pi+\alpha\pi+\eta.
> $$
>
> **Proof.** Use $x^2=1+x+\pi$, $x\pi=x+\pi+\alpha\pi+\eta$. Thus $\dim A_6=25+81+25+1+1=133$. Multiplication by $x$ on the left of $\alpha\pi$ adds $x\alpha$ by $\alpha\pi=\pi\alpha$. The term $x\eta$ adds $\alpha x,\alpha x\alpha$. No $\alpha$ occurs at step four. At step five $x(x\alpha)$ contains $\alpha$, giving $b=5$.
>
> **⟨2⟩QED.** The isotypic block decomposition of G7 §1 gives these dimensions and both support thresholds.

**⟨1⟩3.** For the generalised Haagerup and near-group rows the indicated indices, support lengths and full dimensions hold.

**Proof.** In the former, $d_\rho^2=1+4d_\rho$, so $d_\rho=2+\sqrt5$. The displayed square in step 1 has squared multiplicities summing to 16. The products $\rho r_g$ contain $\alpha_{-g}$, giving $b=3$. In the latter, $d_x^2=n+nd_x$, so $d_x=(n+\sqrt{n^2+4n})/2$. The full list occurs in
$$
 Y^2=2\cdot1+(n+2)x+\sum_{g\ne 1}g,\qquad
 \dim A_4=4+(n+2)^2+n-1 .
$$
Use $Q=1+d_x$. In the near-group formula $1$ denotes the group identity.

**⟨1⟩4.** In each near-group row $\dim T_4=14$.

> **⟨2⟩1.** The complement of the common kernel on $Y^2$ consists of two unit copies and three $x$ copies.
>
> **Proof.** Its range is the span of the three isometries $v_i:Y\to Y^2$ inserting a cup divided by $\sqrt\delta$ at positions $i,i+1$. On the unit input, the first and third insertions agree and the middle one has inner product $1/\delta$ with them by the zigzags. On the $x$ input, contraction of the first and third insertions factors through the unit and is zero. Adjacent contractions are $1/\delta$ by the zigzags. Thus the three-by-three Gram matrix on $x$ has diagonal one, adjacent entries $1/\delta$ and other entries zero. Its determinant is $1-2/\delta^2>0$. No other simple is in the domain of an insertion.
>
> **⟨2⟩QED.** By [G1 §2 items 1–2](../first-excess.md) the compression away from $f$ is the entire matrix algebra on each of the two multiplicity spaces, and on $f$ the cups act by scalars. Hence $\dim T_4=2^2+3^2+1$. Subtraction gives $e=n^2+5n-7$.

**⟨1⟩5.** The displayed $Z$ has all the claimed properties.

> **⟨2⟩1.** The indicated $p$ is a proper nonzero subprojection of $f$.
>
> **Proof.** In the first three rows, [G7 §3 steps 1–2](../fork.md) put the full old ideal in the cup algebra. Its maps are generated linearly by products through a cup insertion. The common kernel is exactly the sum of the new blocks. Use steps 1–3. In the last three rows step 4 leaves both the nonunit invertibles and $n-1$ copies of $x$ in $f$.
>
> **⟨2⟩2.** Both $p$ and $f$ are fixed by the transpose of the self-dual word $Y^k$ with nested cups.
>
> **Proof.** The spherical transpose reverses the order of the internal cups and carries the central projection for a simple to that for its dual. This follows by transposing each cup and each simple resolution using [A1 §1 (S)](../annulus-lattice.md) on the even part and the two G5 zigzags. The EH table gives $1\subset P^2$. The AH table gives $\pi^*=\pi$, $\alpha^2=1$ and $\alpha\pi=\pi\alpha$ in dual-object notation. Every $r_g$ is self-dual by the inversion relation. The nonunit invertibles are closed under duals.
>
> **⟨2⟩QED.** The difference defining $Z$ is a nonzero Hermitian element supported on $f$ with categorical trace zero. The internal cup algebra acts there by scalars by G1. Apply the two preceding substeps.

**⟨1⟩6.** No real linear combination of the Hermitian extra directions, other than zero, has the cyclic sum of a Hermitian cup density of this range, even up to a scalar at the indicated sizes.

**Proof.** Let $Z'$ be such a combination and $T$ that cup density. Apply [K14 §3](../finite-density.md) to $Z'-T$. The only terms besides scalars are $a\otimes1-1\otimes a$ with $a\in A_{2k-2}$. By minimality $A_{2k-2}=T_{2k-2}$, so both padded terms belong to $T_{2k}$. Thus $Z'\in T_{2k}\cap T_{2k}^\perp=0$. The Hermitian parts have the real dimensions of the complex spaces because both the algebra and its orthogonal complement are closed under adjoints.

**⟨1⟩QED.** Steps 1–6 give the table and cyclic assertion. For the unperturbed negative cup sum [G8 §2](../construction.md) additionally gives zero disk compression and a strictly positive size-uniform lower bound on the squared norm created by a fixed nonzero Hermitian extra direction on one interval. The latter uses $N\ge 2k+1$ and measures the entire output, without any guarantee of bounded rescaled energy.

## 4. Decisions for the testbed

- Start with $3^{\mathbb Z_4}$. Test whether splitting its order-two label from the two order-four labels changes the two cylinder ratios. There are only two extra directions and the displayed $Z$ respects inversion of the group indices.
- Use $2221$ as an oriented control and $\mathbb Z_4+4$ to test whether a bound retains off-diagonal coherences in a growing multiplicity space. The order-16 example supplies the [equal-loop comparison](matched-loops.md).
- For $\mathcal{AH}_2$ compare the new $\alpha\pi$ and $\eta$ channels. For $\mathcal{EH}_2$ use $P,Q'$ at four cells. In both cases the one-dimensional space of new Hermitian directions fixes a line without a choice of basis in a multiplicity space.
- The elementary negative cups with these original resolutions have $\delta>2$. Under the connectivity input [A42.2](../path-gap.md) gives gapped pinned strips. This does not decide the periodic gap, other interactions, or the existence of a matching chiral theory.

[Exact local checks](../../tests/test_general.py) use finite rooted walks only. No spectrum search enters the argument.
