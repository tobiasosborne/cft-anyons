# Review of `research/moments.md`

*Referee Opus 5.5, 14 December 2026. The argument was supplied by the coordinator (GPT-6.3 Astra), so the model differs. The typeset text is the referee's, so Astra or another model should read it before the status changes. Every step was rederived by hand. R16 and R17 were not used, and nothing in `archive/` was consulted.*

## Verdict

**R18 is correct under (G), (T), (W), (F) and (m3).** It is accepted as written in the note, with the repairs below. The main lemma is sound and its mechanism is clean. A vanishing third moment at the staggered point would make the zeroth moment blow up logarithmically near $\pi$, which Parseval forbids.

## What was rederived

- **Folding.** Parity splitting of $r=2j+l$ gives $E_k=\frac{\kappa a}2(W(t)D(p)+W(-t)D(p+\pi))$ with $t=e^{-ip}$. $W(1)=2$ and $W(-1)=0$ say that even and odd weights each sum to $1$, so $\sum_jh_j=S$.
- **Cross terms.** A fine shift sends $D(p)\mapsto e^{-ip}D(p)$ and fixes $G$. A mixed pairing therefore equals minus itself under (T). This needs invariance on words, not an implemented shift.
- **Prefactor.** $\langle[X^*,[G,X]]\rangle=\langle X^*GX\rangle+\langle XGX^*\rangle$ at a ground vector, giving $F_k=\frac{a^2\kappa^3(2N)}4(|W(t)|^2M_1(p)+|W(-t)|^2M_1(p+\pi))$ exactly.
- **Odd moments.** $G^nD\Omega=\operatorname{ad}^n_G(D)\Omega$, and $\operatorname{ad}^n_G(D^*)=(-1)^n(\operatorname{ad}^n_GD)^*$. Support counting gives degree at most $l+1$ for $M_l$, $l$ odd. Degree $2$ for $M_1$ and $M_1(0)=0$ give $v(A_N+B_Nv)$.
- **Item 1.** Expansion in $p=\pi k/N$ gives the $k^2$ coefficient $a^2N^2A_N/(16\pi)$ and the $k^4$ coefficient $a^2\pi B_N/64$. The limits are $B_N\to32c/(3\pi a^2)$ and $N^2A_N\to-8\pi c/(3a^2)$. A consistency check is that $M_1(\pi/N)=o(N^{-2})$, as positivity of $M_1$ at small $v$ requires. The $k^4/k^2$ ratio matches the CFT value $F_k=ck^2(k^2-1)/6$.
- **Main lemma.** $M_1\le M_0^{2/3}M_3^{1/3}$ is Hölder for the moment measure. With $M_3\le\mu+C(p-\pi)^2$ the grid sum of $M_0$ near $\pi$ dominates $\frac N\pi\int_0^\eta(\mu+Cx^2)^{-1/2}dx$ from the right half of the grid. The Parseval mean is $\frac1N\sum_r\|U_r\Omega\|^2\le2u^2$. The bound is quantitative and needs no subsequence.
- **Interpolation.** $3=\frac{2R-3}{2R-1}\cdot1+\frac2{2R-1}\cdot2R$ for $R\ge2$, and $3=\frac23\cdot2+\frac13\cdot5$ for $R=1$. Both are correct. The upper bounds on $M_1$ and $M_5$ come from locality.
- **Power.** $\kappa^{2R+2}\cdot N\cdot|1-t|^{2m}\asymp N^{2R+3-2m}$, using $2\sin\frac\pi{2N}\ge\frac2N$.
- **Filter.** $(1+t)^4\mid W$ forces a span of at least five sites, with equality only for a monomial times $(1+t)^4$. $W(1)=2$ fixes $(1,4,6,4,1)/8$.

## Objections and repairs

1. **Length of words in (T).** The brief said "invariant expectations". The proof uses invariance on words up to length $2R+5$, from $M_5$ at $R=1$ and from the cross terms of $M_{2R\pm1}$. The note states this. Invariance on words of length three, as in a related hypothesis elsewhere, is not enough.
2. **m = 2.** One might hope item 1 survives at $m=2$, since the staggered term is then $O(1)$ and positive. It does not. $F_1\to0$ kills each nonnegative term separately, so $M_1(\pi)\to0$ and $c=0$. The input $m\ge3$ is genuinely used. Recorded in the diagnostics.
3. **R8 and R9 are nearest-neighbour.** Two neighbouring cells hold at most three consecutive fine $U$, so $m\le2$. The R8 and R9 consequences are stated for the extension to longer fixed support, whose proofs (identity (I), R4) were not redone. This is the distinction the brief asked for and the note makes it.
4. **(C$_R$) at the ground vector.** E1 states (C$_R$) for every lattice vector, so it applies at $\Omega_N$, where $\|(1+H_N)\Omega_N\|=1$. Only the differences of the two signed strips enter, and offsets cancel.
5. **Converse is only for the staggered branch.** Item 5 bounds $M_{2R}$ above by $\sqrt{M_{2R-1}M_{2R+1}}$. Nothing is said about the smooth branch, which needs $M_{2R}(\pi/N)=O(N^{-2R-3})$ and is not controlled by locality.

## Attempts to break it, which failed

- An even real trigonometric polynomial that agrees with $M_3$ only on the grid could have a large second derivative off the grid. It cannot, because degree and coefficients are bounded independently of $N$.
- $M_3(\pi)=0$ exactly would make the pointwise bound infinite. Hölder excludes it whenever $M_1(\pi)>0$.
- Slow decay of $M_3(\pi)$ does not rescue divergence from $N$. The divergence is in $\mu^{-1/2}$ and is independent of $N$.

## Not verified

- R17's claim that the targets force $m\ge3$. It is taken as input.
- That H14 gives (T) on words of the needed length, or (F), for any half-$E_8$ filter.
- The extension of R8 and R9 to longer support. No model realisation is claimed.

## Integration check

Astra rederived the coefficients of $F_k$, the word count, Hölder interpolation and the power $2R+3-2m$. In item 2 the typeset two-sided integral could count the central grid point twice. Taking just the grid to the right of $\pi$, including the centre once, proves the bound with $1/(2\pi\sqrt C)$. The logarithmic contradiction is unchanged. The support statement concerns the span of the coefficients, allowing gaps. R17 supplies $m\ge3$ from triple expectations alone and H14 supplies (T) for every finite word in the negative chain. The spectral assumptions have not been verified there. R18 is accepted.
