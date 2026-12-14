# Review of `research/filled-details.md`

*Referee Sonnet 5.5, 14 December 2026. GPT-6.3 Astra wrote the proof of W12 and supplied it as a brief. The referee rederived each step independently and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), [lift.md](../lift.md) (Lemma B, Lemma C, W7), [generator.md](../generator.md) (K11, H10) and [annulus-vacuum.md](../annulus-vacuum.md). The canonical-minor lift of the parallel W10 study was not available, so the proof re-derives what it needs from Lemma B and Cauchy–Binet. Nothing in `archive/` was used.*

## Verdict

| Label | Verdict |
|---|---|
| W12 items 1–2 (algebra, UCP compression, composition) | **Accepted with corrections.** Any unitary $Q$ on $\mathbb C^M$, local or not, for every site $Y=1\oplus B$ in the setting of K11. |
| W12 items 3–4 (transfer iff, principal-angle formula, Hilbert–Schmidt criterion) | **Accepted with corrections**, for a product detail $\omega_D\otimes\eta$ with $\eta$ neutral and nonzero, nondegenerate cutoffs at both ranks, and fixed-filling ground spaces. |
| W12 item 5 (orbital assignment, offset, particle–hole, dynamics) | **Accepted with corrections.** Exact identity for orbital assignments. The bound is a corollary. |
| Interleaved details, interacting chains, limits $N\to\infty$ | **Not claimed.** |

## What was checked

- **Minors and labels.** $T_Q$ is built from the orthogonal isometries $\iota_J$. Cauchy–Binet gives multiplicativity and unitarity, with no use of locality of $Q$. Labels stay attached to rank, so a global $Q$ never permutes them.
- **Appending.** $f\otimes\xi$ has positions $J\cup(N+J')$ with every element of the second set larger than every element of the first. So the wedge needs no sign and the label word is the concatenation $\mu_J\otimes\eta_{J'}$.
- **Norm of the label.** $(\mu\otimes\eta)^*(\mu\otimes\eta)=\mu^*\mu\otimes\eta^*\eta$ is the scalar $\|\mu\|^2\|\eta\|^2$. So $\mu\otimes\eta\ne0$ for $\mu,\eta\ne0$, and $\mu\mapsto\mu\otimes\eta$ is isometric. This is where a neutral $\eta$ is needed.
- **Iff.** The projection onto $G_M(z)=\omega_{S_M}\otimes L_{r_M}(z)$ of $\omega_R\otimes\lambda$ is $\langle\omega_{S_M},\omega_R\rangle\,\omega_{S_M}\otimes\lambda$. So the squared distance is $1-|\langle\omega_{S_M},\omega_R\rangle|^2$ for unit $\lambda$. This vanishes iff the singular values of $\Psi^*\rho$ are all $1$, iff $R=S_M$. A dimension count gives existence.
- **Bounds.** $\|P_R-P_S\|_{HS}^2=2\sum\sin^2\theta_k$ for equal dimensions. $1-\sum s_k\le\prod(1-s_k)\le e^{-\sum s_k}$ holds for $s_k\in[0,1]$. The example with $n$ angles $s_k=c/n$ shows operator-norm smallness is not enough.
- **Orbital assignment.** In the basis $(\psi^N_k\oplus0,0\oplus f_j)$ the matrix $Q^*h_MQ$ is diagonal. The identity then follows with $\xi$ the determinant of $f_1..f_\ell$. The ground-state condition and the fine-orbital occupancy of particles and holes follow from the bijection.
- **Mesh and subsequences.** $\lfloor a\rfloor-\lfloor b\rfloor\le\lceil a-b\rceil$ gives $0\le\ell\le K$ for $r_n=\lfloor\nu n\rfloor$. For the open Laplacian with $M+1=2(N+1)$ the coarse eigenvalues are fine eigenvalues, $\pi(k)=2k$, $\sigma(j)=2j-1$ is a bijection onto $[M]$, and $\pi[r_N]\cup\sigma[\ell]=[r_M]$ at half filling: the evens up to $2\lfloor N/2\rfloor$ and the odds up to $2\lceil N/2\rceil-1$ together fill $[N]$.
- **Half-$E_8$.** $x^\ell\supset x^{\ell-2}$ from $x^2\supset1$ and $x^3\supset x^2\supset1$ give $\mathrm{Hom}(1,x^\ell)\ne0$ for $\ell=0$ and all $\ell\ge2$. $\mathrm{Hom}(1,x)=0$ because $x\ne1$ is simple.

## Corrections to the brief

