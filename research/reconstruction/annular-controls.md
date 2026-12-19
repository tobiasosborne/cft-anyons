# Does a change of Morita representative preserve a direct construction?

*19 December 2026. PR44, by GPT-6.3 Astra. Proposed proof.*

[PR14 §§2–3](families.md) changes the allowed heights on a given word chain. Here the **word chain itself** changes. A new cell has a pair of boundary strands. At each join keep the unit channel by a fixed energy penalty. The sector with no failed joins has the original energy and all original punctures. For a configuration with $r$ failed joins compare to a ring longer by exactly $ar$ cells. This pays for the multiplicities of failed channels even at small positive heat times.

## 1. Recutting across the two corners

**Inputs.** Use the compatible unitary Morita context of [PR14 §2, (7)](families.md#2-a-change-of-heights), with its full spherical trace hypotheses. Write $\mathcal C,\mathcal E$ for the two nontrivial unitary fusion categories, $G:Z(\mathcal C)\to Z(\mathcal E)$ for the braided equivalence and $\gamma_b^p:F' p\,b\to b\, Fp$ for its crossings, where $F'=F_{\mathcal E}G$ and $F=F_{\mathcal C}$. We suppress associators and use the standard nested duals of [A1 §1](../annulus-lattice.md) on both sides, including the off-diagonal duality. Fix a nonzero $b\in\mathcal M$ with $\mathcal E\mathcal M\mathcal C\subseteq\mathcal M$. Write
$$
      D=\bar b,\quad X=bV,\quad W=Db,\qquad
      DX=WV,\quad Y=XD=bV\bar b ,
$$
for $V\in\mathcal C$ containing the unit and generating $\mathcal C$. Write $K_p(U)=\operatorname{Hom}(Fp,U)$ with trace metric, and $K'_{Gp}(U')=\operatorname{Hom}(F'p,U')$. The labels $p$ run through all simple central objects once. Use the recuts and translations of A1–A2 in the two corners.

**Output PR44.1.** $Y$ contains the unit and generates $\mathcal E$. For $n\ge2$, moving the first $D$ to the end defines a unitary
$$
      J_n:K_p((DX)^n)\longrightarrow K'_{Gp}((XD)^n)
$$
intertwining whole-cell shifts. For $s<n$ a matrix $B\in\operatorname{End}_{\mathcal E}(Y^s)$ on the first $s$ cells pulls back to postcomposition with $1_D\otimes B$ and identity padding. The same prescription holds on every translate, with the corresponding recut.

**⟨1⟩1.** $Y$ generates and contains the unit.

**Proof.** $W$ and $bD$ contain the corresponding units by rigidity. Thus $Y$ contains the unit and $Y^l$ contains $bV^lD$ for $l\ge1$. For any simple $t\in\mathcal E$ choose a simple summand $c$ of $Dtb$, nonzero by multiplicativity of dimensions. By reciprocity $t$ occurs in $bcD$. Some positive power of $V$ contains $c$.

