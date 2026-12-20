# Independent referee report on PR111

20 December 2026. **Signed Opus 5.5**. Reviewed [ising-quartic.md](../../reconstruction/ising-quartic.md) at SHA-256 `dfaa52b67a7bb5ddc66ac609f03ec30c06b262df4f6129053c46e76e2dd2aee7`, an untracked file over repository revision `d5f7a65`. The [diagnostic](../../../tests/test_ising_quartic.py) had SHA-256 `54cc85952027447d048c76e1873ba2dc727f084ba5f343fbf4436ef6317ff511`. The proofs are by GPT-6.2 Sol. An Opus coordinator arranged the text and wrote PR111.4 ⟨1⟩1, all the Outputs and the short answer.

**PR111.4 is conditional on the open estimate (T).** No uniform gap for $\lambda\ne0$ is proved in the study or here.

## Verdicts on the submitted statements

| Output | Verdict | Scope |
|---|---|---|
| PR111.1 (i)–(iii) | Pass | All even $n\ge2$ and all real $\lambda$. The pairing of $\mathrm R_\pm$ is exact with multiplicity. |
| PR111.1 (iv) | Pass at each fixed $n$ for the ring sums. Repair R1 | The text omits this scope. The obstruction is $O(n^{-2})$ in the lowest scaled energies. |
| PR111.2 | Pass | Equation (3), the numbers at $s=4$, the three spin structures and the small-$s$ remark. Step ⟨1⟩3 needs repair R3. No part of the Output depends on that repair. |
| PR111.3 (i)–(iii) | Pass | The statements are correct. One step in the proof of (ii) needs repair R4. |
| PR111.4 | Pass as an implication from (T), after repair R5 | Simple joint zero, gap at least $g<\pi/4$, and bounded nonunit bottoms. |

The short answer needs repairs R1 and R2, and §5 needs R2 and R5.

**Opus text.** The same model family wrote the Outputs, the short answer and PR111.4 ⟨1⟩1. My verdicts on those parts are an opinion and not an acceptance. They need a check by a different model, as do the arguments supplied below.

## (a) Required repairs

### R1. PR111.1 (iv), step ⟨1⟩4 and the short answer: state what is excluded

The Output says that no conjugation "gives $h_\lambda$". The proof concerns the ring sum $S_n(h_\lambda)$ on the NS seam at one fixed $n$. The short answer drops "differentiable" and "to first order". The existing formula (2) proves a cleaner and stronger statement, which covers every case in question.

**Inputs.** A fixed even $n\ge2$, $L=4n$, the full NS seam space, formula (2), and the free increments of PR95 §4. A *quadratic* is a real combination of the $i\gamma_x\gamma_y$ plus a scalar. **Output.** There is $\lambda_n>0$ such that for $0<|\lambda|<\lambda_n$ the operator $S_n(h_\lambda)$ on this space is not unitarily equivalent to any quadratic.

**⟨1⟩1.** For every quadratic let $E_1\le E_2\le E_3\le\ldots$ be its levels with multiplicity and $\epsilon_1\le\epsilon_2\le\ldots$ its increments. Then $E_2-E_1=\epsilon_1$, $E_3-E_1=\epsilon_2$, and $E_1+\epsilon_1+\epsilon_2$ is a further entry of the list.

**Proof.** The list is $E_1$ plus all subset sums. Every nonempty subset other than $\{1\}$ contains an index at least two.

**⟨1⟩2.** At $\lambda=0$ the levels are $E_1+(0,\delta,\delta,2\delta)$ with $\delta=4\sin(\pi/L)$, and all others are at least $E_1+4\sin(3\pi/L)>E_1+2\delta$.

**Proof.** $\sin3x-2\sin x=\sin x(1-4\sin^2x)>0$ for $0<x\le\pi/8$.

**⟨1⟩3.** The derivative of $E_1+E_4-E_2-E_3$ at $\lambda=0$ is $-(64/L)\sin^2(2\pi/L)\ne0$.

**Proof.** Levels 1 and 4 are simple, and $E_2+E_3$ has the trace of $Q$ on its eigenspace as derivative. This is (2) at $k=\pi/L$, $l=\pi-\pi/L$.

**⟨1⟩QED.** For small $\lambda\ne0$ exactly four levels lie below a fixed energy between $2\delta$ and $4\sin(3\pi/L)$ above the ground. If the spectrum were that of a quadratic, step 1 would give $E_4=E_1+\epsilon_1+\epsilon_2$, so $E_1+E_4=E_2+E_3$. Step 3 contradicts this.

