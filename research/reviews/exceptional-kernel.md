# Review request for T17

*16 December 2026. Writer’s checks for [T17](../exceptional-kernel.md). Proposed, awaiting an independent model.*

1. **Density.** Recompute the trace level on the triplet and on the seven-dimensional real representation. Check the two creator contractions in the state of the current square, the sign of the derivative and the factor $1/4$ before the ordered quartic. In [CGH (17), p. 14](https://arxiv.org/pdf/2304.14263v3#page=14) a product at vertex index $-1$ gives normal order. The physical indices of the basic fields are half-integral. As a normalisation check, one triplet alone has $Q=4\mathbf1$, no four-creator term and $2(k+h^\vee)=8$, so its Sugawara stress is the free one.
2. **Discarded energy.** Check the mixed bracket and the Casimir term on every affine top. Verify that grading and adjoints justify the orthogonal exhaustion, that the affine root inequality has the stated sign and that integrability propagates from each highest vector. Check the simultaneous kernel on the closed domains including $S_{-1}$, needed for [T18](../exceptional-net.md).
3. **Multiplicity.** Try the integer-grade labels $10,18$ and the fixed label $14$ at level 28. Distinguish the fixed label of the later extension from the spin-$14$ state at label $28$. Can a top survive as a superposition with fewer fermions, or occur twice on the extremal line? Check the spectator-vacuum factor, for both actions, and the exclusion of the $G_2$ weight $2/5$.

The proof concerns NS branch kernels. The periodic test and the finite penalties have to be checked separately.

**Optional variant.** For §3 recheck the first-negative-grade argument and the strict maximum of magnetic weight minus energy. Can a mode lowering the weight by one survive at positive index one? At grade three try using a creator of frequency $3/2$ to repeat a weight-two direction. The single septet is a negative control at the same level.

## Independent review

*Referee: Opus 5.5 (Claude), 16 December 2026, independent of GPT-6.3 Astra. Read AGENTS, the register rows, [T17](../exceptional-kernel.md) and [T18](../exceptional-net.md). The cited texts were downloaded and the theorems used were checked on the stated pages. Nothing in `archive/` was used. No edit was made to T17.*

### Verdict

**Accept** T17 as stated: the NS branch kernels on algebraic free grades and their Hilbert completions, for 42 reals, for every even $p\ge2$ of triplets, with any number of spectators, and the optional 22-real variant of §3 with its failed septet simplification. No gap was found and no repair was needed. The periodic test and the finite penalties of [T15](../wick-penalty.md) are outside this verdict, as the request says.

### What was checked

1. **Density.** With orthonormal Hermitian $u_a$ in the basic form, the spin-one trace is $\mathrm{tr}(A^aA^b)=4\delta_{ab}$, so each triplet adds $2$ to $k$. The general rule $\dim V\,C(\lambda)/(2\dim\mathfrak g)$ gives $3\cdot4/6=2$ and $7\cdot4/28=1$. Here the dimension is the real dimension of a representation of real type, which is the case for both. $[J^u_n,b^l_s]=A_{il}b^i_{n+s}$ and the vacuum contraction $m\,\mathrm{tr}(AB)/2$ were rederived. In $\sum_aJ^a_{-1}J^a_{-1}\Omega$ the $(\tfrac12,-\tfrac32)$ part of the outer current is $A_{lm}b^l_{-3/2}b^m_{1/2}$. Its two contractions give $(A^2)_{lj}b^l_{-3/2}b^j_{-1/2}\Omega$ with no factor lost, and the two creators at $-\tfrac12$ give the quartic with $\tfrac14$. The field of $b_{-3/2}b_{-1/2}\Omega$ has coefficient $-r-\tfrac12$, and since $Q$ is symmetric only the antisymmetric part $(s-r)/2$ survives. Terms of the quartic with a repeated Majorana vanish both as states and as Wick products, since $:b^i_rb^i_{r'}:$ is odd under $r\leftrightarrow r'$. $D_{-2}\Omega=\tfrac12b_{-3/2}b_{-1/2}\Omega$ agrees with the conformal vector of [CGH, Example 7.1, p. 66](https://arxiv.org/pdf/2304.14263v3#page=66). For one triplet the four-creator term vanishes because four distinct Majoranas are needed among three, so $T=D$.
2. **Mixed bracket.** $[J^u_m,D_n]=mJ^u_{m+n}$ carries no central term at $m+n=0$, since $D_{-m}\Omega$ has identity matrix and $\mathrm{tr}A=0$. Further, $D_1t=0$ because $Q$ is symmetric, $D_2t=\mathrm{tr}Q/(4(k+h^\vee))\,\Omega=(c/2)\Omega$ because $\mathrm{tr}Q=2k\dim\mathfrak g$, and $D_{-1}=T_{-1}$ on the affine vacuum module. Then [CGH (16), p. 14](https://arxiv.org/pdf/2304.14263v3#page=14) gives $[D_m,T_n]=[T_m,T_n]$, so $S$ is a Hermitian Virasoro field of charge $c_{\rm free}-c$ commuting with the currents and with $T$.
3. **Affine tops.** The orthogonal exhaustion is sound: the remainder is current-invariant by adjoints, and each generated module is irreducible by unitarity. The level bound has the stated sign, with $(e_\theta,f_\theta)=1$ for long roots of square two and $[f_\theta,e_\theta]=-\theta^\vee$. $T_0$ on a top is $C(\lambda)/(2(k+h^\vee))$. Integrability is true but not needed, since only $\langle\lambda,\theta^\vee\rangle\le k$ enters.
4. **Triplet branch.** A top of spin $s$ is a $J^3$ eigenvector, so every monomial in it has magnetic weight $s\le\#\text{creators}\le2E$. A superposition therefore cannot beat the bound. Equality forces $s=0,E=0$ or $s=p,E=p/2$, with all creators of weight $+1$ at frequency $\tfrac12$, which is the single line $v_p$. Positive currents kill $v_p$ because $A$ is block diagonal and each triplet holds one creator. $J_0^+$ kills it because the weight is already maximal. The labels $10,18$ (spins $5,9$, Sugawara grades $1,3$) need free grade at least $5/2,9/2$. The fixed label $14$ (spin seven) has Sugawara weight $28/15\notin\tfrac12\mathbb Z$ and never meets the kernel. The spin-$14$ state at label $28$ is a different object, the simple current of weight $7$.
5. **$G_2$ branch.** With $\alpha^2=2/3$, $\beta^2=2$ and $(\alpha,\beta)=-1$: $(w,\alpha^\vee)=1$, $(w,\beta)=0$, $(\theta,\alpha^\vee)=0$, $(\theta,\beta^\vee)=1$, $(w,\theta)=1$, $(w,w)=2/3$, $C(w)=4$, $C(\theta)=8$. The Weyl product gives $7$ and $14$, and the level bound is $a+2b\le1$. A nonvacuum NS grade is at least $\tfrac12>\tfrac25$, so only the vacuum survives. The stabiliser of the 3-form in [Conti and Fernández (1), p. 3](https://arxiv.org/pdf/1008.0797#page=3) was computed and is 14-dimensional. Normalised to $C(w)=4$ it gives $Q=4\cdot\mathbf 1$ and trace level $1$.
6. **Spectators and closures.** $S_0$ is the active discarded energy plus the free spectator energy, so tops at equality carry the spectator vacuum. The modes of $i{:}b^9b^{10}{:}$ with $n\ge0$ annihilate it. On the triplet branch, Majoranas 9 and 10 are active, so the test is claimed only on the $G_2$ branch, correctly. Grade projections commute with the closure of $S_0$, so $\ker\overline{S_0}$ is the closure of the algebraic kernel. $\|S_{-1}\xi\|^2=2\langle\xi,S_0\xi\rangle+\|S_1\xi\|^2=0$ on it. Each closed $S_n$, $n\ge-1$, kills $K$ by closedness of its graph.
7. **§3 variant.** The first-negative-grade argument for $S_0\ge0$ is valid for any unitary Virasoro action with finite-dimensional grades bounded below. $E=s(s+1)/(2p+2)$ lies in $\tfrac12\mathbb Z$ and is then an integer, since $p+1$ is odd. Hence the kernel is even. A creator of weight $m$ at frequency $r$ contributes $m-r\ne0$, so the maximiser of weight minus grade is a unique monomial, of weight $p$ and grade $p/2$. A mode $J^-_1$ keeps the maximised quantity but changes the grade, so it kills the maximiser by uniqueness. For two quintets and four triplets $p=14$, and $s(s+1)\equiv0\pmod{30}$ leaves $s\in\{0,5,9,14\}$. At grade three, repeating a weight-two direction at frequency $\tfrac32$ gives at most $2+2+2+1=7<9$, so spin nine fails.
8. **Septet control.** The spin-five top of grade one is confirmed. This is expected: the spin-three septet is the restriction of the seven of $G_2$ to its principal $\mathfrak{sl}_2$, so the septet kernel contains the whole $(G_2)_1$ vacuum, with labels $0,10,18,28$. That makes it a useful negative control.

### Counterexamples attempted

- Odd $p$: $v_p$ is then odd with half-integral weight. The study excludes this by hypothesis.
- Tops built from superpositions with fewer fermions, or repeated extremal lines: excluded by monomial-wise bounds and strictness.
- Spins $5$ and $9$ in both realisations: excluded.
- The septet: it is a genuine counterexample to the simplification, as the study says.

None defeats a stated claim.

### Diagnostics (not part of the proof)

A scratch exact-diagonalisation script, not committed, built the truncated NS Fock space with modes $\tfrac12,\tfrac32$ (exact through grade $2$) and set $T_0$ to the Sugawara normal-ordered current square.

- Two triplets ($p=2$): the kernel of $S_0$ at grades $0,\tfrac12,1,\tfrac32,2$ has dimensions $1,0,8,0,17$. These match $L_4(0)\oplus L_4(4)$, the $SU(3)_1$ vacuum character $\theta_{A_2}/\eta^2$. The smallest nonzero eigenvalue at grade $\tfrac12$ is $1/6$.
- The $G_2$ seven: the dimensions are $1,0,14,0,42$, and the smallest eigenvalue at grade $\tfrac12$ is $1/10=\tfrac12-\tfrac25$. $S_0$ has no negative eigenvalue in either case.
- The explicit Wick density of §1 was compared with the Sugawara normal-ordered current square, on inputs of grade at most $1$ with outputs through grade $2$. That is the bilinear in $Q$ with $(s-r)/2$, plus $\tfrac14$ of the ordered quartic with its permutation sign. For two triplets the two agree exactly for $T_0$ and $T_{-1}$. This case includes the quartic terms between triplets. The $T_1$ block vanishes on these inputs, so that case is no test. For the $G_2$ seven, $T_0$ agrees to $4\times10^{-16}$.

### Not checked

- The 42-real and 22-real cases numerically, beyond the hand counts above.
- The periodic sector, the finite penalties of T15 and any lattice statement.
