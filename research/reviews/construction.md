# Review of `research/construction.md`

*Referee Opus 5.5, 14 December 2026. GPT-6.3 Astra supplied G8 as a synthesis brief. The referee rederived each step and wrote the study. Consulted were [AGENTS.md](../../AGENTS.md), [first-excess.md](../first-excess.md), [rainbow.md](../rainbow.md), [field.md](../field.md), [disk.md](../disk.md) and the reviews of the first two. The studies G3, G4, G5 and G7 were not available and were not used. Nothing in `archive/` was used.*

## Verdict

| Label | Verdict |
|---|---|
| G8 | **Accepted, conditional on hypothesis (R).** Items 1 and 2 follow from G1, G2 and (R) as stated. The half-$E_8$ example holds unconditionally on H16 and H19 for arcs beginning at a cell boundary. The $D_4$ example is conditional on (R). |

## What was checked

- **No Wenzl denominators.** The brief's key claim holds. $f_r=1-q(S)S$ lies in $T_r$ with constant term $1$, is nonzero by G1 and kills every cap. G2 Step 2 needs only $U_af_r=0$ in the algebra where the closure is evaluated. Evaluating in $\mathcal C$ through (R2) gives every entry as $0$ or $c\,\delta^\ell D$. The identity $wf_rw=Dw$ is a diagram identity plus the identity closure.
- **Subtlety.** The annihilation must be evaluated in $\mathcal C$, not in the abstract module of G2. A lift of $f_r$ to abstract Temperley–Lieb need not kill the caps there. (R2) is exactly what licenses the categorical evaluation.
- **Compression without a normal form.** H19 Step 4 used a partial-trace reduction with $\mathrm{End}(u)=\mathbb C$. Step 1 replaces it. A non-identity closure has same-side chords on both sides, by counting ends, so $\tau_\Delta(y)=\tau_\Delta(pyp)$, and G1 gives $pZp=0$. Neither simplicity of $u$ nor the fact that planar diagrams are cap words is used.
- **Non-simple $u$ in G1.** G1's proof uses only standard solutions with $R^*R=d_u$ scalar, the zigzag transport and a faithful trace. Simplicity of $u$ is not used. For non-simple $u$ the first excess falls at $r=2$.
- **Dual phases.** An arc starting with $\bar u$ is G1 with $u,\bar u$ exchanged. Frobenius reciprocity identifies both $A_r$ with $\mathrm{Hom}(\bar u,W)$ for the same word $W$ of $2r-1$ letters, so the excess dimensions agree and both phases reach their first excess at the same $r$. The constant $C$ is phase-independent.
- **Root cut.** The closure is taken on the sphere, so no point of the ring is special. Any cut label enters only through the constant $c$ in (R2), as $\sum_b|c_b|^2$ does in H19.
- **Full support.** No hypothesis that $Y$ contains every simple is used.
- **Constant.** $D$ cancels between G1 item 4 and G2. The optimum is $s=r^2/((2r+1)\delta)$. At half-$E_8$ the result is $7.7\times10^{-116}$, consistent with G2's $10^{-114}$, which includes $D_6\approx6.4$ and no factor $\tfrac12$.
- **Examples.** Half-$E_8$ has eleven self-adjoint directions by G1 §4. For $D_4$, $A_2=\mathbb C^3$, $T_2$ is two-dimensional, the $\mathrm{Tr}$-orthogonal complement is $\mathbb C(p_g-p_{g^2})$ and G1 item 3 gives $2-1=1$.

## Corrections to the brief

1. The brief required $N\ge r+1$ without saying in which unit. Here $N$ counts cells $Y$, so the ring has $2N\ge2r+2$ letters, which matches G2.
2. The brief called the compression a consequence of G1 and G2. It needs a pairing hypothesis, now (R2), which no reviewed study gives outside half-$E_8$.
3. The positivity assumption of G2 becomes automatic under (R), since the Gram matrix is that of vectors in a Hilbert space.
4. The brief's compression route through cap normal forms was replaced by Step 1.
5. Half-$E_8$ arcs that begin mid-cell are not covered by H19 and were dropped.

## Not checked or not claimed

- (R) for $\mathrm{Hom}(1,Y^{\otimes N})$, for periodic height spaces and for the $D_4$ ring. Whether the ground vector of the full space lies in $V$.
- Sphericality of closure on the sphere was taken as standard. Sources were not opened.
- The gapped behaviour for $\delta>2$ is quoted as an expectation only.
- No numerics were run.

## Integration of the representation hypotheses

Astra checked the now available G3, G4, G5 and G7 against the three clauses of (R). G3 Step 9 is the pairing with scalar one. In G5 the conjugate bases give the edge reversal rule of G4 even with multiplicities. At an even cut the factors $d_b$ in Step 5 give the common scalar $\sum_b d_b^2$ in Step 7, with the remaining contraction exactly the prescribed spherical closure. G4 identifies the actual ground vector with the disk Perron vector. Thus (R) is available on these cell arcs. G7 checks nonsimple input and identifies the first even interval. The constants for both examples were recalculated from the formula. Item 2 uses the categorical projection throughout, so positivity or faithfulness of an abstract lift of it is unnecessary. G8 is accepted in the indicated realisations, with (R) retained for any others.
