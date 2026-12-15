# Review of `research/dimer-twist.md`

*Referee Opus 5.5, 15 December 2026. GPT-6.3 Astra and the coordinating agent supplied the mechanism as a brief. The referee tried to break each step, rederived it, repaired the gaps listed below and wrote the [study](../dimer-twist.md). Consulted were [AGENTS.md](../../AGENTS.md), the [README](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), [W20](../dimer-bank.md), [W27](../dimer-local.md) with its review and [A1–A2](../annulus-lattice.md). W31 was not on disk and only its fixed notation was used. Nothing in `archive/` was used and nothing was delegated. Since the referee also wrote the study, W33 stays proposed until a different model has read it.*

## Verdict

| Label | Verdict |
|---|---|
| Lemma 0 | **Accepted.** Uniqueness and products need only $\lVert T^\sigma_n\xi\rVert\to\lVert\xi\rVert$ sector by sector. |
| W33.1 | **Accepted.** Both directions, odd words included. The reverse sign $-1$ needs $n/2$ even. |
| W33.2 | **Accepted with a repair.** Convergence of powers needs the limit generator extended to the closures $\bar F_r$ before telescoping. |
| W33.3 | **Accepted.** One counterterm serves both seas. |
| W33.4 | **Accepted with a correction.** On a chart through the seam "$g=\pm1$ on the chart" must refer to the lift, and NS chart fields need the factor $\gamma_\sigma^w$. Odd fields intertwine up to $s$. |
| W33.5 | **Accepted with explicit constants** $2d^{-k}+3e^{-r_n/52}$, under $r_n\ge128$, $n\ge72$ and $d^{n/18-1}\ge2$. |
| W33.6 | **Accepted with a correction.** The flip of $\eta,\zeta$ is not unitary on their span and carries a ratio $\rho_p$, at most $4d^{1-n/18}$ from $1$. |
| W33.7 | **Accepted.** A consequence of W33.4(b), with either lift of the complement of $I'$. |

## What was checked

- *Half shift.* $h_nu_\kappa=u_{\kappa+\pi/n}$ with no phase. $\Gamma(h_n)^2\Omega^+_n=-a^*_{L+\frac12}a_{-L+\frac12}\Omega^+_n$ by moving one factor past $n/2-1$ others. NS particles go to R particles and holes to holes, and the shift keeps the order on each branch, so $S_+$ needs no sign. In the reverse direction the extra pair can cancel against a flip at $(\pm,0)$, and the reduction is a CAR computation on finitely many stable modes, the same on lattice and labels.
- *Normal ordering.* Both seas are arcs of $n/2$ consecutive modes. So $\mathrm{tr}(P_\sigma f_n)=\frac12\sum_yf_n(y)$ for both, aliasing included, and $A_n$ is normal ordered against each.
- *Excitation bound.* The diagonal blocks keep $(N_p,N_h)$ and are bounded by $N_p+N_h$. The cross blocks of $S^m$ have at most $\min(|m|,\frac n2)$ unimodular entries. So $\lVert A_n\rVert\le r\sum|\hat f_m|+2\sum|m||\hat f_m|$ on $r$ flips, and the flip number changes by at most $2$.
- *Trigonometric case.* For $|m|\le M$ a term $a^*_{\kappa+m}a_\kappa$ survives only if $\kappa$ is occupied and $\kappa+m$ empty, which forces $|j|\le J+M$ at one Fermi point. Deep-sea terms vanish. $m=0$ gives the charge. So the action is $n$-independent once $J+M<\frac{3n}{16}$.
- *Smooth case.* Fourier tails $\tau_M\to0$ uniformly in $n$, the closure step, the telescoping identity and the Pochhammer series $(1-2C|t|)^{-(r+1)/2}$ for small time. Iteration by Lemma 0(d), unitarity of the limit from $e^{itA_n}e^{-itA_n}=1$, and strong\* from Lemma 0(e).
- *Charts.* Poisson summation with the lift, the cancellation of $\gamma_\sigma^w$ against the twist of $u_\kappa$, and $e^{i\varepsilon\pi n/2}=1$ from $4\mid n$. Changing the lift by $2\pi$ multiplies the chart fields by $\gamma_\sigma$ and flips $s$, so both sides of W33.4(b) change together.
- *Cup test.* Aligned windows give $Pw=w$. Misaligned windows give $\lVert Pw\rVert=d^{-k}$, including $i_0=0$ for $\zeta$ where the strand leaves through the wrap pair. The two outer partners differ because $p$ is even. $\eta$ is aligned exactly for even $i_0$ and $\zeta$ for odd $i_0$, which is the parity $(-1)^{N_{<y_0}}$.
- *Assembly.* $G_n(-1)^{N_{<y_0}}=\Gamma(g_n)$ on every slot configuration. $G_n$ is $1$ off $I'$ because $g=-1$ before $I'$ meets the prefix sign and $g=1$ after $I'$ meets none. $G_n$ and $Z_n$ commute, so $W_n$ is unitary. The buffer and the support avoid the seam, so labels in the window are contiguous and A2 applies.

