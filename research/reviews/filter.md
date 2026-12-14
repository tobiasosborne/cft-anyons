# Review of `research/filter.md`

*Referee Sonnet 5.5, 14 December 2026. The argument R17 and R17′ is the coordinator's (GPT-6.3 Astra), supplied as a sketch. The referee rederived every step from the definitions before typesetting, read [bridge.md](../bridge.md), [balance.md](../balance.md) and the hypotheses of [transport.md](../transport.md) for conventions only, and wrote the note. No other file and nothing in `archive/` was touched. The typeset text is Sonnet's, so a model other than Sonnet should reread the typesetting before R17 is cited elsewhere, as was done for R8.*

## Verdict

**R17 is correct under (G), (T) and (V$_c$). R17′ is correct as an exact lattice identity with no vacuum.** No step fails. The sketch needed the additions below and no change of mechanism. Both claims stay conditional. Nothing here constructs a state, verifies the targets or asserts criticality.

## What was rederived

- **Splitting.** With $2j=r-l$ and the even-index indicator, $E_k=\frac{\kappa a}2(W(t)D(p)+W(-t)D(p+\pi))$. The even and odd weights of $W$ each sum to $1$, so $\sum_jh_j=S$.
- **Targets.** From $[H,L^s_m]=-mL^s_m$ one gets $[H,E_k]=-kL^+_k+kL^-_{-k}$ and $F_k=\frac c6k^2(k^2-1)$, so $F_1=0$ and $F_2=2c$. The necessity argument uses only $F_1\to0$ and $F_2\not\to0$. It does not depend on the value $2c$, the velocity or the normalisation of $c$.
- **Cross terms.** A one-step shift multiplies $\langle[D(-p),[S,D(p+\pi)]]\rangle$ by $e^{-ip+i(p+\pi)}=-1$. The same holds for the other mixed term. So $F_k$ is the stated two-term sum with prefactor $\kappa^3a^2/4$.
- **Positivity.** $M\ge0$ needs $\Omega_N$ to be a ground vector of $S$ itself. The sandwich form $\langle D^*(S-\lambda)D\rangle+\langle D(S-\lambda)D^*\rangle$ is real and symmetric under $D\leftrightarrow D^*$, which is evenness.
- **Shape.** The commutator $[U_r,[U_u,U_s]]$ vanishes unless $|s-u|=1$ and $r$ is within $1$ of $\{u,s\}$. The frequency $s-r$ then lies in $\{-2,\dots,2\}$. With $A_N=-4c_1-16c_2$ and $B_N=16c_2$ the form $v(A_N+B_Nv)$ follows, with $c_0+2c_1+2c_2=0$ from $M(0)=0$.
- **Scales.** $\kappa^3\cdot2N=N^4/4\pi^3$ gives $F_k=\frac{a^2N^4}{16\pi^3}(\dots)$. Also $|W(-t)|^2=(4v)^m|V(-t)|^2$ exactly, since $|1-e^{-ip}|^2=4v$.
- **Extrapolation.** The affine interpolation through $u$ and $1-u$ was checked at both $v_2=4u(1-u)$ and $1-v_2$. The only term that fails to vanish at $m=3$ is $o(N^{2m-4})=o(N^2)$ in $N^4X_2$. So $m\ge3$ is where the argument is sharp.
- **R17′.** $[S,D(q)]=ia(1-e^{iq})G(q)$, and the match of $\gamma$ with the symbol is the pair $W(\pm t)=(1\pm t^{-1})Q(\pm t)$. The bracket identity uses only $U_s^2=dU_s$ with one $d$ and $U_sU_{s\pm1}U_s=U_s$, with Jacobi for the outer terms. Matching $\bar\gamma=i\kappa(t-1)(t+1)$ gives $R=Q/(1+t)$.

## Additions to the sketch

1. **Realness and evenness of the coefficients** needed a count. A degree-two trigonometric polynomial that is real and even at more than four points has real symmetric coefficients. The ring supplies $2N\ge6$.
2. **Only the ground vector of $S$ works.** For $a<0$ this is still the ground vector of the Hamiltonian $H=\kappa S$. A ground vector of a different operator would break $M\ge0$.
3. **Part 2 was narrowed** as requested. It bounds the staggered summand at each fixed $k$ and says nothing else.
4. **Locality of $R$ needs only $m\ge2$**, one order less than R17 part 1. The note states this.

## Doubts flagged, not resolved

- (G) and (T) together are a real condition. A degenerate ground space need not contain a vector with shift-invariant word expectations. Nothing here shows they hold for any model.
- (V$_c$) is a target. It was taken from the normalisation of R8 and not derived for the chain.
- The $h_j$ act on at least four fine sites. They commute only at coarse distance at least $3$, so [bridge.md](../bridge.md) R8 does not apply verbatim. R2 of [transport.md](../transport.md) is stated for range $R$, as the referee confirmed from its hypothesis (L). The referee did not rerun R2 or the steps of R8 for these densities.
- The wave equation for $R_k$ against $E_k$ was not examined.
- The half-$E_8$ remark is arithmetic. The referee computed the Perron–Frobenius vector of the $E_8$ graph and found $d_x=2.95630=\delta^2-1$ at the vertex two steps from the unit, with $\delta=2\cos\frac\pi{30}=1.98904$. Whether the cyclic fusion-path chain realises $U_r$ with these relations was not checked.

## Diagnostics

A scratch script on an eight-qubit ring with a random translation-invariant two-site bond and a random $W$ with support $-1,\dots,3$ matched $\sum_jh_j=S$, the splitting, $[H,E_k]=\gamma P_k$, the formula for $F_k$ and vanishing cross terms. In the nondegenerate ground state $M/2N$ was real, non-negative and fitted $v(A_N+B_Nv)$ to $2\times10^{-14}$. For $d=2$ on the same ring, $[\sum U,C_s]=i(B_{s+1}-B_s)$ and $[H,P_k]=\bar\gamma R_k$ held for $W=(1+t)^3/4$, its shift and a random double-root $W$. With a simple root the $R$ symbol is not a Laurent polynomial and the test was skipped. An open chain with $d=2.288$ matched the bracket identity at interior sites. These are finite-size algebra and do not test any limit.

## Integration check

Astra checked the affine interpolation at both folded frequencies, the real-coefficient conjugation and the two polynomial divisions. The current is a finite sum for $m\ge1$. The displayed formula for the local flux requires $m\ge2$, so the study now states this before the identity. [H14](../parity.md) verifies ground-state invariance for the negative half-$E_8$ example. The spectral targets remain unverified. R17 and R17′ are accepted.
