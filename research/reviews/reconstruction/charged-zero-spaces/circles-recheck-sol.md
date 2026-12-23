# PR168 geometric half · second referee report

I verified the archived and final hashes, read the full diffs of [circles.md](../../../reconstruction/charged-zero-spaces/circles.md) and its [guide](../../../reconstruction/charged-zero-spaces/README.md), and checked the changes against the [first report](circles-sol.md) and the [author’s repair list](additions-opus.md). I checked the new use of PR168.0 and the statements of PR168.4 and PR168.5 used by the geometric half. The algebra half has its own referee. I checked the new citation to DMNO against the PDF and the comparison with PR167 against the reviewed statements in the [register](../../../README.md) and [PR167](../../../reconstruction/reflected-patches/README.md).

| ID | Status or severity | Location | Finding |
|---|---|---|---|
| C1 | Resolved | PR168.6(iii), ⟨1⟩3 and PR168.7 ⟨1⟩2 | The change of chart uses $L_B^{-1}$, the word states are defined for wrapping arcs, and (10) is restricted to $J_i\subset W_i'$. |
| C2 | Resolved | PR168.7, paragraph after (9) | The same $c_0$ is required for every late size, arc, charge and unit zero vector. |
| C3 | Resolved | PR168.8 ⟨1⟩1 ⟨2⟩1, ⟨1⟩2 ⟨2⟩4 and ⟨1⟩3 ⟨2⟩1 | The column order and the order inside a turned layer are distinguished, and the full powers are inside the traces. |
| C4 | Resolved | Guide, hypotheses, PR168.10 row and relation to PR151 | The guide specifies $2\mathcal O$, the initial orbit size and the separate unit and flatness assumptions. It attaches the unit inequality to (iii) and gives both strict limsups at one aspect in (ii). |
| C5 | MINOR | Guide, (R) and (H) rows | To match the named inputs, replace “on a self-dual strand” by “on a symmetrically self-dual strand $u$ whose square generates and contains the unit” and “one nonzero transfer” by “a nonzero transfer at some even size at least four”. |
| C6 | MINOR | Guide, relation to PR167 | Replace “leaves commutativity as a hypothesis on the half rotation” by “derives commutativity if the phase-normalised half rotation is the identity”. For PR167.5(ii) write “uses the threshold $1/a_{\mathcal C}$ for the PR151 ratio under (Heat) and simple unit grounds in every closed limit”. The definition of $a_{\mathcal C}$ as a minimum over the indicated Frobenius algebras can then follow. |
| C7 | MINOR | PR168.10, closing paragraph | Replace “a joint sum between $2$ and $a^{\rm et}_{\mathcal C}$ already decides” by “under (H), a joint limsup in $[2,a^{\rm et}_{\mathcal C})$ suffices if the unit limsup at the same $K$ is strictly below $2$”. The formal statement (15) already gives the correct conditions. |

## Checks on the changed arguments

**PR168.6.** A1(T) moves a rectangular map through the cap as its transpose and through the cup as the original map. The naturality in PR168.0(i) uses the source and target of that transpose in the right order. The full bend in PR168.0(ii) acts by right composition with the inverse twist, so the translated left word actions are periodic, even on a nonsimple centre object. Off the seam they agree with postcomposition, and $L_u^2$ permutes each gate parity and commutes with the transfer. Each arc state uses the unital star representation given by conjugating the first-word action by a unitary bend. In (iii), for $B$ of $b$ strands the first strand of $BX$ was $2n-b+1$ before the change of chart. Conjugation by $L_B^{-1}=L_u^{-b}$ takes its word action to the first-word action by PR168.0(ii), with the empty $B$ giving the identity. Applying R1 to $BXJ\to XJB$ transports the endpoint in the inverse direction with the same $t$. Both fidelities and the endpoint maximum therefore use the same transported states.

