# Can the same charge operator act on an already charged input?

*18 December 2026. A70, by GPT-6.3 Astra. [Review record](reviews/charged-spectators.md).*

**Question.** An endpoint from the unit puncture carries a coupon. If a charge is already present, do all the outgoing channels and the adjoint survive together? Are their actions determined by the first endpoint?

**Idea.** Use the categorical trace inner product on a nonsimple puncture. The sum of the squares over all outgoing channels is one neutral word, the same word for every incoming charge. The adjoints give the conjugate endpoint after rotating a vertex.

## 1. The finite family

**Inputs.** Use [A1–2](annulus-lattice.md) with its unitary spherical conventions, [A54 §2](arc-fields.md) and a fixed proper chart with a cut before it. All tensor products use the coherent associativity identifications. For a central object $q$ write $K_q=\mathrm{Hom}(Fq,XW)$ with the A1 trace norm on vectors, meaning $\|f\|^2=\mathrm{Tr}_{Fq}(f^*f)$, where $X$ is the chart word and $W$ the remaining word. For a central arrow $v:w\to q$ write $K(v)f=f Fv$. Take a simple $p$, $a=Fp$, and a coupon $t:aX\to X$. Set
$$
      T_q(t) f=(t\otimes1_W)(1_a\otimes f)\in K_{pq},\qquad
      S_q=T_q^{\bar p}(t^\sharp).
$$
The superscript when present denotes the charge being added. Use $t^\sharp$ of A54.2. For simple $q,w$ fix isometries $v:w\to pq$ in the centre forming orthonormal bases, with $v^*v'=\delta_{v,v'}1_w$ for fixed $q,w$. Write $T_{q,v}=K(v)T_q$ and let $\pi_{q,N}$ denote finite neutral word action.

**Output A70.1.** The $K(v)$ are the coordinates of a unitary $K_{pq}\to\bigoplus_{w,v}K_w$. In these conventions
$$
 \begin{split}
 T_q^* T_q &= \pi_{q,N}(t^\sharp t^{\sharp *}),\\
 T_{q,v}^*&=\sqrt{d_w/d_q}\ K(\widetilde v) S_w,\qquad
 \widetilde v=\sqrt{d_q/d_w}\,(1_{\bar p}\otimes v^*)(R_p\otimes1_q),\\
 \sum_{q,v:w\to pq}(d_q/d_w) T_{q,v}T_{q,v}^*
                  &=S_w^* S_w=\pi_{w,N}(tt^*) .                       \tag{1}
 \end{split}
$$
Here $R_p:1\to\bar p p$ is the central cup with underlying $R_a$. For fixed $w$ the $\widetilde v:q\to\bar p w$ resolve $\bar p w$. The maps intertwine exterior words and obey the same chart extensions and local conjugations as A54.2.

**⟨1⟩1.** Precomposition is contravariant and preserves adjoints. The channel coordinates are unitary and the first line of (1) holds.

**Proof.** Cyclicity of the trace in A1 gives $K(v)^*=K(v^*)$. Use the resolution $\sum_{w,v}vv^*=1_{pq}$ and orthogonality. For the square take the inner product of two outputs, using the left partial trace over $a$ in A1 (P). The inserted word is $\mathrm{ptr}^L_a(t^*t)=t^\sharp t^{\sharp *}$ as in A54.2 step 3. In particular $\|T_q\|\le\sqrt{d_p}\|t\|$ uniformly.

**⟨1⟩2.** The adjoint and resolution statements in (1) hold.

> **⟨2⟩1.** For $g\in K_w$ one has
> $$
>      T_{q,v}^* g=(t^\sharp\otimes1_W)(1_{\bar a}\otimes g)
>                  (1_{\bar a}\otimes Fv^*)(R_a\otimes1_{Fq}).
> $$
>
> **Proof.** Pair $T_q f$ with $g Fv^*$. Apply the left partial trace of A1 (P) to $(1_a\otimes f^*)(t^*\otimes1_W)g Fv^*$. Pull $f^*$ outside and use the definition of $t^\sharp$.
>
> **⟨2⟩2.** At fixed $q,w$ the arrows $h_v=(1_{\bar p}\otimes v^*)(R_p\otimes1_q)$ have $h_v^* h_{v'}=(d_w/d_q)\delta_{v,v'}1_q$ and span $\mathrm{Hom}(q,\bar p w)$.
>
> **Proof.** The product is scalar by simplicity of $q$. Its trace is the trace of $vv'^*$ on $pq$ by A1 (P), hence $d_w\delta_{v,v'}$. The inverse bend sends $h$ to the adjoint of $(\bar R_p^*\otimes1_w)(1_p\otimes h)$ by the conjugate equations. Thus the conjugate-linear bend takes a basis to a basis.
>
> **⟨2⟩QED.** Normalise these arrows and sum over simples $q$. Apply ⟨2⟩1 and step 1 with the conjugate coupon, using double conjugation from A54.2.

