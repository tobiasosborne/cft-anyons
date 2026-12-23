# Do the second-edition repairs close the charged-window and half-gap proofs?

Cross-model recheck of all changes from the signed first edition of PR164 and PR165. The mathematical outputs are accepted in the scopes below. The guide still needs the scope corrections in W2. The hypotheses of the half-gap theorem remain supplied, and the PR151 existence target remains open.

## Editions verified before and after reading

| File | SHA-256 before reading | SHA-256 after reading |
| --- | --- | --- |
| [Guide](../../../reconstruction/charged-windows/README.md) | ba2e82a8a1f79359a4c89b1c0df2ca68968b4d3e898a469d11ba6471d5a0cfe7 | ba2e82a8a1f79359a4c89b1c0df2ca68968b4d3e898a469d11ba6471d5a0cfe7 |
| [PR164](../../../reconstruction/charged-windows/light.md) | 7fc27994db4ba7c1a9bb8afa6253770149037e5a15d50d696391adb97a53e9b2 | 7fc27994db4ba7c1a9bb8afa6253770149037e5a15d50d696391adb97a53e9b2 |
| [PR165](../../../reconstruction/charged-windows/gap.md) | a3f1ac465b675360b8d346257f3049457b2b89fa8da42539f51281944d6cf1b0 | a3f1ac465b675360b8d346257f3049457b2b89fa8da42539f51281944d6cf1b0 |

I used unified diffs against the three supplied first-edition copies. Those copies matched the hashes of the signed [first review](review-sol.md) in guide, PR164 and PR165 order.

| First-edition file | SHA-256 |
| --- | --- |
| README.md | 89d1cd40949d403eede0af572bcca31e30333f439e726dc230a5043aef23d247 |
| light.md | 0e103d5ea1a460b3e7e22d441418d58e468025ecf54d831d443d68dcc7880ef7 |
| gap.md | 360096b9662c43409bcafef4b44b5eaf75185706930e9e9ed321f4d4e6ecaf82 |
| review-sol.md | 3bc5496298ff55107a995c7f82a213ffeb27902464051c6fb2b7c4dc70821041 |

The light diff changes L2, one sentence of T1.1, L3, the generator reference and formula (5) in T3, and one sentence of T5. T4 and T4.1 are byte-identical to their signed versions. The gap diff changes the finite-size notation, G1, G1.1, G2, G3, G4, G6, G7 and the inaccessible-charge paragraph. G5, G5.1, G8 and G9 are byte-identical as outputs and proofs. I checked their applications of the amended statements.

## Disposition of R1–R8

| Finding | Disposition | Check |
| --- | --- | --- |
| R1 | Resolved | L2(iii) and L2 ⟨1⟩4, ⟨2⟩1–3, identify each puncture list and the common shift along the already extracted subsequence. T1.1 ⟨1⟩1 and T5 ⟨1⟩2 use only that identification. |
| R2 | Resolved | L3 Convention, (3), ⟨1⟩1–4 specify the marked cycles, order, matrix direction and common drift sign. The altered parts of T3 ⟨1⟩1 and (5) and the existing call in ⟨1⟩7 ⟨2⟩1 are consistent. |
| R3 | Resolved | G1 ⟨1⟩1–4 and G1.1 ⟨1⟩1–3 give the typed fold and both diagonals. G2 Output and ⟨1⟩2–3 use $n,2a,2b\in\mathcal N$ for the bound. All applications meet this range. |
| R4 | Resolved | G3 ⟨1⟩1 deals with $j=0$ before dividing by $2j$. G3 ⟨1⟩6 ⟨2⟩2 takes $\tau n_1\ge1$. |
| R5 | Resolved | G4 ⟨1⟩3 and ⟨1⟩9 compress for support calculations. G4 ⟨1⟩5 proves independence of bounded representatives and then takes the actual polar factor for (4). G4 ⟨1⟩7–8 separate the Hom-space adjoints from the categorical adjoint and establish the Frobenius splitting. |
| R6 | Resolved | G6(iv) and ⟨1⟩3–5 keep the target projection in the general argument. G6(i) supplies the extra hypothesis for $\zeta$, and G7 ⟨1⟩5 supplies it for each component it uses. W1 makes the full-turn notation explicit on a reducible input. |
| R7 | Resolved | G7 ⟨1⟩3 identifies the cup scalar. G7 ⟨1⟩4 extracts both generating columns and compressed action coefficients without changing $A$. G7 ⟨1⟩5 obtains the right-module monodromy identity after (iv). |
| R8 | Partially resolved, wording only | The guide adds the heat horizon, neutral simplicity, simultaneous witnesses, projection, component caveat and compactness scope. Its finite-size and localisation rows still need the restrictions in W2. |

