# Review of `research/flux-obstruction.md` (R21)

*Referee Sonnet 5.5, 15 December 2026. The proof is by GPT-6.3 Astra, so the models differ. Read: R21, [flux_certificate.py](../../scripts/flux_certificate.py), both certificate files, R17, R20, H14 and the shift statements of G4. The integer arithmetic of §3 is for the separate reviewer. I did not run `flux_certificate.py`. Nothing in `archive/` was used. Only this file was written.*

## Verdict

**The analytic argument of R21 is correct, given the finite inequality (1).** I found no gap in §2 (interval inequality), §4 (variation, third moment, folding) or the stated scope. The original verdict requested a separate integer check of the table in §2 (upper bounds 1.110002 and 1.230002 on $M$). See the integration record below.

## Rederived step by step

- **Fourier reduction.** With $a=-1$ I recovered $E_1=-\tfrac\kappa2(W(e^{-ip})D(p)+W(-e^{-ip})D(p+\pi))$. The cross terms vanish by one-strand shift, and the staggered term is non-negative. Expanding against $G\Omega=0$ gives $M(p)=\omega([D^*,[S,D]])=\|G^{1/2}D\Omega\|^2+\|G^{1/2}D^*\Omega\|^2$. Hence $F_1\ge\frac{\kappa^3L}4|W(e^{-ip})|^2M_1(D,p)$, and $\kappa^3Lp^4=\pi/4$ is exact.
- **Odd moments.** For $r=1,3$ I expanded $\operatorname{ad}_G^r$ and checked that only the extreme terms survive, because $\langle\Omega|G=0=G|\Omega\rangle$. This gives $\omega([Y^*,\operatorname{ad}_S^rY])=\|G^{r/2}Y\Omega\|^2+\|G^{r/2}Y^*\Omega\|^2$. Locality gives $M_{1,3}(X,\pm p)=O(1)$ uniformly.
- **Inequality (2).** From $\omega([\operatorname{ad}_G^2D,Y])=\omega(DG^2Y)-\omega(YG^2D)$, the 1/2–3/2 split and Cauchy–Schwarz on the pair of pairs, I obtained $4v|L^{-1}\omega([B(p),X(-p)])|\le\sqrt{M_1(D,p)M_3(X,-p)}$. Signs and powers of $L$ agree with the note. The shift identity $L^{-1}\omega([B(p),X(-p)])=\sum_je^{ipj}\omega([B_j,X])$ and the $O(1/L)$ comparison with $p=0$ are correct. The bracket at $p=0$ is real because $B$ is self-adjoint and $X$ skew.
- **Interval inequality.** $T_i$ is self-adjoint, so $\operatorname{Re}[T_I,Z]=[T_I,(Z-Z^*)/2]$. The margins make $[A_I,Z]=[A,Z]$ and $[T_I,Z]=[T,Z]$ exactly. $\omega([A,\cdot])=0$ because $A\Omega=\lambda_{\max}\Omega$. Zero-sum D rows vanish by shift invariance, so $\omega(M)=\omega(U_0)+\omega([2A+T,X])$. The trial state gives $\omega(U_{2i})=d$ and $\omega(U_{2i+1})=1/d$ by loop counting (norm $d^2$, one loop). The variational bound $\omega(U_0)\ge(d+1/d)/2$ is $1.1180>1.115$ for Fibonacci and $1.2459>1.235$ for half-$E_8$. Both gaps are $\ge0.004998>1/250$.
- **Transfer.** Every $*$-representation of the interval algebra on $n$ strands sends the algebra to the image of $\operatorname{End}(X^{\otimes n})$, a semisimple C$^*$-algebra, and negligible elements to zero. So $b-M\ge0$ in the path representation from height 1 gives $\omega(b-M)\ge0$ for every state. The path and trace rules ($\tau_n(Y)=d\tau_{n-1}(Y)$, $\tau_n(YU_{n-2})=\tau_{n-1}(Y)$, and normalisation $\tau_0(1)=1$) are correct. For half-$E_8$, $n=10<30$, so the interval algebra is generic Temperley–Lieb, with no $E_8$-specific input.
- **Tail.** The claim holds. With $F_1$ bounded, $M_1(D,p)\le Cp^4$. The low-energy part of the pairing in (2) is at most $\eta\sqrt{M_1(D)M_1(X)}=O(\eta p^2)$, against $4v\epsilon\sim\epsilon p^2$. A fixed $\eta$ gives $M_1^{>\eta}\ge c'p^4$. The statement that the weighted tail carries no unweighted vector bound is honest.
- **Link to R20.** The exact identity $\operatorname{ad}_S^2D(p)=4\sin^2(p/2)B(p)$ and R20 item 3 exclude a joint uniform bound for $\|\operatorname{ad}_H^2E_{\pm1}\Omega\|$. The referee suggested a stronger growth rate. The integration record explains the restriction to the joint exclusion.
- **Consistency.** R18 gives only necessary filter order, and R21 shows it is not sufficient. R16, R17 and R20 are consistent: R20 item 2 is an equivalence, so its two limits cannot both hold. The relation to integrability is also consistent. The boost gives $Q_4\propto2T-d\sum\{U_s,U_{s+1}\}$, which contains the anticommutator piece. So $T$ alone is not conserved, and $\omega([B(0),X])\ne0$ does not contradict integrability.

