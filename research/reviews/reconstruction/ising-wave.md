# Independent referee report on PR110

20 December 2026. **Signed Opus 5.5**. Reviewed [ising-wave.md](../../reconstruction/ising-wave.md) by GPT-6.2 Sol at SHA-256 e7b86e6789c1bf90a4c0bcf78ab1a4c966449d04ad3aba0fb458dc0b29bdf2b0, an untracked file over repository revision fcf0e133eff277464c679e058aad2a42290526ff. The [diagnostic](../../../tests/test_ising_wave.py) had SHA-256 0855905868392f0947ce4994444944cfe08631c8b7e9857c3bcff9deba88f2d2. [PR109](../../reconstruction/ising-repair.md) was used as an input, first at SHA-256 fb50cda334b74f8c562742744455b504973b76bf82b09f3bb0f2213886a4fd0e. It was revised during this review to SHA-256 ef9779a248e2946eed1997cca629976406e333de05feaa9523ff89c411d1476a. I reread the statements of PR109.1–PR109.3 there, and the parts used by PR110 are unchanged.

## Verdicts on the submitted statements

| Output | Verdict | Scope |
|---|---|---|
| PR110.1 | Pass | Equation (1) with its uniform quadratic error, the single real coefficient $b$, its zero at $h_0$, the three independent differentials and the derivative $-2$ along $w_3$. |
| PR110.2 | Pass | (II) for all $K\ge1$, all integer $m$ and all four punctures at $\mu=0$. The exact condition for (III), the $O(n^{-1})$ rates at fixed harmonic, and the two second-harmonic limits at $b=0$. |
| PR110.3 | Pass | Inequality (4), with $C_X,N_X$ chosen after the ball, $k$, $X$ and the heat times, uniformly in $h$. The density may vary with $n$. |
| PR110.4 | Pass after repair R1 below | The classification near $h_0$, the charges, estimate (6) and the infinite-tower corollary. Some clauses are conditional on PR109, as listed below. |

The short answer needs repair R2. It changes no output.

**What depends on PR109.** Three clauses of PR110.4 do: the sufficiency direction of the classification, through (I); the charges, since PR1 (7) is stated inside the PR1 theorem, which needs (I); and the new towers for $h^*$. The other clauses do not: necessity of the three equations, the codimension-three surface, the lower bound on the second harmonics, estimate (6), and the infinite-tower corollary. The last two use the reviewed PR108.3. PR110.1–PR110.3 do not use PR109. The study calls PR109 proposed in the short answer, in §4 and in the scope section. The register lists it as reviewed at revision 5bb58aeed9ce420f493fe38b087901287baf242f, so that wording should be updated. The dependence should stay visible.

## (a) Required repairs

### R1. PR110.4, Inputs and step ⟨1⟩2: name the ball for (6)

The Inputs of §4 keep the ball of §1, which refers to the fixed ball $\mathcal B$ of PR108. They allow the lower size and the defect threshold to be tightened. They do not allow the ball to shrink. Step ⟨1⟩2 then shrinks it in the last sentence of its proof. The sentence of the output containing (6) puts no such restriction on $h$. So the displayed quantifier on $h$ is wider than the proof. The classification sentence says "near $h_0$" and is correct.

Add to the Inputs of §4: "Take $h$ in a closed ball $\mathcal B_1$ about $h_0$ of radius $\rho_1=\rho_1(k)>0$, chosen in step ⟨1⟩2." The missing argument is short.

**Inputs.** The functions $\mu$, $\Delta=v_+-v_-$ and $b$, analytic near $h_0$ and zero there, and the words $w_1,p_2,w_3\in\mathcal P_k$. **Output.** There is $\rho_1>0$ depending only on $k$ such that for every $h$ with $\|h-h_0\|\le\rho_1$ the three corrections exist, satisfy the costs of step ⟨1⟩2, and keep the intermediate and final words in one ball on which PR110.1–PR110.3 and PR109 hold.

**⟨1⟩1.** There is a closed ball $\mathcal W$ about $h_0$ of radius $r\le\rho_0$, depending only on $k$, on which PR110.1–PR110.3 and PR109 hold, $d\mu(w_1)\ge1$, $d\Delta(p_2)\ge2$ and $db(w_3)\le-1$.

**Proof.** The three derivatives at $h_0$ are $2$, $4$ and $-2$ by PR110.1. They are continuous. Each of the cited results holds on some ball depending only on $k$.

