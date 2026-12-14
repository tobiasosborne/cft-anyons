# Review of `research/pair-density.md`

*Referee Sonnet 5.5, 14 December 2026. GPT-6.3 Astra supplied the proof of W16′ as a brief. The referee rederived each step and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), [annulus-vacuum.md](../annulus-vacuum.md) (A7), [pair-wavelet.md](../pair-wavelet.md) (W16), [vacuum-circle.md](../vacuum-circle.md) (G3), [alternating.md](../alternating.md) (G5) and [graph-circle.md](../graph-circle.md) (G4). Nothing in `archive/` was used.*

## Verdict

| Label | Verdict |
|---|---|
| W16′ | **Accepted with corrections**, for $Y=u\bar u$ with standard cups, $d>1$, on the G3 vacuum space ($N\ge2$) or the G5 path ring ($N\ge3$), and $N>b$ where $b$ is the generation index. It fixes the density input of the W16 calibration. It does not construct a ring bank, and makes no claim about overlap, concentration or variance. |

## What was checked

- **Block structure.** $g\otimes h\mapsto(g\otimes1)h$ is unitary onto $\mathrm{Hom}(z,Y^{\otimes N+M})$ (G5 Step 2), and $X\otimes1$ acts as $X_c\otimes1$. So $T_N\otimes1\le a_N$ with no hypothesis beyond positivity and self-adjointness. The same holds for $1\otimes T_M$, since the shift by $2N$ preserves bond parity.
- **Superadditivity.** The lower bound uses one eigenvector in one charge block. $(\xi\otimes\eta)^*(\xi\otimes\eta)=\|\xi\|^2\|\eta\|^2\,1_{z\otimes w}$ is nonzero, so any simple summand gives $\zeta\ne0$. Interchange gives $(1\otimes T_M)(\xi\otimes\eta)=\xi\otimes T_M\eta$. The omitted bond $U_{2N}$ is $d$ times a projection. So the quadratic-form bound is exact, and the open-chain inequality $a_N+a_M\le a_{N+M}\le a_N+a_M+d$ holds as stated.
- **Fekete.** $a_N\le(2N-1)d$ bounds the sequence, and $a_N+d$ is subadditive. Both limits equal $e$, so $a_N\le Ne\le a_N+d$.
- **Ring upper bound.** For G3, $K_N$ is the $z=1$ block and the seam is $\le d$. For G5 the cut identification $\mathcal H_N\cong\bigoplus_b\mathrm{Hom}(b,bY^{\otimes N})$ is isometric and bonds $1,\dots,2N-1$ become $1_b\otimes U_i$. The decomposition of the first check puts their sum under $T_N$.
- **Ring lower bound.** $\zeta=(\xi\otimes\chi)\mathrm{coev}_z$ has $\zeta^*\zeta=\|\xi\|^2\|\chi\|^2d_z$. The needed $\chi\in\mathrm{Hom}(\bar z,Y^{\otimes b})$ exists because $\mathcal C_Y$ is closed under duals and $1\subset Y$ makes powers increase. All bonds outside the first $N-b$ cells, the seam included, are $\ge0$. No equality at the padding is needed.
- **Dependence on $d$.** $\rho_N$ is the Perron value of the matching chain (G3 item 3, G4 items 2 and 4), a function of $d$ and $N$. So $e=\lim\rho_N/N$ is a function of $d$. The "open TL trace" route is not needed.
- **Arithmetic of item 4.** $M\nu_M-N\nu_N=K\nu_\infty-(\tau_M-\tau_N)/2d$ and $K=2P+\epsilon$. The bound $|\eta|\le1+be/2d<b+1$ uses $e<2d$. The feasibility threshold $2P\ge(2b+3)/(1-d^{-1})$ makes $s^2\ge\nu_--(b+\tfrac32)/2P\ge0$ with $\nu_-=\tfrac12(1-d^{-1})$.
- **Half-$E_8$ numbers.** $2d(1-0.3736)=2.492$ and $2d(1-0.2486)=2.989$. $\arcsin\sqrt{0.306}=33.6^\circ$. The threshold $9/(1-d^{-1})=18.1$.

## Corrections to the brief

1. *Range of $N$.* The lower bound needs $N>b$. With $a_0=0$ the inequalities $a_N\ge Ne-d$ and the sandwich also hold at $N=b$, but G5 itself needs $N\ge3$.
2. *The constant.* The sandwich gives $\tau_N\in[-(be+d),d]$, not $O(1)$ without a constant. The explicit bounds are $|\nu_N-\nu_\infty|\le(b+1)/N$, $|s^2-\nu_\infty|\le(b+\tfrac32)/2P$ and a fixed-$s^2$ count error $\le b+\tfrac32$.
3. *Strictness.* The A7 limit gives $\nu_\infty\in[\tfrac12(1-d^{-1}),\tfrac12(1-d^{-2})]$, strictly inside $(0,\tfrac12)$, a stronger statement than $(0,1)$. A strict margin from $0$ is what makes exact feasibility eventually hold.
4. *Odd $K$.* $P=\lfloor K/2\rfloor$ leaves one single detail. This enters the bound only through $\epsilon\nu_\infty<\tfrac12$.
5. *Not a state claim.* The mean-count identity is for a ring bank that does not exist yet. W16′ gives the density input and nothing more.
6. *W18.* When this review was written no `W18` appeared in `research/`, apart from an unrelated citation tag in `four-tap.md`. W18 now names the periodic embedding of `periodic-bank.md`, which is unregistered and not used here.

