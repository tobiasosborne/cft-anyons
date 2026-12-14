# Review of `research/coherence.md`

*Referee Opus 5.5, 14 December 2026. Draft by Sonnet from an Astra argument. Every step of K8 was rederived independently. Nothing in `archive/` was used.*

## Verdict

**K8 is correct as stated and is accepted.** Parts (i), (ii) and (iii) hold under the stated hypotheses, with full support, $F\neq0$ and unitary strictification. Only precision fixes were made.

## What was checked

- *Graded Karoubi extension.* The additive idempotent completion of $\mathcal P$ is $\bigoplus_{n\ge1}\mathcal C$ with no maps between degrees, by full support and semisimplicity. The Karoubi extension of the strict monoidal functor $\alpha$ is unique up to a unique unitary monoidal isomorphism that is $1$ on each $X^n$. The source has no unit and no duals, and nothing in the proof uses duality on it. No ungraded rigid source is smuggled in.
- *Naturality.* The tensorators are natural in arbitrary objects $(r,a),(s,b)$ of the graded category, not only at powers of $X$. Restriction to simples is legitimate by additivity.
- *Transport and forcing.* The inductive $\theta_n$ makes $\varphi^{a,1}_{r,1}=1$ for all $r$ simultaneously. Associativity on degrees $(r,s,1)$ and $(1,r-1,1)$ forces every $\varphi_{r,s}$, and degrees $(1,1,1)$ give exactly $(\star)$, with middle factor $1\otimes\beta_c$.
- *Pentagon and confluence.* The only overlapping redexes are $Y(a)Y(b)Y(c)$ and $D\,Y(b)Y(c)$, since moves act only on pairs $(Y,Y)$ and $(D,Y)$. Their joins are $(\star)$ and $(\star)$ at $a=1$. The lexicographic measure strictly decreases, so the coherent form of Newman's lemma applies and every associativity constraint for the transported $\varphi$ follows from $(\star)$. Necessity and sufficiency therefore match exactly.
- *Unit degeneracies.* $(\star)$ at $b=1$ is vacuous. Both sides reduce to $(m_{a,c}\otimes1_D)(1_{Y(a)}\otimes\beta_c)$, because $m_{a,1}=1$ makes the first factor on the left trivial. At $c=1$ both sides are $m_{a,b}\otimes1_D$. The normalisation $m_{a,1}=1$, hence $\beta_1=1$, costs nothing because Step 1 reaches it by transport. The case $a=1$ is the only unit case with content.
- *Gauges.* A gauge commutes with both moves, the shift being its case $a=1$. Conversely the unique extension $\Lambda$ factors as $\lambda_a\otimes\lambda_1^{\otimes(n-1)}$ by monoidality at $(r,1)$. The gauge is also unique, which the draft did not state and which now appears in (ii).
- *(iii).* $D\neq0$ from $F^2\cong Y(X^2)D$, $Y(a)\neq0$ from $Y(a)Y(\bar a)\supseteq D^2$, injectivity blockwise, and $d(Y(a))=d(a)d(D)$ from uniqueness of the non-negative character. The EGNO page pointer was taken from `kinematics.md` and not reopened.
- *Illustration and addendum.* Both verified, including the Fibonacci class $[F]=1+2[\tau]$.

## Changes made

- Status line and theorem label now record acceptance. Uniqueness of the gauge added to (ii) with a one-sentence proof.
- The two vacuous unit cases of $(\star)$ are written out.
- "Hexagon" replaced by the multiplicativity of the half-braiding, which is what is used.
- Rigidity enters only in Step 4. Step 1 needs semisimplicity and full support.
- Scope stated exactly. K8 covers all homogeneous adjacent products at one scale and not coherences of arbitrary spatial subdivisions or iterated refinement.
- Appendix added with the $\mathrm{Vec}_{S_3}$ example, checked by hand and by multiplication in the Grothendieck ring. It shows that the addendum produces data not of the form $T(-)S$ or $ST(-)$ with $T$ a tensor endofunctor. It claims nothing more.

## Open

A classification of solutions of $(\star)$ remains open, as the note says.
