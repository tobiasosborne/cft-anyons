# Independent review of A93

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [endpoint-crossings.md](../endpoint-crossings.md) at SHA-256 `064ff2ed2ac688655eb7c6bb9092df8b613d8b2479d8dedc3bd461fa352e68e5`.*

**Verdict.** A93.1 and A93.2 are accepted on this revision as stated, conditional on the cited statements of Duminil-Copin, Li and Manolescu (DCLM) and on the explicit reading of the three-argument event in (5.4). I find that reading correct. No numbered step needs repair. A93 therefore supplies A44 (R) for $1<d\le2$, including $d=2$, from numbered external statements. It does not give an independent proof of those statements. DCLM Proposition 5.3 is derived in the paper from Propositions 5.4–5.5 by reference to §3.2.2, and §3.2.3 only sketches the proofs of the analogous Propositions 3.6–3.7.

## Sources

I checked the cached DCLM copy at the cited pages.

- **(5.4), pp. 55–56.** Proposition 5.3 gives $\delta>0$, $a\ge3$, $b>3a$ and $n_0$, uniform in $\epsilon\in(0,\pi)$ and $n\ge n_0$, and one boundary law $\xi$ on $R(bn;bn/\epsilon)$ for all six bounds. The first line reads $\phi^\xi(C_h(3an,bn;bn/\epsilon))\ge1-\delta/2$ and the same for $C_h^*$. The second line is $\phi^\xi(C_v(an;2n/\epsilon))\ge\delta$ with its dual.
- **Notation, p. 24 and pp. 25–26.** On p. 24 crossing events carry two or four arguments. The three-argument event of §3.2.1 is the circuit $C(m_1,m_2;n)$ in $R(m_2;n)$ surrounding the base segment between $x_{-m_1,0}$ and $x_{m_1,0}$, with footnote 1 forbidding a crossing of that segment. Condition (3.1) of Lemma 3.4 has exactly the shape of (5.4) with $C$ and $C^*$ in the first and third lines.
- **Further support for the reading.** The text after (5.4) says Propositions 5.4–5.5 imply Proposition 5.3 as in §3.2.2. There (3.5)–(3.7) transport circuits, and (5.5) writes the transported circuit event of (3.6) as the three-argument $C_h(\rho_{\rm in}n,(\rho_{\rm out}+\lambda/\epsilon)n;\lambda n/\epsilon)$. So §5 uses three-argument $C_h$ for the circuit $C$ throughout. The study could cite (5.5) as well.
- **Lemma 3.4, pp. 26–27.** The exploration of the outermost dual circuit and the comparison $\phi^\xi(C^*\cap C_v)\le\phi^0_{\Lambda(bn)}(C_v)$ are as the study uses them.
- **Proposition 5.1, p. 54.** $\phi^\xi_{R(2c;2d/\epsilon)}(C_v(2a;2b/\epsilon))\to\phi^\xi_{Q,R}(C_v(a;b))$ with $R=[-c,c]\times[-d,d]$, at quantum rates $\lambda=2\lambda_0$, $\mu=2\mu_0$. At $q=4$, $\lambda_0=1/(2\pi)$ and $\mu_0=2/\pi$, so $(\lambda',\mu')=(1/\pi,4/\pi)$, as the study states. In general $\mu_0/\lambda_0=q$.
- **Theorem 1.5, p. 8.** For $q\in[1,4]$, $\mu/\lambda=q$ and every $\rho>0$, the free law on $[-(\rho+1)n,(\rho+1)n]\times[-2n,2n]$ gives the horizontal crossing of $[-\rho n,\rho n]\times[-n,n]$ probability at least $c(\rho)$ for all $n\ge1$. The horizontal axis is space and the vertical axis is time.

## Findings by step, §1

