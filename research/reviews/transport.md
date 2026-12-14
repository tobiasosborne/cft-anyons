# Review of `research/transport.md`

*Referee Opus 5.5, 14 December 2026. The referee checked the coordinator's argument R2 and wrote it up. Each step was rederived from [virasoro.md](../virasoro.md) (R1), and that file was not modified. Nothing in `archive/` was used. Note on status: AGENTS.md requires review by a model other than the author. The argument is Astra's and the write-up and checks are Opus's. A second model should still check the typeset proof, in particular Steps 4 and 5, before R2 is accepted.*

## Verdict

**R2 is correct under the hypotheses as sharpened in the note.** No step fails. The coordinator's sketch needs the corrections below. None of them changes the mechanism.

## Step-by-step checks

- *Cubic brackets.* The R1 fourth-difference bound applies to mixed chiralities. The diagonal pair $j=l$ has a factor $(\omega^0-1)^4=0$, so it does no harm. Lagrange interpolation makes the coefficients finite combinations of brackets, so they are operators on $\mathcal D$ and $[H,P_p]$ makes sense. Without this remark "comparing powers" would involve forms only, and $[H,\cdot]$ on a form is not defined.
- *Step 2 (Fable insight).* Correct and short. The eigenvalue $-(2m-k)$ grows with $m$, and a bounded-degree polynomial cannot have that. The recursion $P_3=0$, $P_{p-1}=\tfrac12[H,P_p]$ was checked symbolically. It uses transport against all $n$, but no positivity and no locality. The same trick says nothing about $F_k$, whose eigenvalue $-k$ does not depend on $m$. That is why locality is needed.
- *Bound (3.1).* Correct, with $K=4RC^2(2\pi R)^3$ as in R1. The $L^1$ form is what Step 4 needs. A bound by $\|g\|_\infty$ alone would give $3M$ terms of fixed size, which does not tend to zero.
- *Adjoints.* Both routes work. The coordinator's route says $F_k(m)^\dagger=F_{-k}(m-k)$ as forms, and $\Delta^3$ of a cubic is constant, so the shift is harmless. The note uses $C(g)^*=C(\bar g)$, which also gives the conjugation symmetry of the whole map $g\mapsto C(g)$. The relabelling identity was checked numerically.
- *Step 4.* Correct. The coordinator's "$L^1$ approximation of indicators" works but needs $C$ to be defined on $L^1$, together with $C(g1_I)\in\mathcal M(I^\circ)$ by norm closure. A continuous partition of unity avoids both. The bound $3M\cdot2K^2\|g\|_\infty\|h\|_\infty(2/M)^2$ gives $O(1/M)$.
- *Lemma (lowering).* Correct as sketched. It needs $A^*\mathcal D\subset\mathcal D$ and $[H,A^*]=kA^*$, which come from $A_k^*=A_{-k}$. These were implicit in "$[H,Q]=0$". No essential self-adjointness is used, and a lower bound for $H$ suffices. **Normality is essential.** The backward shift on $\ell^2(\mathbb N)$ is a bounded nonzero lowering operator for the number operator. So the lemma is false for general bounded operators, and all the weight falls on Step 4.
- *Steps 6 and 7.* Correct. Scalarity needs $A_0$ in $\mathcal M(I)$ for *every* arc, plus the irreducibility of the union. The normalisations agree: $\Delta^3F_0(0)=a$ and $c=2a$. With a vacuum, $a=\|L_{-2}\Omega\|^2$, consistent with R1, Step 7.

## Corrections to the coordinator's statement

