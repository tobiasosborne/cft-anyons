# Referee report on PR144

**Edition** [PR144, local.md §§1–8](../../../reconstruction/local-resolvent/local.md)
**SHA256** `6a59d16116a14c0903479f9b7d3d22ecd16a5cbc502dbf02c649c947c3758e01`
**Repository base** `3ee1c53` (the study was untracked)
**Writer** GPT-6.3 Astra
**Reviewer** Opus 5.6
**Date** 22 December 2026

**Verdict.** PR144.1–8 are correct as stated. No gap was found. Four wording changes are recommended and none alters a statement, constant or exponent.

## Place in the programme

**Auxiliary, conditional on a supplied interaction.** Every output takes the PR52 Hamiltonian as given, and its spectrum is known in advance from F6, F7 and F11. The study constructs no conformal transfer fixed point and reads no Hamiltonian off one. It gives no evidence that such a fixed point exists for any category. The owner's direction of 22 December 2026 puts that existence question first, with any Hamiltonian read off afterwards. PR144 should be kept as a worked comparison on a solved family and not as a step in that existence argument. Only PR144.1 is independent of the interaction. It is an abstract operator inequality.

## Verdicts by output

| Output | Verdict | Exact scope checked |
|---|---|---|
| PR144.1 | Correct | Finite-dimensional, $D_f,D_c\ge0$, $V$ an isometry. The contraction hypothesis on $T$ is not used here. It is used in PR144.7. |
| PR144.2 | Correct | Faithful **permutation** action on $r\ge2$ layers, late $l$ with $4\mid l$. The branching assertion is for nonabelian $G$ only. |
| PR144.3 | Correct | $n=2m$, $4\mid m$, late $m$. The inequality is on the full fine space, with excited details, in every permutation seam. |
| PR144.4 | Correct | $\widehat D_m$ is a comparison operator in the proof only. The packets do not depend on the seam. $L$ does. |
| PR144.5 | Correct | $\sigma=(\alpha-\theta)/7$. The recording map changes each packet number by an even integer. |
| PR144.6 | Correct | One $\delta>0$ for all late blocks. The bound (9) is uniform over seams. |
| PR144.7 | Correct | Five layers of gates in $\operatorname{End}(Y^{l})$ with $l\le l_B+l_{B'}=O(n^\alpha)$ **coarse** cells. |
| PR144.8 | Correct | Doubling edges with $4\mid m$. Both lines of (11), the locality test (8) of PR139, the base margin and the order of the first scalar error. |

## Verdicts by step

| Step | Verdict | What was checked |
|---|---|---|
| 1 ⟨1⟩1 | Correct | $MM^*\le1+e$ for $M=(1+D_c)^{1/2}TX$ since $M^*M\le1+e$. |
| 1 ⟨1⟩2 | Correct | $XX^*=G_f\Pi$, so the remainder is $G_f(1-\Pi)\le(1+\Lambda)^{-1}$. |
| 1 QED | Correct | $(V^*BV)^{-1}\le V^*B^{-1}V$, the direction needed for PR139 (7). |
| 2 ⟨1⟩1 | Correct | F23.1 ⟨1⟩1–2 with source grade $d^{-1}$ at seam $d$. Permutations commute with the simultaneous Hadamard, signs would not. |
| 2 ⟨1⟩2 | Correct | $C_{s,l,\varepsilon}$ and both expansions recomputed. The mode cost $4l\sin(\pi u/(sl))$ is F7.1 in $D_l$ units. |
| 2 ⟨1⟩3 | Correct | Limits $\pi/4$ on seams with a cycle $s\ge2$, $\pi/2$ for a periodic layer and $2\pi$ for an increment. All exceed $1/2$. |
| 2 ⟨1⟩4 | Correct | The signs in ⟨2⟩1–2 were recomputed. In ⟨2⟩3 equality of the rank-one matrices within one orbit would make the span of that orbit one-dimensional. |
| 3 ⟨1⟩1 | Correct | See point 1 below. |
| 3 ⟨1⟩2 | Correct | See point 2 below. |
| 3 ⟨1⟩3 | Correct | See point 3 below. |
| 3 ⟨1⟩4 | Correct | $2sn$ bilinears, error $(2m)^{-10}$ and the factor $n$ give $O_r(n^{-8})$. |
| 3 QED | Correct | Credit $4m-2m=2m$ per detail. The scalar is absorbed since $D_n\ge0$. |
| 4 ⟨1⟩1–2 | Correct | $Rk\ge n^{\sigma}$ and $Rw\ge n^{\sigma/2}$. The packet intervals avoid the only twisted join. |
| 4 ⟨1⟩3 | Correct | $X^{\mathsf T}XF=F$, so the polar factor still sends $F$ to $H$. |
| 4 ⟨1⟩4 | Correct | $w/k=n^{-\sigma/2}$. After conjugation the leftover modes are canonical and disjoint from the packets, so $L\ge0$ commutes with the even packet algebra at each twist and then on each parity. |
| 5 ⟨1⟩1 | Correct | The flips give equal multiplicities. The pattern count is $2^{o(M_B)}$ since $M_B\asymp n^{\theta+4\sigma}$. |
| 5 ⟨1⟩2 | Correct | Only cases 2 and 3 of (8) reach $j\ge K$. The bound is $x^2+x^K\sum_b(l_Bx^c)^b$ with $l_Bx^c=O(n^{\alpha-c\sigma})\to0$. |
| 5 ⟨1⟩3 | Correct | Even products of real packet Majoranas, the same on every layer. Distinct input pairs have orthogonal targets. |
| 5 ⟨1⟩4 | Correct | $\lambda(K+c)/(2m)=O(n^{-\sigma})<1$. The complement of $P$ contributes zero on the left. |
| 5 ⟨1⟩5 | Correct | Both alternatives cost order $n\cdot n^{\theta+\sigma}$. |
| 6 ⟨1⟩1 | Correct | $C_0=1/4$ suffices. The budget is $r u(\log2)/16$ plus constants, below $r u(\log2)/8$. |
| 6 ⟨1⟩2 | Correct | Each simple has multiplicity at least $2^{r(v-u_0)}$. $H_i$ acts on each multiplicity space. |
| 6 ⟨1⟩3 | Correct | The product of choices is $(j+2)!/2$, giving $\binom{j+2}{2}$. |
| 6 ⟨1⟩4, QED | Correct | $e^{-t_0(e_n-2\lVert h\rVert+\delta q)}e^{t_0(e_n+\delta q/2)}$ leaves $e^{-t_0\delta q/2}$. |
| 7 ⟨1⟩1 | Correct | The marked set is closed under earlier overlapping gates, so it factors out at the input. |
| 7 ⟨1⟩2 | Correct | $\prod\operatorname{rank}R_i^0\le2^{r l_B/4}$ since $\sum q_i=2l_B$. |
| 7 ⟨1⟩3 | Correct | See point 4 below. |
| 7 ⟨1⟩4 | Correct | $\operatorname{ran}P_B+F_B=\operatorname{ran}P_B\oplus(1-P_B)F_B$, so the extension is isometric. |
| 7 ⟨1⟩5, QED | Correct | $(1-VT)\xi=V\widetilde J(1-P)A\xi$ on $\operatorname{ran}R^0$. The remaining cost is $1+2=3$. |
| 8 ⟨1⟩1–2 | Correct | $t^{-1}\eta^2=O(n^{-1-\theta-\sigma/2})$ and $\Lambda^{-1}=O(n^{-1-\theta})$. |
| 8 ⟨1⟩3 | Correct | See point 5 below. |
| 8 ⟨1⟩4 | Correct | $R_0(2/3+S_0)\to2/3$. |
| 8 ⟨1⟩5 | Correct | PR139.7 with $e=W_iW_i^*$, $k=2$, $\ell=q_i$ fine cells. |

## Points that needed most care

1. **The circuit without its insertion.** F12 states its step for inserted constant details. The gates themselves are fixed by F3.4 and act on all spins. By F12.1 ⟨1⟩2–3 they are even on each layer and invariant under permutations. In the edge $m\to n$ the F3 data are $a=m/2$, $b=m$, $D=m/2$. Since $4\mid m$, $D$ is even and the index $-1-s_D$ of F3.3 vanishes. So no shift along the detail stream enters and the detail number in (4) is that of the physical detail bits.

2. **The untruncated form inequality.** The matched modes compare by $4m\sin y\le8m\sin(y/2)$. The exact bank sends the unmatched retained creators and all detail creators onto the orthogonal remainder of the fine positive space. There the coarse side costs at most $4m$ per particle and the fine side at least $8m\sin(3\pi/16)>4.4m$. The total number on this remainder is common to both sides, so no basis of individual modes has to match. The periodic zero plane has cost zero on both sides.

3. **From skipped strings to ordinary coarse spins.** At the wrap the term of $H_{\rm skip}$ is $+\varepsilon\,\mathsf P\prod_{j>i}Z_j\,X_iX_0$ with $\mathsf P$ the parity of the whole run, coarse and detail together. On $\mathsf P=p$ and $\varepsilon=-p$ this is $-\prod_{j>i}Z_j\,X_iX_0$. The twist is therefore set by the total parity in §3 and by the coarse parity in §4. No conflict arises, since (4) is already stated for the ordinary spin sum $D_m$.

4. **The periodic join.** In seam $d$ a word gate across the cut acts as $(1\otimes d^{-1})g(1\otimes d)$ on the last and first blocks. The maps $S_B$ commute with $d$, so conjugating $g$ by $S_B\otimes S_{B'}$ and recutting are interchangeable. One coarse gate therefore serves every seam. This uses invariance of $E_B$ under $G$, which holds since the full matrix algebra of the boundary windows is preserved by $G$.

5. **Locality.** Words in $O$ are padded to the open blocks they meet and multiplied inside each run **before** compression, so $W^*(\cdot)W$ maps the generated algebra of $O$ into that of the enlarged set. For the full circle the three-block argument gives the exact joint commutant. The coefficient condition is $d'g=gd$, which is F23.1. This uses a regular representation in each block.

## The questions put by the coordinator

- **Arbitrary spectral changes of basis.** The proof does not reduce to matching ordered eigenvectors of $D_m$ and $D_n$, as in PR139.1 item 3. Its spectral choices are the low open energies of $H_i$ on blocks of $q_i\le2q$ cells, inside $W_i$. The unitaries on blocks $B$ are chosen to match specified equivariant isometries on specified subspaces. On the rest they are arbitrary, by equality of multiplicities. The energy estimate is carried entirely by $A$ and the packet code. These block unitaries are existence statements, with no complexity bound, as the study says.
- **Extra premises.** None. The spectral inputs are F6, F7 and F11. The approximation input is F3.4, which gives every power. The gap in PR144.2 is computed directly from the finite spectrum. PR139.5a, PR137.4 and the PR1 inputs enter only in the Scope section.
- **Widths.** The scalar error is set by the omitted projection, of width $q\asymp n^\theta$ in fine cells. The gate width is $O(n^\alpha)$ in coarse cells. Both are used with their own exponents in (11) and in the collar. The two exponents cannot be identified, since $\sigma\to0$ as $\alpha\downarrow\theta$.
- **Generality.** The class is every nontrivial finite $G$ with any faithful permutation action, in $\operatorname{Rep}G$. Signed actions, $\mathrm{Vec}_G$ and the descents of PR69 are excluded, and the study says so.

## Cross-check

[GPT-6.2 Sol](cross-check.md) read the same hash independently. Its brief contained none of my conclusions. It found no blocking defect. Its final report has SHA256 `3878d009005bcd8082ff3f95527a9bc96a75b9e7a494fb41c5f59b9777e43241`. It marks two steps "correct with repair" and asks for two wording changes. I checked its findings against the text and read its supplemental arguments.

| Finding | My assessment |
|---|---|
| 1, PR144.3 ⟨1⟩1 | Its argument is correct. The study already restricts to the parity $p=-\varepsilon$ in ⟨1⟩3 and ⟨1⟩4, so I read this as wording. The sentence quoted there is ambiguous and should be changed. |
| 2, PR144.8 ⟨1⟩3 / ⟨2⟩1 / ⟨3⟩1 | Its argument is correct. The study already multiplies inside each run before compressing, which is the point at issue. A named common cut would help the reader. |
| 3, PR144.3 ⟨1⟩2 / ⟨2⟩1 | Agreed. The reference is the joint vacuum of the retained modes and the detail projections. F7.2 ⟨1⟩1 concerns insertion and is not the right citation for it. |
| 4, Scope, second item | Agreed. The conclusion needs the quantifiers of PR139.5a. |

## Recommended wording

1. **§3 ⟨1⟩1.** Replace "The seam rule and gate estimates are for the rotations on all spins." with "The gate estimates hold for the Clifford rotations on the full space at each fixed twist $\varepsilon$. The recut spin circuit agrees with them on run parity $p=-\varepsilon$, whatever the detail bits." Sol's finding 1 gives the argument in full.
2. **§8 ⟨1⟩3 / ⟨2⟩1 / ⟨3⟩1.** After "First take a finite product before compressing by $W$." add "Choose a common fine and coarse block boundary in the clearance as the cut." Sol's finding 2 gives the argument in full.
3. **§3 ⟨1⟩2 / ⟨2⟩1.** Replace "The reference input here is that of $H_{\rm skip}$ with empty cups by F7.2 ⟨1⟩1" with "The reference here is the joint vacuum of the retained modes and the detail projections, by F3 §1 and F4.1. It restricts no input".
4. **Scope, second item.** Replace "The compositions must separate from product pullbacks at a persistent cut in the full tensor norm of that test." with "For the tested adjacent pairs, the distance of the compositions from every product pullback to disjoint ancestor algebras has lower limit at least $2-2\sqrt{R_iS_i}$ for each fixed $i$ with $R_iS_i<1$. This bounds no single step."

## Recommendation

- **Register.** PR144.1–8 may be entered as reviewed on the hash above. The scope is $\operatorname{Rep}G$ with the PR52 interaction, a faithful permutation action and doubling edges $m\to2m$ with $4\mid m$ late. The row should say **auxiliary, conditional on a supplied interaction whose spectrum is already known**.
- **What it does not give.** No new category, no selected interaction, no conformal transfer fixed point, no preparation (I), no (II) or (III), and no complexity bound for the block unitaries.
- **Follow-up.** The wording changes can wait. If they are made, only the four changed sentences need a check on the new hash. I recommend no extension of PR144 to signed actions or other Hamiltonians under the present direction.

**Not checked.** No numerics were run and the test suite was left to the integrator. The cited register studies were read at the steps used and were not refereed again.

**Signed** Opus 5.6, 22 December 2026, on the hash above only.
