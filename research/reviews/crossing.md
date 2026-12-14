# Review of `research/crossing.md`

*Referee Opus 5.5, 14 December 2026. The argument under review was supplied by the coordinator (GPT-6.3 Astra) as W13. The referee rederived every step and wrote the study. Consulted were [fock.md](../fock.md) §4, [central-vacuum.md](../central-vacuum.md), [lift.md](../lift.md), [coherence.md](../coherence.md), [wavelets.md](../wavelets.md) and [generator.md](../generator.md) H10. Nothing in `archive/` was used. The passages listed under referee additions were re-derived in the audit below.*

## Verdict

**W13 is correct and accepted under the stated hypotheses**, in all three directions, with uniqueness of the half-braiding. The finite test at $b+1$ cells holds, and $b+1$ is sharp for every $b\ge1$ (referee addition). The $\mathrm{Vec}_{S_3}$ obstruction and the half-$E_8$ statement are correct, the latter conditional on H10 and the lift table it uses.

## What was checked

- *Recursion.* $c_{r+k}=(1_{Y^r}\otimes c_k)(c_r\otimes1_{Y^k})$ by induction on $k$, using only interchange.
- *Vacant passage.* $c_k(1\otimes i^{\otimes k})=i^{\otimes k}\otimes1$ from (V) by induction, and then (1). This is the only use of (V) in the forward direction.
- *Rectangles.* Applying (P$_m$) to $p_sfp_r^*$ and cancelling the isometries uses $p_r^*p_r=1=p_s^*p_s$ and (1) twice. Only one length $m\ge r,s$ is needed, so (P$_m$) and (V) give every shorter (P$_n$).
- *Frames.* Each object has a frame into $Y^b$ because $Y^b$ contains every simple and $\mathcal C$ is unitary semisimple. Naturality, frame independence and both unitarity identities use rectangles $Y^b\to Y^b$ only.
- *Agreement with $c$.* $e_{Y^n}=c_n$ for $n\le b+1$ uses rectangles $Y^n\to Y^b$. For $n=b+1$ this needs (P$_{b+1}$). It gives $e_{\mathbb 1}=1_D$ and $e_Y=c$.
- *Multiplicativity.* First with $Y$ on the right, by naturality in $B$ and equality at $B=Y^b$, which is $e_{Y^{b+1}}=(1\otimes c)(c_b\otimes1)=c_{b+1}$. Then with $Y^n$ by induction, then with arbitrary $B'$ through a frame and interchange. The order matters, since the frame step needs $e_{BY^b}$ already factored.
- *Converse and uniqueness.* (V) is naturality at $i$ with $e_{\mathbb 1}=1$, so it is automatic for a half-braiding. A half-braiding is fixed by $e_{Y^b}$ through frames.
- *Gauge.* $A$ is an isometry by (P$_1$), hence unitary in the finite-dimensional $\mathrm{End}(D)$. If $c(A\otimes1)=(1\otimes A)c$ then $c'_n=(1\otimes A^{*n})c_n$ by induction, and conjugation by $1\otimes A^{*n}$ commutes with $T\otimes1$. The counterexample $D=\mathbb 1$, $c=\lambda1_Y$ was checked.
- *$S_3$.* $(12)(123)=(23)$ and $(123)(12)=(13)$ with right-first composition, and $(123)^2=(132)$, so $Y^2$ is the regular sum and $b=2$. The degree argument for $\dim D_g=\dim D_{h^{-1}gh}$ was checked for the strict skeletal model.
- *Half-$E_8$.* $b=3$ is H10 (3). Every lift of $Y$ is $\mathbb 1\oplus(2,1)$ and the one-dimensional $\mathrm{Hom}(1,Y)$ makes the vacancy central for every half-braiding on $Y$. H10 (2) then gives uniqueness.

## Corrections to the brief

1. *Length.* The brief proposed $n=b+1$ with $2b$ as a fallback. $b+1$ suffices and $2b$ is not needed. The $\mathrm{Vec}_{\mathbb Z_k}$ family shows $b$ does not suffice for any $b\ge1$. Sharpness is not claimed for every $Y$.
2. *Uniqueness and converse.* The brief stated existence. Uniqueness and the converse hold, with (V) automatic in the converse.
3. *Gauge.* Proved only when $A$ passes the crossing, which covers simple $D$. The non-simple case stays open, as the brief asked.
4. *$S_3$.* The obstruction lives on $D$, not on $Y$. With $D=Y$ every crossing fails (V) or (P$_3$), and which one fails is not determined. A conjugation-invariant detail object is not excluded for the same $Y$.
5. *Scope.* No braiding of $\mathcal C$ is needed. Ordered minors and right-end appending need no crossing. K8 data and relations among several details are outside W13.

## Referee additions