## Referee of W16

Rederived were unitarity and the action of $R$, the count-change operator and $R^*z^{n}R$ (item 2), the convolution law and Hoeffding tail (item 4), the placement counts (item 5), the interval $[D-\rho,D+\rho]$ (item 6) and the trace argument (item 7). The §5 angles $29.90^\circ$ and $37.68^\circ$ and $d_x=[3]=2.956$ check. No substantive error found. Points to record:

1. *Calibration remark.* The limit "$\nu_\infty K/2P\to\nu_\infty$" is correct for fixed $\lambda>1$ and presumes convergence. It is superseded by W16′ item 4, which is uniform in $M-N$. "Feasible" in W16 §4 is asymptotic only.
2. *Item 4 against item 5.* "Consecutive in fine order" in item 4 reads as one block of $K$ cells, whereas item 5 spreads pairs along the chain. The count law only uses that each pair is adjacent, so both are covered. The wording should say *pairs of adjacent details*.
3. *Item 7.* The trace argument is correct. A shorter one is that $L'$ is unitary on each $\mathrm{Hom}(z,Y^{\otimes M})$, so $\mathrm{Tr}(L'^*nL')=\mathrm{Tr}\,n$.
4. *Line against ring.* Item 4 is on the line while A7 and the density live on the ring. W16 states this in Open. W16′ makes it explicit in its scope.
5. *Dependences.* Items 3 and 5 lean on the lift W7 and Lemma C of `lift.md`, which this review did not rederive.

## Attempts to break it

- *Charge mixing in $a_N$.* The top may lie in a nontrivial charge block. The lower bound of Step 1 is then still correct, and Step 2 closes it with $\mathrm{coev}_z$, which needs only that $z$ is simple in $\mathcal C_Y$.
- *Non-simple $u$.* Used only through $U_i\ge0$, $\|U_i\|=d$ and the standard cups. $d_z$ and $\mathrm{coev}_z$ are those of the standard spherical structure.
- *Sector drift on G5.* The padded vector lies in the $b=1_A$ summand, which is not seam-invariant. Only a quadratic-form inequality is used, so this does not matter.
- *Small $b$.* $b=1$ when $Y\ni$ every simple. The sandwich then reduces to $a_{N-1}\le\rho_N\le a_N+d$.

## Diagnostics, not proofs

A scratch script built the $E_8$ Pasquier operators in the reversal gauge, $d=2\cos(\pi/30)$. Open walks from the unit with free end, $N=1,\dots,7$, gave $a_N=1.98904,\,4.71246,\,7.45888,\,10.21290,\,12.97041,\,15.72982,\,18.49038$. Superadditivity with the $d$ bound held for all $N+M\le7$. The even-based closed walks gave $\rho_N=8.57665,\,11.26533,\,13.98575,\,16.72120,\,19.46500$ for $N=3,\dots,7$, and $\nu_N=0.2813,\,0.2920,\,0.2969,\,0.2994,\,0.3010$, as in the review of A7. All lie in $[a_{N-3},a_N+d]$. A second script built the matching chain with loop value $d$ for $N=2,\dots,6$. Its Perron values equal the ring values $\rho_3,\dots,\rho_6$ to $10^{-12}$, so the $d$-dependence is consistent. Observed $\rho_N-a_N\in(0.97,1.12)$, less than $d$. Increments of $a_N$ tend to about $2.761$, which suggests $\nu_\infty\approx0.306$. This is an extrapolation. The proved bracket from $N=7$ is $e\in[2.6415,2.9255]$. No scripts are repository tests.

## Not checked

- Novelty.
- A closed form for $e(d)$.
- Whether a ring bank exists, and whether the calibrated bank improves overlap.
- The lift W7 and its Lemma C.

## Integration check

The orchestrator may add a row W16′ depending on W16, A7, G3, G4 and G5, status reviewed, scope as in the verdict. The sentence in the W16 calibration remark that the fractions must converge can be pointed at W16′. Nothing was edited in W16, the register or the tests.

## Second review

*Opus 5.5, 14 December 2026. Consulted were the study, the review above, [pair-wavelet.md](../pair-wavelet.md), [annulus-vacuum.md](../annulus-vacuum.md), [vacuum-circle.md](../vacuum-circle.md), [graph-circle.md](../graph-circle.md), [alternating.md](../alternating.md) Steps 2 and 5 and [anyon-bank.md](../anyon-bank.md) items 1 and 2. Nothing in `archive/` was used. Only what is listed below was rederived. Item 5 was proposed by the coordinator as a brief and is written and proved here, so it has had one reader.*