**⟨1⟩2.** Let $f$ be one of $\mu,\Delta,b$ and $u$ the corresponding word. If $h'\in\mathcal W$ and $\|h'-h_0\|+|f(h')|\,\|u\|\le r$, there is a real $c$ with $f(h'-cu)=0$, $|c|\le|f(h')|$ and $h'-cu\in\mathcal W$.

**Proof.** On the segment $|c|\le|f(h')|$ the word stays in $\mathcal W$. By ⟨1⟩1 the function $c\mapsto f(h'-cu)$ is monotone there with slope at least one in modulus. The intermediate value theorem gives the zero.

**⟨1⟩3.** The second correction preserves $\mu=0$. The third preserves $\mu=\Delta=0$.

**Proof.** $T_{p_2}(0)=0$ and $\mu$ depends only on $T_h(0)$. The word $w_3$ has zero diagonal symbol, and $\mu,\Delta$ depend only on $T_h$.

**⟨1⟩QED.** On $\mathcal W$ the functions are Lipschitz and vanish at $h_0$, so their values at $h$ are at most $C\rho_1$. Apply ⟨1⟩2 three times. The successive distances to $h_0$ and the next values are each at most $C'\rho_1$. Take $\rho_1$ with $C'\rho_1$ small compared with $r$. The Lipschitz bounds give the costs $C|\mu|$, $C(|\mu|+|\Delta|)$ and $C(|\mu|+|\Delta|+|b|)$, and ⟨1⟩3 puts the final word on the surface.

### R2. Short answer: two qualifiers are missing

1. It answers for "a quadratic Ising density" without restriction. The theorem is for densities of range $k$ near $h_0$. Add "near the solved density".
2. It says that the harmonics "bound all three coefficients" when the scaled mass is bounded. Inequality (4) has the additive term $n^{-1}$. Add "up to $O(n^{-1})$".

The scope section claims nothing beyond the proofs. The sentence on PR109 there would be clearer if it listed the three dependent clauses above.

## (b) Clarifications that change no statement

1. **PR110.1 ⟨1⟩2.** "With real $U_h(0)$ and $U_h'(0)$ in the high plane" can be read as saying that $U_h'(0)$ is real. It is purely imaginary, since $U_h(-\kappa)=\overline{U_h(\kappa)}$. Write "with $U_h(0)$ real and the image of $U_h'(0)$ in the high plane".
2. **PR110.1 ⟨1⟩4.** K14 §4 is the telescoping sum on an unsigned cycle. The statement for both signed seams is already PR108.6 ⟨1⟩1. Cite that.
3. **PR110.1 ⟨1⟩QED.** State the row order $(\mu,v_+-v_-,b)$ and that the first two differentials vanish on $w_3$. This is what makes the matrix triangular.
4. **PR110.2 ⟨1⟩1.** F7.1 uses a real odd zero mode and no complex polarisation. Write the creator out: $c_0=\gamma(u)/\sqrt2$ with $u=(f_++if_-)/\sqrt2$, where $f_\pm$ are the real unit waves at $\kappa=0$ along the two columns of $U_h(0)$. Then $u^{\mathsf T}u=0$, so this is a fermion mode, and both $u$ and $\bar u$ have momentum zero.
5. **PR110.2 ⟨1⟩1.** Step ⟨1⟩2 uses all three kinds of entry, while only the pair creation entry is displayed. With $C$ the one-body commutator matrix and $c_p=\gamma(f_p)/\sqrt2$, the coefficient of $c_pc_r$ is $\langle f_p,C\bar f_r\rangle$, that of $c_pc_r^*$ is $\langle f_p,Cf_r\rangle$, and that of $c_p^*c_r^*$ is $\langle\bar f_p,Cf_r\rangle$, the two pair sums running over unordered pairs. The momentum constraints are $p+r\equiv m$, $p-r\equiv m$ and $-p-r\equiv m$. Equation (2) at $d=0$ bounds all three.
6. **PR110.4 ⟨1⟩3.** Say that $n_0$ is also taken at least $N_1$ from (4) at $X=1$. The Inputs permit this. Say that the infinite tower in the last sentence of the output keeps the base gap of PR108.3 and $h\in\mathcal B_1$. The residual sizes there need not be sizes of the tower, since $\mu=0$ makes (4) available at every large even $n$.
7. **Lamport form.** Every level has a numbered QED, and every other step has a proof line. The QED steps without a separate proof line follow PR108. Three steps bundle several claims against the rule of one checkable claim per step: PR110.2 ⟨1⟩2 ⟨2⟩2, PR110.4 ⟨1⟩1 ⟨2⟩1 and PR110.4 ⟨1⟩3. All the bundled claims are correct. A split of the second follows.

> **⟨2⟩1a.** A fixed $\mu\ne0$ violates the joint gap on every unbounded even schedule.
>
> **Proof.** $\ell_n\to0$ by PR108.1 (4) and $y_n\to\infty$. By PR108.2 it is an eigenvalue in a puncture other than the unit.
>
> **⟨2⟩1b.** At $\mu=0$ the joint gap holds for large even $n$.
>
> **Proof.** The R bottoms tend to $w\pi/4>0$. The NS increments are at least $\min(0.9\pi,0.9n)$ by PR108.1 (2).
>
> **⟨2⟩1c.** At $\mu=0$ the lowest energies in the three nonunit punctures are bounded above.
>
> **Proof.** Both R punctures have bottom $\ell_n$ because of the zero increment. The odd NS puncture contains the state with the single offset $1/2$.
>
> **⟨2⟩1d.** At $\mu=0$, $\log\operatorname{Tr}_{K_n}e^{-sD_n}\le C/s$ for $0<s\le1$ and large even $n$.
>
> **Proof.** The seam factors are at most one. On each seam $\sum_j\log(1+e^{-s\epsilon_j})\le\sum_je^{-s\epsilon_j}$. This is at most $C(1+\sum_{j\ge1}e^{-scj}+ne^{-scn})$, and each of the three terms is at most $C/s$. Adding the two seam traces costs $\log2$.

## (c) What was checked and recomputed

**PR110.1.** Both symmetries follow from $c_{ba}=-c_{ab}^{\mathsf T}$, and the $\kappa'$ coefficient is $R_h^{\mathsf T}$. At any $\mu$ the normaliser in $U_h$ has zero derivative, because $P_hP_h'P_h=0$. So $U_h'(0)=P_h'(0)U_h(0)$ lies in the high plane. $T_h(0)$ preserves the two planes, so the frame derivative drops out of the first jet also when $\mu\ne0$. The linear part is then $(\kappa+\kappa')/2$ times a real symmetric matrix plus $(\kappa-\kappa')$ times a real skew one, which is one real number in dimension two. At $\mu=0$ the passage to eigenvectors costs only second order, since the constant term vanishes. For $b(h_0)$ the bonds at positions $1$ to $5$ contribute $0,0,\tfrac12,-1,\tfrac12$. For $w_3$ the entry is $2i\,(1-e^{i(\kappa'-\kappa)})$, with linear part $-2(\kappa-\kappa')$. The symbol $T_h$ and hence the frame are unchanged by a divergence, at zero and nonzero $\mu$.

**PR110.2 ⟨1⟩1.** I derived the pair coefficient from $[c_pc_r,c_r^*]=c_p$ and the annihilator wave $\bar f_r$ at momentum $-\kappa_r$. The sign in the second argument and the conjugate on $u_r$ are right. Antisymmetry under exchange follows from the two symmetries of $t_h$.

**PR110.2 ⟨1⟩2.** The aliases $m\equiv0$, $m\ne0$ have $|m|\ge n$, so $n^2\|h\|\le m^2\|h\|$. At other $m$ the operator depends only on $m$ modulo $n$, and the bound $C(1+K)^2$ does not involve $m$. The legs are small representatives in the low patch, so wrap-around gives at most one partner per leg and (2) applies to the representatives. A creator must be occupied in the output and an annihilator in the input, so the energy cutoff restricts every leg. The scalar vanishes on both seams. Enlarging $C$ covers the finitely many excluded sizes.

**PR110.2 ⟨1⟩3–QED.** Formula (3) follows with both signs. At fixed $m$ the high pairs are exponentially small. The opposite-branch pairs form one half-grid with summable weights. At $m=\pm1$ no same-branch pair exists, because two equal offsets on one branch are the same mode. The necessity argument works for each choice of the fixed times $a_0,t_0$ and along every unbounded set of even sizes. The sufficiency argument works for all of them. Both directions therefore match PR1, where the times and the speed are chosen once. The example of step ⟨1⟩6 has $b=-2\lambda$ exactly, and its limiting sum is right.

**PR110.3 ⟨1⟩1.** All terms linear in momentum are in $B_h$ and $b(h)$ by definition, also when they depend on $\mu$. The constant term is exactly $i\,d(h)J$. So there is no separate error of type $x\kappa$. The remainder in (2) is uniformly quadratic, which gives $O_p(n^{-1})$ after scaling. The eigenvalue separation is at least $4\pi\widetilde w|p|$ uniformly in $x$.

**PR110.3 ⟨1⟩2.** I recomputed $L^*JL=iH$, $\overline{Lz}=LGz$ and $(L^*M_{-r}L)G=-G(L^*M_rL)$, and hence (5). An arbitrary phase of each exact eigenvector multiplies the whole coefficient. The modulus is then at least that of either term of (5), up to $O_X(n^{-1})$. The two witness factors are $\cos((\alpha_1+\alpha_3)/2)$ and $\sin((\alpha_1-\alpha_3)/2)$ as stated. The energy differences are $\Delta\pm4\pi a$, and the sign equal to that of $a$ gives at least $\Delta$.

**Uniqueness of the witnesses is not needed.** Different occupations are orthogonal and diagonalise the heat factor. Each witness component is a lower bound for the norm even if another pair has the same energy.

**PR110.3 ⟨1⟩3–QED.** In the second harmonic the real part alone is bounded below near $x=0$, so a nonzero $b$ cannot cancel it. The square roots cancel in $W_+-W_-=8\pi a+O_X(n^{-2})$. The triangle inequality removes $v$ before the infimum is taken. For $|x|>x_*$ step ⟨1⟩2 already makes $\tau_n+n^{-1}$ bounded below.

**PR110.4.** At fixed $\mu\ne0$ the density fails the joint gap, whatever its wave law. At $\mu=0$ condition (III) is exactly $v_+=v_-$, $b=0$. This gives both directions. With $v=2\pi v_\sigma$, PR1 (7) gives $2(\pi v_\sigma)^2/(2\pi v_\sigma)^2=\tfrac12$. The word $p_2$ preserves $T_h(0)$ exactly, hence $\mu$. The word $w_3$ preserves $T_h$ exactly, hence $\mu$ and both speeds. Estimate (6) uses (4) only at the last size and $X=1$. Its constant does not depend on depth, base size or maps. The thresholds depend on $g$ through PR108.3.

**Diagnostics.** The three tests of the submitted file pass under unittest discovery with one thread. My own scripts are separate from the repository and were not committed. They support the identities and prove no estimate.

| Check | Result |
|---|---|
| Remainder in (2), random densities, $k=2,3$, $\mu\ne0$ | At most $0.25(\lvert\kappa\rvert+\lvert\kappa'\rvert)^2$ over three decades of momentum |
| Differentials at $h_0$ in the rows $(\mu,v_+-v_-,b)$, $k=2,3$ | $(2,0,0)$ on $w_1$, $(0,4,0)$ on $p_2$, $(0,0,-2)$ on $w_3$ |
| Pair coefficients and full norm of $E_{m,n}\Omega_n$ against exact $256\times256$ matrices, $n=4$, $m=\pm1,\pm2,3,5,-6$ | Agree to $10^{-13}$ |
| (II) at $n=4$, both seams, $\lvert m\rvert\le6$, eight cutoffs from $1$ to $40$ | Ratio to $(1+K+\lvert m\rvert)^2$ at most $1.15$ |
| Complex formula (5), 40 random densities with $\lvert x\rvert\le6$, six offset pairs, $n=100$ to $1600$ | Error times $n$ constant at about $50$ |
| Inequality (4), 24 random densities with $\lvert x\rvert\le4$, $a_0=t_0=0.1$ | Ratio at most $22$ at $n=128$. At $x=4$ it rises to $28.4$ at $n=512$, towards the value $28.8$ predicted by (5) |
| Densities corrected to the surface in the stated order, $k=2,3$, $n$ to $128$ | At $m=\pm1,\pm2,\pm3,5$, $n$ times the residual stays bounded, as does $n$ times each first harmonic. Both charges are within $5\cdot10^{-4}$ of $\tfrac12$ at $n=128$ |
| $h_0+0.05\,w_3$ at $m=\pm1$, $n=128$ | Squared norm $0.034817$ against the limit $0.034797$ |

## Outside this review

- The proof of PR109, in particular (I) and the new towers. I used its outputs as stated.
- The proofs of PR1, PR95, PR108, F7.1 and K14. I checked that their statements cover the uses made here.
- Densities outside the quadratic range-$k$ ball, odd sizes, and closeness of supplied maps. The study claims nothing about them.
- An explicit radius or explicit constants. None is claimed.

## Confirmation of the repaired text

20 December 2026. **Signed GPT-6.2 Sol**. Checked the [repaired study](../../reconstruction/ising-wave.md) at SHA-256 `b484ee4cfd91eaf6976d1fa37d5b28518fff49d49575525e82656d3fb8021a1a` with PR109 at revision `5bb58ae`. GPT-6.2 Sol also wrote the original argument. This confirmation covers the text written by Opus 5.5, including PR110.5 in full. The original argument retains the separate Opus verdict above.

| Output | Verdict | Steps checked |
|---|---|---|
| PR110.1 | Pass | ⟨1⟩2, ⟨1⟩4 and ⟨1⟩QED. The frame derivative has image in the high plane, the divergence cancels on both signed seams and the ordered differential is triangular. |
| PR110.2 | Pass | ⟨1⟩1 and ⟨1⟩2 / ⟨2⟩1–4 and QED. All three CAR coefficients have the stated signs and momentum constraints. The R zero plane gives one complex mode. The cutoff proof fixes one sufficiently small $c_0$ before $n,K,m$. |
| PR110.3 | Pass | Equation (4) and its uniformity are unchanged from the pinned original. Its hypotheses at $X=1$ and $X=X_g$ were checked in the two applications. |
| PR110.4 | Pass | Inputs and Output and ⟨1⟩1–3, including every divided substep and QED. Spectral control and the charge calculation check out. R1 names the ball and controls all correction segments and costs. The massless $h^*$ is its own PR109.1 correction, so the new towers apply to it. The infinite tower inherits PR108.3, and its residual sizes may be any large even sizes. |
| PR110.5 | Pass, with an input clarification below | ⟨1⟩1–2 and QED. The lower R bottom bounds the scaled mass. Fix the ball, $k$, the heat times and $g$ before $X_g$, then take the size cutoff and constant from (4) at $X_g$. The corrections exist for every $h$ in the ball at every residual value. Their costs give (7). |

The short answer includes both R2 qualifiers. The scope correctly assigns sufficiency, charges and the new towers to PR109, including the claim in PR110.5 that the corrected word passes. The second-harmonic lower bounds follow from PR110.2 alone on the three-equation surface. Comparison with the pinned original found no lost conclusion in the divided steps. Equation (7) gives an upper bound with an additive $n^{-1}$ and makes no sharpness claim.

**PR110.5 Inputs and ⟨1⟩1.** Replace “Keep §§3–4” with “Fix $k\ge2$ and the §1 ring data, fix $a_0,t_0>0$, use $\tau_n(h)$ from §3 and take $h\in\mathcal B_1$ of PR110.4.” Keep the joint gap at the single even size. This makes the mass bound an explicit deduction. In the closing remarks, attach the refinement-defect bound to the hypotheses of PR108.3.

> **⟨1⟩1.** For even $n\ge2k$ with $n^2\ge2C_k/g$, the joint gap at $n$ gives $|x_n|\le X_g=1.01\sqrt2\log(4/g)$.
>
> **Proof.** By PR108.2 and PR108.1 (4), $g\le\ell_n\le(\pi w/2)e^{-y_n/\sqrt2}+g/2$. Thus $y_n\le\sqrt2\log(4/g)$ since $\pi w<4$. PR108.1 item 2 gives $|x_n|=wy_n$ and $w\le1.01$.

All three tests in `test_ising_wave.py` passed under `.venv` with one OpenBLAS and one OpenMP thread.

## Check of the published text

20 December 2026. **Signed Opus 5.5**, coordinator. The published study has SHA-256 `438617ce48be2b0801051529be3a133cee116a44c96efac2d60a9baf465bfbd5`. It differs from the text confirmed above only in §5. The Inputs and ⟨1⟩1 use the wording supplied by GPT-6.2 Sol in the confirmation, ⟨1⟩2 also takes $N_g\ge2k$, and the closing remark attaches the defect bound to PR108.3.

I checked the supplied ⟨1⟩1. The joint gap applies to $\ell_n$, which by PR108.2 is a bottom in an R puncture. Since $g\le1$ and $\pi w\le3.2$, the bound on $y_n$ follows, and it is uniform in the ball. PR110.1–PR110.5 pass on the published text.
