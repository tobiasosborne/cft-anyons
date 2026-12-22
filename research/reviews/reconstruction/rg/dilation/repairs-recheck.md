# Independent recheck of the matched overlap and first returns

**Signed GPT-6.2 Sol, xhigh reasoning effort · 22 December 2026.** Working-tree review at `86b17fbd3c4426ac30833d5b305e6b9648098e28`. SHA-256 values verified with `sha256sum`.

*Formatting corrected by Claude Opus 5.6 on 22 December 2026. Two lost backslashes in one formula below the table were restored. The mathematics and verdicts are unchanged from the signed version with SHA-256 `d8bc0699e54341be4c0c899bc64481dde6fcf28c6a4cc94a7dbd041afbeaa9db`.*

| Target | SHA-256 |
| --- | --- |
| [PR133 SC2–SC3](../../../../reconstruction/rg/synthesis-check.md) | `e49550fce5a9172986f29bdf72ed2800febfa58989122c74dcc45601df95ffed` |
| [R1–R2, Claude Opus 5.6](repairs.md) | `84fb44d87125dee85d94f67c6bfd2620d6d8db72be1205d7ccd902de2b55fa91` |

The reflected setup means PR10 §1 (R), fixed Hermitian bonds on a generating symmetric two-strand cell containing the unit, a nontrivial category, the full late even schedule, common unit subtraction and the original physical time units. (H) below is DIL1's bound on the unit heat at one aspect and (G) its simple joint zero and uniform joint scaled gap. PR10 T-A and T-B, then T-C step 2 with the resulting weighted fixed-aspect bound, give uniform ordinary joint heat on compact positive aspects and $\log Z_{\rm joint}(s)\le C/s$ for $0<s\le1$. A60 §1 gives the two dimension-weighted first rows of the turn, consistent with T-A and distinct from the ordinary traces in the overlap. Only the first ratio of PR10 (4) is needed if one uses a purity premise for (H),(G). [PR10](../../../../reconstruction/pressure.md) · [A60](../../../../cup-pressure.md) · [DIL1](../../../../reconstruction/rg/dilation.md#1-auditing-the-two-spectral-representations)

| Output | Verdict | Exact scope |
| --- | --- | --- |
| SC2 | **Accept with stated repair** | Replace ⟨1⟩3 / ⟨2⟩QED by R1 ⟨1⟩2. The rate uses PR129 S2 as a named input for both lists in the common recut run, or (E) at the indicated rates and the fixed-aspect trace bounds. The mean and inner conclusions also use the reflected setup, (H),(G), one DIL2 sampler, fixed $b>0$, both positive edge weights and vanishing lower mean. One joint test with one common arrow gives the joint word and amplified closed-height conclusions. A unit test gives the unit implementation. |
| SC3 ⟨1⟩1 | **Accept** | Finite isometric edge, positive normalized roots at fixed $b>0$, common joint minimum if testing jointly. Uniform $Z_m(b)$ gives $h\to0$ on good edges. The split identities are exact on any edge. |
| SC3 ⟨1⟩2 | **Accept** | $T=e^{-bD_m/2}$ with $D_m\ge0$, fixed $b>0$, and the same isometry. The geometric sums apply for $h<1$ and tend to zero when $h\to0$. |
| SC3 ⟨1⟩3 | **Conditional on named input** | SC1/DIL5 whole-output transport on the tested physical spaces and a fixed list of bounded marks and adjoints with whole-output physical limits. For prescribed weakly convergent marks use L60 §§1–3 with its heat comparison and two-sided test. For free local representatives use L83 §§1–3 with an inner collar and its propagation hypotheses. |
| SC3 divergence | **Conditional on named input** | PR126 P3, including (8) for the chosen shifts and tested sector system, under all three P1 inputs. In the reflected setup (H),(G) supply the spectral inputs and joint PR1 (I) supplies preparation. Use matched product placements of summable angular widths and corrected SC2 (3), or R1 with summable square-root comparison errors. The original-isometry divergence needs only the P3 inputs and placements. |
| R1 | **Accept** | Unit or ordinary joint ring and retained spaces, $D_r\ge0$ with actual unit zero, product placements, fixed $b>0$, the common convention and bound $M$, $0<\tau_r\le b/2$, (E), and $2M\delta_r<1$ at both ends. PR129 is one conditional source of (E). |
| R2 | **Accept** | $p\ge0$, $r>0$, $0\log0=0$. Includes a zero eigenvalue added by extension in PR132 §A2. |

