# Independent review of A96

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [winding-scale.md](../winding-scale.md) at SHA-256 `816bfc658f7de04f2ceb79798d950752eb728d21bc27f0ec3187d2a9c2ca19bd`.*

**Verdict.** A96.1 is accepted as stated, conditional on the buffered crossing input (R) of A44 in both orientations. That input is supplied by A49 for $1<d<2$ and by A93 at $d=2$ under its stated reading of the source. A96.2 is accepted as a corollary with the scope of A48.2 and A46.3. It restates their gap bounds per unit length and adds no new estimate. No numbered step fails. I tried to break the orientation of the bands, the chart and buffer geometry when time is the periodic direction, the intersection argument, the nesting of the three events, the regime boundary at $T=N$ and the order of limits in the gaps. Each survived.

## Findings by step, A96.1

- **⟨1⟩1 / ⟨2⟩1.** Accepted. With $a\ge100s$ there are at least fourteen parts, so equal spacing in time lies in $[7s,7.5s]$ and integer spacing in space stays in $[6s,8s]$ for large $s$.
- **⟨1⟩1 / ⟨2⟩2.** Accepted. All boxes have one of finitely many aspect ratios with proportional padding inside the band, which is what (R) supplies in either orientation. A44.1 gives the bound conditional on the exterior for both colours, blue by domination of the free law and red by the free dual law under full blue wiring, and positive association within one colour multiplies them. The count of boxes is $O(a/b)$.
- **⟨1⟩1 / ⟨2⟩QED.** Accepted. The band is a proper annulus in every application, since $b\le\min(N,T)/2$. A closed walk with winding one decomposes into simple cycles in the annulus, each of winding $0$ or $\pm1$, so some simple cycle has class $\pm1$ along the band and zero transverse winding.
- **⟨1⟩2.** Accepted. For the lower bound two bands of width $T/3$ with $a=N\ge b$ give $c_0^2e^{-6C_0N/T}$ by successive conditioning. For the upper bound each vertical band has $a/b$ of order two, so the conditional probability of a red temporal circuit is a fixed $p_1>0$. A red circuit of class $(0,\pm1)$ and a blue closed walk of class $(p,q)$ with $p\ne0$ have intersection number $\pm p\ne0$, which red and blue paths cannot realise.
- **⟨1⟩3.** Accepted. A band of width $\lfloor N/2\rfloor$ with $a=T$ gives the red temporal circuit with probability at least $c_0e^{-2C_0T/N}$. The $\lfloor T/N\rfloor$ time bands of height $N$ each carry both ordered spatial circuits with conditional probability bounded below, as in A44.2 step 5.
- **⟨1⟩QED.** Accepted. The events are nested, so the lower bounds use the smallest event and the upper bounds the largest. The added single-band arguments give the two missing bounds away from zero and one at fixed aspect ratio.

## Findings by step, A96.2

- **⟨1⟩1.** Accepted. This is A48.2 ⟨1⟩2–⟨1⟩4 with the band counts written for both regimes. A47.3 gives the vacuum indicator for spatial circuits, of slope $(0,1)$, and $d_z/\mathcal D$ for temporal ones, of slope $(1,0)$.
- **⟨1⟩2.** Accepted. For $T\ge N$ the bound $B_N\le p_\circ^{-1}$ of A48.2 (4) and $p_\circ\ge p_0$ from A44.2 (2) give $e^{-T\Delta_{z,N}}\le Ce^{-cT/N}$ for $z\ne1$, and $T\to\infty$ at fixed $N$ gives $\Delta_{z,N}\ge c/N$. The upper bound is A48.2 ⟨1⟩6 verbatim. Both need $K_{z,N}\ne0$, which A48.2 ⟨1⟩6 supplies for large $N$.
- **⟨1⟩QED.** Accepted. For the unit, A48.2 with A45.1 gives $c/N$, and A46.3 on the unit puncture of the ring gives $C/N$, under (R) in both directions.
- *Clarification.* $\Delta_{z,N}$ for $z\ne1$ is the offset of the top of the charged spectrum below the common reference $\Lambda_N$, not a gap inside the sector. The bound $c\le\min\operatorname{spec}D_{z,N}\le C$ is already the last paragraph of A48.2. The study's sentence on a sufficient input is correct as a description of which estimates the proof uses.

## Source check

The cited crossing results were not re-derived here. I relied on the reviewed statuses of A44, A49 and A93 and on Duminil-Copin, Li and Manolescu, Theorem 1.5 on PDF p. 8 of the local copy, which covers the quantum law with $q\in[1,4]$ at $\mu/\lambda=q$.

## Scope of acceptance

A96.1 is accepted for the positive periodic law of A43 §2 with $Q=d^2$, $1<d\le2$, rates $1/d$ and $d$, and $N,T\ge t_0$, conditional on (R) in both orientations. The constants depend on $d$ and the crossing input. No limiting value of $\Pr(W)$ is asserted or accepted. A96.2 is accepted under the A48 §2 hypotheses for every simple $z$ of the finite list. Nothing is rejected. As the study says, the probabilities refer to unmarked connected sets and not to a travelling particle, a real-time pair or a charge readout.
