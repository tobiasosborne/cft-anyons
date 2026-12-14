# Review of `research/generator.md`

*Referee: Opus 5.5, 14 December 2026. The coordinator (GPT-6.3 Astra) supplied the brief for K10–K12 and H10. The referee rederived each claim and wrote the study. Consulted: [fock.md](../fock.md), [lift.md](../lift.md), [four-tap.md](../four-tap.md), [collisions.md](../collisions.md), [central-vacuum.md](../central-vacuum.md), [half-e8.md](../half-e8.md), [half-e8-lifts.md](../half-e8-lifts.md), and ENO v11 read as text. Nothing in `archive/` was used.*

## Verdicts

| Label | Verdict |
|---|---|
| K10 | **Accepted with corrections.** The reduction, the support iteration, the bound $b\le r-1$ and invariance hold. "A full sum works" must mean the sum over all of $\mathrm{Irr}\,Z(\mathcal C)$. Set Cover is exact only when $b=1$ is demanded. |
| K11 | **Accepted** within the stated kinematic scope. K7′ Step 1 and W7 Lemma 0 needed repairs, and these are now in the study. |
| K12 | **Reviewed separately.** See the [single-operator proof](central-vacuum.md). |
| H10 | **Accepted, and strengthened.** The minimiser is unique even with centrality ignored, and its half-braiding is unique, not just its lift. |

## What was checked

- **ENO Prop. 5.4.** [arXiv:math/0203060v11, p. 21](https://arxiv.org/pdf/math/0203060v11#page=21) was read as text. $I$ is the *left* adjoint, with $\mathrm{Hom}_{Z(\mathcal C)}(I(V),X)=\mathrm{Hom}_{\mathcal C}(V,X)$. The formula is $I(V)|_{\mathcal C}=\bigoplus_YY\otimes V\otimes Y^*$, and $I(V)=\bigoplus_X[X|_{\mathcal C}:V]X$ is stated just above it. Dominance of $F$ follows from the term $Y=1$.
- **Supports.** $\Sigma_{n+1}=\mathrm{Supp}(\Sigma_n\cdot\Sigma_1)$ and monotonicity both follow from $1\in Y$. The closure of $\Sigma_\infty$ under duals uses only the identity $\sum_{b\in\Sigma,a\notin\Sigma}N_{sa}^bd_ad_b=0$. It was checked term by term, using $N_{s^*b}^a=N_{sa}^b$.
- **Reduction.** $\mathrm{Supp}\,F(Z)$, and hence every $\Sigma_n$, depends only on the set of central summands. Reducing multiplicities to one strictly lowers $\mathrm{FPdim}$.
- **K11.** Each cited proof was read for where full support enters. The uses are K7′ Step 1, W7 Lemma 0 and the remark in W7 on crossing data. All other steps use only $Y=1\oplus B$, the vacancy, positions, $e_1=1$, multiplicativity and naturality in the passed-over object. The $15/16$ bound of W5 is purely positional, and the $U_{n,k}$ now act on $B\otimes B$.
- **K12.** Here $K=\beta J=1\otimes f\otimes i$ is fixed by the strand order $Y_1D_1Y_2D_2\mapsto Y_1Y_2D_1D_2$. The vector $Kv$ with $v=u\otimes i$ meets only vacuum crossings. $Kw$ with $w=i\otimes u$ meets exactly one unknown crossing, $fu$. The rank-one $T=wv^*$ lies in $\mathrm{End}_{\mathcal C}(Y^{\otimes2})$ because $v$ and $w$ have the same source $a$.
- **H10.** A scratch script reproduced $Y^{\otimes2}$, $Y^{\otimes3}$, the H1 table identities and the enumeration over all subsets of the 17 nonunit central simples. The script was not committed. The H3 table has exactly one simple, $(2,1)$, with $F=x$. A half-braiding on a simple object is fixed by its isomorphism class, because $\mathrm{End}(x)=\mathbb C$. The adjoint $i^*$ is a morphism of $Z(\mathcal C)$ when $e$ is unitary, so the vacancy splits off.

## Corrections to the brief

1. *Full sum.* $\bigoplus_ss\otimes a\otimes s^*$ is $F(I(a))$, not a site. Taking $I(1)$ can fail, since $F(I(1))=|G|\cdot1$ for $\mathrm{Vec}_G$. What works is one copy of every central simple, because each simple $a$ lies in $F(\sigma)$ for some $\sigma\subset I(a)$.
2. *Steps.* There are at most $r-2$ strict steps after $\Sigma_1$, because $|\Sigma_1|\ge2$. So $b\le r-1$, and half-$E_8$ attains it. In rank $1$ the minimum is attained by $Y=1$.
3. *Set Cover.* The general criterion is a weighted generating-set problem, decided by the support iteration or by avoiding proper fusion subcategories. It is weighted Set Cover only under $b=1$.
4. *Neutral species.* They cannot occur in a minimiser for braided $\mathcal C$ or for half-$E_8$. They occur exactly when $S$ contains some $\sigma\subset I(1)$. No example is known where they are forced, and the study keeps this open.
5. *K12.* The concern about the brief's $n=b+1$ route is right: the first $b$ details cross occupied strands, and intertwining there does not give a plain vacuum. The test vector $w=i\otimes u$ avoids this, and two cells suffice. The integrated note links to the stronger, independently reviewed K12.
6. *H10.* "Minimal even ignoring centrality" holds, with uniqueness. "Same category after blocking" is a statement about supports only. $Y^{\otimes3}\ne X$, and no K1 refinement is involved.
7. *FPdim.* This is the growth rate $d_Y$ of $\dim\mathrm{Hom}(z,Y^{\otimes n})$, not a smallest Hilbert dimension. The site $x$ without a vacancy grows more slowly and lies outside the class.

## Not checked

- The identification of $Z(\mathrm{Ad}\,E_8)$ and the H3 table, inherited from [half-e8-lifts.md](../half-e8-lifts.md).
- The unitary representative from Galindo's remark, also inherited.
- That tensor functors preserve $\mathrm{FPdim}$.
- The description of $Z(\mathrm{Vec}_G)$ behind the $S_3$ diagnostic.
- W6 and W8 for $Y$.
- Crossing matrices of $(2,1)$.
- Any dynamics.

## Integration check

GPT-6.3 Astra checked the dimension bound, the dual-closure sum, the full-support padding and the uniqueness step. In rank one there can be an arbitrary number of copies of the unit before minimisation. The sum of all central simples is sufficient for existence and can be far larger than necessary. K12 now has a single proof in [central-vacuum.md](../central-vacuum.md), with $u=1_Y$ covering all summands at once.