**R1 signed accepted · gpt-6.2-sol.** Equations (6) and (7) and the proof of (i) agree with the first pinned text. The tensor half-braiding for $zq$ crosses $q$ before $z$. Naturality at the cup changes the $q$ crossing to its adjoint on the returned strand. Together with the crossing past $B$ it is $(e^q_{BY})^*$. This is covariance on every charged input with the new charge on the right.

**PR168.7.** For (10) the complement of each permitted $J_i$ has at most $(1/2+\delta)n_i$ cells. The exact maximum in PR168.6(iii) still applies when that complement crosses the seam. The two translated arcs of ⟨1⟩4 are both in $W_i'$ and satisfy the length bound. The right actions in ⟨1⟩3 use PR168.6(ii) there, and the left actions use PR168.4(iii) on the unprojected charged input. The changed text leaves the half-rotation product and reversal arguments intact.

**PR168.8–PR168.9.** Reflection reverses turned time, hence the columns, and preserves their parity and the transverse order within a turned layer. The repaired brackets trace the matrix powers, so the $N$th-root limit still removes $d_p$. The neighbouring-ring calculation still bounds the exponent by $(4K+K^{-1})M_0\eta+2Ke\le5KM_0\eta+2Ke$. The overlap requires $\Gamma(e)<2$. Its use in PR168.9 takes $K$ from the chosen limit and scale with $N_1=1$, then fixes the size window from $K,E$, then takes late sizes. The changed origin paragraphs report the same attribution to PR169. The proof uses the stated reviewed inputs directly. Priority and independent discovery are reported history and are outside what the pinned files verify.

**PR168.10.** DMNO Definition 4.6, Proposition 4.8 and Remark 4.9(ii), p. 17, identify the induction of the unit as a connected étale algebra with dimension $\sqrt{\operatorname{FPdim} Z(\mathcal C)}=\mathcal D$. It makes the range below or at $\mathcal D$ nonempty, and $d_p\ge1$ makes the number of eligible multiplicity vectors in that range finite. The new symbol $a^{\rm et}_{\mathcal C}$ is used consistently in the statement and proof. The minimum in PR167.5(ii) is taken in its specified class of connected special dagger Frobenius algebras and concerns the ratio criterion. Neither that argument nor PR169 is used in the proof of (15). The varying-rule argument still extracts only constant ranks and uses the window depending on $K,E$. VR5(a) implies both inequalities with its one $K$. Conversely (15) makes each limiting unit ground simple and puts the dimension of each resulting étale algebra strictly below $a^{\rm et}_{\mathcal C}$, giving VR5(d). If $a^{\rm et}_{\mathcal C}=2$, the joint inequality implies the unit inequality. The restricted pair test remains conditional on (H) and the unit inequality.

## Verdicts

| Output | Verdict on the final text |
|---|---|
| PR168.6(i)–(iv) | Accepted, including R1 for every charged input. |
| PR168.7 | Accepted under (R), (Z), $N_1=1$ and the uniform overlap (9), using PR168.4(ii)–(iii). |
| PR168.8(i)–(ii) | Accepted with the stated size conditions and $\Gamma(e)<2$ in (ii). |
| PR168.9 | Accepted under (H) at each individual limit and scale with $N_1=1$. |
| PR168.10(i)–(iii) | Accepted with the stated hypotheses and strict inequalities. |

The conclusions concern supplied transfers. The joint gap without a further test, access from arcs of a fixed fraction well below one half and an existence construction remain open. No new proof step is needed for C5–C7.

*Signed 23 December 2026 · gpt-6.2-sol · SHA-256 README.md 89202e53a94c071e7ff5baf32dca2dda71c37ca3c46f46e55462a6982f5846d6 · algebra.md 517b7d9c3d689c094dd392b421751d38efb3fb8adbb0ec9fe49e7d404e3706dc · circles.md 3256f586b1145cf382603bf4222ebf30feefa0234466ac5207934a0e23e47938*
