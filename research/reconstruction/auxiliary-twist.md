# Does a moving line need a second central lift?

*19 December 2026. PR83, by GPT-6.3 Astra. Proposed.*

**A local unit suffices.** The line can finish on a direct summand where it crosses one strand trivially. The rest of the line may have no central structure. To discard that remainder in the energy estimate, one needs an upper bound on its heat generator with the original unit subtraction. Reading its seam in the other direction gives this bound.

## 1. A seam with one crossing

**Inputs.** In the spherical conventions of [A1–A2](../annulus-lattice.md) let $u$ have a symmetric standard cup $r:1\to u^2$. Use $M=2N$ strands with $N$ large and even. Use a single Hermitian heat bond $T\in\operatorname{End}(u^2)$ with $S(T)\ge0$, where $S$ is the rightward turn of [A24 §1](../turned-strip.md#1-the-cut). Use the checkerboard of [PR10 T-A steps 1–2](pressure.md#1-bonds-measurements-and-the-spatial-transfer), [A52.1](../turned-ring.md#1-changing-the-direction-of-the-trace) on arbitrary torus diagrams and the inverse row of [A60.1](../cup-pressure.md#1-the-weight-of-the-unit-coordinate).

For $0\ne Z\in\mathcal C$ take an admissible crossing $C:Zu\to uZ$, meaning $C$ and its complex-linear bend $C^\natural:u\bar Z\to\bar Z u$ of [PR73 (1)](noninvertible-twist.md#1-transport-and-the-norm-of-the-selected-component) are unitary. Let $C^{[m]}$ move $Z$ from left to right past $m$ strands. Require
$$
 C^{[2]}(1_Z\otimes r)=r\otimes1_Z,\qquad
 C^{[2]}(1_Z\otimes T)=(T\otimes1_Z)C^{[2]}.                     \tag{1}
$$
Call these crossings compatible. No crossing on other simple objects is assumed.

Use the unit trace metric on $\mathcal K_C=\operatorname{Hom}(1,Zu^M)$. On this space let $P_C$ first apply $C$ to the initial $Zu$, then apply the plain first-to-last rotation $L_u^1$ of A1 to the resulting word $uZu^{M-1}$. On strands $1,\ldots,M$ put
$$
 L_C=\sum_{j=1}^{M-1}T_{j,j+1}+P_C^* T_{M-1,M}P_C .                 \tag{2}
$$
Use $L_1$ for the ordinary unit ring and $\Lambda=\max\operatorname{spec} L_1$.

**Output PR83.1.** For every $t>0$,
$$
        \operatorname{Tr}_{\mathcal K_C} e^{tL_C}
                   \le d_Z\operatorname{Tr}_{K_1} e^{tL_1},
        \qquad L_C\le\Lambda 1 .                                   \tag{3}
$$
The second claim is vacuous on an empty space.

**⟨1⟩1.** The crossing passes $S(T)$ and $S(1)$ as in the second relation of (1). The dual crossing $D=(C^\natural)^*:\bar Z u\to u\bar Z$ is compatible. Composites of compatible crossings on consecutive auxiliary objects are compatible.

> **⟨2⟩1.** A passing map $H:u^a\to u^b$ means $(H\otimes1_Z)C^{[a]}=C^{[b]}(1_Z\otimes H)$, with $C^{[0]}=1_Z$. Such maps are closed under composition, tensor product and adjoint.
>
> **Proof.** Substitute twice for composition. For tensor product successively move the line through the two factors, by interchange. For adjoints use unitarity. Hence the formula for $S$ in A24 §1, made of the cup, cap, identity and the given word, preserves passage.
>
> **⟨2⟩2.** Bending $Z$ in $C^{[a]}$ gives $(D^{[a]})^*$. Every passing map passes $D$ too.
>
> **Proof.** By the defining zigzag of PR73.1 step 1,
> $$
> (1_{\bar Z}\otimes C^{[a]})(R_Z\otimes1_{u^a})
>             =((D^{[a]})^*\otimes1_Z)(1_{u^a}\otimes R_Z).
> $$
> For the induction pass the first $a-1$ strands, then apply the same identity at the last strand. This characterises the bend by capping the final $Z$. Bend the passing equality in ⟨2⟩1 to obtain $(1_{\bar Z}\otimes H)(D^{[a]})^*=(D^{[b]})^*(H\otimes1_{\bar Z})$. Multiply by the unitaries.
>
> **⟨2⟩3.** $D^\natural=C^*$ under bidual identification. For compatible $C_i:Z_i u\to uZ_i$, the bend of $C_{12}=(C_1\otimes1_{Z_2})(1_{Z_1}\otimes C_2)$ is $(1_{\bar Z_2}\otimes C_1^\natural)(C_2^\natural\otimes1_{\bar Z_1})$.
>
> **Proof.** For the first assertion substitute the adjoint of the bend formula into the bend with the two cups on $\bar Z$ interchanged. The two surrounding cup-cap pairs each cancel by a zigzag. For the second, insert the nested $R_{Z_1Z_2}$ of A1 into the characterising identity of ⟨2⟩2 for one strand. Apply that identity to $C_2$, then to $C_1$, leaving the displayed order of the dual legs.
>
> **⟨2⟩QED.** The formulas show the required unitarities. Use ⟨2⟩1–2 for (1) on the dual and apply the two original passage identities successively for the composite.

**⟨1⟩2.** In a mesh of $l$ periods, $h=t/l$, use gates $1+hT$ on the unwrapped pairs $1,2$ through $M-1,M$ of the first parity and on $2,3$ through $M,1$ of the second parity. The direct unit reading with an extra vertical $Z$ line and crossings $C,C^*$ immediately before and after the wrapped gate in each period tends to the left side of (3).

**Proof.** Put $Z$ just before strand one. The gate on $M,1$ after moving $Z$ past strand one is exactly the conjugation in (2), using the unit recut of A1. Moving $Z$ back uses $C^*$. All other gates of that parity act on disjoint strands and commute with these moves. A period is $1+hL_C+O_M(h^2)$ at fixed objects and size. Take its $l$th power and trace as in PR10 T-A step 1. The trace is an ordinary **unit** reading on the augmented word, so the inverse unit row of A60.1 applies.

**⟨1⟩3.** After a rightward turn, at each simple turned puncture $w$ the mesh trace has the form
$$
        \operatorname{Tr}\big(W_w(AB)^N\big),\qquad
         \|W_w\|\le d_Z,\qquad [W_w,A]=0 ,                         \tag{4}
$$
where $A,B$ are the two ordinary positive turned layers on $K_w(u^{2l})$. In (4) name the layer immediately following the extra strip in the cyclic matrix product $A$. Take its pairs unwrapped.

> **⟨2⟩1.** The extra strip, cut along the edges of strand one, has one crossing on each of its $2l$ legs, with the same returning label $\bar Z$. Its open word map $t':u^{2l}\bar Z\to\bar Z u^{2l}$ is $(D^{[2l]})^*$.
>
> **Proof.** In each period strand one connects its internal gate to the wrapped gate and the latter to the next internal gate. The $Z$ line crosses these two edges once each, in order $C,C^*$. The rest of the turned diagram is exactly the ordinary two layers, by the coordinate rotation $(i,j)\mapsto(j,-i)$ of PR10 T-A step 2. A rightward rotation of $C:Zu\to uZ$ gives $C^\natural:u\bar Z\to\bar Z u$ by bending its lower left and upper right legs. The same rotation of $C^*:uZ\to Zu$ gives
> $$
>    (1_{uZ}\otimes r^*)(1_u\otimes C^*\otimes1_u)
>                           (r\otimes1_{Zu})= C .
> $$
> Indeed the first identity in (1) gives $(1_u\otimes C^*)(r\otimes1_Z)=(C\otimes1_u)(1_Z\otimes r)$, and the final zigzag gives the equality. Thus reading the horizontal return throughout from right to left, with label $\bar Z$, bends this latter $C$ on $Z$ to $C^\natural$ too. More explicitly the bent leg at each such vertex uses $R_Z$ on the left and $\bar R_Z^*$ on the right, exactly the adjacent turns of the original vertical $Z$ line. Adjacent redundant bends cancel by the conjugate equations. All crossings in that reading are $C^\natural$, passing the last strand first. Use step 1 / ⟨2⟩2. The cut between periods can be moved to the gap between the pairs of $A$ by A52.1 step 1. Every cyclic choice of first edge gives the same repeated crossing.
>
> **⟨2⟩2.** The strip operator is
> $$
>       W_w k=\operatorname{ptr}_{\bar Z}^L
>               \big(t'(k\otimes1_{\bar Z})(e^w_{\bar Z})^*\big),
>         \qquad k:Fw\to u^{2l}.
> $$
> It satisfies the norm and commutation claims of (4).
>
> **Proof.** This is A52.1 step 2 / ⟨2⟩1 on the strip. In the trace metric, tensoring $k$ with $1_{\bar Z}$ multiplies the norm by $\sqrt{d_Z}$ and unitaries preserve it. The left partial trace has norm at most $\sqrt{d_Z}$ in this metric, being adjoint to tensoring on the left by $1_{\bar Z}$, by A1 (P). The unwrapped layer is a product of $S(1+hT)$ on disjoint pairs. It passes $D$ by step 1, so $t'(A\otimes1_{\bar Z})=(1_{\bar Z}\otimes A)t'$ in word coordinates. Move $A$ out of the partial trace.
>
> **⟨2⟩QED.** Both layers are positive since $S(1)=rr^*$ and $S(T)\ge0$. Compose the strip and the ordinary layers by A52.1. The other layer may contain a wrapped pair.

**⟨1⟩4.** The modulus of the trace in (4) is at most $d_Z$ times its value with the extra strip removed.

**Proof.** By cyclicity and $[W_w,A^{1/2}]=0$ the trace is $\operatorname{Tr}(W_w(A^{1/2}BA^{1/2})^N)$. Apply (4) to a positive trace power. This argument allows kernels of either layer.

**⟨1⟩QED.** Invert the turn using the same positive weights $d_w/\dim\mathcal C$ for both unit readings, by A60.1. Step 4 compares the two traces at each mesh. Use step 2 with and without the seam and then take the large-$t$ logarithmic slope at fixed size. This proves (3).

## 2. A terminal unit

**Inputs.** Keep §1. Take a nonzero central object $x$ with $X=Fx$. Suppose there is a Lipschitz path $C(s):Xu\to uX$ of compatible crossings from $e_u^x$ to $C(1)$, with constant $L$ in operator norm. Suppose an isometry $i:1\to X$ satisfies
$$
                    C(1)(i\otimes1_u)=1_u\otimes i .               \tag{5}
$$
Use [PR73.1–2](noninvertible-twist.md#2-a-finite-path-criterion) for the open-word identities and the two-order estimate. On the genuine $x$ puncture of A1 use the sum $L_x$ of $T$, including its usual seam.

**Output PR83.2.** With the ordinary unit subtraction,
$$
      0\le \Lambda-\max\operatorname{spec}L_x
                          \le \frac{4d_X\|T\|L^2}{M-1}.             \tag{6}
$$
In particular a fixed positive multiple of a single simple central label gives the same bottom as that label. Condition (5) imposes no centrality on the rest of the terminal crossing.

**⟨1⟩1.** For any list $C_1,\ldots,C_M$ on the path take $W:Xu^M\to u^M X$ to be their successive crossing. On a normalised unit vector $f:1\to u^M$ put
$$
      g=(1_{\bar X}\otimes W)(R_X\otimes f)
                       \in\operatorname{Hom}(1,\bar X u^M X).
$$
Use §1 with seam $Z=X\bar X$ and crossing $(C_M\otimes1_{\bar X})(1_X\otimes(C_1^\natural)^*)$, moving the last $X$ of $g$ to the front by plain unit rotation. Then $\|g\|^2=d_X$. Unwrapped bond expectations on the normalised vector are those of PR73 (2).

**Proof.** The seam is compatible by §1 step 1. Closing the auxiliary $X$ with the initial cup gives the trace over $X$ of the open-word pairing in PR73.1 step 2 / ⟨2⟩1. Use unitarity and PR73.1 step 1 on the preceding crossings. The plain unit recut only reorders the word outside the tested bonds.

**⟨1⟩2.** In the coordinates $\bar X u^M X$, the recut $P_C$ in §1 turns $g$ into the vector of step 1 with $L_u^1 f$ and list $C_2,\ldots,C_M,C_M$.

**Proof.** Move strand one left through $\bar X$ by $(C_1^\natural)^*$, apply the plain first-to-last rotation, then move the last strand left through $X$ by $C_M$. These are exactly the two successive crossings and rotation of §1, after undoing the recut of step 1. The first move cancels $C_1$ by the zigzag in §1 step 1 / ⟨2⟩2. The remaining crossings act only on the other strands and their auxiliary $X$, so the rotation replaces $f$ by $L_u^1 f$. The last move appends $C_M$.

**⟨1⟩3.** For the path samples $C_j=C((j-1)/(M-1))$ the deficit on $g/\sqrt{d_X}$ is at most $4\|T\|L^2/(M-1)$ when $f$ is a unit top vector that is a fine-shift eigenvector.

**Proof.** Such $f$ exists by A1–A2 on the unit. By step 2 each wrapped expectation equals that of the corresponding unit bond, also for the reversed list, since the final two entries of the shifted list agree. For the other $M-1$ positions pair the forward and reverse expectations as in PR73.2 steps 1–2. Step 1 and (1) give precisely that estimate, so the sum of the two deficits is bounded as claimed. Each deficit is nonnegative by §1 applied separately to its own composite seam. Thus the same bound holds on the forward list.

**⟨1⟩4.** On the forward list the component selected by $i$ on the final $X$ has squared norm one before normalisation, reduces (2), and carries the ordinary $x$ ring.

> **⟨2⟩1.** The norm and reduction statements hold.
>
> **Proof.** Closing with the projection $ii^*$ on the final $X$ gives exactly the partial trace of PR73.1 step 3. Its calculation uses only (1) of PR73 and yields $\operatorname{Tr}_X(ii^*)=1$. The last-leg projection commutes with the rotation in step 2 by (5) and unitarity, and with every unwrapped bond. Thus it reduces the sum.
>
> **⟨2⟩2.** The isometry $k\mapsto (1_{\bar X}\otimes k)R_X$ from $K_x$ onto $\operatorname{Hom}(1,\bar X u^M)$ intertwines the ordinary first-to-last bend and the reduced recut.
>
> **Proof.** The metric and surjectivity follow by (P) and the zigzag in A1. On the reduced component the recut is $L_u^1$ after $e^{\bar x}_u=(C_1^\natural)^*$ by PR73.1 step 1. In the first evaluation of $L_u^1$ use
> $$
> (r^*\otimes1_{\bar X})(1_u\otimes e_u^{\bar x})
>                =(1_{\bar X}\otimes r^*)((e^{\bar x}_u)^*\otimes1_u)
> $$
> by naturality at $r^*$. Then use $( (e^{\bar x}_u)^*\otimes1_X)(1_u\otimes R_X)=(1_{\bar X}\otimes e_u^x)(R_X\otimes1_u)$ by naturality at the central cup. The resulting formula is the bend $L_u^x$ of A1 followed by the stated isometry.
>
> **⟨2⟩QED.** Unwrapped words already intertwine by postcomposition. The recut identity supplies the wrapped bond.

**⟨1⟩QED.** The selected subspace inherits the upper bound of §1. The complementary deficit is also nonnegative. Divide the estimate in step 3 by the selected weight $1/d_X$ and apply Rayleigh's principle. A direct sum of copies intertwines the same bond sum copywise by A1. This gives (6).

**Scope.** The noncentral seams are finite comparison spaces. No extra physical punctures or interaction parameters enter the conclusion. A positive lower bound in (6) requires another argument.
