# Does the physical exchange give the categorical braiding?

*18 December 2026. A75, by GPT-6.3 Astra. [Review record](reviews/charged-braiding.md).*

**Question.** We have the fusion channels of the charges present on the vacuum component. What is the exchange defined by moving their localisations apart? Does it give the input crossing with the correct orientation?

**Idea.** Label an endomorphism by the dual of the puncture it creates. This accounts for both reversals in [A71](charged-fusion.md). Resolving an output into its simple channels uses precomposition, and the last charge added is the first tensor factor of the output.

## 1. The arrows of charged words

**Inputs.** Take [A70 §§1–3](charged-spectators.md), A71 and [A72](charged-simplicity.md) on their common extraction with the fixed cut line, uniform cups and buffered crossings, $\mathcal D>1$. Let $\mathcal E$ be the full subcategory of $Z(\mathcal C)$ consisting of sums of present simple objects of A71.1. Use the unitary spherical dual functor of [A1 §1](annulus-lattice.md) on the centre, with coherent identifications. Endomorphisms act on $\mathfrak A$ of A71.2. Arrows are **local** intertwiners as in A72.2. Their tensor product is $L\times M=L\rho(M)$ if $\rho$ is the source endomorphism of $L$, and endomorphism tensor product is composition.

For a word $x=(x_1,\ldots,x_k)$ of present simples let $X=x_1\cdots x_k$, $a_x=\bar X=\bar x_k\cdots\bar x_1$. Letters can use different choices of localised unitaries $U_{\bar x_i}$ of A71.2. The corresponding word endomorphism is
$$
        \rho_x=\rho_{\bar x_1}\cdots\rho_{\bar x_k}.
$$
Write $T^x_q:G_q\to G_{a_x q}$ for the successive applications of their families, in the order $1,\ldots,k$ of the letters. Put $W_x=T^x_1$, so $T^{xy}_q=T^y_{a_x q}T^x_q$. Empty words give identities. Write $K$ for the contravariant precomposition of A70.1.