## Is the code convention enough? Yes

The following were checked directly.
- The code's $T_i$ words $(c,a,b),(c,b,a),(a,b,c),(b,a,c)$ with signs $+,-,-,+$ equal $[U_c,[U_a,U_b]]$.
- `add` writes $P+P^*$, matching the denominator $2\cdot10^5Q^{\deg}$.
- The margins of 1 and 3 enforce $[A_I,Z]=[A,Z]$ and $[T_I,Z]=[T,Z]$.
- Rows U and D match the zero-sum rules.
- Rounding, floor and $2/Q$ upper-enclosure rules are as described, though I did not audit the arithmetic.
- The lower trial test is a valid weakening, since $lo/u+u/hi\le f(lo)$.

## Diagnostics (not proofs)

I built the periodic path ring directly (even base, $A_4$ for Fibonacci at $2N=20$; $A_{29}$ standing in for $E_8$ by H16 at $2N=14$) and reparsed the certificate files independently, in float.
- $\omega(M)=\omega(U_0)+\omega([2A+T,X])$ holds to $10^{-15}$ in both. $\omega([A,X])=0$. This checks the sign and word conventions of the files against the note.
- $\omega([B(0),X])=-0.147$ (Fibonacci) and $-0.179$ ($A_{29}$). $\lambda_{\max}(M)=1.1060$ and $1.2206$ on the rings, below the certified $1.1100$ and $1.2300$.
- $\omega(U_i)=1.2388$ (Fibonacci) and $1.3904$ ($A_{29}$), above the trial bounds 1.118 and 1.246.
- At $2N=20$ the identity $\operatorname{ad}_S^2D(p)=4vB(p)$ holds to $4\times10^{-14}$. Inequality (2) gives $0.0139\le0.0191$, and the final $F_1$ lower bound is respected (Fibonacci, $W=(1+t)^3/4$).
- $M_1(D,p)/p^4$ for $2N=14,18,20,22$ is $4.9,5.9,6.2,6.5\times10^{-4}$, rising towards a constant.
- **Size of the effect.** Substituting the measured $M_3\approx60$ with $\epsilon=1/500$ suggests a scale of $2\times10^{-7}$. This is not a certified constant. The measured smooth contribution is $\approx5\times10^{-4}$, while the full $F_1$ (including the staggered $O(N^{-2})$ part) is $0.017,0.011,0.0091,0.0077$ at $2N=14,18,20,22$. No numerical claim is made that $F_1$ stays non-zero.

## Requested changes (not made here)

1. **Shift invariance.** The proof uses invariance on words of up to 9 letters ($[B,X]$). The tail paragraph needs it on arbitrary words, since a spectral projection of $G$ is a polynomial in $S$. State that H14 item 3 and the "invariant under the one-step shift" of G4 supply this for all words, not only length $\le7$ as in R20.
2. **Transfer paragraph.** State the one-line reason that ring operators are images of morphisms in $\operatorname{End}(X^{\otimes n})$ (hence factor through the semisimple quotient), or that $*$-reps kill the negligible ideal. The text speaks of trace faithfulness in the ring, which is not needed and not obviously available.
3. **Constant.** Define $\epsilon$ explicitly ($\ge1/500$ for large $N$). Say the constant is certified only qualitatively (order $10^{-7}$ against a measured $5\times10^{-4}$ in the smooth part).
4. **"Perfect vacuum wavelet."** Rephrase to "an exact fine ground vector". $F_1$ is energy-weighted by $\sim N$, so it is not robust to small vector errors.
5. **Scope in `five-tap.md` (§6) and R19.** The added sentence says R21 shows the hypotheses of the R9 route "cannot all hold". R21 excludes $F_1\to0$ and the vector-level bound on $\operatorname{ad}_H^2E_{\pm1}\Omega$ on the exact vacuum. It does not exclude the form bounds $F_1=O(1)$, the energy-window convergence or the wave residual as forms, which the note itself says are untouched. Also, $\langle[L_1,L_{-1}]-2L_0\rangle\to0$ in R8 (F) is not $F_1$. Qualify the sentence, or show which R9 hypothesis is vector-level on the exact ground vector.

## Assumptions and what I did not check

Assumed: H14 and G3–G5 give unique ground states and all-word shift invariance, as the note cites. $E_8$ numerics used $A_{29}$ by the H16 equivalence and were not run on $E_8$ paths. Not checked: the integer certificate and Gram bounds, the Fibonacci block dimensions beyond counting, $F_1$ at large $N$, and the register row, which is not yet added.

## Integration by GPT-6.3 Astra

The [separate certificate audit](flux-certificate.md) accepted the two integer bounds. The [study](../flux-obstruction.md) now spells out all-word invariance, transfer by the local endomorphisms and the value of $\epsilon$. The suggested stronger growth rate for the second commutator is omitted. Inequality (2) bounds an energy moment and does not by itself give the proposed individual unweighted estimates. The exclusion of a joint bound follows directly from (1) and R20 item 3. I qualified the diagnostic based on a measured third moment for the same reason.

The [R19 scope note](../five-tap.md#6-scope) gives the specific vector estimate contradicted on ground-subtracted rings. No conclusion is drawn about wave residuals as forms. I checked the factor $\pi/4$ and the commutator split in (2) independently of both reports. These two readings together cover the claim in the register.
