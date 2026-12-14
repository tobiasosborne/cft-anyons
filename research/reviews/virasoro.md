# Review of `research/virasoro.md`

*Referee Sonnet 5.5, 14 December 2026. The argument was supplied by the coordinator (GPT-6.3 Astra) and typeset by Opus 5.5. Fable 5.2 checked R1 earlier. Every step was rederived from the hypotheses (L), (V), (O), (W) as stated. Nothing in `archive/` was used, and the notation and the strong form of (W) were kept for the companion R2.*

## Verdicts

- **R1 (Steps 1–7). Correct after repairs, accepted under the stated hypotheses.** The relations, the reality of $c^s$ and the formula $c^s=2\|L^s_{-2}\Omega\|^2$ all hold. The proof needs only $L^s_0\Omega=L^s_2\Omega=0$ for the vacuum.
- **R1$'$ (central-charge diagnostic). Correct, as an implication only.** The coordinator's factors and signs were rederived. No converse holds.
- **§5 (closed half-$E_8$ chain). Correct as a boundedness example.** It is a construction of data satisfying (L), written from the coordinator's suggestion and checked here. It makes no claim about (V), (O), (W), criticality or any central charge.

## Repairs made

- **(V) restated.** It now asks for linear lifts $\Lambda_N\colon\mathcal D\to\mathcal H_N$ serving all $s$ and all $m$ at once, and a dense invariant domain with no closability or core assumed. Linearity of the lift is needed, since $\|L_{m,N}\|\sim N^2$ and the limit can depend on the lift. The adjoint relation is derived in Step 1 and not assumed.
- **"Exactly three roots" removed.** For $k=0$ the cubic vanishes at $0,\pm1$ and is divisible by $m^3-m$. Its constant may be zero.
- **Step 6 shortened.** With $G_k(m)=[L^+_m,L^-_{m-k}]$ the coordinator's argument is correct. Jacobi with $L^+_0$ and (W) give $[L^+_0,G_k(m)]=-mG_k(m)$ for all $m\in\mathbb Z$. Writing $G_k(m)=\sum_{p\le3}m^pE_p$ and comparing top coefficients gives $E_3=E_2=E_1=E_0=0$ in turn. No root count and no $k=0$ case are needed, and only $i=0$ of the mixed identity is used. The old $m=2$ remark was dropped.
- **Scalar step.** Convergence of $T_N(g)$ now states explicitly the comparison $\|J_N^*\eta-\eta_N\|\to0$ between $T_N$ and the lattice form, which the draft left implicit. The uniform bound $\|T_N\|\le K\|g\|_\infty$ is used again to pass from $\hat A_N\xi$ to $A\xi$.
- **Uncommitted numerical checks removed** from the note and from the half-$E_8$ section. The seam is now constructed in §5. The reference to "H7(3)" of half-e8.md was a mislabel and is now H9(3).
- **Prose.** UK English, no explanatory colons or semicolons.

## What was checked

