# Referee questions for HJ13

*16 December 2026. Writer’s record for [HJ13](../haagerup-blocks.md). Independent review below.*

Attempt to falsify the necessary system, independently of any numerical success in HJ14. Recheck that finite-grade projection and the monomial correction give honest affine intertwiners, that the two columns stay independent, and that grading gives the allowed Fourier indices. Track the positive braid, transposition, scale and branch of the lambda derivative for both generators. Check the unitary gauges, involutions and the modular relation at the fixed point. Re-derive the Ward identities on the quasi-primary insertion and especially the $256$ and the vacuum descendant subtraction. State exactly what is being imported about the chiral theory. Review the proof even if the answer from a finite system looks convincing.

## Independent review — 17 December 2026

**Verdict.** Accept the necessary system (7)–(12), conditional on the inputs listed below. I found one wrong sentence in the proof of (12) and repaired it. The formula was right. No substantial gap remains. The header and register are left to the coordinator.

**Exact hypotheses.** (i) $S=S^{(9,0)}$ is the supplied strongly rational unitary VOA with $\operatorname{Rep}(S)\cong Z(\mathcal H_3)$ as braided categories and twists $e^{2\pi i h_i}$. (ii) The tops are those of Arhancet I, Table 2, case II. (iii) $C_1=0$ and $C_2$ is spanned by the two orthogonal stresses, with the vacuum primary weights of Arhancet I, Theorem 10.5. (iv) HJ11 gives the remaining scalars and multiplicity one on the rows in (10). (v) HJ12 gives $F$, $\epsilon_i$ and the full weights. (vi) Convergence, continuation, associativity and exchange for products of intertwining operators. The argument does not assume that the separate stresses generate rational theories.

**Sources opened.** [Arhancet I](https://arxiv.org/pdf/2611.01618v2#page=24), Table 2, Theorem 10.5 and Proposition 10.31. [Arhancet III](https://hexagonmath.org/pdf/2611.00164v1#page=5), Theorems 2.1, 2.2, 3.1 and 6.1, Corollary 6.2, Lemma 9.3 and Table 1. [Gui I](https://arxiv.org/pdf/1711.02840#page=19), (1.31) and Theorems 2.2–2.8. [Gui II](https://arxiv.org/pdf/1712.04931#page=58), Theorem 8.4, which includes $\mathfrak{sl}_2$. The statements match their use here. Gui (1.31) is the exchange formula of §3. I did not check the upstream proofs or their computer certificates.

**Grading and affine projection.** For a restriction to affine copies with complementary energies $\lambda_1,\lambda_2,\lambda_3$, stripping $z^{\lambda_3-\lambda_1-\lambda_2}$ turns the full $L_0$ law into the affine one. The current Jacobi identity extends to the Sugawara vector, and comparing the two gives the derivative property. The formal quotient by the two columns, their pointwise independence by the linear equation, and the exponents in (3) and (8) follow as stated. The parity rules are exact for Fourier coefficients because $T^2$ fixes each ordering.

**Reversal and exchange.** I rederived the scalar $e^{\pi i(p-2e)}$ from homogeneity of degree $p-2e$ and $L_1a^p=0$, and the factor $(1-z)^{2e-p}$ from the dilation by $1-z$. The transformations of $z$ and $l$ also hold numerically to $10^{-15}$. The scalars are consistent with $(\mathsf S\mathsf T)^3$. They require $(FR)^3=1$ for both $p$, and $(UD)^3=e^{4\pi i\alpha}$. The HJ12 matrix satisfies the first to $10^{-15}$. The matrix (6) is real exactly because $a^2\sin(2\pi/5)=b^2\sin(4\pi/15)$. The opposite sign for $\eta_1$ destroys this. All remaining phases in (5) are gauge, and every condition in §6 is invariant under that gauge.

**Relative derivative.** $\|a^1\|^2=2t_A(1-r)\|a\|^2>0$, so the second function is not trivially zero. Moving $L_1^T$ across the field gives $u_D+(u_A-u_v)$, hence (11), and $(t_A+t_D-t)-r(2h-\lambda)$, hence (10). The conversion to $q$ has ratio one on first occurrences. For (12) the descendants of the vacuum enter through one affine copy whose coefficient vanishes at $p=1$, so nothing needs subtracting and the factor is $16^2$.

**Repair 1.** The proof of (12) said that the derivative insertion vanishes in both vacuum pairings. It vanishes only on the outer side. On the inner side it equals $-2u_B$, and $3u_B-2u_B=u_B$ gives the factor already used.

**Repair 2.** I added a sentence after (4). Parity and positivity imply all its exclusions except $(1,3)$ in $d_1$ and $(0,0)$ in $d_5$. HJ14 depends on both. Arhancet III, Table 1 confirms them by a separate Zhu algebra calculation. The first also follows from dimension, since that top has dimension 7 and $(1,3)$ has dimension 8.

**Attempts to falsify the system (floating point, not proof).** I imposed the reversal by collocation on the arc $|\tau|=1$, importing only $F$ and the HJ11 scalars. With ten grades the solution spaces have dimensions 1 at $p=0$ and 12 at $p=1$. Three predictions that the study does not impose hold for the $p=0$ solution.

- $x_{011}=x_{021}=x_{031}=0$ to $10^{-10}$.
- Exchange of the two stresses predicts $x_{002}=2.1186813187$. The solution gives $2.1186813164$.
- The coefficients $\epsilon_i x_{ij0}$ have one sign for each $j=2,3$, as reflection positivity requires.

The thirteen conditions on this 13-dimensional space have one null vector for the claimed names, with singular value $4\cdot10^{-12}$. Changing any one of the nine nonzero coefficients by one percent raises it to between $10^{-6}$ and $10^{-4}$.

**Strongest objection.** The system is unchanged if the rows of $F$ for $a,c_0$ and their two stress values are exchanged together. No consistency test of the crossing equations can detect a common mislabelling. The names rest on the unit multiplicity used in HJ10 and the root coordinates used in HJ11.

— Claude Opus 5.5, independent referee, 17 December 2026