- **⟨1⟩1 ⟨2⟩1.** Accepted. Inclusion–exclusion gives probability at least $\delta-\delta/2$. A vertical crossing of $R(an;2n/\epsilon)$ meets the base line at a track index in $[-an,an]$, inside the protected segment of half-width $3an$. It is connected and cannot cross the dual circuit, so it lies inside it.
- **⟨1⟩1 ⟨2⟩2.** Accepted. Conditional on the outermost dual circuit $\gamma$ the interior law is free on $\mathrm{Int}(\gamma)\subseteq R(bn;bn/\epsilon)$, whatever $\xi$ is. Free domain monotonicity for the increasing event gives the bound, and summing over $\gamma$ handles random $\xi$. The different horizontal and vertical track scales play no role.
- **⟨1⟩2.** Accepted. With $A_0>a/2+1$ and $B_0>\max(b/2+1,A_0+1)$ the event $C_v(an;2n/\epsilon)$ implies $C_v(2A_0n;2n/\epsilon)$, since both require the same terminal horizontal tracks. $R(bn;bn/\epsilon)\subseteq R(2B_0n;2B_0n/\epsilon)$ gives the free comparison. (5.2) with $(a,b,c,d)=(A_0n,n,B_0n,B_0n)$ and $\epsilon\to0$ through reciprocals of integers gives the quantum bound $\delta/2$ at fixed integer $n\ge n_0$.
- **⟨1⟩QED.** Accepted. Under $t'=t/(d\lambda')$ the rates $(1/d,d)$ become $(\lambda',d^2\lambda')=(\lambda',\mu')$, and the component weight is unchanged. A vertical crossing of the taller rectangle contains a subpath crossing $[-An,An]\times[-n,n]$ in the same horizontal range. The ratio $m/n$ tends to $1/(d\lambda')$, so fixed $A,B$ contain the rescaled rectangles.

## Findings by step, §2

- **⟨1⟩1.** Accepted. Choose $\eta$ below half the smallest margin divided by $L$ so that the window for $\rho k$ has width larger than $k$. Then a fixed integer $\rho$ places $\rho k$ strictly inside it for all large $L$. The DCLM free box then lies in the padded box, Theorem 1.5 applies at the rates $(1/d,d)$ directly with integer endpoints, and the first and last crossings of the two vertical sides bound a subpath crossing the required rectangle.
- **⟨1⟩2 ⟨2⟩1.** Accepted. Tests centred at times $jn$ for $0\le j\le\lceil T/n\rceil$ cover $[-n,T+2n]$. Adjacent ones overlap in $[-An,An]\times[jn,(j+1)n]$, a horizontal shape of fixed aspect $2A$ in units of $n$, with margin $n$ inside the outer square since $B>A+1$.
- **⟨1⟩2 ⟨2⟩2.** Accepted. All events are increasing for one colour under the common free law of the padded box, so A44.1 and free domain comparison give each its individual bound, and positive association gives the product of a bounded number of them. In each overlap band the horizontal path and the two vertical paths cross the band in transverse directions inside the same rectangle, so they meet. The union is connected, lies in the strip and runs from below time $0$ to above time $T$. The portion of a path between its last visit to time $0$ before first reaching time $T$ is a crossing that uses only connections inside the required box, as (R) demands.
- **⟨1⟩QED.** Accepted. At $(\lambda,\mu)=(1/d,d)$ the dual rates are the same pair, as A44 (R) already notes, so either colour may be primal.

## Diagnostic

No numerical checks were run.

## Scope of acceptance

A93.1 and A93.2 are accepted for $1<d\le2$, that is $1<q\le4$, for all fixed shapes with fixed positive proportional padding, horizontal or vertical, for either colour. The acceptance is conditional on DCLM Proposition 5.3 with (5.4) read as circuit events, Proposition 5.1 (5.2), Lemma 3.4 and Theorem 1.5. Nothing is rejected. As the study says, A93 provides neither a finite height truncation for the diagram input at $d=2$ nor a stress tensor there. Downstream results that assume (R) at $d=2$ may cite A93 for it, subject to the same reading.
