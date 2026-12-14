# Review of `research/five-tap.md`

*Referee Sonnet 5.5 (claude-sonnet-5-5), 14 December 2026. The argument R19 is the coordinator's (GPT-6.3 Astra), so the model differs. The referee rederived every step from the definitions, read [two-bounds.md](../two-bounds.md), [bridge.md](../bridge.md), [filter.md](../filter.md), [moments.md](../moments.md), [flux.md](../flux.md) and the hypotheses of [transport.md](../transport.md) and [virasoro.md](../virasoro.md), and wrote the note. Nothing in `archive/` was used and no other file was touched. The typeset text is Sonnet's, so a model other than Sonnet should reread it before R19 is cited elsewhere, as was done for R17.*

## Verdict

**R19 is correct as stated and conditional on (H1)–(H4) of R9 for the five-tap objects.** The answer to the question is yes for the conclusions of R9, including $c^+=c^-$ without a vacuum, R10, R11 and R12 with a vacuum. No step failed. It does not show that any chain satisfies the hypotheses. On the evidence of this review R19 may be marked reviewed, with the scope of the note.

## What was rederived

- **Which inputs R9 uses.** Steps 1–5 of R9 use $[H_N,E_k]=\gamma P_k$, $\gamma\to k$, the adjoint relations, the strips of (H2) at order at most two, and the residual hypotheses. Nearest-neighbour structure enters only through that identity, the range in R2 and the identity of Lemma 0 behind $c^+=c^-$. The referee checked each.
- **Exact lattice identities.** R17′ with $W=t^{-2}(1+t)^4/8$ gives $Q=t^{-1}(1+t)^3/8$ with $q=(1,3,3,1)/8$ and $R=t^{-1}(1+t)^2/8$ with $r=(1,2,1)/8$. Both parity sums of $q$ are $\frac12$, so $P_0=\frac{\kappa a^2}2\sum C_s$ and $[H,P_0]=0$ since $\gamma(0)=0$.
- **Defect.** $|\gamma|^2R_k-k^2E_k=|\gamma|^2(R_k-E_k)+(|\gamma|^2-k^2)E_k$ with $|\gamma|^2=4\kappa^2\sin^2p$. Expanding $B_s=2U_s+\tau_{s-1}$ gives the stated $d_j$, with sum of linear coefficients $\frac a8(8a^2-16)$.
- **Folding.** At $t=e^{-ip}$ the symbols are $W(t)=2\cos^4\frac p2$, $W(-t)=2\sin^4\frac p2$, $Q(t)=e^{-ip/2}\cos^3\frac p2$, $Q(-t)=ie^{-ip/2}\sin^3\frac p2$, $R(t)=\frac12\cos^2\frac p2$ and $R(-t)=\frac12\sin^2\frac p2$. Hence $E_k=c^4E'_k+s^4E'_{k+N}$ and the matching forms for $P_k$ and $R_k$. The $P$ formula is the continuity identity divided by $\gamma=\gamma_fe^{ip/2}c$.
- **Fine chain.** With $E'_m=\kappa aD(\pi m/N)$ one has $\kappa_f=2\kappa$, $\theta_f=\pi/N$, density $\frac a2U_r$, the same $H_N$, $\gamma_f=-2i\kappa(e^{ip}-1)$ and $P'_m=\frac{\kappa a^2}2\sum e^{i\pi mr/N}C_r$. Lemma 0 of R8 on $2N$ bonds gives $[E'_2,E'_{-2}]=2\cos\frac\pi N[E'_1,E'_{-1}]$ exactly.
- **Smallness.** $\|\operatorname{ad}^r_HE'_{k+N}\|\le c_rN^{r+2}$ by fixed support and one factor $\kappa$ per commutator. With $s^4=O_k(N^{-4})$ this vanishes for $r=0,1$ and is bounded for $r=2$. So the relative bounds of (H2) transfer both ways for $r\le2$. The referee also checked the transfer of positivity, which needs $\varepsilon\mapsto\varepsilon c^4$ and an offset change $O(N^{-2})$, by convexity and $H_N\ge0$. The note does not claim it.
- **Equal charges.** The forms of $[E'_k,E'_{-k}]$ are products of single-generator vectors, so they converge to those of $E_{\pm k}$. The R8 Step 5 arithmetic then gives $c^+=c^-$. No vacuum and no coarse Lemma 0 is used.
- **Half-$E_8$ data.** $U_{2j-1}=dv_j$ and $U_{2j}$ as in H12. The cell form of $h_j$, its four-cell support and the three-cell support of $q_j$ follow from the supports on $U$.