## Findings by severity

- **Major, repaired.** SC2 ⟨1⟩3 / ⟨2⟩QED averages the sign unitaries to $2|L|-1$. In particular the proposed average at $|L|=0$ is $-1$. The step is needed for the reverse inequality of optima in ⟨1⟩4. R1 ⟨1⟩2 restores the missing affine term, and the reverse inequality follows in either arrow convention.
- **Minor, repaired.** PR132 §A2's first item drops a factor $y$ in the scalar excess. At a zero-extended eigenvalue the excess is zero. R2 ⟨1⟩1 gives the correct formula. PR131 DIL2 ⟨1⟩1 uses the valid inequality.
- **Scope.** SC2 ⟨1⟩2 and the R1 application require the uniform Schatten bound at the growing exponent, as well as operator-norm control. SC2 ⟨1⟩QED and Sector scope use whole-output limits on the *tested* system. SC3 ⟨1⟩3 needs the separate mark hypothesis for specified representatives. SC3 ⟨1⟩QED uses P3 on independently shifted finite compositions. Its last comparison needs a *summable* cost from (3) or R1. Mere convergence of the two objectives suffices for the mean claim only.

## Matched row and finite optimisation

**Inputs.** For $r=n,m$ use the typed data (H) and (E) of R1, including $S_r$ isometric, $T_r\ge0$ and $0\in\operatorname{spec}D_r$. Use one of its two categorical arrow conventions on every block. For the rate, use PR129 §2 S2 items 1–2 and the product placements stated there and in §§4–7, at fixed $P\ge20,h>0$. These are assumptions in this application. **Output.** R1, the repaired rate SC2 (3), and its mean equivalence.

**⟨1⟩1.** The two matched lists are admissible in one PR129 run.

**Proof.** Choose the first $q_j=3^j q_0$ at least $\sqrt n$, so $q_j<3\sqrt n$ for large $n$. With $a=\lfloor n/(2q_j)\rfloor$ the remainder $n-2aq_j$ is even and less than $2q_j$. Eventually $a\ge4$. Each starting block $2q_j$ has capacity $q_j$ in even increments, so two blocks suffice for the remainder. Thus $x_i\in I_j$, and $qx_i\in[4q_j,9q_j]\cap2\mathbb Z\subset I_{j+1}$. The totals are $n$ and $m=qn$. In the run with upper working size $m$, $4q_{j+1}<36\sqrt n\le m$ eventually, so both levels exist. The widths $\tau_n=t_j/n$ and $\tau_m=t_{j+1}/m$ are of order $n^{-1/2}$.

**⟨1⟩2.** R1 ⟨1⟩1 has the stated constants and ensures nonzero row powers.

**Proof.** Set $X=S_r T_rS_r^*$, $Y=e^{-\tau_rD_r}$ and $k=k_r$. Rounding gives $k\ge1$, $k\tau_r\ge b/4$, $k\le b/\tau_r$. Since $X^k=S_rT_r^kS_r^*$ and $\|X\|\le1+\epsilon_r$, $\|Y\|\le1$, telescoping gives $\|X^k-Y^k\|\le k\epsilon_r(1+\epsilon_r)^{k-1}\le (b\epsilon_r/\tau_r)e^{b\epsilon_r/\tau_r}$. For $E\ge0$ the rounding error is at most $(\tau_r/2) E e^{-bE/4}\le2\tau_r/(\mathrm e b)$. This gives $\|X^k-G_r\|\le\delta_r$. By positivity, (E) and R1's (H), $\|X^k-G_r\|_1\le2M$. Thus $\|X^k-G_r\|_2^2\le2M\delta_r$. Since $\|G_r\|_2\ge1$, $X^k$ is nonzero. The reverse triangle inequality gives $\|X^k/\|X^k\|_2-G_r/\|G_r\|_2\|_2\le2\|X^k-G_r\|_2/\|G_r\|_2$, with $\|X^k\|_2=\|T_r^k\|_2$.