## Repairs to the brief

1. *Wrapped charts.* A smooth $g$ with $g(x+2\pi)=-g(x)$ cannot be constant on lattice sites across the seam. "Constant on the chart" must mean constant on a lift, and then the site values differ by $-1$ on the far side. NS chart fields carry the matching factor $\gamma_+^w=(-1)^w$. With it the intertwining is exact. Without it the NS limit is wrong, as a diagnostic shows.
2. *Odd operators.* Odd chart fields intertwine with the sign $s$, and only even products intertwine exactly. Both statements are proved before restricting to $\mathcal H$.
3. *Normalisation of the flip.* $\mathsf F\chi^\pm_p=\rho_p\chi^\mp_p$ with $\rho_p^2=(1\mp s_hd^{1-h})/(1\pm s_hd^{1-h})$. The brief treated it as exact. The error $4d^{1-n/18}$ is added in W33.6.
4. *Norm against probability.* Sparse buffers contribute the square root of their weight, $3e^{-r_n/52}$, after the Chernoff factor $e^{2k}$, which needs $k\le r_n/64$.
5. *Closures.* Powers of the limit generator act on infinite label combinations, so $A$ is first extended to $\bar F_r$ with the bound $C(r+1)$. Only then does the telescoping identity apply.
6. *Orientation of $g$.* $f$ exists only if $e^{-ix/2}g$ has winding zero, so the phase of $g$ must increase by $\pi$ across $I'$. The opposite transition needs $\bar h_n$ and is not written out.
7. *Adjoints.* The brief derived adjoints from commuting phases. That works too, but Lemma 0(e) gives it at once from unitarity of $W_n$ and $\Theta$.

## Attempts to break it

- *Overlapping seas.* $\Omega^+_n$ and $\Omega^-_n$ are not orthogonal as orbital vectors, so the orbital transcription on $\mathcal F_+\oplus\mathcal F_-$ is not asymptotically isometric. Every limit is taken sector by sector, and on $\mathcal H$ the dimer tags $\chi^\pm$ restore orthogonality.
- *Counterterm inside the one-body phase.* $\Gamma(cV)=c^N\Gamma(V)$, not $c\,\Gamma(V)$. The counterterm has to be a scalar on the whole Fock space. A first numerical run made exactly this slip and showed a drifting phase, which disappeared once the scalar was applied outside.
- *Large Fourier index.* For $|m|\ge n$, $S^m$ aliases, and the bound uses $\min(|m|,\frac n2)$, so the tail estimate stays uniform.
- *Sparse or extreme windows.* $Z_n=1$ on sparse buffers is harmless. $p\ge n/9\ge2k+2$ for $n\ge72$, so the window never closes a loop.
- *Hidden $n$-dependence.* No sign or phase in $S_\sigma$, $X_m$ or $\pi_\sigma$ depends on $n$. $(-1)^{n/2-1}=-1$ and $e^{i\pi n/2}=1$ both use $4\mid n$.
- *Dependence on choices.* Every term of the error in W33.6 tends to $0$ for any admissible $y_0$, $r_n$ and $k$, and the limit is fixed by $g$ alone.

