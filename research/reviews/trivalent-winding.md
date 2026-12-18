# Independent review of A99

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.2 Sol. Reviewed [trivalent-winding.md](../trivalent-winding.md) at SHA-256 `564e81737e0e81253d27e1bc5b76ecb2d84368760eb3507aff70f415102a300b`.*

**Verdict.** A99.1, A99.2 and A99.3 are accepted on this revision as stated, conditional on A94.1 for A99.1 and on A95.2 for A99.2 and A99.3. No numbered step needs repair. Two clarifications are recommended below. I tried to break the separation between the geometric support event, a tagged path and the twist, the sign of the junction configuration, the marked-event (factorial-moment) bound, the covering count and the causal-chain count. No step fails. The study header names no writer and links no review record. The coordinator should add both.

## Findings by step, §3

- **⟨1⟩1.** Accepted. The coefficient of the $P$ at one bond and $J$ at the other is $(-b)(-c)=bc>0$, and the spherical closure of $PJ$ on two strands is $\operatorname{Tr}(PJ)=dx<0$ by A94.1. This is the configuration already named in the final sentence of A94.2, now with the bond coefficients attached. The term $\ell I$ plays no role.
- **⟨1⟩2.** Accepted for a grading valued in an abelian group and conserved at every coupon. The merger $\rho\otimes\rho\to\rho$ gives $2h=h$. Since $\rho$ is self-dual the orientation adds nothing.
- **⟨1⟩QED.** Accepted. A single negative configuration excludes every product-activity measure with positive component fugacity for this term-by-term expansion. The remark that resummation or added labels are left open is correctly kept outside the proof.

## Findings by step, §4, A99.2

- **Inputs.** Accepted. Each $T_i$ changes only height $i$, so the off-diagonal part of $L$ is $\sum_iB_i$. Each $B_i$ is block diagonal over the other heights with blocks of size at most four, so $J_0<\infty$. $L$ is real symmetric after the sign (3) of A95.2.
- **⟨1⟩1.** Accepted. $e^{sV}$ is positive diagonal and every $B_i$ is entrywise nonnegative by A95.2 condition 3, including on its boundary.
- **⟨1⟩2.** Accepted. A history with $n_i$ events at $i\in S$ is counted exactly $\prod_{i\in S}n_i$ times once one event per site of $S$ is marked. Unmarked events at sites of $S$ remain in the resummed $e^{s_jL}$. Hölder with exponents $T/s_j$ gives $\prod_j\|e^{s_jL}\|_{T/s_j}=\operatorname{Tr}(e^{TL})$ because $e^{s_jL}\ge0$. The $m!$ orders of distinct sites times the simplex volume $T^m/m!$ give $T^m$. The same argument holds with $A=C^k$ since only $\|A\|=1$ is used.
- **⟨1⟩3.** Accepted. Only the edge covering is used, so the conclusion holds for vertical segments at arbitrary spatial positions. Two horizontal intervals that meet at a noninteger point both cover the edge containing it.
- **⟨1⟩4.** Accepted. The shift by $k=1,2$ moves every one of the six labels.
- **⟨1⟩QED.** Accepted. On $W$ some set of exactly $\lceil N/2\rceil$ sites all carry events, and the union bound with step 2 gives the binomial factor. The ratio bound $\operatorname{Tr}(C^ke^{TL})\le\|C^k\|\operatorname{Tr}(e^{TL})$ uses positivity of $e^{TL}$.

## Findings by step, §4, A99.3

- **⟨1⟩1.** Accepted. Displacement at least $N$ with increments of size at most two needs at least $\lceil N/2\rceil$ increments.
- **⟨1⟩2.** Accepted. The expected number of increasing $m$-tuples of events with prescribed centres equals the integral over one ordered simplex of $\operatorname{Tr}(e^{s_0L}B_{i_1}\cdots B_{i_m}e^{s_mL})/\operatorname{Tr}(e^{TL})$, with repeated indices allowed. The Hölder bound of A99.2 step 2 gives $(J_0T)^m/m!$.
- **⟨1⟩QED.** Accepted. The probability of existence is at most the expected number of prefixes, summed over at most $5^{m-1}$ lift sequences. For small $N$ several lifts can give the same site, which only overcounts.
- *Clarification.* Closed intervals $[i-1,i+1]$ and $[j-1,j+1]$ meet exactly when $|i-j|\le2$, and a forward path between two events along a vertical segment must sit in both intervals. This justifies the sentence in the output that intersecting support paths are causal chains. The chains are confined to the cut interval and do not wrap the time circle, as the output says.

## Sources

- Jacobsen, Ribault and Saleur, arXiv 2208.14298 v3. §3.3 begins on PDF p. 21. (3.24)–(3.26) are on PDF p. 22 and (3.27)–(3.28) on p. 23. The cluster weight $\sum_s\delta_{s,g^m(s)}$ with $m$ the seam crossings, and the weight $\operatorname{Tr}g$ for a cluster with cross topology, agree with the rank-one statement and the fixed-point condition in §2.
- Morin-Duchesne and Saint-Aubin, arXiv 0812.2925. The decomposition (2) over homology subgroups and $\pi(H)=Z(H)/Z$ are on PDF p. 5. Their introduction says the continuum step of Pinson's computation is not rigorous, which matches the word "proposed".
- Fendley and Krushkal, arXiv 0806.3484. The net expansion with weight the chromatic polynomial of the dual graph is (3.5) on PDF p. 7, prepared on p. 6.
- Lafay, Gainutdinov and Jacobsen, arXiv 2101.00282. §2.1 starts on PDF p. 4 and §2.2 on p. 6. The footnote on p. 6 states that the spin-interface argument does not work on the torus.
- The cross-references to A47 §1 and A48 §2 in §1 are prose context. I did not recheck them.

## Diagnostic

On rings of $N=4,5,6$ with $a,b,c$ strictly inside (2), I rebuilt $L$ from the HJ10 table in floating point. The rephased off-diagonal entries are nonnegative, $L$ is symmetric, $C$ commutes with $L$ and the twisted ratio lies below $(J_0T)^N$ at small $T$. This is a sanity check only and was not used in the verdict.

## Scope of acceptance

A99.1 is accepted for every $b,c>0$ and the ordinary spherical closure of two bond coupons. A99.2 is accepted on closed rings of every length $N\ge4$, for the full boundary of (2), for any graph of event supports and vertical segments, and for the twists $C,C^2$. A99.3 is accepted for time-ordered chains inside one cut interval of the ordinary trace. Nothing is rejected. The study's limits stand. There is no lower bound, no identification of the height twist with any of the twelve double charges, no control at fixed $T/N$, and no random-cluster comparison. The prose of §§1–2 contains no claim beyond the cited sources.