## Corrections and cautions

1. **The nearest-neighbour current fails.** With five taps $[h_j,h_{j+2}]\ne0$, so $i[h_j,h_{j+1}]$ does not satisfy (I). The note says so and uses $q_j$ from $Q$. This is the main point.
2. **Superseded in the second audit.** The note states exactly that the coarse residual is $c^4$ times the fine residual plus a staggered remainder $X_k$ with $\|X_k\|=O(k^4)$. The remainder is not small in norm. So fine (W) is not enough, and the order-four zero only suppresses $X_k$ at a ground vector ([moments.md](../moments.md) R18 item 5, not rederived here). The referee regards this as the sharpest remaining condition.
3. **Range.** (L) holds with range $3$ for $\ell^\pm$, as $h$ and $q$ each commute at distance $3$ and $\ell$ at distance $4$. R2 uses the range only in constants. The referee confirmed this from its Steps 3 and 4 and did not rerun them.
4. **Shifts.** Positivity of $H_N$ and (R$_1^s$) both constrain $a^+_N+a^-_N$. This is R9's remark and nothing new makes it easier. For $a<0$ the shift $e_N$ is of order $N^2$ and is fixed to $O(1)$ only by the first-mode condition.
5. **Sign and speed.** Only $a^2$ enters $d_j/a$. Which sign of $a$ is critical, and the value of $|a|$ giving unit speed, are not decided. No literature value is quoted.

## Not verified

- No model was shown to satisfy (H1)–(H4). Strip convergence (M), no lost heat (N) and (LN) were not examined.
- R18 item 5 and the existence of a ground vector with (G) and (T) were taken from [moments.md](../moments.md) and [parity.md](../parity.md) unread.
- R2 and R9 were reread for their inputs, not rederived end to end.
- The folding note R16 was not read.

## Diagnostics

A scratch script (not committed) built Hermitian Temperley–Lieb rings on $2N=10,12$ qubits with $q=1.3$, $d=2.069$ and a twisted seam. It matched $\sum_jh_j=S$, $[H,E_k]=\gamma P_k$, $[H,P_k]=\bar\gamma R_k$, $[H,P_0]=0$, the three folding formulas, $E_k^*=E_{-k}$, $P_k^*=P_{-k}$, $P_0=P'_0$, the fine Lemma 0, the density $d_j$ and the decomposition of $|\gamma|^2R_k-k^2E_k$ to $3\times10^{-13}$, at $k=1,2,3$. The nearest-neighbour $q_j=i[h_j,h_{j+1}]$ gave residuals of order $5$ to $25$. An earlier run with non-Hermitian generators at $q=e^{i\pi/30}$, $d=2\cos\frac\pi{30}$ gave the same algebraic matches, with adjoint tests skipped. At $2N=16$ the commutator ranges were $3,3$ and $4$ for $h$, $q$ and $\ell^\pm$. For $N=4,\dots,7$ the norm $\|X_1\|$ stayed near $0.16$ and $\|s^4E'_{1+N}\|$ fell from $0.053$ to $0.018$, consistent with $N^{-2}$. These test algebra at finite size and no limit.

# Second audit: the correction R19′