## Diagnostics, not proofs

A scratch script, not committed, computed orbital Slater overlaps at $n=16,\dots,512$. It confirmed the reverse sign $-1$, $n$-independent matrix elements of $c_n\Gamma(g_n)$ for a trigonometric $f$, convergence to $\exp(-\sum_{m>0}m|\hat f_m|^2)=0.92209$ for $f=0.3/(1.25-\cos x)+0.2\sin x$, and the chart-field limit $\hat\phi(\frac32)$ on a chart through the seam, which failed without the factor $\gamma_\sigma^w$. The Gaussian value is a bosonisation formula that the proof does not use.

## Not checked

- The cup test numerically, beyond W20's diagnostic of the same snake algebra.
- Any rate for W33.3, any half-$E_8$ data, and the definitions of W31 against its final text.
- W20 and W27 are themselves proposed. W33.5 and W33.6 depend on them.

# Second review by Sonnet 5.5

*15 December 2026. Sonnet 5.5 is a different model from the writer (Opus 5.5) and from the proposer (GPT-6.3 Astra). Read were AGENTS, the README, the overview, the register, [W20](../dimer-bank.md), [W27](../dimer-local.md), [W31](../dimer-spectrum.md) (now on disk), [A1, A2](../annulus-lattice.md) through their citations, [W11](../hopping.md) through W31, and W35 for the interface only. Nothing in `archive/` was used, nothing was delegated and nothing was staged. Only the study and this file were edited.*

## Verdict

**W33 stands as stated, conditional on W20, W27 and W31, which are proposed.** No mathematical error was found. The scope was sharpened where W35 reads it.

| Label | Verdict |
|---|---|
| Lemma 0 | **Accepted.** It uses a bounded limit operator, which every application supplies. |
| W33.1 | **Accepted.** Both signs, in both directions. |
| W33.2 | **Accepted.** Trigonometric case and smooth case. |
| W33.3 | **Accepted.** The sector change is strong\* in both directions. |
| W33.4 | **Accepted with an addition.** Lift independence is now item (d), with a proof. |
| W33.5 | **Accepted.** |
| W33.6 | **Accepted.** The statement for every nonempty arc is added. |
| W33.7 | **Accepted.** |

## Attempts to break it

