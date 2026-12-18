# Independent review of A104

*Signed by Claude Opus 5.5 (dispatch `claude-opus-5-5`), 18 December 2026. Writer GPT-6.3 Astra. Reviewed [vertex-transfer.md](../vertex-transfer.md) at SHA-256 `309c44f07276a1a91b809cd040ca1b730a2de1078e43d637a15739666e64ec62`.*

**Verdict.** A104.1 and A104.2 are accepted on this revision as stated. No numbered step fails. One step, A104.1 ⟨1⟩1, cites a longer route than it needs, and I record a self-contained Lamport check of it below. I tried to break the order of the closed product, the placement of the auxiliary strand in the open row, the conjugation invariance in a charged puncture, the reordering in ⟨2⟩QED, the derivative at the wrapped bond and the alternating list in (3). Each survived.

## Conventions checked

"Products act from the right" means that the rightmost factor acts first. With this reading $t(a)$ first applies $W_N(a-\xi_N)$ to site $N$ and the auxiliary input at position $N+1$, and the auxiliary strand leaves at output position $1$. Every check below uses this reading. Since $XY$ and $YX$ are the same object $Y^{N+1}$, $t(a)$ is an endomorphism and the closure $\mathcal B_Y$ of A52.1 step 2 ⟨2⟩1 applies verbatim. *Clarification.* The study could state the reading in words.

## Findings by step, A104.1

- **⟨1⟩1.** Accepted. The cited transpose route through L6 is correct but heavier than needed. The direct route in the second sentence is complete, and I verify it in Lamport form below. Conjugation invariance needs naturality of $e^z$ on $\operatorname{End}(c)$ and cyclicity of the left partial trace over $c$, both available from A1 (T) and (P).
- **⟨1⟩2 / ⟨2⟩1.** Accepted. With $t=b-a$ and $v=a-\xi_i$ the two sides are exactly the two sides of the A101.2 braid equation.
- **⟨1⟩2 / ⟨2⟩QED.** Accepted. Write $A_j=W_j(a-\xi_j)$ and $B_j=W_{j+1}(b-\xi_j)$ on the word of length $N+2$, so $t(a,b)=B_1\cdots B_NA_1\cdots A_N$. The factor $B_j$ fails to commute with $A_k$ only for $k\in\{j,j+1,j+2\}$. Moving $B_N$, then $B_{N-1}$, and so on, to the right past the $A_k$ with $k<j$ gives $t(a,b)=(B_1A_1)(B_2A_2)\cdots(B_NA_N)$. Passing $W(b-a)$ from output positions $1,2$ through each pair in turn by ⟨2⟩1 ends with $W(b-a)$ on input positions $N+1,N+2$, and the result regroups into $t(b,a)$ by the same commutations. This is (2).
- **⟨1⟩QED.** Accepted. Inversion gives $W(b-a)^{-1}=W(a-b)$ wherever both are regular, so (2) is a conjugation of the auxiliary pair and ⟨1⟩1 removes it. Meromorphic continuation covers the remaining points.

**Lamport check of ⟨1⟩1.** Inputs as in A104 §1, with $t_1:Xc_1\to c_1X$, $t_2:Xc_2\to c_2X$ and $t=(1_{c_1}\otimes t_2)(t_1\otimes1_{c_2})$.

⟨1⟩1. $\mathcal B_{c_1c_2}=\operatorname{ptr}^L_{c_2}\circ\operatorname{ptr}^L_{c_1}$ on maps $c_1c_2a\to c_1c_2X$.
**Proof.** The nested cup $R_{c_1c_2}=(1_{\bar c_2}\otimes R_{c_1}\otimes1_{c_2})R_{c_2}$ of A1 §1 closes $c_1$ inside $c_2$.

⟨1⟩2. $e^*_{c_1c_2}=(e^*_{c_1}\otimes1_{c_2})(1_{c_1}\otimes e^*_{c_2})$.
**Proof.** Multiplicativity of the half-braiding in A1 §1 and unitarity.

