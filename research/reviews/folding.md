# Review of `research/folding.md`

*Referee Opus 5.5, 14 December 2026. The argument R16 is GPT-6.3 Astra's. The referee rederived every step from the definitions, checked the interfaces with [balance.md](../balance.md) (R5), [bridge.md](../bridge.md) (R8, Lemma 0) and [two-bounds.md](../two-bounds.md) (R9), tried to break the statement, and wrote the note. No other file was modified and nothing in `archive/` was used.*

## Verdict

**R16a, R16b and R16c are correct under the hypotheses stated in the note.** The sketch needed one substantive correction to its hypothesis, given below. The mechanism is unchanged. **Audit 2 below withdraws the correction that follows and the claim that (V$^+$) was needed.**

## What was rederived

- *Folding (1).* The odd-bond coefficient is $\frac{a\kappa}2e^{2ipj}(1+e^{2ip})=a\kappa\cos p\,e^{ip(2j+1)}$. With $\frac12(D(p)\pm D(p+\pi))$ for the even and odd parts this gives $\cos^2\frac p2$ and $\sin^2\frac p2$. $D(p+\pi)$ is well defined because $p\in\frac\pi N\mathbb Z$ makes every phase $2N$-periodic.
- *Positivity and evenness.* $\langle[X^*,[S,X]]\rangle=\|S'^{1/2}X\Omega\|^2+\|S'^{1/2}X^*\Omega\|^2$ needs an exact eigenvector at the bottom of the spectrum. Evenness follows from the same formula.
- *Form (2).* $C_d$ vanishes unless $|d|\le2$. $N\ge3$ suffices for distinct residues. Fourier coefficients on $\mathbb Z/2N$ are unique, so evenness and reality make $C_d$ real and symmetric. The bound $|A_N|,|B_N|\le16|a|u^3$ was checked.
- *Mixed terms.* The fine shift multiplies the cross sum by $e^{i\pi}$. Only three-letter expectations are used, so (T) need not come from an automorphism.
- *Prefactor in (3).* It is $a^2\kappa^3$, since $H_N=\kappa S$ and $S$ already carries one factor $a$. The sketch's $\kappa^3$ is right. $a^2\kappa^3\sin^4(\pi/2N)\cdot2N\to a^2\pi/64$.
- *Asymptotics.* $A_N\to0$ from the staggered term, then $B_N\to0$ from $\delta_N=o(N^{-2})$, then $A_N+4B_N\cos^2(p_k/2)=o(N^{-2})$ for each fixed $k$. The sketch's claim $A_N+4B_N=o(N^{-2})$ holds. The note proves the slightly stronger $F_{k,N}\to0$ for every fixed $k$.
- *R16c.* The uniform energy bounds of R9 (H2), with $P_{k,N}$ through $\gamma_N^{-1}[H_N,E_{k,N}]$, transfer limits from lifts to exact ground vectors once $\|(1+H_N)(x_N-\Omega_N)\|\to0$. The least eigenvalue tends to zero automatically, so $H_N\Omega_N=0$ need not be imposed.

## Correction to the sketch (withdrawn, see Audit 2)

**R5's (V) does not suffice.** With $E_k=L^+_k+L^-_{-k}$ and $P_k=L^-_{-k}-L^+_k$ the mixed part of $\langle[E_{-k},P_k]\rangle$ is $X-\bar X=2i\operatorname{Im}X$ with $X=\langle[L^+_k,L^-_k]\rangle$. R5's $M_N(k)$ is $X+\bar X$. So (V) controls only the real part. The note assumes (V$^+$), that the full complex mixed bracket tends to $0$. This holds in any vacuum with $L^s_n\Omega=0$ for $n\ge1$, and R16c derives it. A random translation-invariant example had $\operatorname{Im}X$ of order one, so the gap is real at the lattice level. The alternative in the sketch, $E_{\pm1}\Omega_N,P_{\pm1}\Omega_N\to0$ with the chiral vacuum Gram at $k=2$, is what R16c uses.

## Attempts to break it