- *Half shift.* $h_nu_\kappa=u_{\kappa+\pi/n}$ exactly, and the shift raises $j$ by $\frac12$ on both branches. $\Gamma(h_n)^2\Omega^+_n$ is the wedge over $j=-L+\frac32,\dots,L+\frac12$. The first factor of $\Omega^+_n$ is missing and $u_{L+1/2}$ is present. Moving it from the front past $\frac n2-1$ factors gives $(-1)^{n/2-1}=-1$ as $\frac n2=2L$ is even. The modes are $(+,\frac12)$, vacant, and $(-,\frac12)$, occupied. A determinant script confirmed the sign $-1$ at $n=16,32,64,128$. NS particles go to R particles and holes to holes, including across $j=-\frac12\mapsto0$ and $(\pm,0)$, so $S_+$ keeps every word in order. The reverse map is a signed bijection of occupation sets, and the image label is $(F+\frac12)$ or $(F+\frac12)\triangle\{(+,\frac12),(-,\frac12)\}$.
- *Full strong\* sector change.* Lemma 0(e) needs $B_n$ and $B$ unitary and nothing else, since $\|B_n^*T\eta-TB^*\eta\|=\|(TB-B_nT)B^*\eta\|$ when $BB^*=1$. Here $B_n=\Gamma(h_n)e^{iA_n}c_n$ and $B=S_\sigma V_\sigma$, both unitary, in both directions. Numerically, $1334$ matrix elements per direction of $c_n\Gamma(g_n)$ between NS and R labels of at most two flips were compared for the trigonometric $f$ of the diagnostics. They differed by $10^{-11}$ between $n=48$ and $n=96$. At $n=24$, where $J+M<\frac{3n}{16}$ fails for some labels, they differed by $3\cdot10^{-4}$, as the sharp condition predicts. The reference element was $0.80654144$, which is $\exp(-\sum_{m>0}m|\hat f_m|^2)$, and the element from the R reference to the label $\{(+,\frac12),(-,\frac12)\}$ was $-0.80654144$, which is the sign of $S_-$. The bosonisation value is a check and not an input.
- *Trigonometric truncation.* The cross blocks of $S^m$ have at most $|m|$ unimodular entries, since the arc of $\frac n2$ modes leaves itself in at most $|m|$ places. In the diagonal blocks, $d\Gamma(PXP)-\mathrm{tr}$ acts as minus a one-body operator on the hole operators. Both keep the flip counts, so the bound $r\sum|\hat f_m|+2\sum|m||\hat f_m|$ holds. The normal-ordering constant is $\frac12\sum_yf_n(y)$ for both seas, aliasing included. The tails $\tau_M$ do not depend on $n$, and $|m|\ge n$ aliases but is controlled by $\min(|m|,\frac n2)$. The Pochhammer series needs $|t|<1/(2C)$, and the iteration $e^{iA_n}=(e^{iA_n/N})^N$ covers the rest.
- *Odd field smearing.* The overlap of $u_\kappa$ with the chart vector is $\sum_m\hat\phi(j+mn)$ on the branch of the field and $\sum_m\hat\phi(j'\mp\frac n2+mn)$ on the other, which has $|j'\mp\frac n2|\ge\frac{5n}{16}$ in the window. Creators and annihilators are both covered because $\|a^\#(u)\|=\|u\|$. A chart through the seam, with $\tilde O=(-1,1.5)$ and $n=64$, gave overlaps equal to $\hat\phi(j)$ to six digits for both sectors, both branches and $j=\frac32,\frac12,-\frac52$ or $0,1,-2$.
- *Chart transition.* With $\theta=-\pi$ on $[0,a]$, $0$ on $[b,2\pi]$ and $\theta(x+2\pi)=\theta(x)+\pi$, one has $g(x+2\pi)=-g(x)$ to $10^{-16}$, $f=\theta-\frac x2$ is smooth and periodic, and $g$ is $+1$ on $(b,2\pi+a)$. On a chart through the seam the lift of $g$ is constant, and it equals $-1$ on $(-1,1.5)$ in the run. The exact relation $g_nu^\sigma_n=s\,u^{-\sigma}_n$ held to $3\cdot10^{-19}$ for $\sigma,\varepsilon=\pm$. Without the factor $\gamma_\sigma^w$ the NS field has the wrong limit, as the first review found.
- *Independent lift.* Replacing $\tilde O$ by $\tilde O+2\pi$ multiplies the chart fields by $\gamma_\sigma$ in both the lattice and the label picture and turns $s$ into $-s$. The two sides of the relation gain $\gamma_\sigma$ and $(-1)\gamma_{-\sigma}=\gamma_\sigma$. So the relation is lift independent for even elements. W35 uses this when it says that $\rho_I$ depends only on $I$.
- *Competition between prefix sign and support.* $G_n$ carries $g_n(y)(-1)^{[y<y_0]}$, which is $(-1)(-1)=1$ at angles up to $a$ and $1\cdot1=1$ from $b$. So $G_n$ is the identity off $I'$. It also satisfies $G_n(-1)^{N_{<y_0}}=\Gamma(g_n)$ exactly, so $G_nZ_n\approx\Gamma(g_n)F$ with the same sign on both bands, since $Z_n(\eta\pm\zeta)=(-1)^{i_0}(\eta\mp\zeta)\pm2Pw_{\rm mis}$ for both signs. The step needs the dimer test to supply the parity, and the parity is of all particles before $y_0$, including those outside $I'$. That is the point. In the spin-$\frac12$ model with $p=8$, $k=1$ and every $i_0=0,\dots,6$, the projection of the window had $\|P\eta\|=1,\|P\zeta\|=\frac12$ for even $i_0$ and the reverse for odd $i_0$. The error of $Z\chi-(-1)^{i_0}F\chi$ equalled $2\|Pw_{\rm mis}\|/\|\eta\pm\zeta\|$ exactly, $0.667$ and $0.756$. This is the alignment claim, at the single snake level.
- *Cup test bounds.* $p\ge t\ge n/9$ because the $t$ modes with $|\kappa|\le\frac\pi8$ are filled in every stable word. The sparse weight is $e^{2k-(1-e^{-1})r_n/9}$ and its square root with $k\le r_n/64$ is below $e^{-r_n/52}$ since $\frac{1-e^{-1}}{18}-\frac1{64}=0.01949>\frac1{52}$. The occupations are orthogonal, which adds the two parts. The flip $\mathsf F\chi^\pm_p=\rho_p\chi^\mp_p$ has $\rho_p=n_\mp/n_\pm$ and $|\rho_p-1|\le4|s|$.

## Hypotheses supplied to W35

(G) of W35 is item 4 with $s=1$ and (c), for a chart of length less than $2\pi$. The unitary $A=\Theta_g|_{\mathcal H_+}$ obeys $A\rho^+_I(x)A^*=\rho^-_I(x)$ for even $x$ on either lift. The field of W35, $h\mapsto h^\sigma$ read by $\langle e_m,h^\sigma\rangle=\hat\phi(j)$, is $\psi^\#_\varepsilon(\phi)$, as $\frac1{2\pi}\int_0^{2\pi}e^{-ij\theta}h^\sigma$ is a period integral for both $\sigma$. The CAR inner product is $\frac1{2\pi}\int\bar\phi\phi'$ in both studies. (Z) is item 6, with $I'=[a,b]\subset J\cap(0,2\pi)$ and $r_n/n\to0$. The family is eventually supported in $[a,b]$ and converges strong\* because it is unitary and Lemma 0(e) applies. A proper arc whose complement is one point is not covered, since $g$ cannot be smooth and antiperiodic there, and the study now says so. Nothing from W32 or W35 enters W33, and W33 cites no study later than W31 apart from the interface sentence, so the graph is acyclic.

## Repairs made in the study

1. The header no longer says the study is unread, and states the conditionality.
2. The CAR inner product $\frac1{2\pi}\int\bar\phi\phi'$ is stated, since the anticommutator of the smeared fields is that and not the plain $L^2$ product.
3. Item 4 gains (d), the independence of the lift, with a proof, and (c) records that a chart has length less than $2\pi$.
4. Item 6 states the form needed for W35, for every nonempty open arc and any sequence of sizes.
5. The scope has an interface paragraph, and the stale statement that W31 is in preparation is replaced.
6. The diagnostics record the second run.

## Not checked

- W20, W27 and W31 beyond their statements. The cup test was run in one snake model with $k=1$ and not for $k\ge2$ or any half-$E_8$ data.
- A rate for W33.3, and whether $V_\sigma(f)$ is the exponential of the smeared sum of the two currents.
- The categorical realisation of $\pi$ on arcs, which the study leaves open.
- Labels with more than two flips, and the matrix elements of $\Gamma(g_n)$ for $f$ that are not trigonometric.

## Recommendation

Register W33 as reviewed, depending on W20, W27 and W31 with W11, A1 and A2, and with the scope that its two exports to W35 are (G) and (Z) in the forms stated.