**⟨1⟩3.** Every original block contraction is a finite convex combination of original block isometries. This repairs SC2 ⟨1⟩3.

> **⟨2⟩1.** A contraction $L:c^x\to c^{qx}$ has a polar extension $L=V|L|$ in the chosen convention.
>
> **Proof.** Unit padding gives the multiplicity inequalities of the original objects. The initial and final polar supports have equal multiplicities, so the inequalities survive on their complements. For the real convention, A1 §1 (T) with the symmetric cups makes bar a conjugate-linear involution on each Hom space, multiplicative under composition and preserving adjoints. The absolute value, support projections and polar partial isometry are fixed by functional calculus and uniqueness. The complement Hom is bar invariant and is the complexification of its fixed space. Choose a complex injection between complements. In a simple-block matrix presentation choose one full column minor per nonzero source block, each nonzero at that injection. Their product is a nonzero complex polynomial and cannot vanish on a real form, by applying one-variable polynomial uniqueness successively in real-form coordinates. A bar-fixed injection thus exists. Its Gram inverse square root on the source complement gives a bar-fixed isometric extension. The zero complement needs no extension.
>
> **⟨2⟩2.** For $C=|L|$, $C=\tfrac12 1+\tfrac12\int_0^1(2\,1_{[t,1]}(C)-1)\,dt$.
>
> **Proof.** At an eigenvalue $\lambda\in[0,1]$ the sign is positive for a set of lengths $\lambda$ and negative for a set of lengths $1-\lambda$. The integral is $2\lambda-1$. The finitely many spectral intervals give a finite convex combination including the identity. Real spectral polynomials preserve the bar convention.
>
> **⟨2⟩QED.** The required combination consists of $V$ times those unitaries.
>
> **Proof.** Multiply ⟨2⟩2 by the isometry of ⟨2⟩1. By tensor multilinearity the block combinations also give a convex combination of product isometries.

**⟨1⟩4.** R1 ⟨1⟩3 and ⟨1⟩QED give the comparison of the two maxima.

**Proof.** Nonempty finite-dimensional compact arrow sets give both maxima. Put $\widehat B_r=S_r\widetilde B_r S_r^*$. A product isometry compresses to the block contractions $S_{m,i}^*V_iS_{n,i}$, and the objective with $\widehat B_r$ equals (2) there by interchange and the trace identity. Conversely lift any retained block contraction by $S_{m,i}A_iS_{n,i}^*$. Its objective with $\widehat B_r$ is (2) again. The function on the full lifted arrow is $\|\widehat B_m^{1/2}L\widehat B_n^{1/2}\|_2^2$, hence convex. By ⟨1⟩3 some original product isometry achieves at least the lifted score. This proves equality of the replaced optimum and (2) with no retained-rank inequality. Each replacement of $B_r$ in a score costs at most $\|\widehat B_r-B_r\|_2$ by Hilbert–Schmidt Cauchy–Schwarz, contractivity and the unit root norms. Summing ⟨1⟩2 gives (R1). The proof applies on the ordinary joint sum because each categorical isometry acts isometrically by postcomposition in every label. The joint trace bound $M$ and the joint normalization are used once across all labels. All bar operations are on individual factors.

**⟨1⟩5.** S2 as stated supplies (E) with $\epsilon_r=O(n^{-1})$ and a common $M$.

