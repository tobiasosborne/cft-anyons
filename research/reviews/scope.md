# Source-check log for `research/scope.md`

*14 December 2026. Sonnet 5.5, the author of the note. This records the original source check. A separate mathematical review follows below.*

## Sources read

PDFs were downloaded from arXiv and converted with `pdftotext`. Page numbers are PDF pages, which equal the printed pages in [ADW].

| Source | What was read | Result |
|---|---|---|
| [ADW] Aizenman, Duminil-Copin, Warzel, [arXiv:2002.02543v3](https://arxiv.org/pdf/2002.02543v3) | Abstract. Pp. 3–6 including (1.8), (1.9), (1.11), (1.14)–(1.16), Prop. 1.1, Thm 1.2 and the remark list. (3.2), (3.5), (3.9) on pp. 12–13 | The note quotes them as stated. The loop weight is $\sqrt Q=2S+1$, so $S=1$ has loop weight $3$ and $Q=9$. Periodic chains appear in §3 only as a loop representation, and Theorem 1.2 is for the open chains of (1.8). |
| [CNPV] Campostrini et al., [arXiv:1410.8662v1](https://arxiv.org/pdf/1410.8662v1) | Abstract and pp. 1–3, Eqs. (3)–(7), (9) | First order for $q>4$ is stated and cited to Baxter and Wu. The $q=10$ evidence is DMRG. The self-dual point is $g_c=J_q$. |

## Not checked

- Aizenman–Nachtergaele, Comm. Math. Phys. 164, 17, which carries the existence of the limits and the gap argument.
- Baxter 1973 and Wu 1982, behind the first-order claim.
- Smith's theorem. The elementary derivation in the note is mine. Its inputs are strict monotonicity of the Perron–Frobenius radius and the affine Dynkin radii. I did not re-derive those.
- Whether the $Y=u\otimes u^*$ path model on $\mathrm{Rep}(A_4)$ equals the spin chain. The fusion graph of $u$ has a loop and $u$ appears twice in $u\otimes u$.
- How S2 matches the repository's definition of the cell algebra. I read a cell as the charge $d_j=x_{j+1}-x_j$ with $p_g$ projecting on it. A reading with diagonal projections on a single leaf label would change the field, not the dimension count.
- Any statement for $q\le4$ and any operator-algebraic limit.

## Numerical checks

The scripts are scratch and uncommitted. Everything is exact algebra or dense and sparse linear algebra at tiny sizes.

- Face rule on the star graph, periodic, $(q,N)=(3,4),(3,5),(4,4),(5,4)$. Residuals at most $2.2\times10^{-16}$ for $U^2-\delta U$, $0$ for $U_iU_{i\pm1}U_i-U_i$ and distant commutation, and at most $1.8\times10^{-15}$ for $\sum U_i-\sqrt q(\sum\delta+\sum|{+}\rangle\langle{+}|)$.
- $q=3$, $N=4$, dimension $81$. The span of all words in the $U_i$ has dimension $1094$. The relative distance of $p_e$ from it is $1.4\times10^{-16}$, of $p_g$ and $p_{g^2}$ is $0.71$, and of $p_g-p_{g^2}$ is $1.00$.
- Characters of $A_4$ give $u\otimes u=1+\omega+\omega^2+2u$ and $\dim\mathrm{End}(Y)=7$.
- Spin-1 in the Cartesian basis $(S^a)_{bc}=-i\epsilon_{abc}$. The cup vector is annihilated by total spin. $P=((S\cdot S)^2-1)/3$ holds to $10^{-16}$, as in [ADW, footnote 1, p. 3]. $P$ commutes with $g\otimes g$ for a three-cycle and for $\mathrm{diag}(1,-1,-1)$.
- Open spin-1 chains of $6$ and $8$ spins. Ground energies $-10.1433$ and $-13.7310$. Bond expectations alternate, as in the note. This is a finite-size diagnostic.
- Smith: all connected simple graphs on up to six vertices and all trees on seven and eight vertices. Those with radius below $2$ are exactly $A_n$, $D_n$ and $E_{6,7,8}$ with the radius of $E_8$ equal to $2\cos(\pi/30)$ to five places. Multigraphs were not enumerated.

## Independent review of G6

The original examples came from GPT-6.3 Astra and were checked by Sonnet 5.5. Astra independently checked the written proofs. The internal end of the unique module simple contains each group element once by adjunction. On the cyclic path space the charge of a cell is the difference of the two leaf labels because $\mathrm{Hom}(x_{j+1},x_j g)$ forces $g=x_j^{-1}x_{j+1}$. A single leaf height is a different observable. Both parity types of backtrack have the amplitudes in G6(a). For $N\ge2$ every ordered pair of leaf labels occurs. Transitivity on distinct pairs proves the intersection in G6(b). Colour inversion need not be absent from the category, so that assertion was removed.

For G6(c) the character calculation and Cartesian invariant tensor give exactly $U=3P_{\rm singlet}$. [ADW (1.8) and Theorem 1.2](https://arxiv.org/pdf/2002.02543#page=5) use the corresponding open-chain terms and particular thermodynamic limits. [CNPV, p. 3](https://arxiv.org/pdf/1410.8662#page=3) gives the bulk coupling. The ADE input was checked in [Jones, Morrison and Snyder, §3.1](https://arxiv.org/pdf/1304.6141#page=18). G6(a)–(c) are accepted in these representations. The paper comparisons are source claims. The earlier S-labels in this log denote the three examples in order.
