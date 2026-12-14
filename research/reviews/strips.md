# Review of research/strips.md

*14 December 2026. Independent referee report by Claude Opus 5.5, a different model from the Astra prover and from the Sonnet scribe. Checked by hand against the initial draft. A short `sympy` run in private scratch confirmed the exact algebra of S2 after the hand check. It is not counted as evidence.*

## Verdicts

| Claim | Verdict | Block to acceptance |
|---|---|---|
| Setting, L1, L2, (T) | Accepted | None |
| S1 items 1–3, 5, 6 | Accepted | None |
| S1 item 4 | Accepted with a supplied step | The note asserts local uniformity in $t$ without proof. The step below closes it |
| S2 | Accepted | None. Add one sentence on the finitely many small $n$ |
| S2′, mixed $\mathrm J_2$ | Accepted | None |
| S2′, cubic asymptotic and diagonal $\mathrm J_3$ failure | Accepted | None |
| S2′, "sharp in $K$" | Rejected as worded | Vague and suggests more than is shown. Replace as below |
| Section 4, "Mixed words are essential" | Rejected as worded | Reads as necessity. S2 shows only insufficiency of diagonal bounds |

## Review path

1. **GNS typing.** $V_{m,n}$ is isometric because $\rho_m\circ\alpha_{m,n}=\rho_n$. For $\xi=J_n\xi_n$ one gets $J_{n+1}^*\xi=J_{n+1}^*J_{n+1}V\xi_n=V\xi_n$. The intertwining $V_{m,n}\pi_n(\alpha_{n,k}a)=\pi_m(\alpha_{m,k}a)V_{m,n}$ gives $\pi(a)J_n=J_n\pi_n(\alpha_{n,k}a)$ and so $J_n\pi_n(\cdot)J_n^*=\pi(a)P_n$. Unitality gives $V\Omega_n=\Omega_{n+1}$, so $J_n^*\Omega=\Omega_n$, which item 5 needs. No typing error found. The generators $A_{n,p}$ are not required to be affiliated with $\pi_n(\mathcal A_n)''$, and nothing in S1 uses that.
2. **(M) local form.** $T^NV-VT'^N=\sum_rT^{N-1-r}(TV-VT')T'^r$ with $\|T\|\le1$ and $N_nh_n=1$. Correct.
3. **L1 (graph).** $\|(B_j-A)z\|^2=\int|(1-e^{-h_j\lambda})/h_j-\lambda|^2d\mu_z$ is dominated by $\lambda^2$, so $B_jz\to Az$ on $\operatorname{Dom}A$. The weak pairing then gives $x\in\operatorname{Dom}A^*=\operatorname{Dom}A$. Correct.
4. **L2 and (T).** $1-e^{-2x}=(1-e^{-x})(1+e^{-x})$ gives $R(h)=R(h/2)(2-R(h/2))$ and the identity. Changing slot $i$ gives the prefactor $(2/h)^{i-1}h^{-1}h^{-(k-i)}=2^{i-1}h^{-k}$, which matches the hypothesis exactly. The constant $2^k-1$ is right.
5. **Compressed calculus (Step 2).** $(J_nSJ_n^*)^m=J_nS^mJ_n^*$ and approximation by polynomials without constant term are both correct. Uniform boundedness makes products of strongly convergent factors converge.
6. **$\ker X_p=0$ (Step 3).** Correct. $X_p^h$ vanishes on $\ker X_p$ because $x^h$ vanishes at $0$.
7. **Uniform convergence (Step 4).** The bound on the cut-off term is stated without proof and is true. For $\eta=J_n^*\zeta$ and $|g|\le1$, $\|(\chi_\delta g)(S)\eta\|^2\le\langle\eta,\chi_\delta(S)^2\eta\rangle$. Writing $\chi_\delta^2=1-f$ with $f(0)=0$ gives $J_n\chi_\delta(S)^2J_n^*=\chi_\delta^2(X_{n,p})-(I-P_n)\le\chi_\delta^2(X_{n,p})$. So the bound holds even without the $\|(I-P_n)\zeta\|$ term. $\chi_\delta(X_{n,p})\to\chi_\delta(X_p)$ strongly by the same splitting. Uniformity over $s$ or $t$ follows because $f\mapsto f(X_{n,p})\zeta$ is $\|\zeta\|$-Lipschitz in $\|f\|_\infty$, so pointwise convergence on a norm-compact family is uniform. Correct.
8. **Steps 5 and 6 (true products on $D$).** $J_nY_{n,w,j}$ is a product of compressions because $J_n^*J_n=I$ and $J_n\xi_n=\xi$. The suffix induction applies L1 with the hypothesis on each suffix, and every suffix has length at most $K$. Both the finite-stage and the limit identifications are sound. The $\varepsilon/3$ bound in item 3 is correct. Item 3 identifies genuine operator products $A_{p_1}(\cdots(A_{p_k}\xi))$ on $D$, not closures or form sums.
9. **Item 4 (local uniformity in $t$).** Missing step. Write $U_n(t)=J_ne^{itA_{n,p}}J_n^*$ and $M_n=\pi(a)P_n$. Then
$$U_nM_nU_n(-t)\zeta-U M U(-t)\zeta=U_nM_n(U_n(-t)-U(-t))\zeta+U_n(M_n-M)U(-t)\zeta+(U_n-U)MU(-t)\zeta .$$
The first term is uniform by item 2. The vectors $U(-t)\zeta$ and $MU(-t)\zeta$ for $|t|\le T$ form norm-compact sets, since $t\mapsto e^{-itA_p}\zeta$ is continuous. Uniformly bounded strongly convergent families converge uniformly on compact sets of vectors, and item 2 applies jointly in $t$ by the same Lipschitz argument. So the convergence is locally uniform.
10. **Items 5 and 6.** $\langle\Omega,X_p\Omega\rangle=1$ with $X_p\le I$ gives $\|(I-X_p)^{1/2}\Omega\|=0$. Item 6 needs words $ww'$ of length at most $4$, hence $K\ge4$. Correct.
11. **S2 algebra.** Every inner product, $A\psi$, $B\psi$, $A^2\psi$, $B^2\psi$, $AB\psi$, $BA\psi$ and $[A,B]\psi=-2u-\varepsilon v+2\varepsilon^3u$ re-derived by hand and agree. $[A+B,A+2B]=[A,B]$ is right. Weak limit $0$ with norm $2$ excludes a norm limit.
12. **S2 hypotheses.** $\min(x,1)^m\le x^{m-1/2}$ holds for $m\ge1$. The products in $\mathrm J_1$ and $\mathrm J_2$ for a single profile are bounded by $\min(h\lambda,1)^{k+1}$ and the spectral bound follows. $\|H_n\|^{1/2}=O(\varepsilon^{-1})$ against $\|H_n\psi\|,\|H_n^2\psi\|=O(\varepsilon)$ gives constants uniform in $n$. In fact $\|H_n^{5/2}\psi\|^2=a^2b^3\varepsilon^2+O(\varepsilon^3)$, so it tends to $0$. (M) holds with rate $O(2^{-n})$.
13. **Contrapositive in S2′.** Valid once S1 is accepted. With $\mathcal P=\{p,q\}$ the diagonal words satisfy $\mathrm J_2$, so some mixed word, slot or vector must violate it.