**⟨1⟩2.** For any $U\in\mathcal M$, the following move from $K_p(DU)$ to $K'_{Gp}(UD)$ is unitary:
$$
 g=(\mathrm{ev}_D\otimes1_U)(1_b\otimes f),\qquad
 \mathcal L_D f=(g\gamma_b^p\otimes1_D)(1_{F'p}\otimes R_D).
$$

**Proof.** Here $R_D:1_{\mathcal E}\to bD$ and $g:b Fp\to U$. The first and last bends have inverses by the zigzags. They are isometries by the two partial trace identities (P) in A1 §1, as in A1 proof step 1 with $X=D$. In the middle, precomposition by $\gamma_b^p$ is unitary by cyclicity. Set $J_n=\mathcal L_D$ with $U=X(DX)^{n-1}$.

**⟨1⟩3.** $\mathcal L_D L_{DX}=L_{XD}\mathcal L_D$ on the source ring, writing $L$ for the ordinary A1 moves and taking a word of at least two cells.

> **⟨2⟩1.** Each side bends the same prefix $DXD$ down and up, with respective crossings on its dual $b\bar X b$
> $$
> (1_b\otimes e^p_{\bar X b})(\gamma_b^p\otimes1_{\bar X b}),
> \qquad
> (1_{b\bar X}\otimes\gamma_b^p)(e^{Gp}_{b\bar X}\otimes1_b).
> $$
>
> **Proof.** For successive moves of $A$ then $B$, expand the two bend formulas. The second cup inserts $\bar B B$ and the first inserts $\bar A A$ between them by interchange. The contraction on $\bar B\bar A AB$ first evaluates $\bar A A$, then $\bar B B$. These are the nested cup and cap of $AB$. The puncture crosses $\bar B$ first, then $\bar A$, as in A1 proof step 3. Use $(A,B)=(DX,D)$ and $(D,XD)$, respectively, and step 2 for the move of $D$.
>
> **⟨2⟩QED.** Both displayed crossings equal $\gamma_{b\bar X b}^p$ by PR14 (7). This proves the identity and hence the identity for the inverse shifts.

**⟨1⟩QED.** Use $n\ge2$ for the local assertions. The pullback follows from step 2 by postcomposing on the first $s$ cells in $U$, since $s<n$. Step 3 transports it to every translate.

## 2. The interaction and the cost of failed joins

**Inputs.** Assume the [PR1 §2 tests](principle.md#2-a-criterion-for-any-unitary-input) on $(\mathcal C,V,h)$, with Hermitian $h\in\operatorname{End}(V^k)$, all large multiples of $q$, original sum $S_n$, unit ground energy $e_n$ and $D_n=n(S_n-e_n1)$. Fix an isometric unit inclusion $i:1\to W$ (for example the normalised cup), write $P=ii^*$, and let $W_-$ denote its orthogonal complement as an object, with a chosen isometric inclusion. All other unit copies, if any, belong to $W_-$. Fix $s_0\ge1$ with $V^{s_0}$ containing all simples. Choose $a\ge1$ divisible by $q$ with an isometry $W_-\to V^a$.

Define $i_k:V^k\to V(WV)^{k-1}$ by inserting $i$ between consecutive copies. Use the new density in $\mathcal E$
$$
 h'=1_b\otimes (i_k h i_k^*)\otimes1_D
       + M\,(1_{bV}\otimes(1_W-P)\otimes1_{VD}),                     \tag{1}
$$
padding both terms on the right to $\max(k,2)$ cells. Take
$$
                  M=1+(2a+2s_0+3k)\|h\| .
$$
Let $S'_n$ be the sum of all translates, with $D'_n=n(S'_n-e_n1)$.

**Output PR44.2.** The subtraction is the new unit ground energy. The sector where every join is in $P$ carries the old model exactly, including each translated density and shift. The other sectors have $D'_n\ge n$ and, for $0<t\le1$,
$$
  \operatorname{Tr}_{\rm other} e^{-tD'_n}\le
    \exp(C(1+a)^{p_0}t^{-p_0})\big[(1+e^{-tn})^n-1\big]             \tag{2}
$$
on the joint sum, with the constants in PR1 test 1. The parameters in (1) require only the finite data of the construction and the chosen size step.

**⟨1⟩1.** The choice of $a$ exists.

**Proof.** By the unit summand and generation, any fixed finite list of simples occurs in a common power. $V^{2s_0}$ contains at least two copies of the unit by the pairs $1,1$ and $x,\bar x$ for one nonunit simple $x$. Taking products with such powers supplies arbitrary finite multiplicities. Pad to a multiple of $q$ by the unit. This works also for zero $W_-$.

**⟨1⟩2.** The pullback of $S'_n$ by $J_n$ reduces according to the subset $R$ of joins in $W_-$. In a sector with $r=|R|$ the word is $\prod_{j=1}^n W_j V$ with $W_j=W_-$ at the indicated joins and $1$ elsewhere. The sum is $Mr$ plus the old interactions on precisely the strings of $k$ consecutive $V$'s containing no failed join strictly between them.

**Proof.** By §1 the first term of (1) acts on $V(WV)^{k-1}$ with identity on the outer strands. It vanishes on an internal failed join and on the all-unit internal range acts as $h$. The penalty reads the join between the first two cells. Apply the shift identity at each position. The $W$ projections are disjoint and commute with every term. For rectangular arrows $s:A\to A'$ and $t:U\to U'$ in $\mathcal C$ the recut satisfies $L_{A'}((s\otimes t)f)=(t\otimes s)L_A f$. Indeed (T) of A1 §1 moves $s$ through the first bend as $s^\vee$, half-braiding naturality moves that arrow through the crossing and (T) returns it on the last bend, as in A1 proof step 2. Thus the induced recuts of the subobjects are the original recuts with the indicated isometries moved at the same time. Thus for $R=\varnothing$ the isometry obtained by inserting all $i$'s and applying $J_n$ identifies the old ring, term by term and including its shift.

**⟨1⟩3.** For $r\ge1$ and $n'=n+ar$ there is an isometry $U_R$ of the sector in step 2 into $K_p(V^{n'})$ for which
$$
                  D'_n|_R\ \ge\ nr\,1+\frac{n}{n'}U_R^*D_{n'}U_R.   \tag{3}
$$
The left side uses the identification in step 2.

> **⟨2⟩1.** The unpenalised sum in step 2 differs from $U_R^*S_{n'}U_R$ by norm at most $(a+k-1)r\|h\|$.
>
> **Proof.** Replace every $W_-$ by its chosen image in $V^a$. Postcomposition gives the isometry. Each retained term acts entirely on its original consecutive $V$'s and is the compression of the longer-ring term at the corresponding start. To align the cuts, rotate the preceding $W_j V$ blocks and their full expansions on the longer ring by the rectangular naturality in step 2. If a failed join immediately precedes the retained start, move its whole expansion of $a$ sites to the end as well. In these coordinates the retained word acts by plain postcomposition on both rings. Omitted longer-ring starts are the $ar$ new sites and at most $k-1$ original starts per failed join. Bound each by $\|h\|$.
>
> **⟨2⟩2.** $e_{n'}-e_n\ge-(ar+2s_0+2k-2)\|h\|$ for large $n$.
>
> **Proof.** On $V^{n-s_0}$ let $E$ be the minimum over simple output blocks of the open sum with starts $1,\ldots,n-s_0-k+1$. Every block occurs on the unit ring at $n$ by pairing its output with the dual in $V^{s_0}$. Thus $e_n\le E+(s_0+k-1)\|h\|$. On the longer ring this open word is bounded below by $E$ and there are $ar+s_0+k-1$ further terms, proving the comparison.
>
> **⟨2⟩QED.** Subtract $e_n$ in ⟨2⟩1, use ⟨2⟩2 and add $Mr$. The chosen $M$ leaves at least $r$ before multiplying by $n$.

**⟨1⟩4.** Equation (2) holds.

**Proof.** The longer ring is on the original schedule. By the min–max principle its ordered eigenvalues are no larger than the corresponding eigenvalues of its isometric compression. Apply (3), take exponentials of the scalar eigenvalue inequalities and sum over each puncture, then over punctures. At fixed $R$ use the old heat bound at $tn/n'\ge t/(1+a)$. Count the $\binom nr$ subsets. The multiplicities inside each $W_-$ have already entered $U_R$.

**⟨1⟩QED.** The old energy is nonnegative, so (3) gives the claimed cost. Step 2 and the old unit ground now give the actual subtraction. Step 4 gives (2). In particular at every fixed positive time the extra trace vanishes as $n\to\infty$.

## 3. Direct reconstruction on the new word chain

**Inputs.** Keep §§1–2 and the original common speed $v$ and heat times.

**Output PR44.3.** $(\mathcal E,Y,h')$ satisfies all four PR1 tests on the same size schedule. Thus the existence construction of [PR0](principle.md#6-the-direct-reconstruction-conjecture) passes along any supplied context as in §1 when the data of the source construction and context can be chosen from the finite input. The symmetric assertion uses the reverse context.

**⟨1⟩1.** The joint spectral test holds.

**Proof.** Use §2 on the finite list of labels carried bijectively by $G$. The gap and tensor-generator upper bounds follow on the all-unit sector, and all other sectors cost at least $n$. Add its heat bound to (2) using the common exponential prefactor there, and take logarithms. The extra term $n\log(1+e^{-tn})$ is at most $1/(et)$, so exponent $\max(p_0,1)$ suffices.

**⟨1⟩2.** Every local effect in the new word algebra compresses on the all-unit sector to a single old word effect, the same in all punctures.

**Proof.** Lift any represented effect to $B\in\operatorname{End}_{\mathcal E}(Y^s)$ by zero on unrepresented blocks. At the recut of §1, $1_D\otimes B\otimes1_b$ acts on $W V(W V)^{s-1}W$ for a segment of $s<n$ cells. Apply the isometry $V^s\to W V(W V)^{s-1}W$ inserting $i$ at all $s+1$ joins and its adjoint. This is positive and unital as a compression of operators and leaves an effect on $V^s$. No puncture crosses the chosen segment. Translate by §1 and §2 step 2. Only compression of a single measurement is asserted.

**⟨1⟩3.** PR1 (I) holds for the new joint restrictions.

**Proof.** Any sequence of effects in a fixed proper arc with vacuum probabilities tending to zero has the same probabilities on its compressions by step 2. Use [PR3 M2](overlap.md#2-a-test-on-finite-chains) and [PR2 V2 statement 1](vacuum.md#2-the-test-on-a-sequence) on the original system, allowing a slightly larger proper arc for rounding. Every fixed energy band eventually lies in the all-unit sector by §2. Hence $\|P'_n(K)F_n P'_n(K)\|\to0$ for the original sequence of new effects $F_n$ and every fixed new band projection $P'_n(K)=1_{[0,K]}(D'_n)$. Apply V2 and M2 back using step 1. On both rings at the chosen inverse temperature $\beta>0$ the smaller-time input of V2 is bounded by the PR1 heat estimate at $\min(\beta/2,1)$ and monotonicity.

**⟨1⟩4.** PR1 (II) and (III) hold.

**Proof.** For $K<n$ the modes compressed to the band agree with the old ones by §2 step 2. For $K\ge n$ use the full bound $n^2(\|h'\|+\|h\|)$ including the subtraction. On the vacuum the full mode outputs and their heat evolutions stay inside the all-unit sector and agree exactly with the old ones, by the termwise identification. Thus the time scale and the comparisons are unchanged.

**⟨1⟩QED.** Apply [PR1 §2](principle.md#2-a-criterion-for-any-unitary-input) by steps 1–4. This yields physical operations, products and time for the word and regular height inclusion of $\mathcal E$ on joint subsequences. No multiplication of unrelated finite compressions was used.

**Scope.** The unit projection at a join selects a particular copy even when $b$ is reducible. The construction permits repeated simple labels and changes the site. It uses no continuum data. A finite module category must supply the compatible spherical context and crossings in §1 to use this result. No existence of such data for an arbitrary proposed partner, or universal source of passing interactions in all Morita classes, is assumed.