1. *Detail dimension.* $\ell$ is the dimension of $D$. The condition $r_M=r_N+\ell$ is part of the iff, not a separate input.
2. *Reduction.* "First $\ell$ slots" is no loss for a single step, since a unitary of $\mathbb C^K$ absorbs into $Q$. It is not preserved by composition, where the filled slots are the first $\ell_i$ of each block. So the general product detail $\omega_D\otimes\eta$ was stated.
3. *Both cutoffs.* The iff needs the gap at the coarse rank, so there is one determinant ground vector, and at the fine rank, so the ground space is exactly $\omega_{S_M}\otimes L_{r_M}$. Without the second gap the condition would only be an inclusion. This case is not examined.
4. *Sector.* The theorem is for fixed-filling ground spaces. They coincide with the sector ground space only when the filling minimises the energy over admissible fillings. The study states this.
5. *Dynamics as a bound.* The relation $H_MV=V(H_N+d\Gamma(\delta)\otimes1+e_D)$ is exact for orbital assignments. The $p\max|\delta_k|$ bound follows, and a general $Q$ has no such statement beyond the quantitative item 4.
6. *Degeneracy.* The image $VG_N(z)$ has the dimension of the coarse ground space. It is a proper subspace of $G_M(z)$ whenever $\dim L_{r_M}(z)>\dim L_{r_N}(z)$, as for half-$E_8$. No channel is selected.
7. *Locality.* The brief permits nonlocal $Q$, and the proof needs none. The tridiagonal form of $h_n$ is used only to guarantee simple spectrum and a nondegenerate cutoff when every hopping is nonzero. Nothing about spread of $\alpha$ is proved.

## Attempts to break it

- *Degenerate cutoff.* If $\lambda_{r}=\lambda_{r+1}$ the ground space at fixed filling is larger and (iii) is no longer necessary. The study excludes it.
- *Detail charge.* A non-neutral detail changes the total charge, so $\mu\otimes\eta$ leaves $L_{r_M}(z)$. Not covered.
- *Entangled detail.* A superposition over several $D_a$ sends $g$ to a sum of determinants of different subspaces. Not covered.
- *Interleaved.* A crossing $e$ acts non-diagonally on $B$-labels ([generator.md](../generator.md), K11). The vector acquires $J$-dependent labels, and no factorised determinant claim follows. The study says "not extended and not refuted". No counterexample was found or looked for.
- *A7.* The study makes no claim against A7. The two statements concern different Hamiltonians, and A7 allows number change. The label-blind free chain does not model the Temperley–Lieb chain.
- *Large scale.* Exactness is size by size. Nothing controls states on fixed coarse observables as $N\to\infty$.

## Diagnostics, not proofs

A private script (not a repository test) used numpy with random unitaries up to $M=9$. $\Lambda^pQ$ was unitary to $4\times10^{-15}$. The determinant overlap equalled $\prod\cos^2\theta_k$ to $10^{-15}$ and lay inside both bounds at three perturbation sizes. The Hilbert–Schmidt identity for $d\Gamma(D)$ on a Slater determinant held to $10^{-11}$. For an orbital assignment with $N=5$, $M=9$ the identity $H_MV=V(H_N+d\Gamma(\delta)+e_D)$ held to $6\times10^{-12}$. For the Laplacian at $N=3$, $M=7$ with $\delta=0$ the intertwining held to $6\times10^{-12}$ at $p=1,2$. The $N=5$, $M=11$ case was checked only for the assignment and the gap, not the many-body intertwining, because the exterior power was too large for the script.
The first pass added no repository test. See the third review for what `tests/test_rectangular.py` now covers.

## Register row

Registered as W12 after the second and third reviews:

W12. One step with a neutral filled detail transfers determinant ground vectors of $d\Gamma(h)\otimes1$ exactly iff $Q$ maps the coarse occupied space plus the detail space onto the fine occupied space. The distance to the fine ground space is $1-\prod\cos^2\theta_k$. Hypotheses: $Y=1\oplus B$ with $\mathrm{Hom}(1,B^\ell)\ne0$, nondegenerate cutoffs, appended details. Status reviewed. Links: [study](../filled-details.md), this review.

## Second review

*Opus 5.5, 14 December 2026, independent of the referee's pass. Read AGENTS, the study, this review, [lift.md](../lift.md) and [W13](../crossing.md). Nothing in `archive/` was used.*

**Verdict.** W12.1–5 stand under the stated hypotheses. Repairs below were made in the study.

