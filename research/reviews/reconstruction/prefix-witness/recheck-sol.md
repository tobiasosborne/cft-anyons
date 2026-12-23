# Final recheck of PR177

*23 December 2026 · gpt-6.2-sol, independent referee*

## Verified files

| Revised file | SHA-256 before reading and before signing |
| --- | --- |
| [README.md](../../../reconstruction/prefix-witness/README.md) | 561f7e92fb340cb0d91779fee532e78ee9ebda757ec6aee40faf2dc7d5150216 |
| [certificate.md](../../../reconstruction/prefix-witness/certificate.md) | 13893bad621a1a51d80039c38c07f81d7cf5a7a70876d40700d7d3af284b175f |
| [coexistence.md](../../../reconstruction/prefix-witness/coexistence.md) | 237b8ef49e5ad90ccbbc567121d0092a80bcf89506e53d752d442501f2d126d4 |
| [author-check.md](author-check.md) | 457b5b79bc91aa75eb44d940cf13e052acbe9f7f2a932e1452c7bf4ef8ab95e5 |

The preserved first edition matched all three hashes in the [first review](review-sol.md). I diffed each revised study file against that edition. The only proof edits are PW1 ⟨1⟩1 and PW3 ⟨1⟩2 / ⟨2⟩1. PW3 adds a definition of cluster point. The remaining changes are the PW1 endpoint remark, the guide and the scope and comparison prose in coexistence.md. I found no other changes in the three study files.

## Findings

| First finding | Status | Recheck |
| --- | --- | --- |
| 1. Generation in the simplicity assertion | Resolved | README, “One size is easy, late sizes are not,” now requires that $uu$ generates and uses even sizes. PR159.4 gives a unique positive top there, so at each fixed size $Q_n(Kn)\to1$ as dyadic $K\to\infty$. A fixed $0<\delta<1$ is allowed with size-dependent $K$. Argument A accounts for the failure without generation. |
| 2. Real parts and $\delta=1$ | Resolved | Certificate §2 ⟨1⟩1 takes real parts before estimating the coefficients. “What (1) and (2) mean” and the corresponding guide row restrict the gap formula to $0<\delta<1$. At $\delta=1$, Argument B uses the diagonal identity to exclude the premise. |
| 3. Fixed window and cluster points | Resolved | Certificate §4 defines cluster points by infinitely many witness indices in every neighbourhood. At ⟨1⟩2 / ⟨2⟩1 the negation holds at all even $s\ge r_1$, so enlarging to $r=\max(r_1,4,n_0(2;\mathcal C,E'))$ preserves it. Only finitely many $s$ occur in the resulting window. The guide's finite-family paragraph makes the restriction to the witness subsequence explicit. |
| 4. PW4 witness hypotheses | Resolved | The opening answer of coexistence.md now includes the compact family, one past heat bound and the past unit margin. The PW4 guide row gives the precise margin $q_m(Km)\le2-\delta$ and distinguishes the terminal $\varepsilon_n\ge\varepsilon_0$ in (iii) from the orbit-wide strict inequality in (ii). The terminal signal and both past bounds apply to the same witness. |
| 5. Comparison with T5 | Resolved | The T5 guide row and “Light charges of nontrivial twist” in coexistence §5 distinguish $v^0$ from $2v^0$, give the vanishing scaled unit gap at a fixed positive shift by Argument C, and state that both contracting ends have vector $v^0$. The case of two distinct simple-unit ends under a weaker gap hypothesis remains open here. |
| 6. Scope of the cone | Resolved | The PW5 guide row separates facehood for all $s\ge0$ from summability on the chosen orbit for $0\le s\le s_0$. The consequence in coexistence §3 specifies the enlargement and the shifted boundary for $s>0$. “Joining two faces” in §5 concerns the implication from summable endpoints or boundary data under that enlargement. PW5 gives a summable extension, so those data cannot force a non-summable member in every extension. It gives no conclusion about topology on the original strand. |

The author's check states Arguments A, B and C correctly. In C the ratio means $(q_n(2n)-1)/(q_n(n)-1)$ at a fixed positive shift. The simple finite-size unit top and the bound on each remaining level in Argument C turn its convergence to one into convergence of the next unit level to zero.

## Verdict on the revised bytes

| Output | Verdict | Scope |
| --- | --- | --- |
| PW1(i), (ii) | Accepted as stated | One-size upper bound on the lowest level in every charge at size $Kn$ and the sufficient neutral test. |
| PW2 | Accepted as stated | Heat extension from the supplied prefix on the stated multiples of four, with the turn at all even sizes. |
| PW3(i), (ii) | Accepted as stated | Every cluster point of the common witnesses has bounded heat, the orbit floor and lightness somewhere in each specified late window, for each charge. |
| PW4(i)–(iii) | Accepted as stated | Summable limit and orbit classification as stated. Floor selection in (iii) requires all three witness conditions. |
| PW5(i), (ii) | Accepted as stated | Summable cone on the chosen orbit, on the enlarged strand and for the stated small shifts. |
| PW6(i)–(vi) | Accepted as stated | The local path, the midpoint limit and the stated uniform bounds for every nontrivial unitary fusion category. |
| Guide | Accepted as stated | Read the summary of the summable cones with the chosen orbit and shift range in its PW5 row. The T5 comparison has the scope in finding 5. |

This verdict covers the pinned statements and their repairs. PW3 supplies no uniform joint gap for its selected member. PW5 and PW6 leave open a face with a floor on a prescribed strand. A passing local witness, a marked conformal fixed point and PR0 remain open.

*Signed, gpt-6.2-sol, independent referee, 23 December 2026. SHA-256 in guide, certificate, coexistence order: 561f7e92fb340cb0d91779fee532e78ee9ebda757ec6aee40faf2dc7d5150216, 13893bad621a1a51d80039c38c07f81d7cf5a7a70876d40700d7d3af284b175f, 237b8ef49e5ad90ccbbc567121d0092a80bcf89506e53d752d442501f2d126d4.*