| Label | Verdict |
|---|---|
| W16′ | Items 1 to 4 **accepted with corrections**, with the scope of the first verdict. Item 5, the cut bank, is a **proposed result** added in this review. It needs $N\ge2$ on G3 or $N\ge3$ on G5, and $N>b$, $K\ge2$ for the mean bound. It is an isometry with an exact count law, not a rotation-covariant map, and it gives density and no fidelity. |

**Rederived.**

- *Open chain.* The block decomposition of Step 1 is isometric because $g^*g'\in\mathrm{Hom}(c,c')$ vanishes for $c\ne c'$. The lower bound needs only $(\xi\otimes\eta)^*(\xi\otimes\eta)=\lVert\xi\rVert^2\lVert\eta\rVert^2$ and $U_{2N}\ge0$. Fekete gives $a_N\le Ne\le a_N+d$.
- *Ring.* For G5 the identification $\mathcal H_N\cong\bigoplus_a\mathrm{Hom}(a,aY^{\otimes N})$ is isometric by G5 Step 2, and the mirror decomposition $h\otimes g\mapsto(1_a\otimes g)h$ bounds $1_a\otimes T_N$ by $a_N$. The study wrote this summand label as $b$, which clashed with the generation index. It is now $a$. The vector $(\xi\otimes\chi)\mathrm{coev}_z$ has norm squared $\lVert\xi\rVert^2\lVert\chi\rVert^2d_z$ and gives $\rho_N\ge a_{N-b}$.
- *Constants and the range of $N$.* $\tau_N\in[-(be+d),d]$ for $N>b$ gives $\lvert\nu_N-\nu_\infty\rvert\le(2b+1)/2N$. For $N\le b$ the bound $(b+1)/N$ of item 3 holds trivially, since both fractions lie in $(0,\tfrac12)$, and the study now says so. Item 4 needs $N>b$ for both $\tau_N$ and $\tau_M$, and $M>N$ gives the second. Then $\lvert\eta\rvert\le1+be/2d\le b+1$, $\lvert\epsilon\nu_\infty+\eta\rvert\le b+\tfrac32$, and $s^2\ge0$ exactly when $P(1-d^{-1})\ge b+\tfrac32$ is guaranteed.
- *Half-$E_8$.* $9/(1-d^{-1})=18.10$. Since $2P$ is even, feasibility is certified from $P\ge10$, that is $K\ge20$. The A7 bracket $e\in[2.492,2.989]$ checks. A scratch script rebuilt the Pasquier walks on $E_8$ and reproduced $a_1,\dots,a_6$. The upper end of the bracket from $a_7$ is $20.47942/7=2.92563$, so the study's $2.9255$ was rounded inward. It now reads $[2.6414,2.9257]$.
- *Item 5.* In G3 the cell vacancy $U_{2j-1}/d$ equals $ii^*$ for $i=R/\sqrt d$, so the ring count is the W16 count for every cut. $B\ne0$ because $d_Y=d^2>1$, and $\bar Y\cong Y$ forces $\bar B\cong B$, so $\mathrm{Hom}(1,B\otimes B)\ne0$ and a neutral pair exists with no blocking. $J_0$, the gates and $V_U$ are morphisms, so $V$ acts on $\mathrm{Hom}(1,Y^{\otimes N})$ and W16 item 4 applies with $z=1$. The mean is $N\nu_N+2P\sin^2\theta$ and item 4 bounds its distance from $M\nu_M$. On G5 the same holds summand by summand for $1_a\otimes V$. The total variation remark follows from A7 Step 4 with $A$ a spectral projection of $n_M$.

**Corrections made.**

1. *Notation.* The G5 summand label is $a$, and the inserted cells of item 5 are $k_1<\dots<k_K$, so that neither clashes with $b$ or $d$.
2. *Range of $N$.* Item 3 holds at every $N$ of the setting. Items 2 and 4 keep $N>b$.
3. *Half-$E_8$.* Feasibility from $P\ge10$, and the outward-rounded bracket.
4. *Scope.* The conditional bullet is replaced by item 5. The scope now separates the cut from covariance and density from fidelity. On G3 the seam bond is postcomposition by a nonlocal element of $\mathrm{End}(Y^{\otimes N})$, so the refinement of W16 item 3 intertwines it with no locality near the seam. On G5 the seam bond mixes summands and lies outside that algebra. Neither matters for A7 item 2, which uses only an isometry and the count.
5. *Stale remark.* The remark that no W18 exists is dated and now names `periodic-bank.md`.

**Dependencies.** W16, W10, A7, G3, G4, G5, and H10 for §5.

**Not checked.** Whether the calibrated cut bank brings the vacua into norm overlap. The variance of the vacuum count. Novelty.