**Output A75.1.** For $f:X\to X'$ in $\mathcal E$ the operator
$$
           L(f)=W_{x'}^* K(f^\vee) W_x                                 \tag{1}
$$
gives a linear bijection onto the local arrows $\rho_x\to\rho_{x'}$. It preserves identities, composition and adjoints, and $L(f\otimes g)=L(f)\times L(g)$. These statements include changes of endpoint choices. Thus on words the assignment is a fully faithful unitary tensor functor.

**⟨1⟩1.** All $T^x_q$ are unitary on the indicated spaces and natural for precomposition in $q$. For $h:a_{x'}\to a_x$ the operator $B_h=W_{x'}^* K(h)W_x$ is local, with
$$
             \pi_q(B_h)=T^{x' *}_q K(h\otimes1_q) T^x_q .               \tag{2}
$$

> **⟨2⟩1.** For each central isometry $v:w\to a_x$ with $w$ simple, $K(v)W_x$ is a local charge-$w$ endpoint with family $K(v\otimes1_q)T^x_q$.
>
> **Proof.** Each factor is unitary by A71.1 and natural by A70.1. Use the common chart containing the finitely many supports with clearance. For one letter the assertion is A70.1–2. At each additional letter insert the preceding simple resolutions, apply A70.3 step 2 to each product and resolve the new output. Every $v$ is a linear combination of these iterated vertices by the identity resolutions at the intermediate objects. The empty case uses the neutral representative of $P$.
>
> **⟨2⟩QED.** Expand $h$ as a linear combination of $vv'^*$ for isometries $v:w\to a_x$, $v':w\to a_{x'}$. Use ⟨2⟩1 and the polarised neutral square of A70.2. This gives locality and (2) term by term.

**⟨1⟩2.** $\rho_x(A)=W_x^*\pi_{a_x}(A)W_x$ for every $A\in\mathfrak A$. Each $B_h$ is an intertwiner from $\rho_x$ to $\rho_{x'}$.

**Proof.** Add a last letter with puncture $p$. By A70.3 (2), $(T^p_{a_x})^*\pi_{p a_x}(A)T^p_{a_x}=\pi_{a_x}(\rho_p(A))$ on local $A$ and then by norm continuity. Induct from the empty word. Central precomposition intertwines all the neutral actions by A70.1 and the direct sum convention of A71, proving the assertion for $B_h$.

**⟨1⟩3.** Equation (1) gives a bijection on arrows and preserves the star category operations.

> **⟨2⟩1.** For $v:w\to a_x$ from a simple resolution, the local isometries $J_v=W_x^* K(v)^* U_w$ resolve $\rho_x$ into copies of $\rho_w$.
>
> **Proof.** Use step 1 with $v^*$ and a one-letter word of puncture $w$. Use step 2, the unitaries and the orthogonal resolution of the identity on $G_{a_x}$.
>
> **⟨2⟩2.** All local intertwiners are linear combinations of $J_{v'}J_v^*$ with the same simple $w$.
>
> **Proof.** Compress any such arrow between the local isometries of ⟨2⟩1. These compressions are local on a larger common chart. Apply A72.2, using the same fixed $U_w$ for both resolutions. Conversely each displayed matrix unit is the arrow $B_{vv'^*}$, and the units are independent by orthogonality and $G_w\ne0$.
>
> **⟨2⟩QED.** The dual is a complex-linear contravariant star equivalence on $\mathcal E$ since this category is closed under duality. Precomposition is contravariant and preserves adjoints by A70.1. The two reversals cancel and the intervening unitaries cancel in products. Apply ⟨2⟩2.

**⟨1⟩4.** For $f:X\to X'$ and $g:Y\to Y'$ the tensor formula holds.

**Proof.** By step 2, $L(f)\rho_x(L(g))$ equals
$$
 W_{x'}^* K(f^\vee) T^{y' *}_{a_x}
               K(g^\vee\otimes1_{a_x}) T^y_{a_x} W_x
$$
using (2) for the second arrow. Naturality moves $K(f^\vee)$ through the adjoint, leaving $K(1_{a_{y'}}\otimes f^\vee)$ there. Contravariant composition gives $K(g^\vee\otimes f^\vee)=K((f\otimes g)^\vee)$. Use $W_{xy}=T^y_{a_x}W_x$ and its counterpart on the target.

**⟨1⟩QED.** Steps 2–4 give the assertion. Words may be concatenated with either bracketing using the coherent central identifications. The empty word implements the tensor unit. Identity central arrows between different endpoint choices give the local unitary transports by (1).

## 2. A separated exchange

**Inputs.** Keep §1. Use the convention of [F21 §2](cube-charges.md) that exchange is the identity when the first endomorphism is localised to the **right** of the second. For local unitary transports $A:\rho_x\to\rho_{\tilde x}$, $B:\rho_y\to\rho_{\tilde y}$ to such separated choices of the same words, define the transported exchange by
$$
                         (B\times A)^*(A\times B) .                   \tag{3}
$$
Initially use the transports of §1 from identity central arrows. Write $c_{X,Y}:XY\to YX$ for the braiding in the centre.

**Output A75.2.** The separated endomorphisms commute and (3) is $L(c_{X,Y})$, independent of the choices of separated intervals and of local unitary transports to those word realisations. The functor extends by finite sums to a braided equivalence onto the subcategory generated by these words, finite sums and subobjects with local arrows. It sends a simple $x$ to the endomorphism with puncture $\bar x$.

**⟨1⟩1.** For $x$ localised to the right of $y$,
$$
                        W_{yx}=K(c_{a_x,a_y})W_{xy}.
$$

**Proof.** For individual letters apply A70.3 (3) with the left coupon of charge $a_y$ and the right coupon of charge $a_x$. For words interchange adjacent letters of opposite blocks until the blocks are reversed. At each interchange the same formula holds on the already present input. Naturality of the subsequent factors moves the precomposition through them, tensoring identities on the left. The ordered crossings are the crossing of the two blocks by the two hexagons in the centre. This is the displayed identity, with the order of the precompositions reversed by $K$.

**⟨1⟩2.** $(c_{X,Y})^\vee=c_{\bar X,\bar Y}$.

**Proof.** Test the transpose identity (T) of A1 with the nested evaluations $\mathrm{ev}_X,\mathrm{ev}_Y$. The two sides reduce to
$$
  (\mathrm{ev}_X\otimes\mathrm{ev}_Y)
        (1_{\bar X}\otimes c_{X,\bar Y}^{-1}\otimes1_Y).
$$
Indeed, naturality at $\mathrm{ev}_X$ and multiplicativity give
$(1_{\bar Y}\otimes\mathrm{ev}_X)(c_{\bar X,\bar Y}\otimes1_X)
 =(\mathrm{ev}_X\otimes1_{\bar Y})(1_{\bar X}\otimes c_{X,\bar Y}^{-1})$.
Naturality at $\mathrm{ev}_Y$ gives
$(\mathrm{ev}_Y\otimes1_X)(1_{\bar Y}\otimes c_{X,Y})
 =(1_X\otimes\mathrm{ev}_Y)(c_{X,\bar Y}^{-1}\otimes1_Y)$.
Uniqueness of the transpose proves the claim.

**⟨1⟩3.** Exchange is identity in the separated order, and (3) is the stated braiding in general.

**Proof.** By steps 1–2 and (1), $L(c_{X,Y})=1$ in the separated order. Since this is an intertwiner the two compositions coincide. Apply naturality of $c$ to the central arrows for the two local unitary transports, available for arbitrary such transports by A75.1. Using the tensor formula there gives $A\times B=(B\times A)L(c_{X,Y})$ in the original coordinates. This proves (3) and independence.

**⟨1⟩4.** Finite sums and subobjects introduce exactly the corresponding objects and maps of $\mathcal E$.

**Proof.** Adjoin formal finite sums on both sides, with matrices of arrows, and extend tensor products by distribution. Full faithfulness and the exchange identities hold entrywise. Every object of $\mathcal E$ is a sum of the simple letters. Any projection on a word or sum in the image lifts by full faithfulness to a projection in a finite semisimple category, hence is the range of an isometry there. The image isometry splits the original projection. To realise a nonempty sum on $G$, take finitely many isometries $s_i$ in one bounded interval with orthogonal ranges summing to one by successive splitting in [A69.2](charge-unitaries.md). The action $\sum_i s_i\rho_i(\,\cdot\,)s_i^*$ gives the sum, with local injections $s_i$. Matrix compression by these isometries and reconstruction preserve local membership. Moving the isometries and all summands into another interval transports the sum by the corresponding sum of conjugated transporters.

**⟨1⟩QED.** Steps 1–3 identify exchange on words. Naturality, the hexagons and coherence follow from §1 and the corresponding identities of the central category. Step 4 gives the extension, retaining a formal zero object.

**Scope.** The category here uses bounded intervals of the cut line and local arrows. No line Haag duality or strong additivity is assumed. The proof identifies the generated braided subcategory and does not classify all possible sectors of the limit.