- *Ising-type counterexample.* A uniform Majorana chain, $U_r=i\gamma_r\gamma_{r+1}$, meets the locality hypotheses and is critical. It does not refute R16. Heuristically the mixed-chirality pairs near momentum $\pi$ give $M(p+\pi)$ of order $N$, so $F_{1,N}$ stays of order one and (V$^+$) fails for this density. On the ring (T) is further tied to boundary conditions and fermion parity. Not checked numerically.
- *Without the staggered term.* For modes at fine momenta only $M(p)$ appears, and $A_N\approx-4B_N\ne0$ is compatible with $c\ne0$, as R3(b) of [range.md](../range.md) allows. So the obstruction is genuinely the folding, together with positivity of the staggered weight.
- *Two-step invariance only.* The cross terms then survive and (3) is lost. The note excludes this case.
- *Approximate ground vectors.* Without (G), and with $S'=H_N/\kappa\ge0$, the error in the positive form of $M(p)$ is at most $2\|D(p)\|^2\|S'\Omega_N\|\le16\pi Nu^2\|H_N\Omega_N\|$. The weight $a^2\kappa^3$ turns this into $O(N^4\|H_N\Omega_N\|)$ in $F_{1,N}$. Positivity of each term separately is essential. R16c avoids this by working with exact ground vectors and transferring only the limits.

## Not checked

- Whether any half-$E_8$ chain satisfies (T). This is H14.
- Whether (V$^+$) fails for a specific critical chain with this density. The mechanism paragraph is heuristic.
- No claim is made against weak low-energy scaling limits, other densities, regulators or fine-momentum modes.

## Diagnostics

A scratch script, not committed, on eight qubits with a random translation-invariant Hermitian two-site bond and $a=0.7$ confirmed (1), the fit (2), the vanishing cross terms in (3), Lemma 0 and the bracket decomposition to $10^{-13}$ for $k=1,2$.

## Audit 2 (Sonnet 5.5, 14 December 2026)

*Fresh read of the revised note and of GPT-6.3 Astra's repair. Rederived by hand; consulted [bridge.md](../bridge.md) (Lemma 0, Step 6), [balance.md](../balance.md) (R5), [parity.md](../parity.md) only for the H14 pointer. Nothing in `archive/` was read. Only `folding.md` and this file were edited. Nothing staged.*

### Verdict

The repair is sound and simpler. **R16a (finite form), R16b with R5's (V), and R16c are correct as now stated.** The earlier referee's correction was wrong and is withdrawn. The text is a rewrite by a third model of an argument by Astra, so status is **proposed** until a reader other than the typesetter has checked it. The register row should not move on this review alone.

### What was wrong in the first referee's correction

$\gamma_N(k)=2\kappa\sin\frac{k\theta}2\,e^{ik\theta/2}$ is complex, with $\operatorname{Im}\gamma_N=\kappa(1-\cos k\theta)$, as [bridge.md](../bridge.md) Step 6 itself records. The first review treated $F_k/\gamma$ as if $\gamma$ were real and concluded that $\operatorname{Im}X$ had to be controlled separately. In fact $\langle[E_{-k},P_k]
angle=F_k/\gamma_N(k)$, and the mixed pair $Y-Y^*$ is purely imaginary while $[L^s_k,L^s_{-k}]$ is self-adjoint. So the real part gives exactly
$$\tfrac\pi N\cot\tfrac{\pi k}N\,F_{k,N}=f^+_N(k)+f^-_N(k),$$
and $\operatorname{Im}X$ is then fixed by $F_k\operatorname{Im}\gamma^{-1}$, not an independent datum. (V) of R5 suffices. The earlier remark that a random example had $\operatorname{Im}X$ of order one was consistent with this and is no evidence of a gap. The note's old hypothesis (V$^+$), its §4 and the "numerics show the gap" reading are removed.

### Rederived

