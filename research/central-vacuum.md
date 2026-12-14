# The empty slot must be central

*14 December 2026. [Independent review of K9 and its strengthening K12](reviews/central-vacuum.md).*

## Question

Hypothesis (H) of [fock.md](fock.md) §4 asks that the vacuum inclusion be a morphism of $Z(\mathcal C)$. Is this a convenience, or is it forced by asking that the refinement map intertwine coarse operators? How many operators, and how much of $\mathcal C$, must be tested?

## Setting

$\mathcal C$ is a unitary fusion category, not assumed braided, and written strictly. This is harmless by coherence. All unit identifications $1\otimes1=1$ and $1\otimes B=B=B\otimes1$ are then equalities, so $i\otimes i\colon\mathbb 1\to X^2$ has no hidden unit isomorphism. In a non-strict model one inserts the unit constraints. The only unit fact used is $e_{\mathbb 1}=1_X$.

$X\in\mathcal C$, $i\colon\mathbb 1\to X$ is an isometry, and $e_B\colon XB\to BX$ is a unitary half-braiding. So $e_{BB'}=(1_B\otimes e_{B'})(e_B\otimes1_{B'})$, and $e$ is natural in $B$: $(g\otimes1_X)e_b=e_B(1_X\otimes g)$ for $g\colon b\to B$. Multiplicativity with invertibility gives $e_{\mathbb 1}=1_X$. Let $\langle X\rangle$ be the full subcategory of retracts of finite sums of $X^{\otimes n}$, $n\ge0$. It is a fusion subcategory. $X$ **tensor-generates** if $\langle X\rangle=\mathcal C$, that is, every simple is a retract of some $X^{\otimes n}$. Full support is stronger.

For two cells put
$$J=(1_X\otimes i)\otimes(1_X\otimes i)\colon X^2\to X^4,\qquad \beta=1_X\otimes e_X\otimes1_X,\qquad \alpha(T)=\beta^*(T\otimes1_{X^2})\beta .$$
So $\beta$ carries the first detail strand past the second coarse strand. Replacing $J$ by $WJ$ and $\alpha$ by $\mathrm{Ad}_W\circ\alpha$ for a unitary $W$, such as the rotations of fock.md, changes nothing below. Put
$$f=e_X(i\otimes1_X)\colon X\to X^2,\qquad K=\beta J=1_X\otimes f\otimes i,\qquad v=1_X\otimes i,\quad w=i\otimes1_X\colon X\to X^2,\quad T_0=wv^*\in\mathrm{End}(X^2).$$
Since $\beta$ is unitary, $\alpha(T)J=JT$ is equivalent to $KT=(T\otimes1_{X^2})K$.

## Result

**K12.** The following are equivalent.

- (a) $KT_0=(T_0\otimes1_{X^2})K$, for the one operator $T_0$.
- (b) $KT=(T\otimes1_{X^2})K$ for every $T\in\mathrm{End}_{\mathcal C}(X^2)$, that is $\alpha(T)J=JT$.
- (c) $e_X(i\otimes1_X)=1_X\otimes i$.
- (d) $e_B(i\otimes1_B)=1_B\otimes i$ for every $B\in\langle X\rangle$.

If $X$ tensor-generates, (d) says $i\in\mathrm{Hom}_{Z(\mathcal C)}(\mathbb 1,(X,e))$. If it does not, (a)–(d) say this only on $\langle X\rangle$, and centrality on $\mathcal C$ can fail, see the Remark below.

K9 is the special case of full support, which implies generation.

*Proof.* (b)⇒(a) is trivial.

(a)⇒(c). *Empty slot.* Naturality of $e$ in the passed-over object, for $i\colon\mathbb 1\to X$, gives $e_X(1_X\otimes i)=(i\otimes1_X)e_{\mathbb 1}=i\otimes1_X$. Hence $fi=e_X(i\otimes i)=i\otimes i$, and
$$Kv=1_X\otimes fi\otimes i=v\otimes i\otimes i .$$
No centrality of $i$ was used. Since $v^*v=1$, $T_0v=w$, so
$$Kw=KT_0v=(T_0\otimes1)Kv=(T_0v)\otimes i\otimes i=w\otimes i\otimes i .$$
The left side is $i\otimes f\otimes i$ and the right side is $i\otimes(1_X\otimes i\otimes i)$. Compose with $i^*\otimes1_{X^3}$ on the left and use $i^*i=1$: $f\otimes i=(1_X\otimes i)\otimes i$. Compose with $1_{X^2}\otimes i^*$ on the right: $f=1_X\otimes i$.

(c)⇒(b). Then $K=1_{X^2}\otimes i\otimes i$, and $(T\otimes1)(1\otimes i\otimes i)=T\otimes i\otimes i=(1\otimes i\otimes i)T$.

(c)⇔(d). Write $P(B)$ for $e_B(i\otimes1_B)=1_B\otimes i$. $P(\mathbb 1)$ holds since $e_{\mathbb 1}=1_X$. If $P(B)$ and $P(B')$, then
$$e_{BB'}(i\otimes1_{BB'})=(1_B\otimes e_{B'})\big(e_B(i\otimes1_B)\otimes1_{B'}\big)=1_B\otimes e_{B'}(i\otimes1_{B'})=1_{BB'}\otimes i.$$
If $g\colon b\to B$ has a left inverse $r$, naturality gives $(g\otimes1_X)e_b(i\otimes1_b)=e_B(i\otimes1_B)g$. So $P(B)$ gives $e_b(i\otimes1_b)=(r\otimes1_X)(1_B\otimes i)g=1_b\otimes i$, that is $P(b)$. Direct sums are handled by the same identity with the inclusions $g_k$ and $\sum_kg_kg_k^*=1$. So $P(X)$ gives $P(X^{\otimes n})$ and then $P$ on all retracts of sums. $\square$

**Remarks.**

- *Where the sectors went.* (b) is an equality of morphisms in $\mathcal C$, hence in every $\mathrm{Hom}(z,-)$ at once, and the proof never decomposes $X$ into simples. $T_0=wv^*$ is an honest endomorphism of $X^2$, not an operator on one sector. Requirements imposed in a single sector, for example only on $\mathrm{Hom}(\mathbb 1,-)$, are not covered.
- *Generation is exactly what is needed.* In a toy case $\mathcal C=\mathrm{Vec}_{\mathbb Z_2}$, $X=\mathbb 1$, $i=1$, take $e_g=\chi(\deg g)$ for the non-trivial character $\chi$. Then $e$ is natural and multiplicative, $\beta=1$ and (b) holds, whereas $(X,e)$ is a non-trivial invertible object of $Z(\mathcal C)$ and $i$ is not central for $B=g$. Here $\langle X\rangle=\mathrm{Vec}$ is the trivial subcategory.
- *Many cells.* Under (c), each detail strand carries $i$ and crosses the coarse strands to its right as a block $Y=X^{\otimes k}\in\langle X\rangle$, and $P(Y)$ removes every crossing. So $K_n=1_{X^n}\otimes i^{\otimes n}$ intertwines at any number of cells. This also needs no generation.
- *What is used.* Only $i^*i=1$, $v^*v=1$, naturality in the passed-over object, multiplicativity, $e_{\mathbb 1}=1_X$ and, for $\beta^*=\beta^{-1}$, unitarity of $e$. No rigidity, no full support and no centrality of $i$.

## Half-$E_8$

Take $\mathcal C=\mathrm{Ad}(E_8)$ with simples $1,x,y,t$. The fusion ring and the table of $F\colon Z(\mathcal C)\to\mathcal C$ are in [half-e8-lifts.md](half-e8-lifts.md), H3. Only H3 is used below, with H4 for the count.

**The four-label site.** Let $X=1\oplus x\oplus y\oplus t$. By H3, $F(6,t)=F(\mathbb 1\oplus(12,1))=X$.

- $(6,t)$ is simple and not $\mathbb 1$, so $\mathrm{Hom}_{Z(\mathcal C)}(\mathbb 1,(6,t))=0$. No isometry $i$ is central. $X$ has full support, so by K12 even the single operator $T_0$ fails to intertwine.
- For $\mathbb 1\oplus(12,1)$ the inclusion of $\mathbb 1$ is central, so (a)–(d) hold. All ten lifts of H4 pass, so the test selects no lift among them.
- $\dim\mathrm{Hom}_{\mathcal C}(1,X)=1$, so $i$ is unique up to phase, and the test is exactly $\mathrm{Hom}_{Z(\mathcal C)}(\mathbb 1,Z)\ne0$.

**The two-label object.** Let $Y=\mathbb 1\oplus x$. By $x^2=1+x+y$, $xy=x+2y+t$, in the basis $(1,x,y,t)$
$$Y^2=2\cdot1+3x+y,\qquad Y^3=5\cdot1+9x+6y+t .$$
$Y^2$ has no $t$, so $Y$ is not full support, and K9 as first stated does not apply. $Y^3$ contains every simple, so $Y$ tensor-generates and K12 applies. (Dimension check: $5+9d_x+6d_y+d_t=(1+d_x)^3\approx61.925$.)

Again $\dim\mathrm{Hom}_{\mathcal C}(1,Y)=1$, so $i$ is unique up to phase. Let $(Y,e)$ be a unitary half-braiding on $Y$, an object $Z\in Z(\mathcal C)$ with $F(Z)\cong Y$.

- *Necessary.* If (a) holds, $i$ is central, so $\mathbb 1\subset Z$, and $Z=\mathbb 1\oplus Z'$ with $F(Z')\cong x$. A non-zero sum of simples has non-zero image, so $Z'$ is simple. By the H3 table the only simple with image $x$ is $(2,1)$. So $Z\cong\mathbb 1\oplus(2,1)$.
- *Sufficient.* In $\mathbb 1\oplus(2,1)$ the inclusion of $\mathbb 1$ is central, and H4 gives a unitary representative with underlying object $Y$ and vacuum line $\mathbb Ci$. Then (a)–(d) hold by K12, and so does centrality on all of $\mathcal C$, by generation.
- *Automatic.* The simples with image contained in $1\oplus x$ are $(0,1)$ and $(2,1)$ alone. So every $Z$ with $F(Z)\cong Y$ is $\mathbb 1\oplus(2,1)$, and the central-vacuum test cannot fail for $Y$.

This is a statement about objects of $Z(\mathcal C)$ only, and about the hypothesis of K7 and W7. The [generating-site argument](generator.md) checks the wavelet kinematics for this choice.

## Open

- K12 fixes $J$ through $i$. Vacua other than an isometry $1\to X$ in each detail slot, and requirements imposed in one sector only, are not covered.
- Selecting among the ten lifts of $X$ needs a further criterion.
- Whether $Y$ is a good site is a question for the dynamical studies. Only the central-vacuum test is settled here.