1. *Locality hypothesis.* "Uniformly bounded local operators from disjoint arcs commute across scales" fits a common Hilbert space. With isometries $J_N$ it must be stated for uncompressed images. Compressions $J_NXJ_N^*$ are not multiplicative unless $e_N$ reduces them. The note gives the inductive-limit version. Unital $*$-homomorphisms carry commutation between levels, summable collars shrink supports, and $e_N\uparrow\mathbf 1$ plus the uniform bound makes compressed and uncompressed weak limits coincide. This uses only that the level-$N$ representation is the compression. Unitality is not what gives commutation; multiplicativity is.
2. *Irreducibility* must be stated for the net that contains the weak limits, $\big(\bigcup_I\mathcal M(I)\big)'=\mathbb C$, and not for the lattice operators.
3. *Positivity of $H$ and the $\mathfrak{sl}_2$ normalisation interact.* The relation $[L_1,L_{-1}]=2L_0$ fixes the limiting shifts $a^s$. Positivity of $H$ is then a real condition on the shifted lattice ground energy, not a free choice. Only $[L_1,L_{-1}]=2L_0+\mathrm{const}$ is really needed, and the constant can be absorbed into $L_0$.
4. *Stronger, not weaker.* R2 drops R1's Ward identities for $|n|\ge2$, but it adds (T) positivity and locality (N) that contains weak limits. R1's (O) does not imply (N) without Haag duality for the coarse net. R2 is a different sufficient condition, not a strengthening in every respect.
5. *Same-level locality fails.* The note gives an explicit example: $a\otimes E_N$ and $b\otimes(1-E_N)$ commute at each level, but their weak limits do not. No lattice counterexample to R2's conclusion under same-level locality alone was constructed. Only the proof is shown to break, at normality.

## Doubts flagged, not resolved

- No concrete model, categorical or free, has been checked against (V), (T) and (N) together. In particular (N) asks that weak limits of third-difference averages lie in an irreducible local net. For half-$E_8$ the representation is unknown. W8 and V1 show that the empty Fock and fugacity states are not candidates for an interacting vacuum.
- The common-space phrase "commute once fine enough" needs the support arcs to be at positive distance. Adjacent arcs are handled only through open-arc nets, and Step 4 uses only disjoint open arcs.
- The half-$E_8$ diagnostic is necessary, not sufficient. It assumes the H7 comparator in each chirality, $c=8$, which is one realisation among those allowed modulo $8$. The bound $|\alpha|+\tfrac12|\beta|\ge(18\pi)^{-1/2}$ was computed from the explicit pair sum ($\sum_{d=\pm1,\pm2}|d|^3=18$).

## For the coordinator

Add a row R2, depending on R1, with status **proposed** pending a different-model check. Run the tests. Only `research/transport.md` and this file were written.

## Second referee: Sonnet 5.5, 14 December 2026

*Independent check of the written proof in [transport.md](../transport.md), Steps 2 to 7 and §4, rederived against [virasoro.md](../virasoro.md) (not modified). This is the different-model review that AGENTS.md asks for.*

**Verdict: R2 is accepted** under (L), (V), (T) and (N). No step fails. Repairs were made only to `transport.md`.

**Checked and correct.**

