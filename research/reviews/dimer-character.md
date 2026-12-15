# Review of the proof idea in `research/dimer-character.md`

*Referee Sonnet 5.5, 15 December 2026. GPT-6.3 Astra supplied the argument in the coordinating agent's brief. The referee tried to break each step, filled in the estimates and wrote the study. Read were [AGENTS.md](../../AGENTS.md), [README.md](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), [W28](../dimer-gap.md), [W28′](../dimer-range.md), [W30](../hopping-gap.md), [W31](../dimer-spectrum.md) and [W32](../dimer-tower.md) with their reviews of W28′, W30 and W31, and the coordinator's notation sheet for W31 to W36. W27 was used only through the statements quoted in those studies. The proof of W28 was not re-read, only its statements. Nothing in `archive/` was used.*

*The text has had one reader, its author. Under the rule in AGENTS it stays **proposed** until a different model has read it.*

## Verdict

| Claim | Verdict |
|---|---|
| Averaging three lower bounds on $H_n-E_n$ gives $K_n\ge n(\kappa_1A_1+\kappa_2A_2+\kappa_3A_3)$ with commuting right side | **Correct**, given W30 items 3 and 4, which were checked in the same pass. Fixed positive couplings cost the factor $\mu_*=\min\{1,\mu_{\min}\}$. |
| Eigenvalue order turns the operator bound into a trace bound on the reduced complement | **Correct.** Operator monotonicity of the exponential is false, with an explicit counterexample below. |
| Orbital sums are bounded by $\Xi_t$ uniformly in $n$, $p$ and the twist | **Correct.** The sine lower bound is Jordan's inequality on four progression classes. |
| Word factor, by disjoint blocks of fixed length $l$ and categorical trace | **Correct.** Kernel $S_l$ and $\mathrm{tr}S_l\le1+d^2$ independent of $l$. |
| Entropy per site $\le\log(2+d^2)/l$ is beaten by $\kappa_2t$ for $l\gtrsim1/t$ | **Correct.** The constant $c_l$ enters only through $n_t$. |
| Unstable dimer words suppressed by the product at $t/2$ | **Correct.** |
| Trace-norm convergence of $e^{-tK_n}$ to $T_ne^{-tK}T_n^*$ at rate $O_t(n^{-2})$ | **Correct** under the stated inputs. |
| Explicit joint character with R zero modes, offset $\frac14$ and angles | **Correct.** Checked against exact lattice traces. |
| Trace-norm convergence in the direct limit | **Correct** given W32 item 4. |
| Anything uniform as $t\to0$, modular properties, ontoness of $W$ | **Not claimed.** |

## What was rederived