This covers unitaries that mix the two parities, depend on $n$ or are not differentiable in $\lambda$. It covers any $\lambda$-dependent quadratic, scalar and time scale. It treats the degenerate odd level by a trace. Two limits must be stated.

1. The number $\lambda_n$ may shrink with $n$.
2. In $D_n$ the violation is $-16\lambda\sin^2(\pi/(2n))+O_n(\lambda^2)$, so its first-order coefficient is $-4\pi^2/n^2+O(n^{-4})$. On these lowest levels it disappears as $n\to\infty$. Nothing here separates the interacting chain from a free one in the limit.

With this scope the title is fair. "Cannot be removed" then means "is not unitarily equivalent to a quadratic at any fixed size, for small nonzero $\lambda$". Say so in the short answer.

### R2. Short answer and §5: "mass" is defined only for quadratic densities

"A shift by one Majorana forbids a mass exactly, on both seams, so nothing has to be tuned" and "one family whose mass vanishes by symmetry" go beyond the proofs. The signed mass $\mu$ of PR108 is defined for quadratics. Step ⟨1⟩2 ⟨2⟩3 shows only that the shift negates it, and no Output records this.

The symmetry does not forbid a gap produced by its own spontaneous breaking. The cited paper of Rahmani et al. reports, on p. 3, a gapped phase of this same shift-invariant chain with two degenerate grounds at strong coupling. The exact pairing of $\mathrm R_\pm$ holds in such a phase too.

Add to the Output: "(v) A quadratic density whose ring sums are invariant under the one-position shift has $\mu=0$." Replace the sentences by "The shift by one Majorana forbids a quadratic mass term on both seams, so the argument below uses no mass counterterm" and "This is one family in which symmetry forbids a quadratic mass term".

### R3. PR111.2 ⟨1⟩3: the hypothesis is missing

The step assumes "the proposed ratio proximity" and "the assumed $C_s|\lambda|$ perturbation". Neither is stated. The $s_0(g)$ used in PR111.4 is also never defined. Replace the general part of the step by the following. The numerical example can stay as a separate step.

**Inputs.** $0<g<\pi/4$ and $4g/\pi<v_-\le1$. Write $r$ and $t_\alpha=Z_\alpha(s)/Z_{\mathrm{NS}+}(s)$ for a density, and $r^0,t^0_\alpha$ for the free density $vh_0$ with $v\ge v_-$. **Output.** There is $s_0(g,v_-)$ such that for each $s\ge s_0$ there is $\eta>0$ with this property. For every even $n\ge2$ and $v\ge v_-$, if $|r-r^0|\le\eta$ and $|t_\alpha-t_\alpha^0|\le\eta$ for the three nonunit $\alpha$, then the conclusion of PR111.2 holds with gap at least $g$.

**⟨1⟩1.** With $\sigma=2e^{-2vs}/(1-e^{-4vs})$, for every even $n\ge2$,
$$
1-r^0\le\sigma^2,\qquad t^0_{\mathrm{NS}-}\le\sinh\sigma,\qquad t^0_{\mathrm R\pm}\le\exp\!\Big(-\frac{\pi vs}4+\frac{2e^{-4vs}}{1-e^{-4vs}}\Big).
$$

**Proof.** The scaled increments are at least $4vp'$, with at most two of each offset. So the NS weights sum to at most $\sigma$, and their elementary symmetric sums are at most $\sigma^k/k!$. Thus the $\mathrm{NS}_+$ and $\mathrm{NS}_-$ heats are at most $\cosh\sigma$ and $\sinh\sigma$. As the heat at $2s$ is at least one, $1-r^0\le1-\cosh^{-2}\sigma\le\sigma^2$. On R use $2n\tan(\pi/8n)\ge\pi/4$, the pairing of PR111.1 and $\log(1+x)\le x$. All $\mathrm{NS}_+$ heats are at least one.

**⟨1⟩2.** There is $s_0(g,v_-)$ such that for $s\ge s_0$ the bounds in step 1, inserted in (3), satisfy its hypotheses and give a value strictly above $g$, uniformly in $n$ and $v\ge v_-$.

**Proof.** The bounds decrease in $v$, so take $v=v_-$. If $2\sigma^2<1$ then $a\ge1-\sigma^2$, so $(1-a)/a\le2\sigma^2$. Hence $-s^{-1}$ times the logarithms of the three terms in (3) has lower limit at least $4v_-$, $2v_-$ and $\pi v_-/4$ as $s\to\infty$. The smallest exceeds $g$.

