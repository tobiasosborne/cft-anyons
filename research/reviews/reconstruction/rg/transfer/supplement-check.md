# Independent check of the binary and ternary transfer supplements

22 December 2026. **GPT-6.2 Sol.** Base revision `86b17fbd3c4426ac30833d5b305e6b9648098e28`.

| Edition reviewed | SHA-256 |
|---|---|
| [Wilson supplement](wilson-supplement.md) | `5b24d5cbe213d998a26cf4d8da944277e77e28fe7948f0a38d72c1759f132d77` |
| [Ternary supplement](ternary-supplement.md) | `0925b1fa66ed4c54f7b1b3cb47ce684945eedf27eaa7ac9af783f09eeb335c04` |
| [Wilson report](wilson.md), specified uses and N1 | `b004483fa7c7b51679d2412beb1b637e8892a1c265c12e6b288f64e8940d96a1` |
| [Ternary report](ternary.md), specified uses and narrowings | `84aa8d6be91d2457da892f83542646e8385327c8144f44a836966cf3e57af25d` |
| [PR127](../../../../reconstruction/rg/wilson.md), cited steps and W5b | `596ea08eea34d75be08bfb22d28b033bad1bd0154bf70ec494ba9a70b7052406` |
| [PR128](../../../../reconstruction/rg/wilson-check.md), C5 and C7c interfaces | `ed2849cc7eebb8c82f413a52b83c7eb5fabeaf38598451c544e09174f641bf3f` |
| [PR129](../../../../reconstruction/rg/scale.md), cited steps and uses | `30b8080621a20f8b323aaae78f7aed271f0b51747d4234b92ed5b8e3d1e85f8e` |
| [PR133](../../../../reconstruction/rg/synthesis-check.md), SC2 step 2 interface | `e49550fce5a9172986f29bdf72ed2800febfa58989122c74dcc45601df95ffed` |

**Verdict.** I accept all seven supplement proofs at their stated scopes and all three narrowings with the readings below. WS1 supplies the open spatial adjoint needed in C5 and at the seam in the corrected square. WS2 supplies the height recut in C7c. T2 extends the heat test to the retained strip. T5 gives the normalised row comparison used in SC2 step 2, with error $O_b(n^{-1/2})$. The assigned later uses fit the narrowed scopes. The nonuniform-strip notation in S4 needs the mirrored inclusion spelled out.

| Item | Verdict | Exact scope |
|---|---|---|
| WS1 | ACCEPTED | All six items with the indicated symmetric standard cups. Covers open physical coupons, the actual half-braiding, and the old column in the corrected C5 square with any positive number of new periods. |
| WS2 | ACCEPTED | Exact left padding and change of cut by $Y$ in $H_d$. Supplies the half-cell displacement at fixed support in C7c step 1. |
| T1 | ACCEPTED | Compatible finite matrices, including rectangular and singular factors. The allowed output exponent may be below one. |
| T2 | ACCEPTED | Any nonzero $X$ with the stated standard duality for (a). The full endomorphism-algebra positivity test on the compressed reflected strip in (b). |
| T3 | ACCEPTED | Sectorwise bound with the maximum with one, including $p=\infty$. The base row has the relative bound in each nonempty puncture. |
| T4 | ACCEPTED | Joint trace-norm bound for the specified compact positive spacings, with a heat factor on each side of each mark, or a closed trace. For arbitrary exposed marks the obstruction applies at each proper retained range. |
| T5 | ACCEPTED | Unit Gibbs roots on the prescribed lists in one run with upper working size $m=qn$. Fixed $b>0$, ratios two and three, with (H). |
| Row trace narrowing | ACCEPTED | Relative row bounds on the joint list and unit puncture through the iteration. The canonical-generator trace bound holds per puncture. |
| W5b N1 | ACCEPTED | Forward invariance of the orbit with its limit in the uniform norm on families on $0\le t\le\sqrt{\delta_1}$. Each fixed-width evaluation is compact. |
| S8 marks narrowing | ACCEPTED | Arbitrary bounded marks in the positive-time product estimate have heat at both ends of each mark, or are read in a closed trace. The exposed-end case has its own output condition. |

## Findings by step

### WS1