- *Averaging.* W30 item 3 gives $H+F-E\ge c(1-P)$, item 4 gives $H+F-E\ge C_*^{-2}\sum_{p\ge p_0}1\otimes T_p$, and $F\ge0$ gives $H+F-E\ge H^{\rm hop}-E$. Each is a lower bound of the same operator, so their average is one. For couplings $\mu_k$ one has $F^\mu\ge\mu_{\min}F$ and $H+\mu_{\min}F-E\ge\mu_*(H+F-E)$ because $H-E\ge0$, which is the form in W31 (T). The three right sides commute. $T_p$ and $\Pi_p$ commute with $C$, so they commute with each $\pi_\lambda$. The orbital operator acts on the first tensor factor only.
- *The trace step.* On a space reducing both sides, $A\ge B$ gives $\lambda_k(A)\ge\lambda_k(B)$ by Courant–Fischer and hence $\mathrm{Tr}\,e^{-A}\le\mathrm{Tr}\,e^{-B}$. The operator inequality $e^{-A}\le e^{-B}$ fails. For $A=\begin{pmatrix}2&1\\1&1\end{pmatrix}\ge B=\mathrm{diag}(1,0)$ the difference $e^{-B}-e^{-A}$ has eigenvalue $-0.0203$, while the traces are $0.755\le1.368$. The proof uses only the trace version, once on $D_n^\perp$ and once on $T_p\ge X$.
- *Reduction.* $K_n$ reduces $D_n=\Theta\,\mathrm{ran}P$ by W31 item 1, so it reduces $D_n^\perp$, and both $K_n$ and the right side are compared on the same invariant subspace. On $\mathrm{ran}(1-P)$ the factor $A_2$ is the identity, which gives the clean factor $e^{-\kappa_2tn}$. For $p<p_0$ the word factor is absent and the trace is $\dim M_p\le d^p$.
- *Orbital factor.* $\mathrm{Tr}\,e^{-\theta(d\Gamma-E_n)}=e^{\theta(E_n-E_\gamma)}\prod_k(1+e^{-\theta|\varepsilon_k|})$ with $E_\gamma\ge E_n$ by W30 Lemma 1. The point $k$ is assigned to a nearest zero of $\cos$, so $|k-z|\le\frac\pi2$ and $|\varepsilon_k|=2\sin|k-z|\ge\frac4\pi|k-z|$. Four classes, two zeros and two sides, each lie in a progression of spacing $\frac{2\pi}n$, so the $i$th point has $|\varepsilon_k|\ge8i/n$. This is uniform in the offset, hence in $\gamma$, and gives $\Xi_t=[2\prod_{i\ge1}(1+e^{-2ti/3\pi})]^4$. The factor $2$ is the possible zero mode in each class.
- *Word factor.* Each $\Phi_l$ placed in a block is a sum of distinct ordered terms of $T_p$, so $T_p\ge X$. The block terms commute by the interchange law and $e^{-\vartheta X}$ is the tensor product of $e^{-\vartheta\Phi_l}$ with $1_{B^{r'}}$. On $\mathrm{Hom}(1,B^{p})$ the postcomposition trace of a positive $Z$ is at most $\mathrm{tr}Z=\sum_cd_c\mathrm{Tr}_{\mathrm{Hom}(c,B^p)}Z$ since $d_1=1$, and $\mathrm{tr}$ is multiplicative. The kernel of the block sum is $S_l$ for every width $\ge4$, by the induction of W28′ Step 5, which needs only $N_k=S_k$ and the nesting of item 1 at $l+1\ge5$. The dimension bound $\mathrm{tr}S_l\le d^{s_0}+d^{s_1}\le1+d^2$ follows from $\mathrm{Hom}(c,P\vee Q)=\mathrm{Hom}(c,P)+\mathrm{Hom}(c,Q)$, weighted by $d_c$. This is the "two open ends".
- *Entropy against gap.* With $\vartheta=tn\kappa_1$ and $d^le^{-c_l\vartheta}\le1$ the word trace is at most $d^{l-1}(2+d^2)^{p/l}\le d^le^{\kappa_2tn/2}$ when $\log(2+d^2)\le\frac12\kappa_2tl$. The $n+1$ values of $p$ and the factor $\Xi_t$ give a bound $(n+1)\Xi_td^le^{-\kappa_2tn/2}$. No uniformity in $l$ of $c_l$ is needed, since $l$ is fixed by $t$ before $n$ grows.
- *Dimer bands.* A word is a subset of the $n$ grid points and its energy is the reference plus $\sum\epsilon_m$ with $\epsilon_m=\frac n{2\pi}|\sin\frac{2\pi j}n|$, as in the proof of W31 item 2. A far mode costs more than $\frac n7$, so $E_n(S)\ge\frac n{14}+\frac12\sum_S\epsilon_m$ and the sum over unstable $S$ is at most $e^{-tn/14}\prod(1+e^{-\frac t2\epsilon_m})\le\Xi'_te^{-tn/14}$.
- *Trace norm.* On $\mathcal S_n$ the difference is diagonal. With W31 item 2, $\min(E_n,E)\ge0.78E_0$ and $|E_n-E|\le n^{-2}(\frac14+\frac{2\pi^2}3E^3)$. The sum over labels is finite for every $t>0$. On $\mathcal S_n^\perp$ the operator is positive and its trace norm is its trace.
- *Character.* Even cardinality is $\frac12[\prod(1+w)+\prod(1-w)]$. In the NS sector each $\varepsilon$ and each $r\in\mathbb N-\frac12$ gives two modes $j=\pm r$ of weight $u_\varepsilon^r$. In the R sector the two zero modes have weight $1$, so the signed product has the factor $(1-1)^2=0$ and the projected value is half of $4\prod_{m\ge1}$. Both the NS and the R reference have phase $1$ under $U^{r}$, $4\mid r$ (W31 item 2). The offset is $e^{-(t-is)/4}$.
- *Limit in $\mathcal K$.* The compressed heat is $J_n(\cdot)J_n^*$ of the lattice operator, and $J_n$ is an isometry. The rank-one operators $|J_nT_ne_\lambda\rangle\langle J_nT_ne_\lambda|$ do not see the common rephase $\lambda_n$. Strong convergence $J_n\tilde T_ne_\lambda\to We_\lambda$ from W32 item 4 and dominated convergence give trace-norm convergence.

## Changes to the brief

1. *(G) for the physical list is direct.* The brief routes through W28′. The three block penalties $q^{(i)}$ of W28 are themselves distinct terms of the cyclic sum $T_p$ over $\mathcal K$, so $T_p\ge G_p\ge(1-2\varepsilon_{28})(1-\Pi_p)$ and the kernel is $K_p$ by W28 item 6. W28′ item 7 is not needed for the main statement. It is needed only for the variant with one short penalty.
2. *Kernel of the block operator for widths $2b,2b+1,2b+2$.* W28′ item 3 is stated for width $3$ or $4$. Its proof gives every width $\ge4$ at once, since only $N_k=S_k$ and nesting at $l+1\ge5$ enter. The write-up says so. The least eigenvalue $c_l$ is defined for the sum over the physical widths and is not a constant of W28′ item 4.
3. *Heat not trace-class without the gap.* Under free hopping the trace is of order $d^{n/2}$ at low energy, so the statement depends on the three-term domination and not only on the orbital estimate. The write-up says where each term pays for what.
4. *Blocks of length at least $p_0$.* The brief allows any large $l$. Taking $l\ge p_0$ removes a case split. It is not needed.
5. *$A_2$ on the complement.* The brief writes $e^{-atn}$ times the sums over $p$. On $\mathrm{ran}(1-P)$ the operator $A_2$ is the identity for every $p$, including $p<p_0$ and odd $p$, so one constant $\kappa_2$ serves for all.
6. *Casimir.* The brief asks that ground normalisation and cylinder Casimir stay apart. The study shows the numbers $-\frac1{12}$ and $\frac16$ for the ground energies against $e_\infty n$, with difference $\frac14$, and states that none of them enters the theorem.
7. *Modular rewriting.* The product formulas equal $e^{-t/12}$ times the usual combination of $|\vartheta_\nu|^2/|\eta|^2$, checked numerically. The study states this as a remark and claims nothing modular.

## Attempts to break it

- *Operator monotonicity.* Not used, see above.
- *Positive trace of $\mathrm{Hom}(1,\cdot)$ against the categorical trace.* The only loss is dropping the charged sectors, each non-negative. It cannot hurt an upper bound. In the $SU(2)$ model with $B=\mathbb C^2$, where $\mathrm{tr}$ is the ordinary trace, the chain $\mathrm{Tr}_{M_p}e^{-\vartheta T_p}\le\mathrm{Tr}_{M_p}e^{-\vartheta X}\le\mathrm{tr}(e^{-\vartheta\Phi_l})^m2^{r'}$ was computed at $p=12,14$ and $\vartheta=0.1,0.5,1,3$ and held every time.
- *Kernel and dimension of blocks.* In the same model the kernel of $\Phi_l$ for the widths $\{4\}$ and $\{4,5,6\}$ has dimension $5$ for even $l$ and $4$ for odd $l$ in $6\le l\le12$, equal to $\dim S_l$. The least non-zero eigenvalue falls slowly with $l$, which is why no uniformity is claimed.
- *Zero modes and twists.* The orbital bound was evaluated over $201$ twists at $n=16,\dots,1024$ and stayed below $\Xi_t$ by a factor of at least $17$. The Ramond zero mode, which sits at $|\varepsilon|=0$, is the reason for the factor $2$ per class.
- *Wrong constants.* Replacing the Ramond offset $\frac14$ by $0$ or the zero-mode multiplicity $2$ by $1$ changes the lattice error at $n=256$ from $0.028$ to $3.5$ and $6.2$. So the exact trace tests the offset and the multiplicity.
- *Sign of the angle.* The product over $\varepsilon=\pm$ is symmetric under $x\to-x$, which is why the checked traces do not distinguish the two conventions. The sign of $P$ was checked in W31, where a hole at $\varepsilon j<0$ carries $e^{ijx}=e^{-i(-j)x}$, equal to the phase of a particle at the same $\varepsilon|j|$.
- *Is W30 item 4 plausible?* In the toy of W30 with $M_p=(\mathbb C^2)^{\otimes p}$, $q_2=|00\rangle\langle00|$ and $C$ the cyclic shift, the largest $c$ with $H+F-E\ge cT_p$ was about $0.24,0.22,0.55,0.79$ at $(n,p)=(8,3),(8,4),(8,5),(12,3)$, and the corresponding constant for $c(1-P)$ was about $0.50,0.22,0.78,2.3$. The bisection resolution is about $3\times10^{-4}$. This is positive everywhere tested and below the item 3 constant, as it must be. It is four tiny sizes and no asymptotic statement.
- *Where the argument could still break.* At small $t$, where the choice of $l$ makes $n_t$ large and $c_l$ is unknown. At the use of W30 item 4, whose only reader besides its writer is the present referee, and at W28 and W28′, which are proposed. No hidden dependence on $n$ was found in $c_l$, $C_*$, $c$ or the bounds $\Xi_t,\Xi'_t$.

## Diagnostics, not proofs

Scratch scripts, not committed. The exact lattice traces for $n=16,\dots,256$ agree with the product formulas, with error falling by a factor of about $4$ to $5$ per doubling of $n$. The theta rewriting matches to $10^{-14}$. The ground-energy limits are $-0.08371,-0.083357,-0.083335$ at $n=16,64,256$ against $-\frac1{12}$ and $0.1671,0.16669,0.166668$ against $\frac16$. The unstable-word sum stays below $\Xi'_te^{-tn/14}$ by a factor of at least $470$ for $n\le512$.

## Not checked

- W28, W28′ and W31 as proofs. The statements used were read for form and the use made of them was checked.
- Any categorical instance with $d<2$, any non-$SU(2)$ model of the block bound, and the value of $c_l$.
- W32 and W20 beyond the statements that are used in item 6 of the study.
- The identification of the characters with anything conformal. The study makes none.
- Independent second-model reading of the proof.

## Proposed register row

Not added to the register, which is outside this task.

| Label | Claim | Scope and assumptions | Depends on | Status | Study and review |
|---|---|---|---|---|---|
| W37 | For the penalised ring of W31 with the W28 penalties, $\|e^{-tK_n}-T_ne^{-tK}T_n^*\|_1=O_t(n^{-2})$ for every $t>0$, so $\mathrm{Tr}\,e^{-(t-is)K_n}U_n^{r_n}$ converges, for rotations by multiples of four sites, to the explicit parity-projected character $\chi_++\chi_-$ with NS half-integer modes and R integer modes, zero-mode multiplicity $2$ and offset $\frac14$. The compressed heat in the direct limit of W32 converges in trace norm. | Trivial puncture, $4\mid n$ large. Conditional on W28, W28′, W30 and W31 items 1 and 2, and on W32 for the direct limit. Not uniform as $t\to0$, no modular property, no claim on ontoness of $W$, constants $c_l$ not computed. | W28, W28′, W30, W31, W32 | proposed | [study](../dimer-character.md), this review |

# Independent review by Opus 5.5

*15 December 2026. Opus 5.5 did not propose or write W37. Read were AGENTS, the README, the overview, the register, the study, the referee pass above, [W28](../dimer-gap.md) §§1–2, [W28′](../dimer-range.md), [W30](../hopping-gap.md), [W31](../dimer-spectrum.md) §§1–2, [W32](../dimer-tower.md) and the reviews of these studies. Nothing in `archive/` was used and nothing was delegated.*

## Verdict

**Accepted as a conditional result, for both penalty lists.** Every step was rederived and none failed. The single short penalty of the W31 Corollary is now part of the theorem.

| Claim | Verdict |
|---|---|
| Lemma 0, (G) for the block list | **Correct.** The W28 windows are distinct terms of the cyclic sum, and W28 item 6 gives the kernel inclusion for every cyclic window. |
| Lemma 0, (G) for the short list | **Correct.** It is W28′ item 7 with its passage, that is W30 item 5, for $p\ge\max(p_0,2b)=p_0$. |
| Lemma A, orbital factor | **Correct**, uniform in $n$, $p$ and the twist. |
| Lemma B, block kernel, trace and factorisation | **Correct** for both lists. |
| Lemma C, unstable dimer words | **Correct.** |
| Items 1 to 3, domination, discarded heat, trace norm | **Correct.** |
| Items 4 and 5, character and lattice traces | **Correct**, with the branches as written. |
| Item 6, direct limit | **Correct** given W32 item 4. |
| Item 7, normalisations | **Correct.** |

## The short list, checked in full

Take $\mathcal K=\{r\}$ with $r=3$ for $d>\sqrt2$ and $r=4$ for $d=\sqrt2$, one coupling $\mu>0$ and $b\ge4$ as in §1.

- *(G).* W28′ item 7 gives $\ker T^{(r)}_p=K_p$ and $T^{(r)}_p\ge\frac{c'}2(1-2\varepsilon_{28})(1-\Pi_p)$ for $p\ge\max(b^2-b,2b)=b^2-b$. Its $T^{(r)}_p$ is the $T_p$ of the study and its $\Pi_p$ is the study's. So W30 applies with $\ell=r\le p_0$ and gives items 3 and 4 there.
- *Coupling.* $F^\mu=\mu F$ and $H^{\rm hop}_n\ge E_n$ give $H_n-E_n\ge\mu_*(H^{\rm hop}_n+F-E_n)$ with $\mu_*=\min\{1,\mu\}$. Item 1 follows unchanged.
- *Reduction.* W31 items 1 and 2 need (N) and the kernel inclusion, which for $\{q_r\}$ is W28′ item 7. That is the W31 Corollary.
- *Block kernel.* W28′ item 3 gives $\ker Q^{(r)}_l=S_l$ for every $l\ge r$, where $r=3$ uses $d>\sqrt2$ through Step 3. At $d=\sqrt2$ one has $q_3=0$ and width $4$ is used, so no case is lost. Every block term is an ordered translate $q_r^{[j]}$ with $j\le p-r+1$, and distinct blocks give distinct terms, so $T_p\ge X$.
- *Rest.* Lemmas A and C and items 2 to 7 do not see the list. Item 2 needs $l\ge p_0\ge\ell$, which holds for both lists.

The study now states both lists in §1, proves Lemma 0 and Lemma B for each, and asks $l\ge p_0$ in the theorem. The old scope line called the variant unwritten, and it is removed.

## Attempts to break it

- *Trace step.* Only eigenvalue order is used. The step is applied on $D_n^\perp$, which reduces $K_n$ and the commuting right side, and on $M_p$ to $T_p\ge X$. Both are legitimate.
- *Rank bounds in the neutral sector.* Upper bounds are what the proof needs, and each points the right way. Dropping the seam translates and the terms that straddle two blocks lowers $T_p$ and so raises the trace. $\mathrm{Tr}_{\mathrm{Hom}(1,X)}Z\le\mathrm{tr}Z$ drops only the charged sectors, each non-negative. The ranks of the eigenspaces $M_{p,\lambda}$ of the bend never enter, because Lemma A is uniform in $\gamma$ and $\sum_\lambda\mathrm{Tr}_{M_{p,\lambda}}=\mathrm{Tr}_{M_p}$. On the other side, $\mathrm{tr}\,S_l=d^{s_0}+d^{s_1}$ exactly for $l\ge4$, since the two patterns are independent there (W28′ Step 1), so the bound $1+d^2$ is sharp for even $l$. The cyclic kernel has rank exactly $2$ for even $p$ and $0$ for odd $p$, which matches the unique ground state of W31 item 3.
- *Entropy against gap.* On $D_n^\perp$ the gap $\kappa_2tn$ is extensive, and the word entropy is at most $p\log(2+d^2)/l\le\frac12\kappa_2tn$ by the choice of $l$. The constant $c_l$ enters only through $d^le^{-c_l\kappa_1tn}\le1$, which fixes $n_t$. No uniformity in $l$ is used.
- *Trace norm.* The difference is block diagonal over $\mathcal S_n\oplus\mathcal S_n^\perp$ because $\mathcal S_n$ reduces $K_n$. On $\mathcal S_n$ the entries are bounded by $tn^{-2}(\frac14+\frac{2\pi^2}3E^3)e^{-0.78tE_0}$. Here $0.78$ comes from $\sin x\ge x\sin(3\pi/8)/(3\pi/8)>0.784x$ on stable modes, and $\Sigma|j|^3\le E_0^3$.
- *Character signs.* A particle at $(\varepsilon,j)$ with $\varepsilon j>0$ has rotation phase $e^{-2\pi ijr/n}=e^{-2\pi ir\varepsilon|j|/n}$ for $4\mid r$, and a hole at $\varepsilon j<0$ the inverse, which is again $e^{-2\pi ir\varepsilon|j|/n}$. Both match $\mathsf P$. The R zero modes have weight $1$ and the signed product vanishes, so $\chi_-$ carries the factor $2$.
- *Branches and $2\pi$.* Half-integer powers are defined as $u_\pm^r=e^{-r((t-is)\pm ix)}$, continuous in $x$, and the offset as $e^{-(t-is)/4}$. Under $x\mapsto x+2\pi$ every half-integer power changes sign, which swaps the two products in $\chi_+$ and leaves $\chi_\pm$ unchanged. This matches the lattice, where $U^n=1$ and $\mathsf P$ is an integer on every label.
- *Ground subtraction against Casimir.* $K_n$ subtracts the exact NS ground energy, so $K=0$ on the vacuum. Against $e_\infty n$ the shifts are $-\frac1{12}$ and $\frac16$, which are $-\frac c{12}$ and $\frac14-\frac c{12}$ for $c=\bar c=1$ and Ramond weight $\frac18+\frac18$. With $q=e^{2\pi i\tau}$ one has $\mathrm{Tr}\,q^{L_0-1/24}\bar q^{\bar L_0-1/24}=e^{t/12}\,\mathrm{Tr}\,e^{-tK-ix\mathsf P}$, which is the factor $e^{-t/12}$ of the rewriting. Nothing modular enters the theorem.
- *Dependencies on disk.* W28 has a second review by Sonnet 5.5. W28′ items 1 to 6 were reviewed by Opus 5.5 and item 7 with the passage by Sonnet 5.5. W30 items 1 to 3 were reviewed by Opus 5.5 and items 4 and 5 by Sonnet 5.5. W31 was read by Opus 5.5 and its Corollary by Sonnet 5.5. W32 was read by Sonnet 5.5. So every input has a reader other than its writer, and the study no longer calls them unread. None of W28 to W37 has a register row yet.

## Repairs made in the study

1. Header and scope no longer describe the inputs or the study as unread.
2. The short list is in §1, Lemma 0, Lemma B, the theorem, the scope and the dependencies.
3. $\mu_{\min}$ is defined, item 5 writes $\mathsf P$ for the momentum, Lemma 0 uses $\ker T_p$ for the W31 kernel, and Lemma A counts its progression from $i=0$.
4. The open item asking for a second reading of W28 and W28′ is removed.

## Diagnostics, not proofs

A scratch script, not committed, computed the exact even-parity free-fermion traces $\mathrm{Tr}\,e^{-(t-is)K_n}U^{r_n}$ on both twists with $r_n=4\lfloor nx/8\pi+\frac12\rfloor$. Against $\chi_\pm$ at the lattice angle $2\pi r_n/n$ the errors at $n=64,256,1024$ were $0.52,0.028,0.0018$ at $(t,s,x)=(1,0,0)$ and $0.021,0.0024,0.00013$ at $(0.7,0.4,1.1)$, a rate $n^{-2}$. The same numbers came out at $x=1.1+2\pi$, which tests the branch, and at $(1,-0.3,-4)$. Multiplying out the products reproduced the coefficients $1,6,17,38,84,172,325,594$ and $2,8,20,48,102,200,380,688$.

## Not checked

- The proofs of W28, W28′, W30 and W31 themselves, beyond the statements used and their interface.
- Any value of $c_l$, $C_*$ or $c'$, and any categorical model with $d<2$.

## Recommendation

Register W37 as accepted conditional on W28, W28′, W30 and W31 items 1 and 2, and on W32 for item 6. The claim should name both penalty lists, with the short list as the preferred Hamiltonian of W31.