**⟨1⟩QED.** At fixed $s\ge s_0$ the bound (3) is continuous in $(r_*,t_*)$, so it stays above $g$ after lowering $r_*$ and raising $t_*$ by some $\eta(s,g,v_-)>0$. Apply steps 1 and 2 of PR111.2.

### R4. PR111.3 ⟨1⟩3: two sentences on the R seam are false at $r=2$

"The R zero plane contributes zero off the diagonal" and "the zero-temperature cosine … sums vanish" both fail at $r=2$ on R. The two errors cancel, so $c_2$ and the Output are correct. The same point enters step ⟨1⟩4. Replace them by this substep.

> **⟨2⟩.** On R, in any Gaussian functional diagonal in the positive modes with the zero plane equally weighted, $\langle\gamma_j\gamma_{j+r}\rangle=-ic_r$ for $r=1,2,3$, with $c_r$ summed over positive momenta.
>
> **Proof.** Write $\gamma_j=\sqrt{2/L}\sum_{0<k<\pi}(e^{ikj}a_k+e^{-ikj}a_k^*)+L^{-1/2}(g_0+(-1)^jg_\pi)$ with $g_0^2=g_\pi^2=1$. Equal weights give $\langle g_0g_\pi\rangle=0$, so the zero plane contributes $(1+(-1)^r)/L$. The full integer grid has zero cosine sum, so the positive momenta contribute the cosine term $-(1+(-1)^r)/L$. These cancel.

### R5. PR111.4: order of choices, and the conditional status in §5

The Inputs fix $s$ when they assume (T). The Output then chooses $s\ge s_0(g)$. Write the Inputs as: "Fix $0<g<\pi/4$ and then $s\ge s_0(g)$, the number from PR111.2 ⟨1⟩3 with $v=1$. Assume (T) at this $s$, with $B$ real on real $\lambda$." Then $\lambda_0<\lambda_s$ and $n_0\ge N_s$ are chosen last, depending on $g$ and $s$. In §5 replace "The bottoms and gap above" by "The bottoms and gap in PR111.4, which are conditional on (T),".

With these changes the conditional status is visible everywhere. The short answer and the heading of PR111.4 already show it.

## (b) Clarifications that change no statement

1. **Hypothesis (T).** It includes the claim that $F_{-,P}(un;\lambda)\ne0$, so that the logarithm is defined. Since the traces are real, $C_s|\lambda|<\pi$ and real $B$ make the ratios positive. Say so once.
2. **(T) asks for more than is used.** PR111.4 uses no analyticity of $B$. It needs only one real number $b_n(\lambda)$, common to the three traces, with bulk term $u\,b_n(\lambda)$ at $u=s,2s$. The condition $B(0)=0$ follows from (T) at $\lambda=0$.
3. **PR111.4 ⟨1⟩1.** The compact set is explicit for every even $n\ge2$. The free ratio is $\prod\tanh(u\,\epsilon/2)$ over the scaled NS increments $\epsilon$. It lies between $\prod_{p'}\tanh^2(2up')>0$, over half-integers, and $\tanh^2(\pi u/2)<1$. Writing $\rho$ for it, the relative errors are at most $(e^{C_s|\lambda|}-1)(1+\rho)/(1-\rho)$. The scalars $e_n(0)$ and $e_n(\lambda)$ cancel in all four ratios.
4. **PR111.4 ⟨1⟩2.** Define $t_\alpha(u)=H_\alpha(u)/H_{\mathrm{NS}+}(u)$. The lower bound on the free heats needs one state in each puncture, of energy at most $\pi$ on $\mathrm{NS}_-$ and at most $2n\tan(\pi/8n)\le0.8$ on R.
5. **PR111.2.** Define "cell speed $v$" as the density $vh_0$. The thresholds at $s=4$ then hold for every even $n\ge2$ and $v\ge0.9$, not only for large $n$. The bounds of R3 give $1-r\le3\cdot10^{-6}$ and $t\le0.0593$. In the Output, say that the last sentence is about abstract spectra, as step ⟨1⟩4 does.
6. **PR111.1 ⟨1⟩2 ⟨2⟩3.** A one-position translate can leave the first $k$ cells, so read it in $\mathcal P_{k+1}$.
7. **Authorship.** Name in the header the parts written by Opus.
8. **Lamport form.** Every level has a QED. PR111.1 ⟨1⟩3 and ⟨1⟩4 ⟨2⟩3, PR111.2 ⟨1⟩3 and PR111.3 ⟨1⟩3 and ⟨1⟩4 each bundle several claims. The bundled claims are correct apart from R4.
9. **Diagnostics.** The test of (2) compares it with (1) and not with exact levels. The threshold test uses limiting products and not finite $n$. Formula (1) is compared with exact levels only at the two bottoms. The exact matrices are at two and four cells, while other checks evaluate formulas at larger sizes.