⟨1⟩3. $\operatorname{ptr}^L_{c_1}\big(t(k\otimes1_{c_1c_2})e^*_{c_1c_2}\big)=t_2\big((\mathcal B_{c_1}(t_1)k)\otimes1_{c_2}\big)e^*_{c_2}$.
**Proof.** By ⟨1⟩2 the factor $1_{c_1}\otimes e^*_{c_2}$ acts first and is the identity on $c_1$, and $1_{c_1}\otimes t_2$ acts last and is the identity on $c_1$. Both leave the partial trace over $c_1$ by its definition in A1 (P). What remains inside is $t_1(k\otimes1_{c_1})e^*_{c_1}$ tensored with $1_{c_2}$.

⟨1⟩4. QED. Apply $\operatorname{ptr}^L_{c_2}$ to ⟨1⟩3 and use ⟨1⟩1. The result is $\mathcal B_{c_2}(t_2)\mathcal B_{c_1}(t_1)k$. With $c_1=c_2=Y$, $t_1=t(a)$ and $t_2=t(b)$ this is $R(b)R(a)k$.

## Findings by step, A104.2

- **⟨1⟩1.** Accepted. For $t=1$ the closure is $(g\otimes1_Y)(1_{\bar Y}\otimes e_Y^*)(R_Y\otimes1_a)$ with $g$ as in A1 §1. A1 §3 step 4 gives $(e_{\bar Y}\otimes1_Y)(1_a\otimes R_Y)=(1_{\bar Y}\otimes e_Y^{-1})(R_Y\otimes1_a)$, so the closure is $L_Y$. A bond $T$ on the first $N$ inputs gives $\mathcal B(t(T\otimes1_Y))=\mathcal B(t)T$, and a bond on the last $N$ outputs gives $\mathcal B((1_Y\otimes T)t)=T\mathcal B(t)$.
- **⟨1⟩2.** Accepted. At $\xi=0$ every factor is the identity at $a=0$, so $R'(0)$ is the sum of single-factor derivatives. For $j<N$ positions $j,j+1$ lie in the first $N$ inputs. For $j=N$ positions $N,N+1$ are output sites $N-1,N$, and $W'_{N-1}U^{-1}=U^{-1}W'_N$ is the A2 translate, including the wrapped bond. Differentiating $R(a)R(b)=R(b)R(a)$ at $a=0$ gives the commutation of $R(0)^{-1}R'(0)$ with every $R(b)$.
- **⟨1⟩3.** Accepted. At argument $t$ the surviving odd factors sit on input pairs $(1,2),\ldots,(N-1,N)$. At argument $0$ the surviving even factors sit on positions $(2,3),\ldots,(N,N+1)$, which are output sites $(1,2),\ldots,(N-1,N)$. Hence $R(0)=B_o(-t)U^{-1}=U^{-1}B_e(-t)$ with $U^{-1}W_jU=W_{j+1}$ indices taken cyclically.
- **⟨1⟩QED.** Accepted. $R(0)^{-1}R(t)=B_e(t)UU^{-1}B_o(t)$ by inversion on disjoint pairs.

## Diagnostics

The fine Yang–Baxter equation and the cell equation of A101.2 were checked numerically in a generic Temperley–Lieb representation with loop value above two (residual below $10^{-14}$). I did not build an annular puncture numerically. The verdict rests on the hand checks above.

## Scope of acceptance

A104.1 is accepted for any object $Y$ of a unitary fusion category, any simple central puncture, any fixed list $\xi$ and any meromorphic $W$ with inversion and the spectral braid equation. Regularity is not used in A104.1. A104.2 is accepted for even $N\ge6$, in every such puncture. The Hamiltonian commutes with the homogeneous family, and the checkerboard $B_e(t)B_o(t)$ commutes with the family at its own alternating list. Nothing is rejected. As the study says, no commutation between the Hamiltonian and the checkerboard, or between checkerboards at different $t$, follows. No positivity, critical point or spectral statement is claimed or accepted.
