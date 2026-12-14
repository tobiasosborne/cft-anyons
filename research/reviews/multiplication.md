# Review of `research/multiplication.md`

*Referee Sonnet 5.5, 14 December 2026. The argument was supplied by the coordinator (GPT-6.3 Astra), so the model differs. The referee rederived each step from [two-edges.md](../two-edges.md) H12 and H13, then wrote the note. Nothing in `archive/` was used and no outside source was consulted.*

## Verdict

**H15 is correct as stated and accepted.** It proves at most one multiplication up to gauge. It does not prove existence, and the note says so. The consequences for the boundary projection are accepted in the weaker form given there.

## What was rederived

- **Components.** With $\eta=\sqrt d\,i_0$ the unit law fixes the three mixed components to $d^{-1/2}$. The cross components vanish because $\mathrm{Hom}(x,1)=0$. Self-duality and $N_{xx}^x=1$ make $\mathrm{Hom}(x\otimes x,1)$ and $\mathrm{Hom}(x\otimes x,x)$ one-dimensional, so $m_{xx}=\alpha i_0u^*+\beta i_xv^*$ is general.
- **Moduli.** The diagonal entries of $mm^*=d$ give $|\alpha|^2=d-1/d$ and $|\beta|^2=d-2/d$. These reproduce the squared moduli $1/d^2$, $1-1/d^2$, $1-2/d^2$ of H13.2 after division by $d$. The off-diagonal entries vanish by Schur.
- **Gauge.** For $\phi=1\oplus e^{i\theta}$ the transformed components are $e^{-2i\theta}\alpha$ and $e^{-i\theta}\beta$, and the unit components are unchanged.
- **Associativity.** On $x^{\otimes3}\to x$ the $\alpha$ term is $\alpha d^{-1/2}(A-B)$ and the $\beta$ term is the same morphism for both solutions once $\beta$ and $v$ are fixed. So the difference of two solutions kills it and leaves $(\alpha-\alpha')(A-B)/\sqrt d=0$.
- **Overlap.** $AA^*=BB^*=1_x$ and $AB^*=(1/d_x)(\eta_x^*\otimes1)(1\otimes\eta_x)$. For the standard solution of the conjugate equations the zigzag scalar has modulus one, because $\bar R$ is a multiple of $R$ in a one-dimensional space and both have norm $\sqrt{d_x}$. Hence $(A-B)(A-B)^*=2-2\,\mathrm{Re}\,\lambda\ge2-2/d_x>0$.

## Remarks and repairs

1. **The $\beta$ term.** The argument never evaluates $v^*(v^*\otimes1-(1\otimes v^*)a)$. It only uses that this morphism is the same for both solutions. This is the point that makes the proof short, and the note states it.
2. **Redundant hypothesis.** The hypothesis $d_x>1$ follows from the others. An invertible simple $g$ with $N_{gg}^g=1$ would give $g\otimes g\cong g$, hence $g=1$. It does no harm, and it marks where positivity of $|\beta|^2$ and $|\lambda|<1$ are used.
3. **Weaker than a Q-system.** The Frobenius relation is not used. Since the half-$E_8$ solution of H13 is a Q-system and Frobenius is invariant under unitary $\phi$, every solution there is a Q-system. This is a side remark and is not in the note.
4. **Phases in H13.2.** H13.2 left a diagonal unitary free in each block. H15 ties the phase of $\alpha$ to that of $\beta^2$ once $u,v$ are fixed. That is the sense in which H13.2 sharpens, and the note words it so.
5. **What follows for the density.** The vacancy projection $i_0i_0^*$ needs only $\mathrm{Hom}(1,Y)$. The boundary term needs a multiplication, and H15 says all admissible ones agree up to gauge. So the density of H12.4 is canonical up to real scale and site gauge. It does not say this is the only sensible density in the 12-parameter space of H11, nor that the symmetric split is forced. Criticality, a gap and the central charge are untouched.

## Subfactor context

A multiplication of this kind is a Q-system, so it corresponds to an irreducible subfactor with $\theta=1\oplus x$. The proof uses nothing about the principal graph beyond that and $N_{xx}^x=1$, so it needs no $3$-supertransitivity. In the $E_8$ graph with the unit at the end of the long arm, the dimensions $[1],\dots,[5]$ of [half-e8.md](../half-e8.md) show the junction at distance four, so there is a path of four edges before any branching. Conventions for counting supertransitivity differ and the referee did not fix one.

The referee did not compare with the literature on uniqueness of Q-systems for $2$- or $3$-supertransitive subfactors. The result is elementary and likely known, and no novelty is claimed. For Fibonacci the answer agrees with a second route. A Q-system $A\cong1\oplus\tau$ is an internal endomorphism object of a simple object in a module category, Fibonacci has only itself as a module category, and $\tau$ is its only simple with $\tau\otimes\bar\tau=1\oplus\tau$. This route is quoted from memory and not checked against a source.

## Not verified

- Existence of a multiplication outside half-$E_8$, and H13 beyond what [two-edges.md](../two-edges.md) records.
- That a general Q-system on $Y$ can be normalised to $\eta^*\eta=mm^*=d$. For H13 it holds by construction.
- Frobenius–Schur values, and the literature comparison above.

## Diagnostics

A scratch script, not committed, took the Fibonacci $F$-matrix and the trees $e_1,e_\tau$. The two associativity equations have rank one, so they are consistent. Their null vector has $\beta^2/\alpha=\varphi^{-2}$. The values $|\alpha|^2=1$ and $|\beta|^2=\varphi^{-2}$ agree with the formulae, and $AB^*=1/\varphi=1/d_x$. Floating point, and a test of the algebra only.