## Hand proof of the cubic asymptotic

The span of $\psi,u,v$ is invariant. Directly,
$$Av=\varepsilon(\psi+v),\quad Bv=\varepsilon^{-1}u+v+\varepsilon w,\quad Aw=2\varepsilon(\psi+v)-\varepsilon^{-1}u,\quad Bw=\varepsilon(2+\varepsilon^2)w .$$
Hence $H(\psi+v)=b\varepsilon^{-1}u+O(1)$, $Hw=-a\varepsilon^{-1}u+O(\varepsilon)$ and $Hv=b\varepsilon^{-1}u+bv+O(\varepsilon)$. From the note,
$$H^2\psi=ab\,\varepsilon v+\varepsilon^2\big(c_1(\psi+v)+c_2w\big),\qquad c_1,c_2=O(1).$$
Applying $H$, the $\varepsilon^2$ part contributes $\varepsilon^2\cdot O(\varepsilon^{-1})=O(\varepsilon)$ and the first part contributes $ab^2u+O(\varepsilon)$. So $H_n^3\psi=ab^2u_n+O(\varepsilon)$, which does not tend to $0=A_p^3\psi$ for $a,b>0$. The O-terms must be tracked because $\|H_n\|=O(\varepsilon^{-2})$ magnifies them, and the argument above does so. The note's sketch ("by the same bookkeeping") should be replaced by this paragraph.