**Proof.** S2 fixes $c=uu$ with $B$ on a cell and $A$ between cells. Its placements in §§2,4 are indexed by level and width in that cut, and its allowed cyclic lists in §2 include both nonuniform lists from ⟨1⟩1 with one upper size. S2 item 1 supplies positivity with the actual shorter-ring subtraction. The second line of (S3) bounds the difference from the original heat by $O(m^{2-P})+2e^{-\tau_r\Lambda_r}$, $\Lambda_r=rK_0\log^2(m)/8$, by bounding the omitted original heat and the positive complementary block separately. Here $\tau_r\Lambda_r=t_{\rm level}K_0\log^2(m)/8$ grows at least as a positive constant times $\sqrt n\log^2(m)$. The third line of (S3), with the exponent-uniform bound specified by §7 step ⟨1⟩1, gives $\operatorname{Tr}T_r^{k_r}\le e^{O(k_rm^{2-P})}Z_{r,\rm joint}(k_r\tau_r)$. This follows on the joint spaces by positivity and on the unit space by restriction. The bound is uniform since $k_r=O_b(\sqrt n)$ and $k_r\tau_r\to b/2$. Fix $M$ to bound this and the original trace of $G_r$, using PR10 or assumed DIL1. S2's joint trace convention is ordinary, and its product isometries are real in the cups of §§3–4. These outputs and the schedule and trace conventions exhaust the uses of S2. Its canonical generator, dimension bounds, spatial positivity, first line of (S3) and marked estimates play no part in R1.

**⟨1⟩QED.** The rate, mean equivalence and independence of the finite lemma follow.

**Proof.** By ⟨1⟩1 and ⟨1⟩5, $\delta_r=O_b(n^{-1/2})$, giving (3) by ⟨1⟩4. Equivalently SC2 ⟨1⟩2 has operator error $O_b(n^{-1/2})$ after telescoping and rounding, trace difference bounded at the power $k_r$, and normalized Hilbert–Schmidt error $O_b(n^{-1/4})$ by ⟨1⟩2. For the R1 Consequence, each sampler escapes finite sets (harmonic normalization diverges, and a square has at most a fixed number of points in any fixed finite set). Uniform late-edge differences tending to zero give differences of the weighted means tending to zero. All overlaps lie in $[0,1]$. Original edge maximizers realize the best means, and every other assignment has at least as much loss. This proves the equivalence with (1), including zero lower mean. Steps ⟨1⟩2–4 use (E) directly. Neither the finite lemma nor this mean transfer with vanishing $\delta_r$ requires PR129 or a uniform spectral gap.

## Local compression and sector scope

**Inputs.** A matched product isometry on $c^{x_i}\to c^{qx_i}$ in a common angular chart, the two word balls of DIL5a (19) and fixed arcs $I\Subset J$. Optionally use the regular-height balls, with the L3 §2 amplification for seam object $1$. For the limiting conclusion assume the SC1 good-box and heat conclusions on the tested system and use DIL5 steps 2–3 and the DIL5a argument. **Output.** Exact equality with a coarse contraction in (19) on late edges and the stated inner comparison.

**⟨1⟩1.** The compression uses only corresponding coarse blocks.

**Proof.** Cover $I$ by its consecutive fine blocks. If the fine operator is given in a represented ball, lift it to a contraction in the finite word algebra by taking zero on absent simple blocks. Inside the covering interval the compression is $V_{\rm int}^*A V_{\rm int}$. Outside it $V_i^*V_i=1$ by interchange. To move a seam out of the cover, use A1 §§1–3 and A2 §2. The bending formula for $L_X$ slides a rectangular morphism through the cup and cap by (T) and through the puncture by naturality of the half-braiding. Thus the product map in the shifted charts is the cyclically reordered product map, with the matching block moved in each ring. The same cancellation holds there. Since corresponding block endpoints have identical fractions of a turn, each end enlarges by at most $\max_i x_i/n=O(n^{-1/2})$ plus the cell rounding and recut error $O(1/n)$. For late sizes the coarse cover fits inside $J$ and the compression is exact before applying $P_n(K)$.

**⟨1⟩2.** The optional height compression is exact on the amplified spaces.