- *Squared distance.* The answer in brief called $1-\prod\cos^2\theta_k$ a distance. It is the squared distance, as item 4 says. Item 4 now also requires $r_N+\ell=r_M$; otherwise $Vg\perp G_M(z)$ and the angles are undefined.
- *Neutral hypothesis.* For half-$E_8$, $\mathrm{Hom}(1,x)=0$, so a neutral product detail cannot add exactly one particle. The every-mesh statement and the answer now keep the hypothesis $\mathrm{Hom}(1,B^{\otimes\ell})\ne0$ with $\ell=r_M-r_N$. Steps such as $N\to N+1$ at half filling from odd $N$ are excluded for half-$E_8$.
- *Naming.* $h_n=-(\text{shift}+\text{shift}^*)$ is adjacency hopping. The example is renamed and the constant shift to the Dirichlet Laplacian is recorded.
- *Exact step.* Rechecked for $M=2N+1$: $-2\cos(\pi k/(N+1))=-2\cos(\pi\cdot2k/(M+1))$, $\pi(k)=2k$, $\sigma(j)=2j-1$ is a bijection onto $[M]$, $r_N=\lfloor N/2\rfloor$, $r_M=N$, $\ell=\lceil N/2\rceil$, and evens up to $2\lfloor N/2\rfloor$ with odds up to $2\lceil N/2\rceil-1$ give $[N]$. This holds for every $N\ge3$, not only the doubling sequence. The exactness is for unscaled lattice Hamiltonians. Under any physical normalisation the coarse and fine factors differ by $2$ or $4$, so $\delta\ne0$. The study now says so and makes no physical-time claim.
- *Proof of items 1–5.* Cauchy–Binet, the composition $v_2v_1=T_{Q_2}T_{Q_1\oplus1}(1\otimes\xi_1\otimes\xi_2)$, the sign-free wedge for appended positions, Löwdin's overlap, $\|P_R-P_S\|_{HS}^2=2\sum\sin^2\theta_k$ and the identity of item 5 via $d\Gamma(A\oplus B)(f\otimes\xi)=d\Gamma(A)f\otimes\xi+f\otimes d\Gamma(B)\xi$ were rederived. No gap found.
- *W13.* Appended details use no crossing. Interleaved details need one, and by W13 a local crossing with vacant passage and stable padding is exactly a half-braiding on the detail object. This differs from a periodic seam, which bends a strand round a puncture. The determinant claim for interleaved details remains open.

*Not checked.* No new numerics. The referee's diagnostics were not rerun.

## Third review

*Sonnet 5.5, 14 December 2026, after the second review and its repairs. Not the author of the proof (GPT-6.3 Astra). Read AGENTS, the study, this review, [lift.md](../lift.md) and [W13](../crossing.md). Nothing in `archive/` was used.*

**Verdict.** W12.1–5 stand under the stated hypotheses. No claim changed. The study now says that the criterion covers every charge $z$ with $\mathrm{Hom}(z,B^{\otimes r_N})\ne0$ and that the neutral detail word is the only categorical constraint, that $r_N+\ell=r_M$ is required before angles are defined, and which tests exist.

- *Rederived.* Appended wedge without sign, $\mu\otimes\eta$ landing in $L_{r_M}(z)$ for every $z$ with $L_{r_N}(z)\ne0$, so (ii) is what (i) gives charge by charge. The overlap $|\det|=\prod\cos\theta_k$, the squared distance $1-\prod\cos^2\theta_k$ and the bounds with $\varepsilon^2=2\sum\sin^2\theta_k$. The identity of item 5 through $d\Gamma(A\oplus B)(f\otimes\xi)$.
- *Open chain.* Rechecked the unscaled orbital assignment $\pi(k)=2k$, $\sigma(j)=2j-1$ for $M=2N+1$, $r_N=\lfloor N/2\rfloor$, $r_M=N$, $\ell=\lceil N/2\rceil\ge2$ for $N\ge3$.
- *Diagnostic.* A scratch script, not committed, built $Q$ from the closed-form eigenvectors for $N=5$, $M=11$ and checked $H_MV=V(H_N+e_D)$ on all of $\Lambda^p\mathbb C^5$ for $p=1,2,3$ and that $V$ is an isometry, to $10^{-15}$. This is the case the first referee did not run. The arithmetic of the assignment for $3\le N\le40$ is now a repository test.
- *Scope kept.* Label-blind free chain, appended details, nondegenerate cutoffs. No interacting chain, no local vacuum, no statement in physical time. A7 is not contradicted.
- *Not checked.* Interleaved details, entangled or non-neutral details, degenerate cutoffs.