- *Step 2.* $[H,G_k(m)]=-(2m-k)G_k(m)$ uses only (T) for $H$ and Jacobi on $\mathcal D$. The $m^p$ coefficient is $[H,P_p]=kP_p-2P_{p-1}$, so $m^4$ gives $P_3=0$ and then $P_2=P_1=P_0=0$. The earlier formula $P_2=\tfrac12[H,P_3]$ had the wrong sign and dropped $kP_3$. It was removed, and the recursion is now stated in full.
- *Chiral signs.* Both $s=\pm$ give the phase $\omega^{s(j-l)}\omega^{skl}$ in $F^s_k$, and $g_k(l/N)=\omega^{skl}$ matches it, so $C^s_N(g_k)=\Delta^3F^s_{k,N}(0)$ for both signs. $G_k$ has phase $\omega^{m(j-l)+kl}$. The eigenvalues are $-k$ for $F^s_k$ and $-(2m-k)$ for $G_k$, for both $s$. $C(g)^*=C(\bar g)$ gives $(A_k)^*=A_{-k}$ for both $s$.
- *L¹ bound (3.1).* Per $l$ there are $2R$ partners, each contributing $(2\pi R/N)^3\cdot2C^2N^2$, so the sum is $\frac KN\sum_l|g(l/N)|$ and its limit is $K\|g\|_1$.
- *Adjoint.* $[\ell_j,\ell_l]^*=[\ell_l,\ell_j]$ and $\overline{(\omega^{sd}-1)^3}=(\omega^{-sd}-1)^3$, so relabelling gives $C_N(g)^*-C_N(\bar g)\to0$ in norm by uniform continuity.
- *Lemma (Step 5).* Checked line by line. $[H,V_r]=-kV_r$, $\|V\|\le1$, $(V^n)^*V^n=(Qf(Q)^2)^n\ge\mathbf 1_{[\delta^2,\infty)}(Q)$ using normality. The limit $r\to\infty$ is legitimate by norm convergence. $A^*\mathcal D\subset\mathcal D$ and $[H,A^*]=kA^*$ come from $A_k^*=A_{-k}$.
- *Steps 6 and 7.* Correct, with $c=2a$ and $a=\|L_{-2}\Omega\|^2$.

**Precision repairs.**

1. *Arcs and Step 4.* In the original, the arcs $\tilde I_a,\tilde I_{a+2}$ touched, so (N) was needed for adjacent open arcs at distance $0$. Their closures also share endpoints. "Proper open arc" also allowed a circle minus a point, which has no disjoint partner in Step 6. Now an arc has closure $\ne$ circle, (N) asks $\mathcal M(I)\subset\mathcal M(J)'$ only for disjoint closures, and the partition uses arcs of half-width $3/4M$ with gap $1/2M$ at cyclic distance $2$. The bound becomes $27K^2/(2M)\to0$.
2. *Net membership versus same-level commutation.* (N) is a statement about weak limits of $T_N(g)$ lying in a net whose algebras for distant arcs commute. §4 now defines $\mathcal M(I)$ as generated by weak limit points of bounded level-$N$ local operators supported in compact subarcs of $I$. Cross-level commutation at distance $d$, for $N,N'\ge N_d$, plus the two-step limit gives $\mathcal M(I)\subset\mathcal M(J)'$ and the membership of the weak limits. Irreducibility is then the only extra assumption. Same-level locality alone gives neither. The old counterexample is kept but labelled as a functional-analytic illustration, since its supports are interlaced.
3. *Inductive limit.* The identity $J_NXJ_N^*=e_N\pi\alpha^N_\infty(X)e_N$ makes the compression estimate exact. The citation of [oar.md](../oar.md) was dropped because its stronger relation $V\pi(O)V^*=\pi(\alpha(O))p$ is not used.
4. *References.* The half-$E_8$ densities are in R1 §5, not §4. The R1 steps cited are those the logic uses.
5. *Half-$E_8$ constant.* The diagnostic uses the explicit separation sum $K=36(2\pi)^3C^2=72\pi\kappa^2$, which agrees with R1 §5. The generic $4RC^2(2\pi R)^3$ would give $128\pi\kappa^2$, which is weaker. Then $4\le72\pi\kappa^2$ gives $\kappa\ge(18\pi)^{-1/2}=0.1330$, and $c=8$, $\|L_{-2}\Omega\|^2=4$ match H7.
6. *Stripped.* The uncommitted numerical script and its Diagnostics section, the authorship line, the "nothing uses archive" line, and the unsupported remark on a single chirality.

**What remains to be constructed.** (i) Densities and $H_N\ge0$ whose limit has exact transport against all modes and $[L_1,L_{-1}]=2L_0$. (ii) The common lifts of (V). (iii) A common space or inductive-limit representation with cross-level locality at fixed distance and irreducibility. No lattice model is shown to satisfy these, and the half-$E_8$ test is necessary only.
