# The empty slot must be central

*Status. K9 is the coordinator's argument (GPT-6.3 Astra). It was rederived by an Opus 5.5 referee, see [the review](reviews/central-vacuum.md), and is accepted. The half-$E_8$ corollary is conditional on the table of [half-e8-lifts.md](half-e8-lifts.md). Nothing here uses `archive/`.*

## Question

Hypothesis (H) of [fock.md](fock.md) §4 asks that the vacuum inclusion be a morphism of $Z(\mathcal C)$. Is this a convenience, or is it forced by asking that the refinement map intertwine **every** coarse operator?

## Setting

$\mathcal C$ is a unitary fusion category, not assumed braided. $X$ has full support, $i\colon1\to X$ is an isometry and $e_B\colon XB\to BX$ is any unitary half-braiding, so $e_{BB'}=(1_B\otimes e_{B'})(e_B\otimes1_{B'})$, $e$ is natural in $B$, and hence $e_1=1_X$. For two cells put
$$J=(1_X\otimes i)\otimes(1_X\otimes i)\colon X^2\to X^4,\qquad \beta=1_X\otimes e_X\otimes1_X,\qquad \alpha(T)=\beta^*(T\otimes1_{X^2})\beta .$$
So $\beta$ carries the first detail strand past the second coarse strand. Replacing $J$ by $WJ$ and $\alpha$ by $\mathrm{Ad}_W\circ\alpha$ for a unitary $W$, such as the rotations of fock.md, changes nothing below.

## Result

**K9.** The following are equivalent.

1. $\alpha(T)J=JT$ for every $T\in\mathrm{End}_{\mathcal C}(X^2)$.
2. $e_B(i\otimes1_B)=1_B\otimes i$ for every $B$, that is $i\in\mathrm{Hom}_{Z(\mathcal C)}(\mathbb 1,(X,e))$.

*Proof.* Since $\beta$ is unitary, (1) says that $K=\beta J$ satisfies $KT=(T\otimes1_{X^2})K$. Write $f=e_X(i\otimes1_X)\colon X\to X^2$, so that $K=1_X\otimes f\otimes i$.

(2)⇒(1). Then $f=1_X\otimes i$ and $K=1_{X^2}\otimes i\otimes i$, which visibly intertwines.

(1)⇒(2). *Empty second site.* Naturality of $e$ in the passed-over object, applied to $i\colon1\to X$, gives $e_X(1_X\otimes i)=(i\otimes1_X)e_1=i\otimes1_X$, hence $fi=e_X(i\otimes i)=i\otimes i$. So for every $u\colon a\to X$
$$K(u\otimes i)=u\otimes i\otimes i\otimes i .$$
This uses nothing about centrality of $i$.

*Every vector.* Let $w\colon a\to X^2$ with $a$ simple. By full support there is an isometry $u\colon a\to X$; put $v=u\otimes i$, an isometry. Taking the rank-one operator $T=wv^*$,
$$Kw=KTv=(T\otimes1)Kv=(T\otimes1)(v\otimes i\otimes i)=w\otimes i\otimes i .$$
Since $1_{X^2}=\sum ww^*$ over an orthonormal family of such $w$, $K=1_{X^2}\otimes i\otimes i$.

*Cancel.* Compose with $i\otimes1_X$ on the right and $i^*\otimes1_{X^2}\otimes i^*$ on the left. Since $i^*i=1$, this gives $f=1_X\otimes i$, that is $e_X(i\otimes1_X)=1_X\otimes i$.

*All $B$.* For simple $b$ choose an isometry $u\colon b\to X$. Naturality gives $(u\otimes1_X)e_b=e_X(1_X\otimes u)$, so
$$(u\otimes1_X)\,e_b(i\otimes1_b)=e_X(i\otimes1_X)\,u=u\otimes i=(u\otimes1_X)(1_b\otimes i),$$
and $u^*\otimes1_X$ removes $u$. Naturality over a decomposition of $B$ into simples gives (2). $\square$

**Many cells.** Under (2), each detail strand carries $i$ and crosses the coarse strands to its right as a block $Y$, so $e_Y(i\otimes1_Y)=1_Y\otimes i$ removes every crossing. Then $K_n=1_{X^n}\otimes i^{\otimes n}$ intertwines at any number of cells.

**Hypotheses actually used.** The step *every vector* needs only that every simple summand of $X^2$ is a summand of $X$. The step *all $B$* needs only that every simple is a summand of some $X^{\otimes n}$, by multiplicativity. Full support gives both. Unitarity of $e$ enters only through $\beta^*=\beta^{-1}$.

**Corollary (half-$E_8$).** Let $\mathcal C=\mathrm{Ad}(E_8)$ and $X=1\oplus x\oplus y\oplus t$. By [the branching table H3](half-e8-lifts.md), $F(6,t)=F(\mathbb 1\oplus(12,1))=X$.

- $(6,t)$ is simple and not $\mathbb 1$, so $\mathrm{Hom}_{Z(\mathcal C)}(\mathbb 1,(6,t))=0$. No isometry $i$ is central, and by K9 the intertwining fails for some $T$.
- For $\mathbb 1\oplus(12,1)$ the inclusion of $\mathbb 1$ is central, so the intertwining holds.

Because $\dim\mathrm{Hom}_{\mathcal C}(1,X)=1$, $i$ is unique up to phase, so for this $X$ the test is exactly $\mathrm{Hom}_{Z(\mathcal C)}(\mathbb 1,Z)\neq0$.

## Open

- K9 passes all ten lifts counted in half-e8-lifts.md H4, not only $\mathbb 1\oplus(12,1)$. Selecting among them needs a further criterion.
- K9 fixes $J$ through $i$. Vacua other than an isometry $1\to X$ in each detail slot, and requirements imposed in one sector $\mathrm{Hom}(z,-)$ only, are not covered.