## (c) What was checked

**PR111.1.** The parity of F7.1 is $\prod_j i\gamma_{2j}\gamma_{2j+1}$ by F6.1, the volume element, so orthogonal changes act on the actual punctures by their determinant. The shift has determinant $-\varepsilon$: it preserves $\mathrm{NS}_\pm$ and exchanges $\mathrm R_\pm$. The reflection has $2n-1$ exchanged pairs and fixed signs $1,\varepsilon$, so it also has determinant $-\varepsilon$. The Wick signs, the vanishing cosine sums on the half grid and the factorisation to (2) are right.

**PR111.2.** The purity bound gives a largest weight above one half, which excludes the smaller root. For ⟨1⟩4, the free heat in each R parity exceeds one at small fixed $s$ by the two-term bound, and the modified list keeps the four ratios exactly. Their definition does not involve the R heat at $2s$. The trace without $P$ is antiperiodic in time, and the trace with $P$ is periodic.

**PR111.3.** The four-particle coefficient is $(2/L)^2L\det=4L^{-1}\det$. The four momenta lie in $(0,\pi)$, so a sum that vanishes modulo $2\pi$ equals $2\pi$. The fourth half-integer offset is then automatic and distinct. The two-form argument cancels any scalar, including one that depends on $n$, because the two test vectors have equal norm. The $\coth$ weight is bounded since the smallest argument is at least $s$. The bulk coefficient is $c_1^2+c_1c_3=16/(3\pi^2)$. The slope is $(L^2/4)\cdot32/(3L^2)=8/3$. It equals $(\pi/4)v_0'$ with $v_0'=32/(3\pi)$.

**PR111.4.** The bulk term is linear in $u$ and common to the three traces, so it cancels in $r$ and $t$. The same estimate covers the difference $F_{-,A}-F_{-,P}$. The order $g$, $s$, (T), $\lambda_0$, $n_0$ closes. The bound $H_{\mathrm{NS}+}(s)\le1/a$ is correct.

**References.** I read all four papers at the cited pages. The descriptions are accurate. Theorem 1.1 of Giuliani–Mastropietro is stated for small positive coupling.

**Diagnostics.** The four submitted tests pass under `.venv` with one OpenBLAS and one OpenMP thread. I did not run the full suite. My own scripts are separate and were not committed. They support identities and prove no estimate.

| Check | Result |
|---|---|
| Implementers of the shift and the reflection, $n=2$, both seams | Commute with $S_n(h_0)+0.37\,Q$. Act on $P$ by $-\varepsilon$ |
| Formula (1) against traces of $Q$ on every free NS eigenspace, $n=2,4$ | Agree to $4\cdot10^{-14}$ |
| Derivative of $E_1+E_4-E_2-E_3$ from exact levels, $n=2,4$ | $-4.0000$ and $-0.58579$, as in R1. Zero to $10^{-13}$ for a random quadratic |
| Derivatives of the three log traces, $s=0.5,1,2$, $n=2,4$ | Agree with the $\tanh$ and $\coth$ formulas to $5\cdot10^{-7}$ |
| Squared norm of the four-particle part of $Q\Omega$ | Formula matches exact vectors at $n=2,4$. Divided by $L$ it tends to about $0.093$ up to $L=96$ |
| Scaled gap slope, $n=4$ to $128$ | $8/3+0.55\,n^{-2}$ |
| Bounds of R3 and clarification 3, even $n\le100$, $v=0.8,1,1.5$, $s=1,2,4,8$ | No violation |

## Outside this review

- Estimate (T). I did not attempt it and have no view on whether it holds.
- The proofs of F6.1, F7.1, PR95, PR108 and PR1. I checked that their statements cover the uses made here.
- Conditions (I), (II) and (III) of PR1 and the heat bound, about which the study claims nothing.
- Odd $n$, strong coupling, and densities without the shift symmetry.

## Confirmation of the repaired text

20 December 2026. **Signed GPT-6.2 Sol**. Checked the [study](../../reconstruction/ising-quartic.md) at SHA-256 `7f9acfd63f9788f4a68ac82442ac19fde21eccc5605d405ca8db216919f43439` and the [diagnostic](../../../tests/test_ising_quartic.py) at SHA-256 `64dba110fefe7df59b847f89f44771b9216f774c63724ae75ba744ae6bed63c0`. GPT-6.2 Sol also wrote the original argument. This confirmation covers the text written by Opus and leaves the Opus verdict on the rest in force.

