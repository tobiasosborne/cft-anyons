# Can we turn the trace with an arbitrary measurement still in it?

*18 December 2026. A52, by GPT-6.3 Astra. [Review record](reviews/turned-ring.md).*

**Question.** A measurement supported in a proper arc can be an arbitrary norm-one matrix in the word algebra. Its entries can have either sign. Can we still use the winding estimates of [A48](charged-heat.md)?

**Idea.** Read the same torus in the other direction. The trace with a measurement then pairs a strip containing the measurement with a strip containing no measurement. The latter retains a positive transfer matrix. Reflection bounds the former by a trace with two contractions, this time in the original direction.

## 1. Changing the direction of the trace

**Inputs.** Let $\mathcal C$ be a unitary fusion category with the duality and bend of [A1 §1](annulus-lattice.md). Let $z$ run over the simple objects of its centre, write $a_z=Fz$, $d_z=d_{a_z}$, $\mathbf d=(d_z)_z$ and $\mathcal D=\sum_{i\in\mathrm{Irr}\,\mathcal C}d_i^2$. Use [L6 §§1–2, items 2–5](tube-product.md), with cups $R_c:1\to\bar c c$ and $\bar R_c:1\to c\bar c$. In this section $F$ before an object denotes forgetting the crossing. Write $f_z(D)$ for the ordinary trace on $K_z(X)=\mathrm{Hom}(a_z,X)$ from reading an oriented, labelled torus diagram $D$ in the time direction, with the bend $L$ moving the first strand to last. The two cuts miss the coupons and their common point misses the diagram. Write $g_w(D)$ for the same evaluation with the cycles changed by a fixed orientation-preserving quarter turn, using space as the new time. Take straight cuts in the respective product coordinates. Coupons are arbitrary morphisms and can be bent using the specified duals.

**Output A52.1.** There is an invertible matrix $C$ depending only on the category and convention such that, for every such $D$,
$$
                   g(D)=C f(D),\qquad C\mathbf d=\mathcal D\,e_1,       \tag{1}
$$
where $e_1$ is the unit coordinate vector. In particular $f_z-d_z f_1$ is a fixed linear combination of the $g_w$ for $w\ne1$.

**⟨1⟩1.** In either direction the trace is invariant under moving the cuts, isotopy and local planar equality. The adjoint of the operator of a band is obtained by reflection reversing its time, taking adjoints of its coupons.

**Proof.** Use [A47.1 ⟨1⟩2–3](torus-words.md). For general labels orient the intersection word in increasing time, taking duals on downward legs. The rectangular identity there uses (T) of A1 for arbitrary objects, including at a change of orientation by a cup. The same proof with $R_X,\bar R_X$ and their adjoints at the extrema applies without the special vertices of A47.1 ⟨1⟩1. In a band with unchanged end cuts, postcomposition takes adjoints to adjoints by the trace inner product. A cut passage is unitary by A1 item 1 and is reversed in the reflection. Compose these elementary rows in reverse order.

**⟨1⟩2.** On cutting open in both directions, the trace $f_z$ is the ordinary matrix trace of the tube action $\rho_z$ of L6.

> **⟨2⟩1.** Use $X$ for the word at the time cut and $c$ for the bundle returning from left to right at the spatial cut. The remaining disk is a morphism $t:X c\to c X$. Its time action on $k:a_z\to X$ is
> $$
>             B_z k=\mathrm{ptr}^L_c\big(t(k\otimes1_c)e_c^*\big),
> $$
> with $e=e^z$ and $\mathrm{ptr}^L_c$ tracing the first strand.
>
> **Proof.** Bend the two side boundaries to the bottom right and top left, preserving their orders. For the closure first form $\bar R_c\otimes k$, apply $L_c$ to its first leg, apply $1_{\bar c}\otimes t$ and cap the first two outputs by $R_c^*$. This recreates the side return by the zigzags. The bend gives $(1_{\bar c}\otimes k\otimes1_c)(e_{\bar c}\otimes1_c)(1_{a_z}\otimes R_c)$. Replace the last two factors by $(1_{\bar c}\otimes e_c^*)(R_c\otimes1_{a_z})$ using naturality at $R_c$ and multiplicativity. This is the displayed trace.
>
> **⟨2⟩2.** The algebraic transpose of $B_z$ on $\mathrm{Hom}(X,a_z)$ is $\rho_z([t])$.
>
> **Proof.** Pair $k$ with $\psi:X\to a_z$ by $\mathrm{Tr}_{a_z}(\psi k)$, a nondegenerate pairing by positivity. By (P) and cyclicity in A1,
> $$
> \mathrm{Tr}_{a_z}(\psi B_z k)
> =\mathrm{Tr}_{a_z c}\big(e_c^*(1_c\otimes\psi)t(k\otimes1_c)\big)
> =\mathrm{Tr}_{a_z}\big(\rho_z([t])\psi\,k\big).
> $$
> The final expression pairs the output $\rho_z([t])\psi$ with $k$ by L6 item 2.
>
> **⟨2⟩QED.** The ordinary linear traces of transposes agree, including for a zero space.