*Referee Opus 5.5 (claude-opus-5-5), 14 December 2026. The correction R19′ is the coordinator's (GPT-6.3 Astra), so the model differs. The referee rederived it from the definitions in [five-tap.md](../five-tap.md), the hypotheses of R9 in [two-bounds.md](../two-bounds.md) (H1)–(H4) and Step 1 (lifts), (M), (N) and (C$_R$) of [energy.md](../energy.md) and (N) of [transport.md](../transport.md). No numerics were run, nothing in `archive/` was used and only this file was edited.*

## Verdict

**R19′ is correct, and the draft §6 is too pessimistic.** The wave residual transfers as a form on lifts, so the five-tap (R$_k$) holds iff the fine (R$_k$) holds. The condition $X_kx_N\to0$ is not needed. The strip hypotheses (H2) transfer in both directions after a fixed offset, with the same continuum strip generators. (N) is unchanged. (H4) does not transfer automatically and should be stated as an assumption on the five-tap averages. No sign error was found.

## What was rederived

- **Folding signs.** At $t=e^{-ip}$, $W(t)=2c^4$, $W(-t)=2s^4$, $Q(t)=c^3e^{-ip/2}$ and $Q(-t)=is^3e^{-ip/2}$, using $1+t=2ce^{-ip/2}$ and $1-t=2ise^{-ip/2}$. The coefficient of $U_r$ in $E_k$ is $\kappa a\,e^{ipr}\tfrac12(W(t)+(-1)^rW(-t))$, which gives $E_k=c^4E'_k+s^4E'_{k+N}$, and likewise $P_k=e^{-ip/2}(c^3P'_k+is^3P'_{k+N})$. Independently, $\gamma=4\kappa sce^{ip}$, $\gamma_f(k)=4\kappa se^{ip/2}$ and $\gamma_f(k+N)=4i\kappa ce^{ip/2}$. Then $c^4\gamma_f(k)P'_k+s^4\gamma_f(k+N)P'_{k+N}=\gamma e^{-ip/2}(c^3P'_k+is^3P'_{k+N})$, which agrees with the $Q$ folding. With $|\gamma_f(k+N)|^2=16\kappa^2c^2$, the formula for $X_k$ in §6 is right.
- **Residual as a form.** Put $T=s^4E'_{k+N}$. Then $X_k=[H_N,[H_N,T]]-k^2T$. Since $\|E'_m\|\le2\kappa|a|Nd$ and $[U_r,U_{r'}]=0$ for $|r-r'|\ge2$, one has $\|T\|=O_k(N^{-2})$ and $\|[H_N,T]\|=O_k(N^{-1})$. The scalar $e_N$ drops out. Moving the outer $H_N$ across,
$$|\langle y_N,X_kx_N\rangle|\le\|[H_N,T]\|\big(\|H_Ny_N\|\|x_N\|+\|y_N\|\|H_Nx_N\|\big)+k^2\|T\|\|y_N\|\|x_N\|=O(N^{-1})$$
on lifts, since $\|(1+H_N)^3x_N\|\le\|(1+H)^3x\|$ by Step 1 of R9. The other term is $c^4F_k$ with $F_k$ the fine residual. Here $c^4-1=O(N^{-2})$, and $\langle y_N,F_kx_N\rangle$ is bounded on lifts by the $r=0,2$ bounds of (H2), which transfer by Step 5. So the five-tap and fine forms differ by $o(1)$, and each vanishes iff the other does. The norm $\|X_k\|=O(k^4)$ is true but irrelevant.
- **Strip transfer.** For a real profile, $\Delta=\varepsilon\big(E_N(f)-E'_N(f)\big)$ is the real or imaginary part of $\varepsilon\big((c^4-1)E'_k+T\big)$. So $\sup_N\|\Delta\|<\infty$, and given (C$_0$) in either prescription $\|\Delta z\|=O(N^{-2})\|(1+H_N)z\|$. Commutators transfer: $\|[H_N,\Delta]z\|=O(N^{-1})\|(1+H_N)z\|$, and $\operatorname{ad}^2_{H_N}\Delta$ is bounded in the sense of the relative bound. With $b\ge\sup_N\|\Delta\|$, the same for both signs, $A'+b=A+b\mp\Delta\ge0$. A fixed scalar offset multiplies each strip by $e^{-b}$, so (M) and (C$_R$) are unaffected by it. Duhamel gives
$$e^{-(A'+b)}-e^{-(A+b)}=\pm\int_0^1e^{-(1-u)(A'+b)}\,\Delta\,e^{-u(A+b)}\,du .$$
Write $f(u)=\|(1+H_N)e^{-u(A+b)}z\|$. A second Duhamel formula and $\|[H_N,A]w\|\le C\|(1+H_N)w\|$ give $f(u)\le\|(1+H_N)z\|+C\int_0^uf$, so by Gronwall $f(u)\le e^{Cu}\|(1+H_N)z\|$ for $u\in[0,1]$. Therefore $\|(e^{-(A'+b)}-e^{-(A+b)})x_N\|=O(N^{-2})$ on lifts. For $x\in\mathcal E$ one has $\|J_N^*x-x_N\|\le\|(e_N-1)x\|+\|x-J_Nx_N\|\to0$. All strips are contractions and $\mathcal E$ is dense, so (M) for one prescription gives (M) for the other with the same limit. The continuum generators then agree up to the common offset. (N) involves only $H_N$, which is the same in both prescriptions ($E_0=E'_0$, since both parity sums of $w$ equal $1$). The $P_0$ strip is identical since $P_0=P'_0$.
- **Other claims.** The density $d_j$, the smooth coefficient $\kappa a(\frac{a^2}2-1)$, the supports of $h_j$ and $q_j$, $\gamma\to k$, the scalar choice of $e_N$ for $a>0$ and for $a<0$, and the Lemma 0 arithmetic $4(L^+_0-L^-_0)+\frac12(c^+-c^-)$ in Step 6 were all checked and agree.

## Corrections for the study

1. **§6 should be rewritten.** The current sentence "(R$_k$) needs the fine residual and $X_kx_N\to0$ on lifts" is false as a requirement, because $X_k$ vanishes as a form on lifts. The sentence placing $X_k$ "small only at a ground vector" should go too. Caution 2 of the first review is superseded in the same way. The remaining analytic content is the fine (R$_k$), or equivalently $\langle y_N,\mathcal D_kx_N\rangle\to0$.
2. **(H2) may be stated for either prescription.** The equivalence needs the fixed offset $b$ and the Gronwall–Duhamel step above, not only the relative bounds in Step 5.
3. **(H4) should not be called transferred.** R2 (N) is a statement about weak limits of the five-tap averages $T^s_N(g)$, which are built from $\ell^s_j$ of range $3$. These are different operators from the fine averages. A single irreducible local net that contains the weak limits of both families is enough to give (N) for each. Nothing shown here derives the five-tap averages' (N) from the fine one.
4. **A domain caution.** (C$_R$) for $A'$ also needs $A'\mathcal E_N\subset\mathcal E_N$. This is automatic when the $\mathcal H_N$ are finite-dimensional lattice spaces, or when each $U_r$ preserves $\mathcal E_N$. On general GNS spaces it should be stated explicitly. The same applies to the commutator $[H_N,A]$ in the Gronwall step.

## Not verified

- The half-$E_8$ cell supports in §4 against H12 were not reread.
- R10–R12 were not reread. Whether any chain satisfies the fine (R$_k$), (M), (N), (R$_1^s$) or (H4) remains open.

## Integration

Astra adopted the second audit's form argument and offset convention. The fixed-size operators here are finite sums of bounded terms, so their smooth lattice spaces are the entire spaces, independently of the dimension of the representation. The old conclusions about a failure in order three and about the choice of sign have been removed. The order-three upper bound alone is inconclusive. The claims about charge balance and the conditional passage to R10–R12 use the hypotheses of those notes. R19 and R19′ are accepted, with the local net hypothesis explicitly retained.