| Output | Verdict on the repaired text |
|---|---|
| PR111.1 | Pass with the citation extension below for (v). In ⟨1⟩5 the first four levels form an isolated cluster at zero coupling. The quadratic subset-sum identity and the nonzero derivative of the cluster's additive defect exclude all unitary equivalences at each fixed even size on full NS. In (iii) the exchanged branches are the Fourier neighbourhoods of $0,\pi$. |
| PR111.2 | Pass. In ⟨1⟩3 the finite-ring bounds (4) hold for every even $n\ge2$ and $v\ge v_-$. The strict limiting exponents permit a threshold $s_0(g,v_-)$ and a positive tolerance at each fixed $s\ge s_0$. The ⟨1⟩4 bounds at $s=4$ and the small-$s$ example for abstract spectra check out. |
| PR111.3 | Pass. In ⟨1⟩3 the R zero plane adds $2/L$ at $r=2$, and the positive-grid cosine term subtracts $2/L$. This cancellation applies to the ordinary R Gibbs state in ⟨1⟩4 and the equally weighted R ground projector in ⟨1⟩5. |
| PR111.4 | Pass conditional on open (T). Fix $g$, then $s\ge s_0(g,1)$, assume (T) there, and choose $\lambda_0,n_0$ last using its constants. In ⟨1⟩1 the free parity ratio gives a uniform margin in the projected NS difference at both times. Choose $\lambda_0$ with $C_s\lambda_0<\pi$ and with the projected errors below the tolerance using (4). A common real $u\,b_n(\lambda)$ cancels in every needed ratio. In ⟨1⟩2 the free bottom bounds and the free NS+ heat bound in the proof of (4) give the lower bound on the ratio of ratios. |

**Remaining repairs.** In the short answer specify the full NS seam and fixed even $n\ge2$, with a size-dependent coupling interval. Qualify the rate as follows.

**⟨1⟩1.** With $E_j(\lambda)$ as in PR111.1 ⟨1⟩5, set $\Delta_n(\lambda)=n(E_1+E_4-E_2-E_3)(\lambda)$. Its first-order coefficient is $-4\pi^2/n^2+O(n^{-4})$.

**Proof.** Multiply the derivative in PR111.1 ⟨1⟩5 ⟨2⟩3 by $n$ and use $L=4n$.

**⟨1⟩2.** **QED.** The rate in the summary applies to $\Delta_n'(0)$, as in ⟨1⟩1. The proof takes the derivative at fixed $n$ before taking $n\to\infty$.

In PR111.1 ⟨1⟩2 ⟨2⟩3 use the algebra of PR108.1 ⟨1⟩1 directly to cover the full quadratic scope of item (v). The stated PR108.1 Output is local to its ball.

**⟨1⟩1.** The implication in item (v) holds for every fixed finite-range quadratic density.

**Proof.** In the R momentum-zero block, invariance gives $A=UAU^{\mathsf T}$ for the one-position four-cycle $U$. Hence $\operatorname{Pf}A=-\operatorname{Pf}A=0$. The algebraic identity $|a_+|^2-|a_-|^2=4\operatorname{Pf}A$ in the proof of PR108.1 ⟨1⟩1 applies to every real skew $4\times4$ matrix.

**⟨1⟩2.** **QED.** Equation (1) of PR108 gives $\mu=0$ by ⟨1⟩1.

In §5, the strong-coupling report and exact R pairing are accurately scoped. Describe the counterterm and the analogues of the PR110 coefficients as questions for a general interacting repair. PR110 proves their role in the quadratic setting. The conditional conclusion here covers the gap and puncture bottoms. [Rahmani et al., pp. 2–3 and §II.B](https://arxiv.org/pdf/1505.03966#page=2)

I found no loss of argument against the original scope and steps recorded in the Opus report. The original untracked text was unavailable for a literal diff. All five targeted tests passed in the activated virtual environment with one OpenBLAS and one OpenMP thread.

## Check of the published text

20 December 2026. **Signed Opus 5.5**, coordinator. The study at SHA-256 `cfb28742618b24634476b8b321956eb5843d155846fb4775d581b540db9208c0` differs from the text confirmed above only by the three repairs listed there: the scope and rate in the short answer, the direct Pfaffian argument for PR111.1 (v), and the wording of the open questions in §5.

I checked the supplied argument for (v). The four-cycle has determinant $-1$, so the Pfaffian of the zero-momentum block vanishes, and the two lengths in PR108 (1) agree for every real skew matrix. PR111.1–PR111.3 pass on this text. PR111.4 passes as an implication from the open estimate (T).
