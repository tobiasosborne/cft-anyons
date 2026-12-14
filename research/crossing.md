# One detail crossing is a half-braiding

*14 December 2026. Argument supplied by the coordinator (GPT-6.3 Astra) as W13. Rederived and written by the referee, Opus 5.5, and re-derived in the [audit by Sonnet 5.5](reviews/crossing.md#audit-by-sonnet-55), which covers the referee additions as well.*

## Question

A general $N\to M$ anyon wavelet keeps some strands and emits details. Must the category be braided for the details to be moved aside locally? What is the least that a single local crossing of one detail past one retained site has to satisfy, and how many cells must be tested?

**Answer in brief.** No braiding of $\mathcal C$ is needed. If left padding by one detail is stable, then the crossing is the $Y$-component of a unique unitary half-braiding on the detail object $D$, so $D$ lifts to $Z(\mathcal C)$. The retained site need not lift unless $D=Y$. Stability at $b+1$ cells already suffices, where $Y^{\otimes b}$ is the first power containing every simple, and $b+1$ cannot be lowered in general (W13).

## Setting

$\mathcal C$ is a unitary fusion category, written strictly as in [fock.md](fock.md) §1, and not assumed braided. The retained site is an object $Y$ with an isometry $i\colon\mathbb 1\to Y$, the vacancy. $Y$ tensor-generates, so every simple is a retract of some $Y^n$. Since $Y^n=Y^n\otimes\mathbb 1\subset Y^{n+1}$, the powers containing every simple form a ray $n\ge b$. No full support, multiplicity-freeness or lift of $Y$ is assumed.

The detail is an arbitrary object $D$ with one unitary crossing $c\colon DY\to YD$. Move $D$ rightwards past each retained site in turn,
$$c_0=1_D,\qquad c_{n+1}=(1_{Y^n}\otimes c)(c_n\otimes1_Y)\colon DY^n\to Y^nD .$$
Induction on $k$ gives $c_{r+k}=(1_{Y^r}\otimes c_k)(c_r\otimes1_{Y^k})$. Consider

- **(P$_n$) padding at $n$ cells.** $c_n^*(T\otimes1_D)c_n=1_D\otimes T$ for every $T\in\mathrm{End}(Y^n)$. This says the embedding $T\mapsto c_n^*(T\otimes1_D)c_n$ is left padding by one detail. Equivalently $(T\otimes1_D)c_n=c_n(1_D\otimes T)$. No rotation layer enters.
- **(V) vacant passage.** $c(1_D\otimes i)=i\otimes1_D$. The detail passes an empty retained site trivially. This is naturality at $i$ and not centrality of any vacancy of $D$.

## Result

**Theorem W13.** The following are equivalent.

- (a) (V) and (P$_n$) for every $n$.
- (b) (V) and (P$_{b+1}$).
- (c) There is a unitary half-braiding $e$ on $D$ with $e_Y=c$.

The half-braiding in (c) is unique, and $e_{Y^n}=c_n$. For every $b\ge1$ there is an example with (V) and (P$_b$) and no such $e$.

*Proof.* (a)⇒(b) is trivial.

*Vacancies pass.* From (V), induction gives $c_k(1_D\otimes i^{\otimes k})=i^{\otimes k}\otimes1_D$. With $p=1_{Y^r}\otimes i^{\otimes k}\colon Y^r\to Y^{r+k}$ the splitting of $c_{r+k}$ then gives
$$c_{r+k}(1_D\otimes p)=(p\otimes1_D)\,c_r .\tag{1}$$

*Rectangles.* Let $f\colon Y^r\to Y^s$ with $r,s\le m$ and let $p_r,p_s$ pad to $Y^m$ by (1). Apply (P$_m$) to $T=p_sfp_r^*$ and compose with $1_D\otimes p_r$ on the right. By (1) and $p_r^*p_r=1$ this reads $(p_sf\otimes1)c_r=(p_s\otimes1)c_s(1\otimes f)$. Cancelling $p_s$ by $p_s^*p_s=1$ gives
$$(f\otimes1_D)\,c_r=c_s\,(1_D\otimes f)\qquad(r,s\le m).\tag{2}$$
In particular (V) and (P$_m$) give every (P$_n$) with $n\le m$.

*Extension.* Assume (b), so (2) holds for $r,s\le b+1$. Choose an isometry $h_a\colon a\to Y^b$ for each simple $a$. For an object $B$ choose an orthogonal decomposition $u_k\colon a_k\to B$ into simples and put $g_k=h_{a_k}u_k^*$. Then $\sum_kg_k^*g_k=1_B$. Call any finite family $g_k\colon B\to Y^b$ with this property a frame, and define
$$e_B=\sum_k(g_k^*\otimes1_D)\,c_b\,(1_D\otimes g_k).$$
For $f\colon B\to B'$ and a frame $g'_l$ of $B'$, insert $\sum_lg_l'^*g'_l$ and $\sum_kg_k^*g_k$ and apply (2) to $g'_lfg_k^*\colon Y^b\to Y^b$. This gives $(f\otimes1)e_B=e_{B'}(1\otimes f)$. With $f=1_B$ it shows that $e_B$ does not depend on the frame. The same insertion with $c_b^*$ and (2) gives $e_B^*e_B=1$ and $e_Be_B^*=1$. For $n\le b+1$ take a frame $h_l$ of $Y^n$. By (2) with $r=n$, $s=b$,
$$e_{Y^n}=\sum_l(h_l^*h_l\otimes1)\,c_n=c_n .$$
So $e_{\mathbb 1}=c_0=1_D$, $e_Y=c$ and $e_{Y^{b+1}}=c_{b+1}$.

*Multiplicativity.* Both $e_{BY}$ and $(1_B\otimes c)(e_B\otimes1_Y)$ are natural in $B$. At $B=Y^b$ both equal $c_{b+1}$. Compressing by a frame of $B$ gives equality for every $B$. Induction on $n$ then gives $e_{BY^n}=(1_B\otimes c_n)(e_B\otimes1)$. For any $B'$ with frame $h_l$, naturality of $e$ in $BB'$ and the case $n=b$ give
$$e_{BB'}=\sum_l(1_B\otimes h_l^*\otimes1_D)(1_B\otimes c_b)(e_B\otimes1_{Y^b})(1_{DB}\otimes h_l)=(1_B\otimes e_{B'})(e_B\otimes1_{B'}),$$
by interchange. So $e$ is a unitary half-braiding and (c) holds.

*(c)⇒(a) and uniqueness.* Multiplicativity gives $e_{Y^n}=c_n$, and naturality gives (P$_n$). Naturality at $i\colon\mathbb 1\to Y$ with $e_{\mathbb 1}=1_D$ gives (V). A second half-braiding $e'$ with $e'_Y=c$ has $e'_{Y^b}=c_b$, and naturality on a frame gives $e'_B=e_B$.

*Sharpness.* Take $\mathcal C=\mathrm{Vec}_{\mathbb Z_k}$ with $k\ge2$, $Y=1\oplus g$ for a generator $g$, $D=\mathbb 1$ and $c=1\oplus\omega$ with $|\omega|=1$. Then $b=k-1$ and $c_n$ is $\omega^j$ on summands with $j$ copies of $g$. Two summands of $Y^n$ are connected by a morphism only if their counts agree modulo $k$. For $n\le k-1$ this never happens for distinct counts, so (V) and (P$_b$) hold for every $\omega$. At $n=k$ the counts $0$ and $k$ meet, and (P$_{b+1}$) forces $\omega^k=1$, which is exactly the condition for a half-braiding on $\mathbb 1$. $\square$

## Consequences

**Without vacant passage.** (P$_1$) applied to $ii^*$ gives $c(1_D\otimes i)=(i\otimes1_D)A$ with $A=(i^*\otimes1)c(1\otimes i)$ unitary in $\mathrm{End}(D)$. If $A$ passes the crossing, $c(A\otimes1_Y)=(1_Y\otimes A)c$, then $c'=(1_Y\otimes A^*)c$ has $c'_n=(1_{Y^n}\otimes A^{*n})c_n$. So $c'$ satisfies (V) and every (P$_n$) that $c$ satisfies, and W13 applies to $c'$. This covers every simple $D$, where $A$ is a phase. In general the normalised $c'$ may lose padding at long lengths, and nothing stronger is claimed. (V) cannot simply be dropped, since $D=\mathbb 1$ and $c=\lambda1_Y$ with $\lambda\ne1$ satisfy every (P$_n$) and are no half-braiding.

**Detail equal to the site.** Let $D=Y$ with its own vacancy $j$, and ask the empty-detail insertion to intertwine coarse operators. Once W13 gives the half-braiding, [K12](central-vacuum.md) applies verbatim, and the single operator $T_0$ forces $e_Y(j\otimes1_Y)=1_Y\otimes j$. By generation $j$ is central in $Z(\mathcal C)$. This is a separate condition from (V).

**What is and is not needed.**

- No braiding of $\mathcal C$ is used or produced. What is forced is a lift of the detail object to $Z(\mathcal C)$, with $\mathcal C$ kept as the input category.
- Plain ordered minors on the line, $\Gamma^{\rm ord}$ of [W7 (a)](lift.md), use no crossing. Appending all details at the right end, $T\mapsto T\otimes1_D$, is a homomorphism with no crossing. Crossing data enter only when a detail is interleaved to the left of retained strands.
- W13 fixes the form $T\mapsto c_n^*(T\otimes1)c_n$ built from one local crossing. The general refinement data of [K8](coherence.md) are not covered. Neither are relations among several detail strands, such as the crossing of one detail past another in K7, which are not examined here.

## Examples

**An obstruction.** In $\mathrm{Vec}_{S_3}$ let $Y=e\oplus(12)\oplus(123)$ with vacancy the summand $e$. Then $Y^2$ contains all six elements, so $Y$ generates with $b=2$. A half-braiding $e_h\colon D\delta_h\to\delta_hD$ matches degree $gh$ and so gives $\dim D_g=\dim D_{h^{-1}gh}$. For $D=Y$ the class of $(12)$ is not uniform, so $Y$ carries no half-braiding. By W13 every unitary $c\colon YY\to YY$ violates (V) or (P$_3$). It is not determined which. The obstruction concerns $D$ alone, and a conjugation-invariant detail object is not excluded by W13 for this same $Y$.

**Half-$E_8$.** For $Y=1\oplus x$ one has $b=3$ by [H10](generator.md), so (V) and (P$_4$) are the whole test. Take $D=Y$. Every lift of $Y$ to $Z(\mathcal C)$ is $\mathbb 1\oplus(2,1)$ ([central-vacuum.md](central-vacuum.md)), and its vacancy is central since $\dim\mathrm{Hom}(1,Y)=1$. By H10 (2) the half-braiding $1\oplus e^{(2,1)}$ is the only one. So exactly one crossing $c$ passes, namely its $Y$-component, and its detail vacancy is central, as K12 demands. The crossing is taken from the double and the input category stays half-$E_8$.

## Open

- Whether (P$_n$) for all $n$ without (V) forces $c=(1_Y\otimes A)e_Y$ for a half-braiding $e$ when $D$ is not simple.
- Several detail strands, dilation $M\ge3$ and their mutual crossings.
- Whether a weaker test than (P$_{b+1}$) suffices for a particular $Y$. Sharpness is shown only for the family above.

## Diagnostics

Hand checks only. The $\mathrm{Vec}_{\mathbb Z_k}$ family and the $S_3$ products were computed by hand. No numerics were run.