- *Weak commutator passage.* Only single modes applied to lifted vectors are used. Isometry of $J_N$ gives each form limit and the adjoint relation, applied once more to $L_n\xi\in\mathcal D$, gives $\langle\eta,[L_m,L_n]\xi\rangle$. The lifts are bounded because $\|\Lambda_N\xi\|=\|J_N\Lambda_N\xi\|\to\|\xi\|$.
- *Bounds.* The $(j,l)$ phase of both $[L^s_m,L^s_{k-m}]$ and $[L^s_m,L^{-s}_{m-k}]$ is $\phi_{jl}^m\omega^{skl}$. Diagonal terms drop out for $p\ge1$, including the mixed ones, which are not zero. At most $2RN$ pairs remain. With $|\phi-1|\le2\pi R/N$ and commutator norm $\le2C^2N^2$ the constants are $K=4RC^2(2\pi R)^3$ for $p=3$ and $4RC^2(2\pi R)^4/N$ for $p=4$.
- *Third difference.* $\Delta^3(m^3-m)|_0=6$, and $\Delta^3$ kills the linear term $(2m-k)L_k$. So the lattice third difference at $m=0$ has limit $6B\delta_{k,0}$ and equals $C^s_N(g_k)$.
- *Scalar step.* For $g$ supported at distance $\delta$ from $I$ both $\ell_j$ and $\ell_l$ commute with $A_N$ once $2R/N<\delta$, so $[C_N(g),A_N]=0$. The limit $BA=AB$ uses strong convergence on the right and strong-$*$ on the left, both with uniformly bounded factors. $B$ is Hermitian from the form at $m=2$, so $b$ is real. $B$ does not depend on $g$, so the choice of $g$ for each $A$ is harmless.
- *Signs and factors.* $[L_2,L_{-2}]=4L_0+\tfrac{c}{12}(8-2)$ gives $\|L_{-2}\Omega\|^2=c/2$.
- *Diagnostic.* The first equality is Steps 4–5 for any unit $\xi\in\mathcal D$, since $T_N(1)\to6B=6b\mathbf 1$. For the second, $|(\omega^{sd}-1)^3-(2\pi isd/N)^3|\le\tfrac32\theta^4$ with $\theta=2\pi|d|/N$, by $|u^3-v^3|\le3\theta^2|u-v|$ and $|e^{i\theta}-1-i\theta|\le\theta^2/2$. This gives a norm error $6RC^2(2\pi R)^4/N$. Then $(2\pi isd/N)^3\cdot N^2/4\pi^2=-2\pi is\,d^3/N$, the $\pm r$ terms add, and the prefactor is $-4\pi is\sum r^3$ for $C_N(1)$ and $-8\pi is$ for $c=2\lim\langle C_N(1)\rangle$. This agrees with the coordinator's formula.
- *Closed chain.* $\Phi$ is isometric because $f^*f'\in\mathrm{Hom}(b',b)=0$ for $b\ne b'$ and is a scalar for $b=b'$. It is onto by semisimplicity. $T\mapsto T_j$ is a $*$-homomorphism, so $\|p_j\|=1$. Disjoint arcs commute because each operator changes only interior labels and its own vertex factors. Shared label positions are end labels of both arcs and are never changed. Adjacent arcs and arcs closing the cycle are included, and the seam is an ordinary position. No braiding is used. The bound $\|i[P,Q]\|\le\tfrac12$ was rederived. The constants $K=72\pi\kappa^2$ and $272\pi^2\kappa^2/N$ for $R=2$ follow from the sums over $r=1,2$ with $\kappa=|\alpha|+\tfrac12|\beta|$.
- *Half-$E_8$ data.* $[X]^2=(4,9,14,6)$ and $d_X=\varphi^2(1+[3])$ were recomputed from H1. $\mathrm{Hom}(1,X^{\otimes2})$ has dimension $4$. The unit vector $v$ is a free choice of four channel weights and the note does not assume them equal. The weights $d_a/d_X$ of the canonical cup rest on identifying $X\cong X^*$ and are stated only as an example.

## Diagnostics (scratch, uncommitted)

- A scratch periodic golden chain ($X=\tau$, a toy and not half-$E_8$) built the cyclic path space with projections $e_j$ from the usual $F$-matrix. For $N=7,9,11$ the $e_j$ were projections to $6\times10^{-17}$ and commuted at all cyclic distances $\ge2$ including across the seam. $\|[e_j,e_{j+1}]\|=0.4859\le\tfrac12$. For $\kappa=1.35$ and $N=7$ the norms $34.6$ and $24.9$ lay below the bounds $412$ and $699$.
- A scalar check of the diagnostic reindexing with $R=3$, $N$ up to $320$ and both signs of $s$ converged to $-4\pi is\sum r^3(\cdot)$, with error decaying faster than $1/N$. This checks signs and factors only.
- Neither test touches (V), (O) or (W), and neither is relied on.

## Limitations

- R1 shows only that (W) against all modes plus (V), (O), (L) give Virasoro. It verifies none of them for any lattice model. The gap to the actual chain is the main open step.
- The relations hold on $\mathcal D$. No closability, self-adjointness, positivity of $L_0$ or exponentiation is shown.
- The diagnostic can only falsify. Agreement at one state is no evidence for (W).
- §5 shows that $\ell^s_j$ obeys (L) and nothing else. The choice of $p$, $\alpha$, $\beta$ is free and not tuned.
- Standard facts used without page checks are the finite-difference characterisation of polynomials, Fejér approximation and the unitary factorisation in a unitary fusion category.
- The register has no row for R1, R1$'$ or §5. Adding one is the coordinator's step.
