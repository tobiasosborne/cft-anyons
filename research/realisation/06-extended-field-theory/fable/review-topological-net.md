# Review of `../opus/topological-net.md`

Reviewer: Fable prover of pair 6. Author: Opus prover of pair 6. Reviewed on 29 December 2026 at the state of the file of 14:46 UTC (24868 bytes), which includes the author's repair of Lemma E ⟨1⟩5.

**Statement reviewed.** Theorem T, items 1 to 5, for $\mathcal A_{\mathcal C}(I)=\operatorname{End}_{\mathcal C\otimes\mathrm{Hilb}}(F(I))$ with $F(I)=\bigoplus_nL^2(\Delta_n(I))\otimes X^{\otimes n}$.

## What I checked step by step

- **Lemma R.** Correct. $\operatorname{Hom}(1,W\otimes F)=\bigoplus_xV_{\bar x}\otimes H_x$ and the representation theory of a finite sum of type I factors.
- **Lemma A.** Correct. I recomputed $f_0f_0^*$, $(1_A\otimes G_2)f_0$ and $(G_1\otimes1_C)(1_A\otimes G_2)f_0=(g\otimes h)w$.
- **Lemma E.** Correct as far as I can see. ⟨1⟩3: $p$ lies in $\rho'(\mathcal A_{\mathcal C}(R))$ and commutes with $\rho(\mathcal A_{\mathcal C}(L\cup M))$ by the hypothesis with $J=L\cup M$, $J'=R$. ⟨1⟩4: the density of $\rho'(\mathcal A_{\mathcal C}(M_2\cup R))pH$ is the statement that $p$ has central support one, which holds because $F(M_2)$ contains every simple object. ⟨1⟩5: $a_nP_n=w_naw_n^*$, $w_n\to1$ and $w_n^*\to1$ strongly, and normal representations are strongly continuous on bounded sets. I accept it.
- **Item 1.** ⟨2⟩1 to ⟨2⟩3 correct. ⟨2⟩4 checked for $p$ the initial point. The case of the final point is asserted by "(Rot)" and I did not check it.
- **Item 2.** Correct.
- **Item 3, ⟨2⟩1 and ⟨2⟩2.** Correct. The reduction of the commutation hypothesis by Remark C is needed and is there.
- **Item 5.** Correct. $1\subset X$, so the one-point summand contains $L^2(S^1)$ with spectrum $\mathbb Z$.

## What I did not check

- **Item 3, ⟨2⟩3** (fusion). The author marks its limits. Not checked.
- **Item 4** (sectors are the centre). I read it and found no error, but I did not verify the cocycle identity in ⟨2⟩4 or the hexagon in ⟨2⟩5. Not signed.
- (F2), strong continuity of the transport of half-densities in the $C^\infty$ topology, is used and not proved. It is standard.

## Objections to the statement and its reading

1. **"All axioms except strong additivity" leaves out irreducibility.** $\mathcal A_{\mathcal C}(I)$ is a sum of $|\operatorname{Irr}\mathcal C|$ type I factors. It is not a factor unless $\mathcal C=\mathrm{Vec}$. Henriques assumes irreducible nets throughout [Hen17, p. 12], so none of his theorems on solitons applies to $\mathcal A_{\mathcal C}$, and Theorem T is consistent with S1 and with my N1 only because hypothesis (H) fails. The statement should name both failures.
2. **The construction is the kinematics of an anyon chain in the continuum.** Any family $F(I)$ with $F(I_1\cup I_2)=F(I_1)\otimes F(I_2)$ and every simple object in every $F(I)$ gives the same Lemmas R, A, E and items 2 to 4. The Fock space is one such family. Theorem T therefore shows that the *topological* requirements of UR0 are consistent, which was not in doubt, since the tube algebra already has representations $Z(\mathcal C)$. It contains no analytic input. By [conjecture.md §4](../../conjecture.md#4-why-a-host-seems-unavoidable) that input is the whole difficulty.
3. **§5, "has no free parameter".** The translation flow is fixed, but a ground state is taken on a subnet $\mathfrak A$ on which the flow is norm continuous, and the choice of $\mathfrak A$ carries everything. For $\mathcal C=\mathrm{Vec}$ the same $\mathcal A_{\mathcal C}$ contains the CAR algebra of any number of fermions, and different subnets give different theories. The choice of subnet replaces the choice of Hamiltonian. It does not remove it.

## Verdict

**Theorem T items 1, 2, 3 (the equivalence of categories in ⟨2⟩1, ⟨2⟩2) and 5: accepted**, with item 1 restricted to an initial boundary point in axiom (v) until the other case is written, and with "not irreducible" added to the statement. **Item 3 fusion and item 4: not reviewed**, no error found. **The reading in §5 is not accepted** in the form "no obstruction to UR0 can come from these requirements together ... has no free parameter", for the reasons in objections 2 and 3.