**⟨1⟩3.** Chart extensions preserve the family in the corresponding cut coordinates, and all maps intertwine exterior words.

**Proof.** Postcomposition on $W$ intertwines directly. For a left extension $LX$ use $t'=(1_L\otimes t)(e_L^p\otimes1_X)$ as in A54.2. In the bend moving $L$ around the puncture $pq$, expand
$$
                e_{\bar L}^{pq}=(e_{\bar L}^p\otimes1_{Fq})
                                      (1_a\otimes e_{\bar L}^q).
$$
The crossings of $p$ with $\bar L$ and $L$ combine and cancel at $R_L^*$ by naturality. What remains is the bend for $q$ on $f:Fq\to LXW$ followed by $T_q(t)$ with the additional trailing $L$. This is A54.2 step 4 with the incoming crossing retained. Each $K(v)$ commutes through the bends by centrality. Right extension just tensors identities. Conjugate extension is A54.2 step 4, and conjugation by a word unitary $U$ sends $t$ to $Ut(1_a\otimes U^*)$ on every coordinate.

**⟨1⟩QED.** Steps 1–3 give the assertions. On a reducible input use the direct sum over its simple resolution. Naturality $K(1_p\otimes v)T_q=T_w K(v)$ for $v:w\to q$ follows by substitution.

## 2. Simultaneous implementation

**Inputs.** Use the joint local extraction of [A68 §§1–3](charge-support.md) including its hypotheses. For reducible punctures form $H_q$ by the same direct sums as §1, with energy the corresponding direct sum. Keep $K(v)$ for the limiting channel maps. A chart here lies on a fixed circle cut open at a point. Supports are compactly contained and extensions use the paths inside the chart. The cut for computing a finite map can be moved to the start of the chart by A1, using that same path throughout. Write $T_1=B$ for the physical endpoint on the unit input.

**Output A70.2.** There is one further extraction such that in every such chart every $B\in\mathcal F_p(I)$ of A68.3 has representatives implementing the entire family $T_q,S_q$ with adjoints on physical inputs in $I$. One can also start with an endpoint implemented along a further subsequence there. The family on this extraction is uniquely determined by $B$ among simultaneous implementations. Equations (1) hold with the two neutral words on the right replaced by $\pi_q^I(B^*B)$ and $\pi_w^I(S_1^*S_1)$ respectively. Local time translates while the support fits, and finite products of these families on composable spaces, are implemented without intermediate heat.

**⟨1⟩1.** One further subsequence makes every subsequential weak compression limit of all the coordinates of bounded coupons on a basis arc attainable along the whole new sequence.

**Proof.** For each simple $p$, each interval with rational endpoints in the cut line, and each positive integer coupon bound take the tuples of compressed maps of §1, including $S$, in their finite product of bounded weak operator balls. Use ordered coordinates, so the balls are on fixed separable spaces, adjoining zero on missing indices. The image of each finite coupon ball is compact. Apply the compact metric selection of [L83.3 step 2](local-time-limit.md) to these sets of tuples, diagonally over the countable choices. Equivalently, on each finite net record which balls meet the image and stabilise these lists at all accuracy levels. Then every cluster tuple is approximated at every sufficiently large size, with errors tending to zero. This uses compactness only for weak compressions.

**⟨1⟩2.** Every tuple of step 1 can be implemented with adjoints on physical inputs using bounded coupons in any fixed slightly larger arc.

> **⟨2⟩1.** At all sufficiently small fixed times the dynamics of all entries are approximated in operator norm by conjugating the same coupon with the word dynamics in the larger arc.
>
> **Proof.** By §1 each entry intertwines disjoint interaction terms. Use the off-diagonal commutator and collar argument of A54.3 step 2 for the finite list, with the same subtraction in all sectors. Extend as in §1 step 3 and use the local conjugation there. The channels commute with word actions and with energy by centrality and the A1 bend.
>
> **⟨2⟩QED.** Average at small fixed width with the same real kernel, using [L60 §3](thermal-probes.md) as in A54.3 step 3. This gives convergence with adjoints on physical inputs at fixed width, including the conjugate with the same averaged coupon. Send widths down to zero after the size limit by a common diagonal choice on finite lists of basis vectors on all inputs and outputs. The weak tuple is recovered by strong continuity. The coupon bound is retained by unitary conjugation and averaging with a probability kernel.