**Proof.** L3 §2 items 1–3 identify $V$ with the amplified map using identities on $\operatorname{Hom}(1,Fz)$. Resolving the two endpoint heights of the covering interval as $a,d$, the isometry inside acts on $\operatorname{Hom}(d,a c^{\rm length})$ by $1_a\otimes V_{\rm int}$. A height contraction acts within each endpoint block. Compress those blocks by the indicated isometries. The exterior factors separate at the fixed endpoints and cancel, and L3 item 3 transports the identity across a seam. The word action uses the same compression inside this height action.

**⟨1⟩QED.** The word and optional height conclusions on fixed grid paths have the claimed scope.

**Proof.** On the unit use SC1 and the unit version of (19) from ⟨1⟩1. For a common ordinary joint root test the good-box argument works on the joint loss. Squaring the roots gives the normalized trace comparison. The actual zero restores the absolute trace, so DIL2 steps 4–6 apply from that point, and DIL5 has both edge directions on the ordered physical inputs. The categorical maps preserve labels, and the closed amplification is fixed and finite. In DIL5a steps 1–4 the weak-ball inclusions follow from (19), the packing argument gives asymptotic equality on shifted grids, and the final finite diagonal can use the root losses wherever the proof lists entropies. The other entries in that diagonal are weak balls, ordered heats and map actions. L83 gives implemented representatives in collars as in the DIL5a QED, using the local scaled bonds and positive clearance. This proves the comparison including fixed products and times. The unit test estimates no charged action of its maximizing maps. The conclusion compares algebras using representatives and permits path dependence.

## SC3 splits, returns and marks

**Inputs.** Isometry $V:K_n\to K_m$ between finite tested spaces, $T=e^{-bD_m/2}$ with $b>0,D_m\ge0$, and $F=B_m=T/\sqrt{Z_m}$, $B_n$ positive of Hilbert–Schmidt norm one. Write $P=VV^*$, $Q=1-P$, $C(X)=V^*XV$, $h=\operatorname{Tr}(QT^2)$ and $f=\operatorname{Tr}(B_n C(F))$. On good edges assume $f\to1$ and the uniform trace bound. For marks use the additional hypotheses in the table. **Output.** SC3 steps 1–3 on their stated domains.

**⟨1⟩1.** The three-term identity, secondary split and band estimate hold.

**Proof.** The squared Hilbert–Schmidt distance of $F$ from $VB_nV^*$ is $2(1-f)$. Decompose its input by $P,Q$, then the first output by $P,Q$. The three squared terms are $\|C(F)-B_n\|_2^2$, $\|QFV\|_2^2$ and $\|FQ\|_2^2=h/Z_m$, as in A15 §2. The middle term is $\operatorname{Tr}(C(F^2)-C(F)^2)$. Decompose $QF$ by its input projections to get $h/Z_m=\|QFV\|_2^2+\|QFQ\|_2^2$. Decomposing all four blocks of $F$ gives the normalized identity $1=\|C(F)\|_2^2+2\|QFV\|_2^2+\|QFQ\|_2^2$. Thus convergence of the compressed root alone forces both other terms to vanish. For $E_K=1_{[0,K]}(D_m)$, $T^2\ge e^{-bK}E_K$ gives $\|Q E_K\|^2\le\|QE_K\|_2^2\le e^{bK}h$. The uniform bound on $Z_m$ gives $h\to0$ on good edges.

**⟨1⟩2.** All three estimates in SC3 ⟨1⟩2 hold.

**Proof.** The power defect equals $V^*T^iQT^jV$. Each Hilbert–Schmidt factor $QT^jV$ is bounded by $\|QT\|_2=\sqrt h$ since $T$ is contractive, giving the bound $h$ by Schatten Hölder. For a first return of length $l\ge2$ the two endpoint Hilbert–Schmidt factors again cost at most $h$ together, and $\|QTQ\|^{l-2}\le h^{(l-2)/2}$ bounds the repeat segment on $QK_m$. Positivity gives $\operatorname{Tr}[(QTQ)^l]\le\|QTQ\|^{l-2}\|QTQ\|_2^2\le h^{l/2}$ for the closed term. Each of the last two bounds sums over $l\ge2$ to $h/(1-\sqrt h)$ for $0\le h<1$. The first bound is uniform in $i,j$. Equality $C(T^2)=C(T)^2$ is equivalent to $QTV=0$ by the positive square of $QTV$. Self-adjointness gives the adjoint off-diagonal zero too, so both multiplicative-domain identities hold with any intervening operator. This leaves $QTQ$ free. Actual finite positive-time heat is invertible, so $h=0$ forces $Q=0$. The estimates are for fixed positive width, with no differentiated generator bound or sum over sizes.

