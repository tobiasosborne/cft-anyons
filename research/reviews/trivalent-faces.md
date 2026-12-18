# Independent review of A94

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [trivalent-faces.md](../trivalent-faces.md) at SHA-256 `245f6a292919f0458285ec29fd6ac1c748d7b22613d84d1d3e0b919c02c5ca88`.*

**Verdict.** A94.1 is accepted as stated. A94.2 is accepted, conditional on A24.1 and A24.5, with one clarification on the extension of A24.5 step 6 from cups to general bonds. Its final sentence is accepted only in the reading given below. No numbered step needs repair. I tested the quarter-turn signs and normalisations against the HJ10 table, the gauge dependence of the trace formula and the reduction of the strip test to one bond. No step fails.

## Sources

The HJ10 associator table is the one in [the exact script](../../scripts/haagerup_overlap.py). I reran its pentagon check, which passes on all 46,494 entries, and its orthogonality check. With all outer labels $\rho$ it gives $F_{**}=1/d$, $F_{*j}=F_{j*}=1/\sqrt d>0$ and $F_{ij}=X_{i+j}$, as in §1 ⟨1⟩1. I checked Huang, Lin, Ohmori, Tachikawa and Tezuka in the archived copy. Equations (4)–(5) on p. 2 give the projector as the outer product of a column of $F^{a_{i-1}\rho\rho}_{a_{i+1}}$ and $H=-\sum_iP^{(i)}_\rho$, and their evidence for criticality is numerical. I did not check the cited pages of Huang and Lin or of Morrison, Peters and Snyder. The table itself is verified by the pentagon, so those citations affect attribution only.

## Findings by step, §1

- **⟨1⟩1.** Accepted. $dF_{**}=1$ is the zigzag for the real standard cup, so the Frobenius–Schur sign is $+1$ and the same cup serves at both ends. The matrix is symmetric, and orthogonality reduces at the unit row to $d^{-2}+3d^{-1}=1$, which is $d^2=3d+1$.
- **⟨1⟩2.** Accepted. One finds $L_i=\sqrt d\,F_{i*}e^L_i$ and $M_j=\sqrt d\,F_{*j}e^R_j$, so $\operatorname{Tr}(L_i^*M_j)=d^2F_{i*}F_{*j}F_{ij}=\sqrt{d_id_j}F_{ij}$. The product $F_{i*}F_{ij}$ is unchanged by a sign change of the left vertex basis at $i$, and likewise for columns. The trace is therefore independent of the real vertex gauge once the cup $R$ is fixed, and the sign of $R$ cancels in $S$. This answers the question of rotation signs. With $\rho$ self-dual and $S^2=1$ the two senses of the quarter turn agree.
- **⟨1⟩3.** Accepted. The coefficient of $P_i$ in $S(P_j)$ is $\sqrt{d_j/d_i}F_{ij}$, which gives (1). $S^2=1$ is $F^2=1$.
- **⟨1⟩QED.** Accepted. In the coordinates $(P_*,P_0,P_1,P_2)$ the elements are $I=(1,1,1,1)$, $U=(d,0,0,0)$, $P=(0,1,0,0)$, $J=(1,x,y,z)$, independent since $y\ne z$. Using $x+y+z=-1/d$ one gets $S(I)=(1/d+3)P_*=U$, consistent with A24.1. $\operatorname{Tr}(PJ)=dx=-(7+\sqrt{13})/6$.

## Findings by step, §2

- **⟨1⟩1.** Accepted. $S(T)=\ell U+aI-bJ-cP$ has coefficient $C_i$ on $P_i$ for $i=0,1,2$.
- **⟨1⟩2.** Accepted with a clarification. The middle bond is A24.1 with $X=\rho\otimes\rho^{m-1}$ and factor $d_B=d^{m-1}$. *Clarification.* A24.5 step 6 is written for cups. For a general bond the needed identity is the naturality $(f\otimes1)R_V=(1\otimes f^\vee)R_W$ together with $f^\vee=S^2(f)=f$ for every $f\in\operatorname{End}(\rho^2)$, which holds here by §1 ⟨1⟩3. Self-adjointness of $T$ then makes the two turned terms adjoint with zero $Q,Q$ block, as in A24.5 step 6. The scalar part $\ell$ turns into a multiple of the vacuum projection and also has zero $Q,Q$ block.
- **⟨1⟩QED.** Accepted. Condition 2 of A24.5 reduces to $C_i\ge0$, and A24.5 gives the equivalences for every $m$ and the small-time necessity at one $m$. For $T=P$ one has $b=-1$, $a=c=0$ and $C_0=x<0$. The last sentence of the output is accepted in the following reading only. The closed diagram $\operatorname{Tr}(PJ)$ built from two junction pairs of opposite orientation evaluates negatively, so the evaluation of closed junction diagrams is not nonnegative. No statement about a statistical model follows from it, as the Scope says.

## Diagnostic

[tests/test_trivalent_faces.py](../../tests/test_trivalent_faces.py) passes, with three tests in exact arithmetic. Independently in floating point I checked $S^2=1$, $dx=-(7+\sqrt{13})/6$ and, at $m=1$, that $S(e^{tT})\ge0$ on a grid of $t\in(0,10]$ holds exactly when all $C_i\ge0$, for 3,000 random $(\ell,a,b,c)$. These checks are diagnostics only. Wider strips were not computed.

## Scope of acceptance

A94.1 is accepted for $\mathcal H_3$ with the real HJ10 associator and the real standard cup on $\rho$. A94.2 is accepted for all $m\ge1$ and all real $(\ell,a,b,c)$, conditional on A24.1 and A24.5 and with the clarification above. Nothing is rejected. Positivity of the turned strip does not give nonnegative height entries, which is the subject of A95.