**⟨1⟩1 / ⟨2⟩1–QED.** The cup in $t_N$ inserts two copies of $c$ to the left of $Uc$. The second feeds $N$ and the first survives as the first output. The cap consumes the $c$ output of $N$ and the last input. Thus $t_N$ and $N^\sharp$ have the printed types. In the adjoint calculation the trace starts on $cFw$. After taking the adjoint, cyclicity moves it to $Fw\,c$ and the right partial trace leaves a map $Fw\to U$. Both traces are unnormalised. Naturality at $R_c$ gives $e_{cc}(1_{Fw}\otimes R_c)=R_c\otimes1_{Fw}$. In $e_{cc}$ the crossing past the first copy of $c$ acts first. The inverse of the remaining crossing is $e_c^*$ on the last two legs. The substitution in ⟨2⟩QED cancels the outer cap against the first leg of the inner cup, leaving the last cap of the right partial trace. This is the closure in A52.1 ⟨1⟩2 / ⟨2⟩1, with the source allowed to be reducible. [A1 §1](../../../../annulus-lattice.md#1-setting) · [A52 §1](../../../../turned-ring.md#1-changing-the-direction-of-the-trace)

**⟨1⟩2–3.** For the time stack the bent maps act first on $U_2c$ and then on $U_1c$. The intervening bend cancels by the common zigzag. For the joined pair, the two new outgoing strands of the bend feed the original physical inputs in reverse order. The first incoming return strand goes to the cap at the output of $N_2$, and the second to the cap at the output of $N_1$. Thus the bent order is $Ucc\to cWc\to ccV$. Adjointing the two products gives items 2 and 3. In item 4 the history coupons move by interchange. For the physical coupon the two slides put $g^\vee$ on the first output of the bend and $(g^\vee)^*$ on the last input. The substitution $g^\vee=g^*$ is used before the adjoint. This is the required reality condition on a rectangular morphism.

**⟨1⟩4 / ⟨2⟩1–QED.** In $t_{1\otimes a}$ the first strand of the original physical input passes to the last output and cancels the corresponding outer bend. The remaining cap is $(1_u\otimes R^*)(M\otimes1_u)$. In $t_{b\otimes1}$ the passthrough strand cancels the opposite bend and the remaining map is $(1_u\otimes M)(R\otimes1_u)$. Taking adjoints gives $b\otimes1_u$ and $1_u\otimes a$, respectively. On a gap $t_G=G^\vee$ by (T) and a zigzag. The hypotheses on $B$ give $G^\sharp=G$ for $G=e^{vB}$. Chronological order is preserved and the two event lists exchange. W4 step 1 gives the summable squared kernel bound, including the empty history. This verifies self-adjointness before any mesh limit. [PR127 W1 and W4](../../../../reconstruction/rg/wilson.md)

**⟨1⟩5 / ⟨2⟩1–QED.** The coefficients in (5) are real. Spatial reflection exchanges the histories, and the chronology on each side stays in order. Item 3 applies to the two equal columns, and item 2 to the two time rows of the joined column. The base physical object $c=uu$ has the nested common cup. Each C3 physical projection is transpose invariant. Restriction of the cup along its range isometry gives both zigzags with identity on the range and the restricted spherical traces. The next physical word in (C10) is a square of the same retained object, so the dual reversal gives the same word and the nested common cup. This also covers any number of repetitions of that physical block. Items 1–4 require the cup only on the physical return word. In this reading the history isometry acts as the pair of exterior coupons. The twisted polynomial cup for the other reading is the one specified in PR129 §10.

For the old column $B$, an internal $q=ww^*$ is a time-stack factor with empty history on either side. It is fixed by $\sharp$ since $q=q^*=q^\vee$. Placing $q$ at both ends of the open stack implements the closing projection $q^2=q$. The placement is valid at the puncture seam by naturality of the crossing, or by making the open cut at that join and using item 1 there. A single new period has two old slots, the identity at their internal join, and precisely this closing projection. For more periods the pattern alternates. WS1 supplies the spatial assertion in C5 step 2 / ⟨2⟩1 and the open coupon assertion cited in PR129 §10 step 2. C1 still supplies its closed mesh identification. [PR128 §§3,5](../../../../reconstruction/rg/wilson-check.md) · [PR129 §10](../../../../reconstruction/rg/scale.md#10-adversarial-check-of-the-binary-proposal)

### WS2

**⟨1⟩1–2 and QED.** Isometry orthogonality leaves the same $b,\gamma$ after multiplying the padded endomorphisms. Unitary changes among the copies of a fixed $b$ cancel by summing their scalar coefficients. In L3 item 3 the initial insertion is $1_d\otimes\gamma$, and the removed $Y$ appears at the far right of $f_a\otimes1_Y$. On the output, $\gamma^*$ acts on $aY$ before $V_1V_2Y$. Moving $E_b$ out of that contraction leaves precisely $1_{V_2Y}$ to its right and leaves $\sqrt{d_a/d_b}$ untouched. The inverse change of coordinates follows by unitarity of $T_Y$. For C7c step 1 take $Y=u$ across the boundary of the padded interval. This resolves the old incoming height inside the enlarged interval while its two exterior endpoint heights stay fixed. Along with word covariance and the endpoint compression in C7c, it supplies the asserted recut in both charts. [L3 §2 items 2–3](../../../../tube-paths.md#2-results) · [PR128 C7c](../../../../reconstruction/rg/wilson-check.md#c7c-local-actions-in-both-directions)

### T1

**⟨1⟩1–3 and QED.** Use a direct-sum slot for each space along the chain of factors. Extend each matrix by zero from its input slot to its output slot. The product then has the same positive singular values in the endpoint slots. Approximation by invertible square matrices is valid by singular-value continuity even for a quasi-norm. The exterior power gives every ordered logarithmic partial-sum bound. For each real $t$, the sum of positive parts is the maximum of the partial sums after subtracting $t$ per entry, including the empty sum. The argument includes negative logarithms. For each real $x$ the integrand $(x-t)_+e^{rt}$ vanishes for $t\ge x$ and has an integrable linear factor times $e^{rt}$ at $-\infty$. The integral gives $e^{rx}/r^2$ for every $r>0$. Scalar Hölder uses the exponents $r_a/r\ge1$, including infinity. No triangle inequality at the output exponent is used. R38 supplies the positive-part argument. Its stated trace bound has narrower matrix and exponent hypotheses. [R38 §1](../../../../cup-energy-inequality.md#1-a-finite-inequality)

### T2

**⟨1⟩1–2.** In the bent product the first transformed factor acts at the input of $TU$. It is $S_X(U)$. The inserted $\bar R_X$ and the cap of the first factor cancel on the $X$ leg, and the inserted $R_X$ and the middle cap cancel on the $\bar X$ leg. This leaves $S_X(TU)$ in the printed order. The inverse, $S_X(1)=d_Xp_0$, the product formula and the positive-curve argument use interchange, the two zigzags, and the finite-dimensional norm topology. The order-$N^{-2}$ step error telescopes with $\|Z_N\|\le1+O_t(N^{-1})$. A24 §5 inherits an alternating-word input through A24.1. Its algebraic proof applies to arbitrary standard duals. [A24 §§1,5](../../../../turned-strip.md)

**⟨1⟩3–5 and QED.** The adjoint transpose $\bar v=(v^\vee)^*$ maps the reversed dual half into the original reversed dual half. The two slides of the restricted cup and cap generate the exterior pair $v\otimes\bar v$ after turning. Padding with $W=uB$ leaves $R_B$ and $R_B^*$ on the outer pair of legs, giving the factor $d_B$ for the normalised $J_1$. At this cut the original heat-sign middle edge is $A$, so PR10 (R) supplies the required positive turn. The two half-sums are adjoints after turning because $a=b^\vee$ and $b=b^*$. Each has a cup on at least one end, so its double $Q$ compression vanishes. A scalar has the same vanishing compression and multiplies the heat by a positive scalar. The alternation and negative cup assumptions in the example of A24 §5 are unnecessary here. The original citation is narrower than its use, and T2 supplies the extension. [PR10 §1](../../../../reconstruction/pressure.md#1-bonds-measurements-and-the-spatial-transfer) · [PR129 §4](../../../../reconstruction/rg/scale.md#4-physical-sides-and-the-canonical-hamiltonian)

**S4 ⟨1⟩6, mirrored nonuniform strips.** The displayed $v\otimes v$ is justified in the homogeneous identification. For a general ordered half, the two sides have reversed types. The following is the literal repair for that sentence, **proposed by GPT-6.2 Sol, awaiting a fresh check**.

**Inputs.** An ordered half $X=X_1\cdots X_\ell$ with isometric inclusions $v_i:X_i\to W_i$ as in S4 ⟨1⟩1, the corresponding $W=W_1\cdots W_\ell$, and its reflected strip. The original right internal sum is $b_{\rm old}=b_{\rm old}^*$ and the left internal sum is $b_{\rm old}^\vee$. The original central term is the padded $-A$ from PR10 (R). Use A1 §1 (T), A24 §1 padding and reviewed T2.

**Output.** The compressed reflected strip passes $S_X(e^{-tH})\ge0$ for every $t\ge0$.

**⟨1⟩1.** Put $v=\bigotimes_i v_i$ and let $\bar v$ be the product of the $\bar v_i$ in reverse order. The compressed internal sums are $b=v^*b_{\rm old}v$ and $a=b^\vee$.

**Proof.** The dual of the ordered product reverses its factors by A1 §1. The left compression is $\bar v^* b_{\rm old}^\vee\bar v$, which equals $(v^*b_{\rm old}v)^\vee$ by the adjoint compatibility and contravariance of the unitary dual.

**⟨1⟩2.** The turned compressed middle heat-sign term is positive.

**Proof.** The old turned middle heat-sign term is positive by A24 §1 padding and PR10 (R). Apply T2 ⟨1⟩3 with $\bar v\otimes v$ on the original strip and $v\otimes\bar v$ in the turned reading.

**⟨1⟩QED.** The compressed strip passes the heat test.

**Proof.** By ⟨1⟩1 and T2 ⟨1⟩5 the internal terms give a self-adjoint turn with zero complementary compression. By ⟨1⟩2 the middle term gives a positive turn. T2 (a) applies.

### T3

**⟨1⟩1.** At level zero the logarithm estimate restricts to each puncture, and eigenvalue comparison uses that puncture's heat. The marked slot factorisation and Cauchy coefficient extraction in S3 preserve the block and its reference norm. The half-row comparison uses exponent $2p$, followed by Hölder for the squared row. This gives the relative bound with the same constants on each nonempty block.

**⟨1⟩2–QED.** For $1\le p<\infty$ the exponent $3p$ stays in the induction class and is at least two. The block restriction of (S12) therefore bounds the perturbation in that norm. The same comparison holds for $p=\infty$. Since the reference $N_i(3p)$ is at least one, each of the two modified factors costs at most an extra $e^{n^{-P-2}}$. The old list has at least twelve columns. The product and compression give the recursion, and cubing the maximum with one gives exactly $N_{i+1}(p)$. Its solution has $u_j=O(n^{-P-1})$. PR10 T-A puts an energy zero in the unit puncture. A nonunit block with heat norm below one has only the printed absolute bound from this recursion. The exact relative row bound there remains unproved. Min–max on the canonical compressed generator compares ordered eigenvalues in each puncture and needs no lower bound on the reference heat. [PR129 §§3,6,7](../../../../reconstruction/rg/scale.md) · [PR10 T-A](../../../../reconstruction/pressure.md#1-bonds-measurements-and-the-spatial-transfer)

### T4

**⟨1⟩1–4.** Every lifted $\mathsf C_i$ has support in $P_S$, so it absorbs the adjacent range projection on either side. The same cancellation takes place cyclically for the closed trace and works for a single mark. Each use of (S15) is at a separate fixed positive spacing bounded in $J_0$ with $\beta_i\ge\tau$ and $m$ comparable to the working size. Positive fractional powers commute with zero extension in this convention. The row operator norm costs $e^{O(n^{3-P})}$ after taking $\beta_i/\tau=O(n)$ powers. The canonical factor is contractive. Each telescoping term has a single trace-norm difference and bounded remaining operator norms. The rate $n^{(4-P)/4}$ is exactly the printed (S15) rate. Its proof under (H) even gives $O(n^{(3-P)/4})$ using the stated (S16) errors and the negligible high tail. [PR129 §7](../../../../reconstruction/rg/scale.md#7-iteration-rank-and-the-closed-complement)

**⟨1⟩5 and QED.** The rank-one mark sends a unit ground to a discarded unit vector. The lifted product is zero and the original product has trace norm one, since the ground bra is unchanged by the heat. For any larger fixed list the other marks can be identities. The adjoint gives the obstruction at the other exposed end. The error stays one along any unbounded sequence of proper ranges. The obstruction uses the arbitrary joint marks of T4. S8 step 5 gives a separate band-output test, with its own hypotheses and conclusion. [PR129 §8](../../../../reconstruction/rg/scale.md#8-the-open-spatial-comparison-and-physical-products)

### T5

**⟨1⟩1–2.** Both width lists consist of even widths. Multiplication by two or three puts the longer list in $I_{j+1}$. There are eventually at least four columns and $4q_{j+1}\le m$. The calibration four-copy lists through the needed transition fit the same working size. Both applications of (S3) are inside the run with upper size $m$, with the same tables of projections for each level and width. The row on each circumference uses its own original unit subtraction and band cutoff $rK_0\log^2m/8$. The two durations are of order $\sqrt n$, so both aspects are of order $n^{-1/2}$. The high blocks give at most $2e^{-\tau_r\Lambda_r}$, smaller than every inverse power.

**⟨1⟩3–6 and QED.** There are $O_b(\sqrt n)$ factors in the power comparison, giving operator error $O_b(m^{5/2-P})$. At $p=k_r$ the unit row bound gives trace norm $O_b(1)$ because $k_r\tau_r\ge b/4$ eventually. PR10 T-A and the fixed-aspect argument from T-C step 2 give the (H) bound at $b/4$. The Hilbert–Schmidt comparison before rounding has exponent $(5/2-P)/2$. The scalar rounding estimate at $E\ge0$ is $(4\tau_r/eb)e^{-bE/8}$. Squaring and summing uses the same $b/4$ trace bound. Here the aspect and bound in (H) are both fixed data. Since the exact root has Hilbert–Schmidt norm at least one, the approximate power is nonzero eventually and normalisation costs a factor at most two. This yields exactly the lifted, normalised unit root of SC2 step 2 and improves its $O_b(n^{-1/4})$ estimate. The joint version uses a single joint normalisation and the same heat bound. No assumption (G) enters this interface. [PR129 §2](../../../../reconstruction/rg/scale.md#2-a-transfer-with-growing-time-on-the-full-even-schedule) · [SC2 step 2](../../../../reconstruction/rg/synthesis-check.md#2-matched-blocks-give-a-compact-test-on-the-two-axis-recursion)

### Narrowings and later uses

**S2 part 2, S7 ⟨1⟩1 and (S16).** The row bounds are written with the joint trace. Their proof also works on the unit puncture, which has an exact ground at the common subtraction. The needed lower bound of one holds on any list containing this zero. The same argument does not give a relative bound throughout the iteration for an arbitrary single nonunit puncture. The narrowing concerns the row trace and Schatten bounds. The canonical min–max bound and the operator comparisons retain their puncturewise scope. S7 step 3 uses a unit trace, S8 steps 1–3 use unit traces with joint upper bounds, and S8 step 6 and §11 use absolute joint comparison. Restriction of that comparison gives absolute errors in individual punctures. These uses and the SC2 interface require no relative charged bound. [PR129 §§7–8,11](../../../../reconstruction/rg/scale.md)

**W5b QED and N1.** Equation (17) needs the value at $t/\sqrt2$. It defines a map on families on the interval, and gives no action on a single tensor specified only at $t>0$. W5a step 3 gives uniform convergence there. The sequence of families plus its limit is compact, and (17) sends the sequence forward and fixes its limit. Pointwise evaluation gives compactness at each width. W5c works with germs of families. W7a and W8 use the pointwise estimate (8) with $\kappa_s$ from (18). These uses survive the narrowing. [PR127 W5a–c, W7a and W8](../../../../reconstruction/rg/wilson.md)

**S8 output and ⟨1⟩3.** The text says “between positive spacings”. Requiring the two end spacings makes the trace-norm interpretation precise. Closing the trace supplies the two neighbours cyclically. The necessity is for a uniform claim about arbitrary marks, as T4 ⟨1⟩5 shows. S8 steps 4–7 use band estimates and physical-output convergence in their real-time and local-action arguments. They do not use an unrestricted exposed-end trace-norm estimate. [PR129 §8](../../../../reconstruction/rg/scale.md#8-the-open-spatial-comparison-and-physical-products)

## Not checked

I used A1, A24, A52, L3, PR20 and PR10 at the cited interfaces. I did not re-referee their underlying results or the rest of PR127–129. I did not check SC1 or SC2 beyond the row estimates supplied to SC2 step 2. I did not decide whether the relative row bound fails for an actual nonunit puncture of the PR129 construction, or whether additional hypotheses restore it. I did not run numerical tests.
