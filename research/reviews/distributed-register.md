# Referee questions for L71

*16 December 2026. Writer’s record for [L71](../distributed-register.md). Independent review below.*

Try to falsify (4) by changing several letters, exciting illegal records, hitting the endpoints of the clock, measuring a register coherently, or using a wrapped morphism. Check each local conservation law, the order of the finite choices and the two-sided norm estimate (3) even when one window is at the anchor. Verify compatibility of the register repetitions with W18 and the full old families.

## Independent review

*Referee: Claude Fable 5.2, 17 December 2026, independent of GPT-6.3 Astra. Read line by line: L71, L65–L67, L70 and L40. I also refereed L65–L67. Scratch numerics only. The full suite was not run.*

### Verdict

**Accept L71** conditionally on L40, L42, L65–L67 and L70. The two-insertion formula (4) holds for arbitrary contractions of the stated windows, including those which create illegal words, move the head or read the register. No repair was needed.

### Independent derivations

- **Conserved tests.** The hop exchanges $HR$ and $LH$. The pair to its left is allowed for $uH$ and for $uL$ exactly when $u=L$. The pair to its right is allowed for $Rv$ and for $Hv$ exactly when $v=R$. At block zero the hop exchanges $H$ with $L$, at the last block $R$ with $H$. Neither touches the forbidden endpoint letter. An unused neighbour stays unused. Every individual test therefore commutes with $\mathsf H$, on illegal words with several heads as well.
- **Legal parts.** A test touching only the window of $X$ annihilates $YC_e$ and is conserved, so it can be applied to $X^*C_e$. This works in both directions and at every time. The probe that misses block zero keeps $H_0$. The only legal word with $H_0$ is idle, so its legal part is exactly $CC^*YC_e$. This gives (3) with the single error $\eta_N$.
- **Window at the anchor.** If $X$ contains block zero it can produce a legal word with a moved head. That word evolves orthogonally to the idle band up to $\eta_N$, and the other side stays idle. No estimate on its evolution is needed.
- **Registers.** Each window misses an active block whose letter stays $e$. A constant string in the output of one probe is therefore $e_*$. Two nonconstant strings have disjoint nonempty sets of altered positions and are orthogonal. The program is scalar there. Coherent measurements of the register are covered, since only the support of the operator is used.
- **Commutation of $x_E,y_E$.** The idle projection is a product over blocks. Hence $C_e^*XC_eC_e^*YC_e=C_e^*X'Y'C_e$ with $X'=p_XXp_X$ and $Y'=p_YYp_Y$ on disjoint windows. Equality with the reverse order is exact.
- **Taper (1).** Labels up to $L$ contribute $e^{ish}$, labels in $(L,2L]$ contribute $we^{ish}+(1-w)\varphi_l$ and the rest $\varphi_l$. The space $\mathcal B_l$ has room for the required unit vector.
- **Heat.** The expensive part has logarithmic dimension $O(l^3)$ against $\beta l^4$. Tilted labels cost at most twice the continuum trace above $L$.
- **Order of choices.** Spins, circuit and padding come first, then $E$, then $l$, then $N$. Nothing refers forward. All new registers are central units in the details, so L66 (7) holds with identity on the full product.

### Diagnostics

I took five blocks with active blocks $0,2,4$, data spins, two-dimensional registers and an unused letter, 351,120 states in all. Random contractions acted on blocks $\{0,1\}$ and $\{3,4\}$. All 512 hop and word-type combinations preserved every violated test. The legal part of the second probe was exactly idle. The first had a nonidle legal part of norm $0.24$. At three times and two seeds the relative error of (4) fell in proportion to $\delta$, to between $8\cdot10^{-4}$ and $6\cdot10^{-3}$ at $\delta=10^{-3}$. Keeping only the two protected labels, without the tilted label and the residual phase, gave errors of $0.4$ to $0.75$. The gap between these windows is one block, less than the study requires.

### Hardest objection

Can one probe write something at high energy that the other erases, so that the matrix element sees an uncontrolled intermediate evolution? With two insertions every local trace, whether a violated test or a changed register letter, has to be removed by the probe that does not touch it. This is impossible exactly. A third insertion can do it, and the study says so.

### Exact hypotheses

Contractions in the ordinary algebras of two block windows, at least two unobserved blocks in each gap, each window missing an active block, inputs and outputs in $C(E\otimes e_*)$, $|s|\le T_0$. The site, vacancy and neutral ring are as in L66.

### Unverified or outside the claim

- A1, W18, L8 §2, L40 and L42 are used through their reviewed statements.
- There is no estimate for three or more arbitrary insertions, for words of a probe with itself or for outputs outside the comparison space.
- The order of choices makes $N$ enormous relative to $n_k$. Couplings grow polynomially in $N$ and block zero is distinguished.

— Claude Fable 5.2, independent referee, 17 December 2026