## Requested checks

### 1. Marked torus and modular signs

In L3 ⟨1⟩2 ⟨2⟩1, applying $B$ and then $B'$ multiplies the column basis by $BB'$, and multiplies the trace vector by $M_{B'}M_B$. Thus the action is an antirepresentation. The two opposite quarter turns exchange $C$ and $C^{-1}$ and the shear can carry either sign before comparison. The modular relation in the opposite order uses $(\Theta\mathsf S^{-1})^3$, which is conjugate to $(\mathsf S^{-1}\Theta)^3$ by $\Theta$. Its required value $\mathsf S^{-2}$ commutes with $\Theta$, so the displayed order in ⟨2⟩3 is valid as well. If the differing sign is the shear sign, first apply the simultaneous sign reversal $\operatorname{diag}(1,-1)$ on the group to reduce to the case with only $\mathsf S$ reversed. Then $\mathsf S^{-1}=\mathsf C\mathsf S$ and the cube in the relation is $\mathsf C^3\mathsf C=1$, while $\mathsf S^{-2}=\mathsf C$. This gives $\mathsf C=1$. Inversion and the simultaneous sign reversal both preserve the principal congruence subgroup of the canonical linear centre representation, so the kernel implication in ⟨2⟩4 is unchanged. [Ng–Schauenburg, (5.1) and Theorem 6.7](https://arxiv.org/pdf/0806.2493v3#page=29)

In L3 ⟨1⟩3, $\det B_\epsilon=ak-bl=1$. With the stated $e_1,e_2$, the new columns are $(0,bm)$ and $(-n/b,-\epsilon km)$. In the coordinates $(y,-x)$ they become $(bm,0)$ and $(-\epsilon km,n/b)$. Thus the rotation is $-km$ with the original drift convention. The readout in the new basis equals $M_{B_\epsilon}$ times the old readout. Solving for the old readout gives $M_{B_\epsilon^{-1}}$, the matrix actually used in (3). Positivity of $b$ follows from $n/b\in\mathcal N$. Both readout sizes are in $\mathcal N$. Cell shifts preserve both checkerboard layers, so the cyclicity step also holds with the skew insertion.

In T3 (5) the phases follow from the insertions $U^{an/b}$ and $U^{-km}$ with no extra sign on either phase. In T3 ⟨1⟩7 ⟨2⟩1 the changes of $a,k,l$ are multiples of $N$. The entries of $B_\epsilon$ are therefore constant modulo $N$, as are the entries of its inverse, by determinant one. This is the matrix-independence needed for the character comparison. T4 ⟨1⟩2 uses the categorical generator relations on an invariant span. It does not import the local skew-torus formula or the congruence theorem as an assumption on closed data.

### 2. Frobenius identities in G4 ⟨1⟩8

**Inputs.** G4 ⟨1⟩5 and ⟨1⟩7, A1 §1 standard duals and the trace form on $\operatorname{Hom}(W,A)$. **Output.** The cap, pairing identity and Frobenius formulas in G4 ⟨1⟩8 ⟨2⟩1–3.

**⟨1⟩1.** $B=\bar R_A^*(1_A\otimes\jmath^{-1})$, and $B,B^*$ satisfy both zigzags.

**Proof.** Naturality of $J$ under conjugation of the source identifies it with $X\mapsto\jmath\bar X$, and its antiunitarity on simple coefficient spaces gives $\jmath^*\jmath=1$. The isometric resolutions of $A$ show that $\jmath$ is onto, and $J^2=1$ gives $\jmath\bar\jmath=1$ in the pivotal identification. For $X,Y:p\to A$, the pairing $B(Y\otimes JX)\bar R_p$ is $b'(X,Y)=\operatorname{Tr}_p(X^*Y)$, which is also $\bar R_A^*(Y\otimes\bar X)\bar R_p$ by (T). These cup tests span the unit channels of $A\otimes\bar A$. The two transported standard cups $(1_A\otimes\jmath)\bar R_A$ and $(\jmath\otimes1_A)R_A$ coincide by $\jmath\bar\jmath=1$ and (T), so the two zigzags follow.

**⟨1⟩2.** $B_2(1_{A^{\otimes2}}\otimes m^*)=B(m\otimes1_A)$.

**Proof.** Nested cups give $B_2=B(1\otimes B\otimes1)$ paired with the conjugation $J_2$ reversing the two factors. The identity $J(mU)=mJ_2U$ follows by testing on tensor products of constituent inclusions and precomposing with central maps into their tensor products. In categorical terms it is $\jmath\bar m=m\jmath_2$ for the unitary implementing $J_2$. Taking adjoints and moving the unitaries gives $\jmath_2\overline{m^*}=m^*\jmath$. Hence for $U:W\to A^{\otimes2}$ and $Z:W\to A$ the two cap tests are $\langle Z,mU\rangle$ and $\langle m^*Z,U\rangle$, which agree. Taking $W$ simple suffices, since the maps $(U\otimes JZ)\bar R_W$ span the unit channels of $A^{\otimes3}$.

**⟨1⟩3.** Both displayed Frobenius formulas equal $m^*$ and give the bimodule property.

**Proof.** Pair $(1\otimes m)(B^*\otimes1)$ in the last two factors of $B_2$. The inner pairing contracts against the first leg of $B^*$ by the zigzag, leaving $B(1\otimes m)$. Pair $(m\otimes1)(1\otimes B^*)$ in the same position. Move the multiplication inside the inner pairing from the two right inputs to the two left inputs by $B(1\otimes m)=B(m\otimes1)$, then apply the same zigzag. Both mates are $B(m\otimes1)$ by associativity. The nondegenerate pairing $B_2$ determines the original maps, so ⟨1⟩2 gives equality with $m^*$. The first formula is right-linear and the second is left-linear by associativity.

**⟨1⟩4. QED.** Steps ⟨1⟩1–3 verify G4 ⟨1⟩8 ⟨2⟩1–3. The last part of the proof uses the regular bimodule map $mm^*$, which is determined by its scalar value on the unit. Positivity and $m\ne0$ give a nonzero scalar and hence the indicated bimodule splitting.

### 3. Typed right-multiplication comparison in G4 ⟨1⟩7

The domain of $R_{X,W}$ is $\operatorname{Hom}(W,A)$ and its range is $\operatorname{Hom}(W\otimes p,A)$. The adjoint closes the final $p\bar p$ pair using $\bar R_p$. With the trace convention antilinear in the first entry, $b'(Z,R_{X,W}Y)=b'(R_{X,W}^\dagger Z,Y)$ is the correct order. The cup inside $J(R_{X,W}^\dagger Z)$ is the conjugate of the same standard cup with the factors reversed. This combines with $\bar R_W$ to give $\bar R_{W\otimes p}$ in the other pairing. The resulting $R_{X,W}^\dagger R_{X,W}$ is $b'(X,X)$ times the identity because $(X\circ JX)\bar R_p$ is a scalar times the unit.

The polar-factor calculation in ⟨1⟩5 proves (4) for the actual unit $X$ independently of the representatives used to define $m$. In ⟨1⟩7 ⟨2⟩2 polarisation of the isometry of $R_{X,W}$ is on that Hom space. The endomorphism $y$ postcomposes and its upper and lower bounds do not depend on $W$. Decompose $W$ by isometries to see that these are the bounds on the finitely many simple-source blocks. Pulling the bounds back from $W=p^{\otimes k}$ one factor at a time gives $\beta\,b'(X,X)^k\le y\le\beta' b'(X,X)^k$ on the nonzero unit-source space. This forces $b'(X,X)=1$ and the polarisation in ⟨2⟩4 is valid. These are inequalities on Hom spaces, so this argument does not require the stronger categorical identity involving $y\otimes1_p$.

### 4. Projected continuation in G6 and naturality in G7

**Inputs.** G6(i), (iv) and ⟨1⟩3–5, A1 items 2–4, L1, and G5(i)–(ii) for the G7 application. **Output.** The continuation and full turn for fixed reducible or simple background charge, and the range hypotheses in the cited applications.

**⟨1⟩1.** The short-window sample indices work even for the first integer $s>j$.

**Proof.** For large $i$, $M$ is bounded, $j=\lfloor\alpha n\rfloor$ and $\delta=\lfloor j/M\rfloor\ge1$ with $M\delta\le j$. For the least $\mu\ge0$ in G6 ⟨1⟩3 ⟨2⟩2, the first node $s-(\mu+1)\delta$ is in $(j-\delta,j]$. For $\mu=0$ the lower inequality is from $s>j$. For $\mu>0$ it is from minimality at the previous value. The last node is greater than $j-M\delta\ge0$ and all are integers. Also $\delta\ge j/(2M)$ eventually, so $\mu\le n/\delta$ is uniformly bounded at fixed positive $\alpha$. Replacing $\eta$ by $\Pi\eta$ gives a uniform $o(1)$ remainder, and the same L1 estimate applies to the exact exponential sum. For fixed reducible $r$, the source and output cluster dimensions are still bounded because they are finite sums with fixed central multiplicities.

**⟨1⟩2.** The monodromy identity at $s=n$ holds on a reducible background as a source identity.

**Proof.** By (5), $\omega^n=1$, and the naturality of the insertion in both charges,
$$
 O_X^n\eta=(O_X\eta)\circ(\theta_p^{-1}\otimes\theta_r^{-1})\circ\theta_{p\otimes r}.
$$
Here $U^{-n}$ precomposes with the corresponding inverse twists by A1 item 4. The balancing identity simplifies the source map to $c_{r,p}c_{p,r}$. Precomposition with this central map commutes with $T$ and $\Pi$. Continuation from ⟨1⟩1 at $s=n$ gives the projected equality.

**⟨1⟩3.** Each application removes the output projection only where the range condition holds.

**Proof.** For $\zeta$ we have $\Pi\zeta=\zeta$, and G6(i) gives both the short-range equality and $\Pi O_X\zeta\approx O_X\zeta$ by taking $s=0$. In G7 put $\eta=O_X\zeta$. It is bounded and vacuum-like by G5(i), and G5(ii), first on $\zeta$ and then on $\eta$, makes both $\eta$ and $O_{X'}\eta$ quasieigenvectors of $\hat T^n$ at $e^{-e}$. The finite limit level is isolated, so both range conditions follow. The short-rotation relation in G7 ⟨1⟩5 uses G5 on the recut $\zeta$, G7 ⟨1⟩1 for the ground product and G6(i) for the projected insertion. For $\iota:t\to p\otimes r$ central, $O_{X'}^s(\eta\iota)=(O_{X'}^s\eta)(1_{p'}\otimes\iota)$ by (5), A1 covariance and the definition of the unshifted insertion. The same precomposition commutes with $\Pi$. These bounded precompositions preserve all estimates and the spectral conditions, and resolve the reducible puncture into the required simple components.

**⟨1⟩4. QED.** Steps ⟨1⟩1–3 give the uniform projected comparison for general $\eta$, the projected double braiding and the unprojected applications to $\zeta$ and the module vectors. The factor involving both twists in ⟨1⟩2 is a tensor product of source maps.

### 5. Cup scalar and local-module action in G7

In G7 ⟨1⟩3 set $R_p^*c_{p,\bar p}=s\,\bar R_p^*$, which is possible by simplicity in the centre. Compose $(R_p^*c_{p,\bar p}\otimes1_p)(1_p\otimes R_p)$ and use A1 item 4 and the zigzag to obtain $s=\theta_p^{-1}$. Since the braiding is unitary and both standard cups have squared norm $d_p$, $c_{p,\bar p}\bar R_p=sR_p$. The coefficient of $X\circ JX$ closed with $\bar R_p$ is $b'(X,X)$, while that of $JX\circ X$ closed with $R_p$ is $b(X,X)$. Both equal 1 by G4 ⟨1⟩7 for a unit vector. Therefore the braided product relation forces the twist to be one.

G7 ⟨1⟩4 keeps the already extracted product coefficients of $A$. The finite cluster and its finitely many central insertion channels give bounded arrays. The extracted columns define the subspace, and the additional matrix coefficients of $\Pi O_{X_a}\Pi$ make the action well defined on it. The generator with $X=h$ and $\iota=1_r$ gives the nonzero limit of $\zeta$ by the overlap bound. G5(ii) on $\zeta$ gives stability of the generated span, and on $O_X\zeta$ it gives compatibility of the action with $m$. Natural precomposition gives the same on the simple constituents. This is a left module built from the given accessible vectors, without assuming the converse accessibility statement.

**Inputs.** G7 ⟨1⟩3–5, $m c_{A,A}=m$, and DMNO Definition 3.12 and (19). **Output.** The induced right action of G7 is a local right action in the convention of the dimension theorem.

**⟨1⟩1.** $\rho=\lambda c_{M,A}$ is a right action.

**Proof.** Naturality at the unit gives its unit law. For multiplication, naturality at $\lambda$ and the hexagon give
$$
 \rho(\rho\otimes1_A)
 =\lambda(1_A\otimes\lambda)(c_{A,A}\otimes1_M)
 (1_A\otimes c_{M,A})(c_{M,A}\otimes1_A).
$$
Left associativity and commutativity replace the first three factors through $(c_{A,A}\otimes1_M)$ by $\lambda(m\otimes1_M)$. The remaining two factors give $c_{M,A\otimes A}$, so naturality at $m$ gives $\rho(1_M\otimes m)$.

**⟨1⟩2. QED.** Compose the left monodromy identity $\lambda c_{M,A}c_{A,M}=\lambda$ on the right with $c_{M,A}$. This gives $\rho c_{A,M}c_{M,A}=\rho$, the condition of (19). [DMNO, Definition 3.12 and (19)](https://arxiv.org/pdf/1009.2117v2#page=11)

### 6. Downstream hypotheses and finite-size ranges

- **G1–G2.** In G1 ⟨1⟩1 the cap and cup remaining after sliding $g^\vee$ across $\bar R_{c_0}$ match the inverse quarter turn. In ⟨1⟩2 the internal bonds of $B_a^{\rm int}$ avoid the two boundary strands, and bending the other arc transposes the half coupons and the entire order of composition. The two-layer factors then have precisely the displayed order in $K_a^{(1)}$. In ⟨1⟩3 the cup transforms the inverse half-braiding on $c_0$ to the forward one on $\bar c_0$, and multiplicativity handles nesting in ⟨1⟩4. In G1.1 ⟨1⟩2 the $w$ crossing happens before the $\bar w$ crossing. The displayed cup move puts the latter on the target as $(e^w_{\bar c})^*$ and preserves the former on the source. G2 can therefore use a single positive map on $V_a\oplus F(w)V_b$. The spectral bound is only applied at admissible sizes.
- **G3–G5.1.** At the $n$-ring comparison in G3, $2a=n+2j$ and $2b=n-2j$ are even and at least $7n/8\ge28$. For the positive ground vector of size $2a$ in G3 ⟨1⟩3 both doubled arcs are also of size $2a$. For G4 and G5 the balanced cut has $n=2a=2b$, even and eventually at least four. Thus all uses of G2, including its positive block map in G5 ⟨1⟩2, meet the range. Neither the size $2b$ nor a larger interval of sizes is required for the neutral gap. G5 uses the new G1.1 diagonal identification in the same way it used the earlier consequence of G1. G5.1 depends only on A1 and is unaffected.
- **G6–G9.** The finite level count is for fixed categorical input and charges. The fixed $\alpha$ in G7 ⟨1⟩1 can be chosen small enough for its basis approximation and then held fixed in G6. Each accessible charge in G8 comes from G3(iii) independently of $A$ or of any local module. The further module extractions do not change the original $A$. The local modules of the resulting connected étale $A$ satisfy exactly the hypotheses needed by G8's dimension count. G9(i) obtains (H1) from all-even heat and (H2)–(H3) from the eventual bounds. G9(ii) fixes the same $u$ and uses nonzero transfers at each member and size, a common $n_0$, and one witness for all inequalities through each horizon. The closed finite-window intersection has a common point, to which (i) applies. VR5 then gives the strict ratio on each doubling orbit.
- **T1.1–T5.** L2(iii) at rounded multiples of $q$ transports the single bottom level in $p$ for T1.1. T2 uses T1 alone and was unchanged. For T3 the amended L3 preserves the same input sizes, two phases and residue dependence; T1.1 is still used with the same $q_*$. T4 applies the generator relations to the surviving span and uses VR5(d) after restricting to an orbit. T4.1 uses L2 analyticity at fixed second aspect for the compact family with a common heat bound, then T2 at $H=2n$. T5 ⟨1⟩2 uses L2(iii) at $n_i+2$ to identify counts in each puncture across adjacent even sizes. No downstream proof depends on the order of tied levels from different labels.

## Remaining wording findings

No new substantive obstruction or missing hypothesis in a proof output was found. The following textual changes make the written scope precise.

**W1 — wording.** G6 ⟨1⟩4 uses scalar notation for the twist factors even when $r$ is reducible. Replace the first equality of its display by
$$
 O_X^n\eta=(O_X\eta)\circ(\theta_p^{-1}\otimes\theta_r^{-1})\circ\theta_{p\otimes r}.
$$
The second equality is then the balancing identity of check 4 ⟨1⟩2. This changes neither the statement nor the proof hypotheses.

**W2 — wording, required for the guide.** The G1/G1.1/G2 row still says “exact at every size,” while G2's combinatorial spectral statement is passed from VR0 only when $n,2a,2b\in\mathcal N$. Replace its kind cell by “G1 and G1.1 are diagram identities. G2 is exact when $n,2a,2b\in\mathcal N$.” Replace the G3 row statement by “A contraction gives the localisation error $2\delta(\alpha,\eta)$ in (ii). Under (iii) a low level has a fixed overlap with such an insertion. The arc is balanced if $j=0$ and shorter than half if $j>0$.” This keeps the quantitative distinction between an approximation at a fixed positive margin and exact creation. In the first answer and the T2 row write “at infinitely many horizons $H$ one member has the same heat bound through $2H$ and a level $\le L$ for each requested charge at some $s_p\in[\omega H,H/2]\cap q\mathbb Z$.” It is this range, simultaneity and common bound that compactness uses. In the T1 row qualify the windows and output sizes by the same $q\mathbb Z$, starting at $n\ge n_0(q)$. The guide's statement that PR151's existence target stays open is correct.

## Verdict by output

All verdicts below apply to the exact second-edition hashes in the first table. “Carried” means that the first-edition acceptance as stated survives, including when its inputs are now printed with the accepted repair. G1.1 was previously checked as G1's consequences.

| Output | Second-edition verdict | Scope and first-edition disposition |
| --- | --- | --- |
| L0 | Accepted as stated | All-even turned data and the stated heat horizon. Carried unchanged. |
| L1 | Accepted as stated | Positive term count, repeated or padded nodes allowed, sharpened constant for $\mu\le4N$. Carried unchanged. |
| L2 | Accepted as stated | Common spectral extraction and analytic slices. Uniqueness at asymptotically equal circumferences is puncturewise. R1 is integrated. |
| L3 | Accepted as stated | Categorical marked-basis action and the exact local skew trace with (3), modulo the order of the twist. R2 is integrated. |
| T1 | Accepted as stated | Linear bound on the same arithmetic progression through half the heat horizon after one expensive window. Carried unchanged. |
| T1.1 | Accepted as stated | Light or linearly confined at all even sizes with infinite-horizon heat. Carried with the puncturewise citation checked. |
| T2 | Accepted as stated | One member from simultaneous per-horizon witnesses, with the explicit failure alternative. Carried unchanged. |
| T3 | Accepted as stated | Nonconfined nontrivial-twist label forces the CF3 floor for one local rule. Carried with the rewritten skew matrix checked. |
| T4 | Accepted as stated | For closed data, the stated confinement gives the turn-invariant limit vectors and failure of VR5 on each orbit. Carried unchanged. |
| T4.1 | Accepted as stated | A compact continuous family with common heat and infinitely many fixed-aspect ratio witnesses gives a light nontrivial-twist charge in one member. The floor requires local data. Carried unchanged. |
| T5 | Accepted as stated | Connected family with common heat and neutral gap and the two-value hypothesis on its confined locus. Carried with the puncturewise citation checked. |
| G1 | Accepted as stated | Exact folded diagram on the stated two-layer word. R3 is integrated. |
| G1.1 | Accepted as stated | Isometric neutral and charged diagonal identifications on the doubled arcs. Former G1 consequence made explicit. |
| G2 | Accepted as stated | Two-space inequality and spectral bound at $n,2a,2b\in\mathcal N$. R3 is integrated. |
| G3 | Accepted as stated | Localisation bounds at balanced and imbalanced cuts with the same constants and the stipulated thresholds. R4 is integrated. |
| G4 | Accepted as stated | Subsequential connected separable $C^*$-Frobenius algebra and two-sided bounded representatives under (H1), (H2). R5 is integrated. |
| G5 | Accepted as stated | Vacuum-like class, its transfer and multiplication estimates and the bounded-insertion uniformity. Carried unchanged. |
| G5.1 | Accepted as stated | Exact recut, shifted insertion and half-turn seam identities. Carried unchanged. |
| G6 | Accepted as stated | (i)–(iii) for $\zeta$. The general extension (iv) keeps the output projected unless its range hypothesis is verified. R6 is integrated. W1 only expands the source-map notation. |
| G7 | Accepted as stated | Commutativity, trivial twist and the necessary local-module condition for accessible charges. R7 is integrated. |
| G8 | Accepted as stated | Uniform joint gap for one rule at a tested size under (H1), (H2), (H3) with the strict positive margin. Carried unchanged after checking the revised inputs. |
| G9 | Accepted as stated | The one-rule and compact-family sufficient conditions for VR5 on every doubling orbit. Carried unchanged after checking the revised inputs. |
| README guide | Scope corrections still required | The conditional conclusions and open PR151 status are accurate. The guide as a standalone scope summary is not accepted pending W2. |

I did not re-referee unchanged imported proofs, read the earlier same-model audit or other uncommitted studies, run tests, or use numerical or category-specific checks. Only this recheck file was written.


**Signed.** GPT-6.2 Sol, xhigh reasoning effort, 2026-12-23 11:58:33 UTC. The verdict applies to the three second-edition SHA-256 hashes in the first table.