**⟨1⟩3.** Any endpoint in the statement has such an extension. Equations (1) pass to this extension.

**Proof.** Enclose its given supports inside a basis arc still compactly contained in $I$. Extend the coupons there and extract a subsequential weak tuple by boundedness, retaining $B$ at the unit input. Apply steps 1–2 inside $I$. The finite sums and products in (1) converge on physical inputs with adjoints by L60 §2. Thus the square words on the right are implemented jointly. The weak inclusion of L83.3 (5) puts them in $\mathcal A(I)$, and A68.1 identifies them from their unit coordinates. The same argument applies to two simultaneously implemented families by polarisation.

**⟨1⟩4.** A simultaneous implementation with $B=0$ vanishes on all inputs, including the conjugate.

**Proof.** The first equality of (1) in step 3 gives $T_q^*T_q=0$ for every $q$. The last then gives $S_w^*S_w=0$ for all $w$. Use differences on common supports for uniqueness. The argument works on any further subsequence with the inherited joint net by L83.3 (5).

**⟨1⟩QED.** Steps 1–4 give existence, the identities and uniqueness. Use restricted conjugation from step 2 for small time translates and L60 §2 for all fixed products. The replacements in step 2 may differ from the original unsmoothed coupons.

## 3. Composition, neutral action and exchange

**Inputs.** Use §2 on a common chart $I$. Write $T^p$ for the extended family of $B$ and $U^r$ for that of a second endpoint $C$ of charge $r$. Write $\pi_q$ for the common chart maps on neutral operations, with direct sums for reducible $q$. Let $A$ be a neutral operation from a compactly contained subarc, with arbitrarily small extra clearance for its representatives. Use $c_{r,p}=e_{Fp}^r$ for the central braiding.

**Output A70.3.** With compatible coordinates,
$$
 \begin{split}
             T_q^{p*}\pi_{pq}(A)T_q^p
                        &=\pi_q(B^*\pi_p(A) B),\\
           (T^p U^r)_q &=T^p_{rq} U_q^r .
 \end{split}                                                          \tag{2}
$$
In the second line the left side means the family of the composite coupon adding $pr$. It can be resolved along any central vertices $v:w\to pr$. For $B$ strictly to the left of $C$ with disjoint supports one has
$$
        U^r_{pq} T_q^p=K(c_{r,p}\otimes1_q)\,T^p_{rq}U_q^r .           \tag{3}
$$
The first line of (2) also holds with a different endpoint of charge $p$ on the right, with both sides polarised. All families intertwine the common lift of each global central unit projection.

**⟨1⟩1.** The first line holds with the stated polarisation.

**Proof.** Use joint representatives of $\widehat A$ as in A68.2 step 3, by linearity and the same unitary lifting for self-adjoint contractions in an enlargement. On a common word $X$ the finite left side is the action of $\mathrm{ptr}_a^L(t^* A_N u)$ with $A_N$ acting on the output word $X$ of $u$. This follows by the same inner product as §1 step 1 with $A_N$ inserted. Pass to products by L60 §2, then apply A68.1 to this bounded neutral word on the common support.

**⟨1⟩2.** The second line and its channel resolutions hold.

**Proof.** In common word coordinates the composite coupon is $t(1_a\otimes u)$. Substitution gives the product. For $v:w\to pr$ precompose the coupon by $Fv\otimes1_X$, giving the family obtained by applying $K(v\otimes1_q)$ at every input $q$. These maps and their adjoints converge by the product assertion of §2. Formula (1) recovers the conjugate coordinates from adjoints via its resolving bases. Thus the channel families are simultaneous implementations. The unitary changes of basis are exactly those in the central category by contravariant precomposition.

**⟨1⟩3.** The ordered exchange is (3).

**Proof.** Write $b=Fr$ and use the union word $XY$ with the first coupon on $X$ and the second on $Y$, padding the gap. The second extends by $(1_X\otimes u)(e_X^r\otimes1_Y)$. To apply it after the first use
$$
        e_X^r(1_b\otimes t)=(t\otimes1_b)
                           (1_a\otimes e_X^r)(e_a^r\otimes1_X).
$$
This is naturality and multiplicativity. The rightmost crossing precomposes by $c_{r,p}$ and the rest is the opposite order. Tensor the incoming identity and pass to fixed products by §2.

**⟨1⟩QED.** For the final assertion choose representatives of the central projection on a separated exterior arc by A68.2 step 3. Apply exterior intertwining in §1 and pass to the limit. Steps 1–3 give the formulas.

**Scope.** The comparison fixes a common cut line. A full winding can act with different twists on different channels. No surjectivity of the charged family on a nonunit input is assumed or proved here.