**⟨1⟩3.** Whole-output marks have vanishing leakage on fixed paths.

**Proof.** The square defect evaluated on $\xi$ is $\|QAV\xi\|^2$ by inserting $P+Q$. For successive compressions of one operator, L88 §1 gives the exact transported sum, with each term a squared norm. Along a fixed path $V$ and $V^*$ converge in whole output on physical inputs to inverse unitaries by SC1/DIL5. For inputs converging to a physical vector and uniformly bounded implemented $A$, $AV\xi$ converges in whole output to a physical vector. Then $QAV\xi\to0$ because both directions of the path transport converge there. Repeat with $A^*$ and telescope on the limiting intermediate vectors for any fixed list with bounded physical times.

**⟨1⟩QED.** The hypotheses on marks are independent of the heat overlap.

**Proof.** L60 §§1–3 uses trace-norm heat in the ordered charts and weak physical convergence, then its two-sided test is equivalent to whole-output convergence for $A,A^*$. A flip between a fixed ground vector and one diverging level can have zero physical compression with square equal to identity on the ground, regardless of agreement of the heats on physical vectors. With free representatives, L83 §§1–3 uses localized time averages of shrinking width to get full outputs and adjoints inside an arbitrary fixed collar. The reflected fixed finite-range interaction meets its speed estimate as used in DIL5a, with bounded overlap, range $O(1/n)$ and term norms $O(n)$ in the scaled generator. This proves the conditional mark assertions for fixed products on the selected comparisons.

## Divergence from a fixed ancestor

**Inputs.** Use the translated fixed Hamiltonian on the late even schedule with common subtraction. Assume joint PR1 (I), the joint gap and heat growth of PR126 §1, and PR126 P3 §3 including (8) as a named assumption. Take $n_j=q_jn_{j-1}$, $q_j\in\{2,3\}$, with the matched block isometries of SC2 on late edges. Here $q_j$ denotes the ratio. Use the same tested system throughout. To compare the row maxima assume corrected SC2 (3), or a bound $|\widetilde f_j^*-f_j^*|\le a_j$ with $\sum_j\sqrt{a_j}<\infty$. **Output.** The original and, with that comparison, blocked square-root loss series diverge on every such chain.

**⟨1⟩1.** P3's placement and preparation hypotheses apply.

**Proof.** In the recut $Y=c$, translation by a whole cell commutes with the common Hamiltonian, and recutting by one strand transports the Hamiltonian and states unitarily by A1–A2. A recut word algebra for a fixed proper arc embeds, after that transport, in the original word algebra of any fixed slightly larger proper arc for all late sizes. One pads the end strands of the recut word with identities. By PR3 M2, (I) is equivalent to the domination test for the joint heat by the unit ground in the stated limiting order. Restriction of this test to subalgebras preserves the bound, since it is a bound on positive contractions. This gives joint (I) in the recut. Its temperature may be different from the fixed inverse temperature $b$ of the root test. In the reflected setting (H),(G) and PR10 supply the other two P3 inputs as above. The widths in SC2 ⟨1⟩1 give $u_j=O(n_{j-1}^{-1/2})$, and $n_j\ge2n_{j-1}$ gives $\sum_j u_j<\infty$. The maps are tensor products of independent isometries between corresponding blocks of the same $Y$. Fix any sufficiently late ancestor index $i$. For each $J>i$ use the shifts furnished by P3 for this finite composition. Its unit version gives the unit band even though the preparation hypothesis is joint. The joint version uses the joint band.