**⟨1⟩3.** Every $g_w$ is a fixed linear combination of the $f_z$.

> **⟨2⟩1.** It suffices to work on the diagonal corners of the tube algebra on all simple seams.
>
> **Proof.** Resolve both cut words by isometric decompositions into simples on their return lines. In each term the inclusion and projection can be absorbed at opposite sides of the disk by step ⟨1⟩1. For the side word this is $[t]$ of L6. Both evaluations respect these linear identities. Thus each is determined by the closures of $t:i c\to c i$ for simple $i,c$.
>
> **⟨2⟩2.** Extending $g_w$ by zero on the off-diagonal corners gives a trace on the tube algebra.
>
> **Proof.** For tubes from $i$ to $j$ and back, close the two coupons with their two separate side returns. In one order resolving the parallel side returns gives exactly the product of L6 item 3, by inserting the resolution on their tensor product. Changing the cut between the coupons gives the other product. These are the same closed diagram by step ⟨1⟩1, also when read in the turned direction. For all other corner pairs both extended functionals of the products vanish.
>
> **⟨2⟩3.** The $f_z$ form a basis for these trace functionals.
>
> **Proof.** Step ⟨1⟩2 and L6 item 5 identify them with the ordinary traces on the separate full matrix blocks. Every block occurs since $a_z$ contains some simple. In a matrix algebra a trace kills off-diagonal matrix units and takes one common value on diagonal ones, by cyclicity.
>
> **⟨2⟩QED.** Apply ⟨2⟩3 to ⟨2⟩2, then ⟨2⟩1.

**⟨1⟩4.** The matrix in step 3 is invertible and has the asserted value on $\mathbf d$.

**Proof.** Exchanging the two readings gives a reverse linear map by the same steps. Both lists are independent on closed diagrams by step 3, so the maps are inverses. Take the formal sum of single vertical circles labelled by $i$ with coefficients $d_i$. Its time trace is $\sum_i d_i\dim\mathrm{Hom}(a_z,i)=d_z$. Turned, it is the closure at seam $1$ of $\sum_i d_i 1_i$ in the notation of L6 item 5. Reversing all circle orientations leaves the sum unchanged. That element is $\mathcal D$ times the unit-puncture matrix unit by the formula there. Its trace vector is $\mathcal D e_1$.

**⟨1⟩QED.** Steps 3–4 give (1). The unit column of $C^{-1}$ is $\mathbf d/\mathcal D$, so its contribution cancels in $f_z-d_zf_1$.

## 2. A positive transfer in the other direction

**Inputs.** Use [A47 §§1–2](torus-words.md) on $Y=u\bar u$, $d=d_u>1$, $Q=d^2$, $\mathcal C=\langle Y\rangle$. Write $\mu,\eta$ for its normalised multiplication and unit, so $\eta^*\eta=Q$, and $P=\mu^*\mu$ on $YY$. Use the A1 translates on each puncture, with $U_o=\eta\eta^*/d$ on a cell and $U_e=dP$ on a pair. For integers $l,M\ge3$ and $h>0$ form
$$
 B_{z,l}=\left[\prod_{j=1}^l(1+h U_{e,j})\prod_{j=1}^l(1+h U_{o,j})\right]^M.
$$
Write $f_z^l(A)$ for $\operatorname{Tr}(B_{z,l} A)$ with a single word coupon on consecutive cells, extended by identities. Let $g^l(A)=C f^l(A)$, with rightward spatial time. Suppress $M,h$ from these symbols and write $f_z^l,g_w^l$ without arguments for the identity insertion.

