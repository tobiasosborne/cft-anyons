# Independent review of R57

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [plane-energy.md](../plane-energy.md) at SHA-256 `ae1d611c135029b62e9d3424e06d9515e8b8e6339ed2f154591d5abf74713df5`.*

**Verdict.** R57.1 and R57.2 are accepted on this revision as stated. They are conditional on R32.2 (3), R38.2 (2) and the uniform scaled gap of A48.2 on the diagram input of A80.1 with the crossing input of A49. These carry the inputs A47.1, A52.1–2, A60.1 and R14 recorded in the reviews of R32 and R38. No rate input is used. In particular A60.2 and the rate hypothesis of R47.2 do not enter. No numbered step needs repair. Two clarifications are recommended, in the Inputs and in §1 ⟨1⟩1.

## Findings by step

**§1.**

- **⟨1⟩1.** Accepted. For $m\ne0$ the subtraction drops out, so $E_{m,M}=\lambda_0 E_m$ with $E_m$ the mode of R32.2 at size $M$. Then $\int u\,d\mu_{m,M}\le\lambda_0^3\|(1+D)^{1/2}E_m\Omega_M\|^2\le C(1+|m|)^4$, uniformly in $m\in\mathbb Z$, so the last mode at even $M$ is covered. The form bound $\|(1+D)^{-1/2}F_m(1+D)^{-1/2}\|\le C_d(1+|m|)$ of R38.2 (2), applied to $(1+D)^{1/2}\Omega_M$, gives $\langle E_m\Omega_M,(1+D)^{-1}E_m\Omega_M\rangle\le C(1+|m|)^2$. The vector $E_{m,M}\Omega_M$ is orthogonal to the simple ground and lies in its sector. On that complement A48.2 gives $D\ge g>0$, so $H_{M,M}^{-1}\le C(1+D)^{-1}$ there. Cauchy–Schwarz needs no mass at $u=0$, which orthogonality supplies.
- **⟨1⟩2.** Accepted. The three weighted masses at $p=m/R$ are $Cp^4/R$, $Cp^2/R$ and $C|p|^3/R$, so the masses on boxes are bounded for $R\ge1$. Lower semicontinuity under continuous truncations gives the limiting bounds. The truncation $\min(e^{-1},K)$ excludes an atom at $e=0$. The $p$-marginal of the limit is at most $C|p|^3\,dp$, which is all the disintegration needs even though energy may escape. The entries of $h_j$ and $\Omega_M$ are real, so $\mu_{-m,M}=\mu_{m,M}$ and the unpaired mode sits at $p=N/2$.
- **⟨1⟩3.** Accepted. The Fourier coefficients of $f_R$ are $\widehat f(m/R)/R$, and grouping modulo $M$ gives $F_N(m'/R)$ because $(m'+aM)/R=m'/R+aN$. The prefactor is $N/(RM)=R^{-2}$. On $|p|\le N/2$ every alias satisfies $|p+aN|\ge N/2$.
- **⟨1⟩QED.** Accepted. $b(H_{M,N})$ commutes with $S^2$ and the characters $e^{-2\pi im/M}$ are distinct on the principal range, so the pairing is diagonal in $m$. The momentum and energy tails are as stated, and they also hold for the limit by (2).

**§2.**

- **⟨1⟩1.** Accepted. Exactly $\nu_{M,N'}=(N'/N)^4(S_{N'/N})_*\nu_{M,N}$.
- **⟨1⟩QED.** Accepted. The bounds (2) are invariant under $\nu\mapsto a^4(S_a)_*\nu$. Indeed $\nu^a_q=a^3(e\mapsto ae)_*\nu_{q/a}$, so the three moments scale to $Cq^4$, $Cq^2$ and $C|q|^3$. Thus the local mass bound used for the diagonal is uniform in $a_j$.

## Clarifications

1. **Inputs.** State that R32.2 and R38.2 are used with $D=M(\Lambda'-L)$, where $\Lambda'$ is the common reference of A48. If $\Lambda'$ exceeds the disk value $\Lambda_M$, then $H_{M,M}\le\lambda_0D$ and the difference $M(\Lambda'-\Lambda_M)$ is bounded by the common subtraction of A48. Both replacements in ⟨1⟩1 then hold with modified constants.
2. **⟨1⟩1.** List the inherited inputs of R32.2 and R38.2 explicitly. Their crossing input A44 (R) is supplied by A49 for $1<d<2$.

## Scope

- **Accepted.** R57.1 for every sequence with $N,R\to\infty$, and R57.2 as stated, under the inputs of the verdict.
- **Not claimed.** Equality of limiting and finite first moments, or any relation between limits on unrelated sequences. The quartic weight may still escape to infinite energy, as R32 allows.

## Checks

No numerics were run. The scalings in (1) and (4) were checked by hand against R32.2 and R38.2. This review uses dollar-delimited mathematics. I checked it for control characters other than newlines.