The sharpness family over $\mathrm{Vec}_{\mathbb Z_k}$, the counterexample showing (V) cannot be dropped, the gauge lemma for $A$ passing $c$, and the argument that every half-braiding on the half-$E_8$ site has central vacancy.

## Not checked

The lift table of half-e8-lifts.md beyond what H10 uses, unitary strictification as a citation, and any dynamical role of the crossing. No numerics were run.

## Audit by Sonnet 5.5

*14 December 2026. A model different from the writer (Opus 5.5) and from the prover (GPT-6.3 Astra). The theorem and every referee addition were rederived by hand, with `central-vacuum.md` K12 and `generator.md` H10 and `half-e8-lifts.md` H3 reread. Nothing in `archive/` was used.*

**Verdict. W13 is correct and accepted** under the stated hypotheses, including the referee additions. The $S_3$ obstruction and the sharpness family were also worked out by hand.

- *Forward direction.* Formula (1) was checked by splitting $c_{r+k}=(1\otimes c_k)(c_r\otimes1)$ and using $c_k(1\otimes i^{\otimes k})=i^{\otimes k}\otimes1$. The rectangle identity (2) follows by applying (P$_m$) to $p_sfp_r^*$ and cancelling the isometries.
- *Extension.* Naturality, frame independence and both unitarity identities use only rectangles $Y^b\to Y^b$. Agreement $e_{Y^n}=c_n$ for $n\le b+1$ uses frames of $Y^n$ in $Y^b$, which exist because $Y^b$ contains every simple, and (2) with $r=n$, $s=b$. The case $n=b+1$ is where (P$_{b+1}$) is used. Multiplicativity was rederived in the stated order: first with $Y$ on the right by naturality in $B$ and agreement at $B=Y^b$, then $Y^n$, then arbitrary $B'$ through a frame and interchange. Uniqueness and the converse are correct.
- *Sharpness.* For $\mathrm{Vec}_{\mathbb Z_k}$, $Y=1\oplus g$, $D=\mathbb1$, $c=1\oplus\omega$: $b=k-1$, and (P$_n$) says $\omega^j=\omega^{j'}$ whenever $j\equiv j'\pmod k$ with $0\le j,j'\le n$. This is vacuous for $n\le k-1$ and equals $\omega^k=1$ at $n=k$. For $\omega^k\ne1$ it follows that (V) and (P$_b$) hold and (P$_{b+1}$) fails. So $b+1$ cannot be lowered, for every $b\ge1$.
- *Gauge.* $c(1\otimes i)=(i\otimes1)A$ with $A=(i^*\otimes1)c(1\otimes i)$ is an isometry of $D$, hence unitary. If $A$ passes $c$, then $c'=(1\otimes A^*)c$ satisfies (V) and $c'_n=(1\otimes A^{*n})c_n$, and (P$_n$) is unchanged. For simple $D$, $A$ is a scalar and passes. The counterexample $D=\mathbb1$, $c=\lambda1_Y$ is correct. The non-simple case is open, as stated.
- *$\mathrm{Vec}_{S_3}$ and H10 caveat.* With $Y=e\oplus(12)\oplus(123)$, composition right-first, $Y^2$ has support all six elements, since $(12)(123)=(23)$, $(123)(12)=(13)$ and $(123)^2=(132)$, and $Y^1$ has only three. So $b=2$ and $b+1=3$. A half-braiding on $D=Y$ would give $\dim Y_g=\dim Y_{h^{-1}gh}$, but $Y_{(12)}\ne0=Y_{(13)}$. So $Y$ carries no half-braiding and by W13 every unitary $c$ violates (V) or (P$_3$). The study correctly states that this concerns $D$ and not $Y$, and does not decide which condition fails.
- *Detail equal to the site.* K12 applies to the half-braiding that W13 supplies, with the same $i$ in both roles. So $e_Y(j\otimes1_Y)=1_Y\otimes j$ for $D=Y$.
- *Half-$E_8$.* The simples of $Z(\mathcal C)$ with image inside $1\oplus x$ are $(0,1)$ and $(2,1)$ by the table of H3, so every lift of $Y$ is $\mathbb1\oplus(2,1)$. Its unit inclusion spans the one-dimensional $\mathrm{Hom}_{\mathcal C}(1,Y)$, so the vacancy is central. H10 (2) gives uniqueness and (3) gives $b=3$. So the test is (V) and (P$_4$), and exactly one crossing passes. This depends on H3 and H10 as reviewed.

**Preserved caveats.** No braiding of $\mathcal C$ is used or produced. The form $T\mapsto c_n^*(T\otimes1)c_n$ is all that is covered, not K8 data or relations among several details. Sharpness is shown only for the $\mathbb Z_k$ family. A weaker test for a particular $Y$ is not excluded. The non-simple gauge case is open. No dynamical role is claimed. No numerics are used as evidence.