**Output A52.2.** Define on $K_w(Y^M)$, with the product of one-cell maps acting by postcomposition,
$$
 H=\eta\eta^*+hd\,1_Y,\qquad
 R_w=(H^{1/2})^{\otimes M}
           \left[\prod_{j=1}^M((h/d)1+P_j)\right](H^{1/2})^{\otimes M}.
$$
Then $R_w$ is positive, $g_w^l=\operatorname{Tr} R_w^l$. For $l=a+b$, $a,b\ge2$ and $A\in\mathrm{End}(Y^a)$,
$$
                 |g_w^l(A)|^2
             \ \le\ g_w^{2a}(A\otimes A^{\rm r})\,g_w^{2b},            \tag{2}
$$
where the reflected word coupon $A^{\rm r}=(A^*)^\vee$ uses the canonical self-duality in reverse order and has norm $\|A\|$. Both factors on the right are real nonnegative.

**⟨1⟩1.** The torus for $B_{z,l}$ is a square grid on $l$ columns and $M$ rows. Every vertex is the cyclic four-leg vertex of A47.1. Horizontal edges carry $H$ and vertical edges carry $V=1_Y+(h/d)\eta\eta^*$.

> **⟨2⟩1.** In a horizontal row an edge with $1_Y$ connects its two vertices. With $\eta\eta^*$ it is absent.
>
> **Proof.** The two leaves of an absent edge prune by the unit identities in A47.1 ⟨1⟩1. The connected pair of trivalent vertices gives $P$ by the Frobenius relation there. Several incident bridges can be placed in order along the original line. Their resolutions in a vertex disk all agree by A47.2 ⟨1⟩1. This also handles a row with every link present since the resolution is local at each vertex. Across a seam use A47.1 ⟨1⟩2.
>
> **⟨2⟩2.** The factors on a row are precisely those in $B_{z,l}$.
>
> **Proof.** The coefficients of absence and presence on a horizontal edge are $1,hd$. The resulting factor is $1+hdP$. On a vertical edge the factor is $V=1+hU_o$. Take the time cut just before a vertical layer and put any insertion there.
>
> **⟨2⟩QED.** Contract all rows, with the same marked axes as in §1.

**⟨1⟩2.** The unmarked column from one horizontal edge midpoint to the next has operator $R_w\ge0$ in the new time direction.

**Proof.** Split each $H$ into two positive square roots. The rotated four-leg vertex is the same by A47.1 ⟨1⟩1. The new transverse edges are $V$, with coefficients $h/d,1$ for absence and presence. Step 1 in these coordinates gives the formula for $R_w$. The $P_j$ commute since on unwrapped words they act on disjoint fine pairs, including for adjacent cells by associativity. For any two of them choose a cut avoiding both bonds and use A1. Thus the middle product is positive. Taking the trace yields $g_w^l$ by §1.

**⟨1⟩3.** If the first $a$ columns include the insertion and have turned operator $S_w(A)$ between midpoint cuts, then
$$
              g_w^l(A)=\operatorname{Tr}(R_w^b S_w(A)),\qquad
              g_w^{2a}(A\otimes A^{\rm r})
                           =\operatorname{Tr}(S_w(A)^* S_w(A)).
$$

**Proof.** Use step 2 for the remaining columns. For the second trace glue the inserted strip to its reflection in the midpoint cut by §1 step 1. The reflected vertices are unchanged by the cyclic reading and adjoints of A47.1. The links are unchanged since the straight strand and the pair of leaves are both reflection invariant, including in $H^{1/2}$ by spectral calculus. In the original coordinates the reflection preserves the time of insertion and reverses the order of its legs. Turning the adjoint back gives the transpose of the adjoint, using (T) of A1 with the nested cups. This is isometric since the dual functor is unitary. Choose the turned spatial seam away from the band of the insertion, so the reflected coupon lies at the very same time as the first one.

**⟨1⟩QED.** Apply Hilbert–Schmidt Cauchy–Schwarz to step 3 and use $\operatorname{Tr}(R_w^{2b})=g_w^{2b}$ from step 2. Both lengths use the same $M,h$ as the original grid.

**Scope.** The rotation relates finite labelled diagrams. It requires no modular transformation law for a continuum partition function. It uses no sign hypothesis on the measurement.