**⟨1⟩2.** For these shifted compositions the terminal Gibbs distance from the pushed ancestor tends to two.

**Proof.** Write $W_{J:i}$ for the chosen composite, $\rho_j=B_{n_j}^2$, and $E_{K,J}=1_{[0,K]}(D_{n_J})$ in the tested system. For every fixed $K$ the pushed ancestor has band mass at most $\|W_{J:i}^* E_{K,J}\|^2$, tending to zero by P3 (8) at fixed $i,K$. The terminal state has complementary mass at most $e^{-bK/2}Z_{n_J}(b/2)$ because $Z_{n_J}(b)\ge1$. Test the difference on $2E_{K,J}-1$, send $J\to\infty$ at fixed $i,K$, and then $K\to\infty$ using uniform heat. This gives a lower limit of two, also the upper bound for state distances. The shifts may depend on $i,J$ but the P3 compositions satisfy its assertion for each fixed $i$ and every fixed $K$.

**⟨1⟩3.** The original overlap losses cannot be summable in square roots.

**Proof.** Choose unshifted original maximizers $V_j$ on the tested system. A shifted map $R_jV_jS_{j-1}$ with independent whole-cell rotations has the same root overlap and full-state error because each thermal state commutes with its rotation by A2. The shifted map need only be used in the P3 placements. By A15 §1 the root distance is $\sqrt{2(1-f_j^*)}$, so factoring the difference of the squares and applying Schatten Hölder bounds the state error by $2\sqrt{2(1-f_j^*)}$. Isometric pushforward preserves trace norm. Telescoping the state errors between $i$ and $J$ therefore gives an upper bound $2\sqrt2\sum_{j=i+1}^J\sqrt{1-f_j^*}$ on the distance from ⟨1⟩2, also when the finite composition changes with $J$. Taking the lower limit in $J$ requires a tail sum at least $1/\sqrt2$ at every sufficiently late $i$, which contradicts convergence of the series.

**⟨1⟩QED.** The divergence transfers to the blocked optimum under the stated summability.

**Proof.** Both optima lie in $[0,1]$, so the difference of their square-root losses is at most $\sqrt{|\widetilde f_j^*-f_j^*|}$. In (3) this is $O(n_{j-1}^{-1/8})$, summable on the geometric chain. More generally the assumed $\sqrt{a_j}$ is summable. Apply ⟨1⟩3. No vanishing lower mean or good-box extraction enters the proof. Moving bases and fixed path lengths in SC1 need no tail from a fixed ancestor, so the two assertions are compatible.

## R2 scalar entropy excess

**Inputs.** Real $p\ge0,r>0$, $y=\sqrt{p/r}$ and $0\log0=0$. **Output.** The scalar identity and inequality of R2, including at a zero-extended eigenvalue.

**⟨1⟩1.** The excess is $2ry(y\log y-y+1)$.

**Proof.** For $p>0$, substitute $p=ry^2$. The entropy bracket is $2ry^2\log y-ry^2+r$ and the squared root difference is $r(y-1)^2$. Subtract to obtain the asserted excess. At $p=0$ the two terms being subtracted are both $r$ and the formula equals zero by continuity.

**⟨1⟩QED.** The excess is nonnegative, and PR131 DIL2 ⟨1⟩1 remains valid.

**Proof.** The factor $y\log y-y+1$ has minimum zero at $1$ by its derivative $\log y$ for $y>0$ and has limit $1$ at zero. The inequality survives summation with the nonnegative squared overlaps of the two eigenbases. With full-size bases after extension those overlaps have row and column sums one. Thus the original inequality in DIL2 is valid, including on the kernel of the pushed state.

**Review limits.** PR129 S2 and PR126 P3 were checked for their stated outputs and applicability only. SC1 and DIL1–DIL2 were taken as allowed. The review establishes neither feasibility of either mean test for a new interaction nor any analytic hypothesis of P3 for a new Hamiltonian. No numerical evidence was used.