## Sufficiency against necessity

- (M) is sufficient for convergence of $X_{n,p}$, not necessary. Summability is a rate assumption.
- ($\mathrm J_1$) is far more than items 1, 2 and 4 need. Those hold whenever $\ker X_p=0$, for instance under $\lim_{h\to0}\sup_n\|R_{n,p}(h)\xi_n\|=0$ on $D$.
- ($\mathrm J_K$) is not necessary even for the conclusion of item 3 at $k=1$. Take $H=\ell^2$, $A_n=A=\operatorname{diag}(2^m)$, identity refinement, and $\xi=\sum_m c_me_m$ with $c_m=2^{-m}/m$. Then $\xi\in\operatorname{Dom}A$ and item 3 is trivial, yet for $h=2^{-j}$ the terms $m\ge j$ alone give $\|R(h/2)^2\xi\|/h\ge c\big(\sum_{m\ge j}2^{2(j-m)}m^{-2}\big)^{1/2}\ge c'/j$, which is not summable. So ($\mathrm J_K$) is a uniform Besov-type regularity strictly stronger than uniform domain membership. The note should call it a sufficient condition and say so once.
- S2 shows that diagonal ($\mathrm J_2$), for every positive combination of two generators, does not imply convergence of the commutator on $D$. It does not show that mixed-word Hölder bounds are necessary. Since diagonal ($\mathrm J_3$) already fails in S2, the example also does not decide whether diagonal control at every order, or at the order $4$ that item 6 uses, implies mixed control. Polarisation recovers only symmetrised words from diagonal powers, and $\|[A,B]\xi\|^2$ involves $\langle\xi,(ABBA+BAAB-ABAB-BABA)\xi\rangle$, which is not symmetric. A counterexample at all orders is therefore plausible but is not established. This is open.

## Required corrections

1. Item 4. Add the three-term splitting and the compactness argument of path step 9.
2. Step 4. Add the one-line bound of path step 7 for the cut-off term. The $\|(I-P_n)\zeta\|$ term can be dropped.
3. S2. Add that for the finitely many $n$ at which $\xi$ meets $u_n$ or $v_n$, the bounds hold with constant $\max_n\|H_n^{k+1/2}\xi\|<\infty$ since each $H_n$ is bounded.
4. S2′. Replace the cubic sketch by the hand proof above. Replace "The obstruction is sharp in $K$ for diagonal words" by "In this example diagonal ($\mathrm J_2$) holds and diagonal ($\mathrm J_3$) fails. Whether diagonal control at all orders implies mixed control is open."
5. Section 4. Replace "Mixed words are essential by S2" by "Diagonal bounds alone are insufficient by S2. No necessity of the mixed bounds is claimed."
6. Section 1 or 4. State that (M) and ($\mathrm J_K$) are sufficient conditions, and cite the diagonal example above to show ($\mathrm J_1$) is not necessary.
7. Section 3 question line. The answer to "Does control of powers of a single generator suffice?" should read "No at order $2$. Open at higher order."

## Numerical diagnostics

Remove the *Numerical check of S2* bullet. All of S2 and S2′ now rests on exact hand algebra in a three-dimensional invariant block, so the run adds no weight, and the remark on ill conditioning at $n=16$ invites doubt where there is none. Keep the transcription check and the record of repairs.

## What remains open after this review

- Whether (M) and ($\mathrm J_K$) hold for any lattice model with locality, Levin–Wen strips included. Unexamined.
- Whether diagonal control at all orders implies mixed control.
- Everything listed in Section 4 of the note beyond the two rewordings above.

**Disposition.** The seven corrections are incorporated in the study. The numerical diagnostic was removed.