- *(1), (2), (3).* Unchanged. With $v=\sin^2\frac p2$, (2) is the old form after $A=2A_{
m old}+8B_{
m old}$, $B=-8B_{
m old}$, using $1-\cos2p=8v(1-v)$. Bounds on $A_N,B_N$ are no longer needed.
- *Collapse to $F_k=Kt_kg(2t_k)$.* $(1-v)^2v(A+Bv)+v^2(1-v)(A+B(1-v))=t(A+2Bt)$, $t=v(1-v)$. Checked by hand.
- *Positivity.* $M(\pi/N)\ge0$ and $M(\pi)\ge0$ (note $\pi\in\frac\pi N\mathbb Z$) give $g(v_1),g(1)\ge0$, so $g\ge0$ on $[v_1,1]$. Also $F_k=\|(H-\lambda)^{1/2}E_k\Omega\|^2+\|(H-\lambda)^{1/2}E_{-k}\Omega\|^2\ge0$ uses only (G).
- *Inequality.* $v_2=4t_1$, $t_2=4t_1(1-2v_1)^2\le4t_1$, $x_1-v_1=v_1(1-2v_1)$, $x_2\ge x_1$ for $N\ge3$. Case $B\le0$: $g(x_2)\le g(x_1)$. Case $B>0$: only $g(v_1)\ge0$ is needed, giving $g(x_2)\le g(x_1)(x_2-v_1)/(x_1-v_1)$, and the ratio equals $8(1-v_1)(1-2v_1)-1/(1-2v_1)\le7-26v_1+16v_1^2\le7$. So $F_2\le28F_1$. Astra's $(1-2t_2)/(1-2t_1)\le1$ and $g(1)$ are not needed in this two-case form. The constant is attained in the limit by $g=u-v_1$, so it is sharp for the form (2) with the two sign conditions only. No optimality over physical states is claimed, and none is made in the note.
- *Valid range.* The proof of R16a needs $N\ge3$, not $N\ge6$. The note keeps $N\ge6$ for the R5/R8 interfaces.
- *Coefficient.* The $c^s/24$ in the draft was a typo. The vacuum value is $\frac{c}{12}(m^3-m)$, i.e. $c/2$ at $m=2$, matching R5's $f(2)=c/2$. R16b gives $F_2\to c^++c^-$ and R16c gives $F_k\to\frac c6k(k^3-k)$, which agree at $k=2$ with $c^+=c^-=c$.
- *R16c signs.* $E_{-k}=L^+_{-k}+L^-_k$, $P_{-k}=L^-_k-L^+_{-k}$. With $L^s_n\Omega=0$ for $n\ge-1$: $E_k\Omega=P_k\Omega=L^-_{-k}\Omega$, $E_{-k}\Omega=-P_{-k}\Omega=L^+_{-k}\Omega$, so both terms are $+\|L^s_{-k}\Omega\|^2$. The sign is correct.
- *R16a for all fixed $k$ is dropped.* The old asymptotic proof of $F_k\to0$ for every $k$ is replaced by the finite $F_2\le28F_1$. Nothing downstream used $k\ge3$. The same method would give $F_k\le C_kF_1$ with $C_k\sim2k^2\cdot k^2$ for fixed $k$, but this was not carried out.

### Diagnostic

Scratch script, not committed and not reproducible from the note: random translation-invariant two-site bond on rings with $2N=6$ and $8$ qubits, $a=\pm0.7$, three seeds, ground state of $S$ (non-degenerate, hence one-step invariant). Lemma 0, $F_k\in\mathbb R$ to $10^{-14}$, identity (4) to $10^{-14}$ for $k=1,2$, and $F_2/F_1\in[1,5]\le28$ in all twelve runs. A sweep of random affine $g$ with $g(v_1),g(1)\ge0$ for $N=3,\dots,40,100,1000$ never exceeded the ratio $28$. This tests and does not prove.

### Not checked

- Whether the half-$E_8$ chain of [parity.md](../parity.md) satisfies the other hypotheses, including (V). The pointer to H14 for (T) is taken from that note's statement of its result.
- Anything in R9 beyond the interfaces used in R16c, as in the first review.
- The heuristic that $A_N\not\to0$ in a critical chain is removed from the note and remains unchecked.

## Integration after Audit 2

Astra independently checked the finite inequality with $v_2=4v_1(1-v_1)$, including the case $g(2t_1)=0$ without division by this quantity. Taking the real part of $F_k/\gamma$ avoids any further condition on the imaginary part of the mixed bracket. With $k=2$ the two bracket limits contribute $c^+/2+c^-/2$, giving $F_2\to c^++c^-$. The graph-norm argument for exact ground states requires the convergence of ground vectors stipulated in R16c. R16a–c are accepted in the revised version.
