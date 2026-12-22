# Referee report on positive-turn confinement and PR119 C(e)

22 December 2026. **Reviewer GPT-6.2 Sol. Author Claude Opus 5.6.** Repository base `86b17fbd3c4426ac30833d5b305e6b9648098e28`. I verified both reviewed SHA-256 pins.

| Reviewed text | SHA-256 |
|---|---|
| [Positive-turn confinement](positive-turn-confinement.md) | `5ad25d80a7d10b86bfbf8ca09449a44eb88cf06f40a0576219850bc06f7e4f39` |
| [PR119 §4.5](../../../reconstruction/clock/opus.md#45-explicit-members-with-branching) | `8e06aefbabb47c21b197053d976db895f6bb95135bf4a21c23ba805a61749b7d` |

| Output | Verdict |
|---|---|
| C1(a–d) | **Accepted** relative to the imported R7 steps specified below. |
| C2 | **Accepted** with the same dependency. |
| C3 | **Accepted** given (R5.2). |
| C4 | **Accepted.** The application is **accepted with the stated scope repair**. |
| PR119 C(e), cone membership (15), block rule and expansion (16) | **Accepted.** |
| PR119 C(e), existence of nonzero $m$ for universal $V$ | **Accepted.** |
| PR119 C(e), (17) | **Accepted with stated repair** for zero blocks. |
| PR119 C(e), (18) | **Accepted with stated repair** to the three-strand trial. |

## A. Positive-turn confinement

1. **Lines 54–81.** A24.1 gives the input pair $(\bar f_1,e_1)$ and output pair $(f_2,\bar e_2)$ for the inverse turn. The two letters are self-dual. This gives every entry of the table, in particular the interchange between the two diagonal mixed blocks and creation/annihilation, and between the vacuum-to-double off-diagonals and the diagonal one-particle events. Standard bending preserves the trace Hilbert norm. For reflection, $S(T)^*=S^{-1}(T^*)=S(T)$ by $T^*=T^\vee=T$ and $S^2=\vee$. The inverse-turn calculation for $\mathsf Z$ gives one-site terms, and averaging over adjoint and transpose gives a Hermitian $e$. Each odd site receives opposite copies of $e$, each even site opposite copies of $e^\vee$, including the wrap by A1–A2 covariance. Thus $S(\mathsf A)=(1-P)Q_0(1-P)$ and $S(\mathsf B)$ is Hermitian. Apply PR10 T-A for attainment in the unit puncture and T-B (3) for the bulk estimate on $n/2$ even cells. The bulk density is halved in strand units. [A24.1](../../../turned-strip.md#1-the-cut) · [A1–A2](../../../annulus-lattice.md#2-results) · [PR10](../../../reconstruction/pressure.md)

2. **Lines 85–101, (1).** Positive block factorisation on the two mixed slots gives the hop bound. On $00\oplus UU$ it bounds the square of the column norm by $t_i\|q_i\|$, with $t_i\le2f$ from the vacant trial and $\|q_i\|\le\|q_i\|_2=\|C_i\|_2$. The inverse turn to a diagonal block preserves its Hilbert–Schmidt norm, which dominates its operator norm. For a three-leg block factor it as $q_i^{1/2}Vk^{1/2}$, with $V$ a contraction. Use Schatten Hölder in the categorical trace on the endomorphism algebra of the direct sum of the two slots, with exponents $4,\infty,4$. This trace is a sum of matrix traces with positive simple-dimension weights and gives the stated $\sqrt{c\kappa}$ per block. In the dimer trial each off-diagonal one-strand reduction traces a partner with orthogonal occupations. Both one-strand marginals therefore have occupation weights $1/2,1/2$. Across two dimers their categorical reduced state is a product, by interchange and the partial trace of disjoint unit-input tensors. The own-link lower bound is $\|k_i\|_2-c/2$. The crossing-link bound is $-g/2-c/4$, from two mixed slots of weight $1/4$ each and the occupied pair of weight $1/4$. Parity 1 is the cyclic shift of the same construction. Dividing by the number of dimers gives exactly $2f+3c/4+g/2$.

3. **Lines 105–125, exact resummation and contraction order.** R7a uses both positive turns, reflection symmetry and the subsequential bulk limit under doubling. R7b is a categorical norm and contraction argument without activity assumptions. R7c ⟨1⟩1–3 uses the occupied incidence rules and the open-word bound. In particular none of these steps uses the dimension threshold, the lower bound $1/2$ on $f$, or the activity constants in PR122 §6.1. A diagonal event on a marked site uses one occupied strand and one vacancy, with a projection at the end of one complementary interval. The marked set stays fixed across that event. A diagonal event wholly in the complement belongs to the full open propagator. This is precisely the exclusion rule in R7c and preserves exact summation before absolute values. [PR122 §§6.2–6.3](../../../reconstruction/clock/astra-followup.md#62-open-sums-and-diagram-norms)

   For ⟨1⟩5 ⟨2⟩QED, keep the composite $x$ on its returning edge until the R7b empty-monogon contraction. A merge of distinct vertices can transport its basepoint and preserves the loop. It does not consume any of its operator factors, since the merged bundle consists only of edges between the two distinct vertices. The central arc is routed outside the disk as in R7b ⟨1⟩3. When the loop is capped, rotate the legs into position isometrically and use $\|R^*(x\otimes1)\|=\|x\|_2$ or its adjoint. The two-sided ideal estimate pays for precisely one turn in $\|\cdot\|_2$ and every other bivalent map in operator norm. This works even if the monogon was initially nonempty. The bound $2n$ for loops based on boundary tensors is sufficient and enters only the prefactor at fixed $n,z$. I read (5) as a product of local weights with the indicated replacement, including when a turn weight is zero.

4. **Lines 127–153, counting and threshold.** A returning path has a reversal at positive time distance almost everywhere. For one event the link is fixed and its two lengths coincide, giving $\kappa/(2\gamma)$. For $l\ge2$ the successive time differences have Jacobian of absolute value one. At fixed first-turn position $p$, the preceding no-turn restrictions can be dropped for an upper bound. The factor is at most $s^{p-1}(2\kappa/\gamma)s^{l-p}$, with the last fixed connection carrying only its discarded damping. Summing over $p$ gives $l s^{l-1}$, hence the displayed tail. In the exploration, a no-new-event step has a fixed endpoint at the first recorded obstruction or boundary. A new bivalent event leaves one tip. A new junction is first entered from a distinct vertex or lower boundary, leaving at most one returning pair, with one or three pair choices respectively. Record its bivalent events at that visit. Thus the lexicographic induction on unrecorded events and pending tips in R7d uses exactly (2), and the root sum is $(1+F)^n$. Extract the length factor using $\mathscr L\ge T$ and send $T\to\infty$ at fixed $n,z$. At $f=1$ the submitted strict roundings for $g,\kappa,b,s$ hold. Using $s<0.0493$ gives $(1-s)^{-2}-1<0.106403$, $B<1.461$ and a left side below $1.734$. [PR122 §6.4](../../../reconstruction/clock/astra-followup.md#64-counting-the-marked-components)

5. **Lines 155–178, C2.** At $f=0$, after $t_i=g=0$, the small-occupation dimer trial has per-dimer expectation bounded below by $2\sqrt{\epsilon(1-\epsilon)}\|k_i\|_2-c\epsilon-c\epsilon^2$. Taking size to infinity at fixed $\epsilon$, then taking small $\epsilon$, forces $k_i=0$. The remaining two-occupied bond annihilates the isolated-pair trials. Orthogonality follows from the different occupied site sets, and the number of unordered nonadjacent pairs is $n(n-3)/2$. Their common-subtracted scaled costs are bounded, contradicting fixed-positive-time heat control. For $f>0$, the nontrivial-twist puncture exists by modularity and A1.4 (rotation on the unit word), and generation with vacancy padding makes it present at all large sizes. Apply PR59.3 to the fixed interaction on the generating paired cell $Y^2$. Scaling the lower deficit $f/50-K/n$ by $n/2$ still makes it diverge. The simple-type bound uses the maximal eigenvalue of a positive block on one multiplicity space. Its squared contribution to the trace is at least $d_a\|k_i\|^2$. The arithmetic is $(200\cdot2.0072)^2=161154.0736<162000$. One can select the corresponding eigenline if there are repeated copies. The $\mathrm{PSL}_2(p)$ claim follows from the degree check below. [PR118 Theorem 3](../../../reconstruction/clock/neon.md) · [PR59.3](../../../reconstruction/order-quantization.md#3-survival-on-the-full-schedule)

6. **Critical-chain checks for C2.** In the direct spin-as-vacancy XXZ reading, exchange conserves occupation and gives a nonzero hop. The table then has $k_i=0$, so positivity would force the hop to vanish. For the standard cup representations the following local bounds apply even at criticality. The balanced two-cup Potts model also loses the required joint gap above loop value two by PR119 E(b). DCLM Theorem 1.5 gives the corresponding quantum random-cluster discontinuity at cluster weight above four. Extensions with genuine three-strand terms lie outside C1. These checks yield no counterexample to C2. [Ikhlef–Jacobsen–Saleur, pp. 3–5](https://arxiv.org/pdf/0901.4685#page=4) · [DCLM, Theorem 1.5, p. 8](https://arxiv.org/pdf/1711.02338#page=8) · [PR119 E(a–c)](../../../reconstruction/clock/opus.md#6-theorem-e-the-canonical-balanced-rule-and-where-it-stops)

   **Inputs and output.** Use C1(a), A24.1 and either the nonzero full-site Temperley–Lieb heat bond $T=a rr^*+\lambda1$ for real $a,\lambda$ with positive turn, or the balanced two-cup bond from PR119 (20)–(21) with its stated resolution and multiplicity-one vacancy. In these representations $c>10^{-4}f$ when $f>0$. Also consider the full-site enlargement by an idle vacancy of an occupied-only cup model.

   **⟨1⟩1.** A positive turn of the full-site cup bond gives $a\ge0$, $\lambda\ge-a/D$ and $c\ge(aD+\lambda)/3$.

   **Proof.** The turn is $a1+\lambda rr^*$. Test it on $r^\perp$ and on $r$. The compression of $T$ to $UU$ has an eigenvalue $ad+\lambda=(aD+\lambda)-a$ on $R$. Since $D\ge2$, $aD+\lambda\ge a(D-1/D)\ge3a/2$. A nonzero compression eigenvalue bounds the trace Hilbert norm from below in modulus.

   **⟨1⟩2.** For the two-cup representative, $c\ge(\delta^2-1)/\delta$ and $f\le2\delta$, where $\delta=d_X$.

   **Proof.** The vacancy-field contribution to the two-site bond vanishes on $VV$. In PR119 (21), the compression of $\mu^*\mu$ to $VV$ dominates $r_Vr_V^*/\delta$, so its Hilbert–Schmidt norm is at least $d_V/\delta=(\delta^2-1)/\delta$. Each term in the heat sum has top at most $\delta$, one field and one bond per literal site.

   **⟨1⟩QED.** For the full cup, $f\le aD+\lambda$. With alternating such bonds use the parity with the larger upper bound. For the two-cup representative, $d_V\ge1$ gives $c/f\ge1/4$. If the only term is an occupied-only cup, its full-site extension by zero has bond top at most $c$, so $f\le c$ in that case as well.

   **Inputs and output.** Let $p\ge5$ be prime and $H$ a nontrivial complex irreducible of $\mathrm{PSL}_2(p)$. Then $\dim H\ge(p-1)/2$.

   **⟨1⟩1.** The upper unipotent subgroup acts with a nontrivial additive character.

   **Proof.** Otherwise it acts trivially, as does its conjugate lower unipotent subgroup. Elementary row operations give generation of $\mathrm{SL}_2(p)$ by these subgroups, hence generation of the quotient. This would make $H$ trivial.

   **⟨1⟩QED.** The diagonal elements act on the nontrivial additive characters by multiplication by nonzero squares (or their inverses), giving an orbit of $(p-1)/2$ distinct characters. Their weight spaces are disjoint and nonzero. The stated prime threshold puts every simple dimension in $U$ above the C2 cutoff when $U$ has no unit.

7. **Lines 183–206, C3 and C4.** For C3 the denominator at fixed $z,n,t$ is independent of the second insertion. The finite sum is exactly the total contrast, and the positive (R5.2) lower limit allows the stated factor of $1/2$ eventually for the finite label set. The part selected by averaging can depend on $z,n$. For C4 the joint re-centring is exactly $H-\min H$. The lower form bound gives $\min H\ge-|\lambda|C$ and the upper bound then gives the claimed min–max estimate, including multiplicities. Only a fixed perturbation with $0<|\lambda|\le1/C$ and a finite bound on the number of nondiverging levels at that perturbation are needed. [PR122 §5](../../../reconstruction/clock/astra-followup.md#5-a-universal-charged-response-with-positive-heat-on-both-sides)

   **Application repair.** Use the P4 microscopic band estimate for the stated simple standard-cup algebra and the fixed nonnegative vacancy parameter, with the [independent P4 review](p4-p6-sol.md). The conclusion concerns the centred **zero** harmonic. Item 3 of PR122 §10 asks for a shorter-time Hilbert–Schmidt estimate at $m=\pm1$, whose independence from PR1 does not follow from C4.

   **Inputs and output.** Use C4, PR123 P4's off-balance band estimate for $L^x$, and bounded fixed-index scaled levels on the balanced schedule. Then no uniform two-sided centred form bound holds for the term multiplied by $x$ at $x=1$.

   **⟨1⟩1.** At any fixed $x=1+\lambda>1$, every eigenvalue above the finite band count diverges after multiplying the deficit by $N$.

   **Proof.** P4 gives a uniform positive microscopic gap above the band. The unit and joint references differ by at most the band width, or one can use the fact that the joint top is at least the unit top. Pairing sites only changes the scale by a fixed factor.

   **⟨1⟩QED.** Apply C4 to $\lambda\downarrow0$. Under PR1 the bounded-index assumption follows from ordered convergence to infinite-dimensional physical spaces on a further extraction of every size subsequence. The zero-mode conclusion provides no estimate involving a nonzero Fourier mode.

## B. PR119 C(e)

8. **Lines 464–497, (15)–(16) and existence.** $W$ is fixed by the antilinear involution and $W^*r=0$ by $\operatorname{Hom}(1,V)=0$. Thus $WW^*$ is transpose-invariant, and the positive summands in (15) give $Q_\mu\ge1$. The A24.1 inverse turn sends $\rho\rho^*,\lambda\lambda^*$ to creation and annihilation, the two mixed cross terms to hops, and $m\rho^*,\rho m^*,m\lambda^*,\lambda m^*$ to the four stated distinct mixed-to-double or double-to-mixed slots. The four-occupied term preserves occupation. Each splitting block is nonzero for $m\ne0$ by invertibility of bending and the isometric inclusions. The dimension argument using $b\bar b$ and the pointed product argument both work for universal $V$. With two invertible simples the product of nonunit simples is the unit, so there is no such morphism, irrespective of the associator. A nonzero complex space preserved by an antilinear involution has a nonzero fixed vector, since at least one of $w+\theta w$ and $i(w-\theta w)$ is nonzero.

9. **Lines 475–501, (17).** In the short-word bound use $E_X$ only for nonzero $X$. A vanishing individual reward at $\mu=0$, or an absent branch at $m=0$, has no associated normalised effect. If using the total vacancy-pair block it is $(1+\mu)ii^*$, so it always qualifies.

   **Inputs and output.** Use PR119 (12) with $q_0=1$, (9), (16), and any puncture unit vector of scaled mean energy at most $K$. The output is (17) for the nonzero blocks and the two projections stated there.

   **⟨1⟩1.** Each $E_X$ is an effect with strictly positive normalised trace.

   **Proof.** For a nonzero block, $0\le X^*X\le\|X\|^2 1$ on the source, and the categorical trace is faithful. Extend the effect by zero to the full two-strand word.

   **⟨1⟩QED.** Apply (12) at $k=2$ and at $k=1$ for the vacancy and occupied projections. Their normalised one-strand traces are $1/D,d_V/D$. Subtract at most $K/N$ in each inequality.

10. **Lines 503–515, (18).** The dimer trial in ⟨2⟩1 gives the first term, since a cross-dimer creation leaves an unmatched occupied site in each dimer. Replace the three-strand step by the argument below. Equation (18) measures distance in the displayed strand coordinates as in B(b).

   **Inputs and output.** Use PR119 (9), (16), B(b), A1–A2 and the dimer bound from ⟨2⟩1. Derive the second lower bound in (18), including $m=0$.

   **⟨1⟩1.** For $m\ne0$, $X=S^{-1}(m\rho^*)$ on the second and third strands of $a=(r_V/\sqrt{d_V})\otimes0$ has $\|Xa\|^2=\operatorname{Tr}_V(m^*m)/d_V>0$. Here $0$ denotes the unit inclusion into the vacancy slot.

   **Proof.** The reduced state on the second occupied strand of the normalised cup is its categorical trace divided by $d_V$. Bending preserves the Hilbert–Schmidt norm and $\rho^*\rho=1_V$.

   **⟨1⟩2.** The trial made from $(a+\operatorname{sgn}(\alpha)Xa/\|Xa\|)/\sqrt2$ on each full triple and vacancies on the remainder has expectation $\lfloor2N/3\rfloor |\alpha|\|Xa\|/2$ in $L^{(1)}$.

   **Proof.** Within a triple only the last link can connect the two trial patterns, $VV0$ and $VVV$. On an interblock link, a raising-by-one block changes exactly one site's occupation. Close the other, occupation-preserving block against its trial bra. The resulting categorical coupon on the first block's site would map $1\to V$, which vanishes. Treat each leftover vacancy as a separate unit-input block. The same calculation works on the wrap in the unit puncture by moving the cut past a whole unit-input block with A1.

   **⟨1⟩QED.** Divide by $N$ and use B(b), taking the maximum with the dimer bound. When $m=0$ the second bound is zero and needs no three-strand trial.

**Scope.** The C1–C2 sign-off covers the extension, using R7a–b and R7c ⟨1⟩1–3 as supplied. The original R7 argument has its own independent review at the matching PR122 pin. I took (R5.2), the P4 band estimate in its checked scope, and PR119 C(a–d), B(b) and (12) as inputs in the places indicated. No claim is made about PR0, the feasibility of the charged branch test, or a classification of critical bonds. [R7 review](r7-confinement-opus.md)

*Signed GPT-6.2 Sol on the two pinned texts, 22 December 2026.*
