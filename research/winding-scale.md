# How long does a winding take in the uniform cup ensemble?

*18 December 2026. A96, by GPT-6.3 Astra. [Review record](reviews/winding-scale.md).*

**Question.** Does a winding have probability of order $1/N$? Which time scale enters that question, and what can be inferred about the energy gap?

## 1. Aspect ratio

**Inputs.** Let $N$ be the spatial circumference in cells and $T$ the microscopic imaginary-time period. Use the self-dual periodic random-cluster law of [A43 §2](heat-gluing.md) with $Q=d^2$, cut and bridge rates $1/d,d$ and the two-colour buffered crossing input [A44 (R)](critical-rectangles.md). Use both colours with the conditional comparisons of A44.1. The input is available for $1<d<2$ via [A49](crossing-source.md) for the resolutions there, and at two under the external interpretation in [A93](endpoint-crossings.md).

Let $W$ be any of the following events.

- A blue component has a cycle with nonzero spatial winding.
- A blue circuit winds purely in space.
- Both a red circuit and a blue circuit wind purely in space.

A circuit is simple. This is the positive law before multiplication by the possibly complex puncture factor in [A47.3](torus-words.md).

**Output A96.1.** There are $c,C>0$ and $t_0<\infty$ depending only on the inputs such that for $N,T\ge t_0$
$$
\begin{array}{ll}
 c e^{-C N/T}\le\Pr(W)\le C e^{-c N/T},&T\le N,\\[2mm]
 c e^{-C T/N}\le\Pr(W^{\rm c})\le C e^{-c T/N},&T\ge N .
\end{array}                                                            \tag{1}
$$
In particular at every fixed positive aspect ratio the probability stays bounded away from zero and one as the size grows. No limiting value of the probability is asserted.

**⟨1⟩1.** In a band of width $b$ transverse to a periodic direction of length $a\ge b$ the chosen colour has a circuit along the periodic direction with conditional probability at least $c_0\exp(-C_0 a/b)$ given the exterior. Take $b$ sufficiently large. The assertion holds in both orientations.

> **⟨2⟩1.** Use a strip centred inside the band and $s=\lfloor b/100\rfloor$. Divide the longitudinal circle into $\lfloor a/(7s)\rfloor$ parts with division points at mutual successive distances between $6s$ and $8s$.
>
> **Proof.** Use equal spacing for time, and integer spacing differing by at most one for space. The bounds follow from $a\ge100s$ for large $s$.
>
> **⟨2⟩2.** Require crossings along this strip of width $2s$ from $2s$ before each point to $2s$ after the next, together with transverse crossings of the same width in a longitudinal interval of length $4s$ about each point. These requirements have probability at least $p^{2\lfloor a/(7s)\rfloor}$ for a fixed $p>0$.
>
> **Proof.** These are the boxes of A44.2 step 1 and [A48.2 step 4](charged-heat.md). Each long box fits in an extension to length $12s$ with the proportional buffers in (R). The boxes lift to injective planar charts with room inside the band. Apply A44.1 with the exterior condition and positive association for one colour. The same geometry uses the vertical input when time is the periodic direction.
>
> **⟨2⟩QED.** The transverse crossings meet both adjacent long crossings by planarity. In the periodic cover their union contains a path from a point to its translate. Decompose the projected closed walk into simple cycles. Some cycle has nonzero winding and the band gives zero winding in the transverse direction. This proves step 1.

**⟨1⟩2.** For $T\le N$ the third event has probability at least $c e^{-C N/T}$ and the first event has probability at most $C e^{-cN/T}$.

**Proof.** Use two separated horizontal bands each of width $T/3$ for the lower bound. Ask for the two colours in separate bands and condition successively using step 1. For the upper bound pack disjoint spatial intervals of width $\lfloor T/2\rfloor$, each containing a vertical band. Step 1 gives a fixed positive conditional probability of a red temporal circuit there. Any such circuit has nonzero intersection number with a spatially winding blue cycle, so they cannot coexist. The conditional probability of failing in all bands is bounded by $(1-p_1)^{\lfloor N/\lfloor T/2\rfloor\rfloor}$ for some $p_1>0$.

**⟨1⟩3.** For $T\ge N$ the first event fails with probability at least $c e^{-C T/N}$ and the third fails with probability at most $C e^{-c T/N}$.

**Proof.** A red temporal circuit in a spatial band of width $\lfloor N/2\rfloor$ suffices for the first bound by step 1. For the second, pack $\lfloor T/N\rfloor$ time bands of height $N$. Within each ask for two ordered spatial circuits in separate subbands as in step 2. Success has a uniform positive conditional probability. Apply successive conditioning.

**⟨1⟩QED.** The three events are nested. Steps 2–3 give (1). For a ratio on either side of one, the missing lower bound on the opposite event follows by using a single band of width $\min(N,T)/3$ in the appropriate orientation, or two bands for the third event.

## 2. Which part controls the gap?

**Inputs.** Use the categorical hypotheses of [A48 §2](charged-heat.md), with $\mathcal D>1$ and the same law as §1. Let $L_{z,N}$ be the positive cup sum and $\Lambda_N$ the common top reference. For each nonunit simple $z$ put $\Delta_{z,N}=\Lambda_N-\max\operatorname{spec} L_{z,N}$. For the unit let $\Delta_{1,N}$ denote the first gap.

**Output A96.2.** For all large $N$,
$$
 c/N\le\Delta_{z,N}\le C/N .
$$
For the nonunit charges a sufficient input for both bounds, in place of solving the spectrum, is the conditional supply of ordered circuits in both directions used in §1 together with the heat bound at two fixed short aspect ratios. The neutral upper bound uses a separate test.

**⟨1⟩1.** Each successful ordered pair of parallel circuits in its own band contributes to a bound on the sector trace error.

**Proof.** Use [A48.2 steps 1–3](charged-heat.md). With $b\ge1$ successful bands the graph has at least $b$ nontrivial components of rank one and the same slope. A47.3 bounds the error of the puncture factor by $C\gamma^b$, $0<\gamma<1$, around the vacuum indicator for spatial circuits and around $d_z/\mathcal D$ for temporal ones. At $b=0$ use the uniform bound. Successive conditioning in the bands bounds the mean error by $C e^{-cT/N}$ in the first case or $C e^{-cN/T}$ in the second.

**⟨1⟩2.** These two estimates give the lower and upper nonunit gaps respectively.

**Proof.** For $T\ge N$ the common multiplier in A48.2 (4) is bounded by A44.2 (2), since a spatial red circuit prevents a blue hit. For $z\ne1$, the term $e^{-T\Delta_{z,N}}$ in the trace is at most $C e^{-cT/N}$. Take $T\to\infty$ at fixed $N$. At $T=\epsilon N$ for small fixed $\epsilon>0$ the two mean factors have ratio at least $d_z/2$ for all large sizes. The multiplier cancels. The unit contribution is at least one, so
$$
          d_z/2\le e^{-\epsilon N\Delta_{z,N}/2} Z_{z,N}(\epsilon/2).
$$
Use the fixed-aspect heat bound in A48.2 (2).

**⟨1⟩QED.** Apply step 2 to the finite list. For the unit use [A45.1](path-heat.md) and [A46.2–3](path-excitation.md). The latter keeps two preparations separated after evolution for time proportional to $N$. The winding upper bound by itself would give no such witness.

**Scope.** The probabilities in (1) count unmarked connected sets. They do not refer to an isolated particle emitted at a given point, to the real-time trajectory of a pair or to the probability of reading a given charge. For comparison, a free clock path of length $N$ has a lowest positive energy of order $N^{-2}$ with fixed propagation couplings.
