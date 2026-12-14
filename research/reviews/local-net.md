# Review of the kinematic local algebras

**Final disposition.** The second reading verifies W8 and the normal-state corollary. The final integration check covers simplicity and the application to half-$E_8$. Earlier objections are recorded below.

*Referee Opus 5.5, 14 December 2026. The claim W8 and its proof sketch are by the Astra coordinator. The same Opus instance wrote the note, so this record documents the check of the supplied argument. It is not an independent review of the write-up. Nothing in `archive/` was used. `four-tap.md` and `collisions.md` were read as they stood on that date.*

## First reading, before independent review

- **The supplied argument is correct in substance. No real gap was found.** Three points of execution needed repair (items 3, 5 and 6 below). The repaired proof is in the note.
- **W8 stays proposed.** Acceptance needs a review by a model other than Opus. W8 also inherits the unreviewed status of W3 and W4. Part 2 uses W6 of [collisions.md](../collisions.md), accepted in [its review](collisions.md).
- The consequences in §4 (simplicity of $\mathfrak A_O$, type I GNS algebras of $\pi$-normal states) are new to this note. They are marked as proposed. The interpretation and the type III$_1$ target are marked [P] and [S].

## Check of the supplied proof

1. *Comparison maps.* $I_mJ_m^*\to1$ strongly follows from W4(a) with $r=0$ and the proof of W4(c). The adjoint converges strongly because a contraction $B$ with $B\to1$ strongly satisfies $\|B^*f-f\|^2\le2\|f\|^2-2\,\mathrm{Re}\langle Bf,f\rangle$. Extension to all $p$ goes through $\Lambda^p(I_mJ_m^*)=\Lambda^pI_m(\Lambda^pJ_m)^*$ and the telescoping in Corollary 7, and to direct sums by the uniform bound. Accepted as sketched.
2. *Exact factorisation at dyadic cuts.* With aligned cells, $J_m$ preserves the number of points in each region and does not touch labels or fusion vectors. So it splits as $J^L\otimes J^J\otimes J^R\otimes1$ in the decomposition (1). Accepted. A convenient choice of $J$ is the hull $h_n[i,j]$ itself, which is dyadic at level $n$ and contains every $\alpha_{m,n}(T)$ by the hull identity. No auxiliary interval is needed.
3. *Forward inclusion.* The sketch says $J_mT_mJ_m^*\to\pi_n(T)$ "by coherence of $I_m$ and convergence of range projections". The precise mechanism is the identity $J_mT_mJ_m^*=B_m^*\pi_n(T)B_m$. It follows from $\pi_n(T)I_m=I_mT_m$ and $I_m^*I_m=1$, and it needs strong convergence of both $B_m$ and $B_m^*$. The note uses the equivalent form $Q_mY_m=B_m^*\pi_n(T)B_m$ with $Y_m\in\mathcal B(J)$. Replacing the exterior range projections by identities is legitimate because $Q_m$ commutes with $Y_m$ and $\|Y_m\|\le\|T\|$. **Repair:** this identity is written out.
4. *Nesting.* "Hence for $O$" needs $\mathcal B(J)\subset\mathcal B(O)$. The regrouping of the splittings at the endpoints of $J$ and of $O$ composes outer fusion trees and leaves the $K_b(J)$ factor fixed, by strictness. Added as Lemma C(i).
5. *Converse with varying $T_m$.* This is the delicate step of the sketch. The clean form is the exact intertwining
$$\pi_m(T')\,I_mJ_m^*=I_mJ_m^*\,\hat Y_m(T')$$
for any lattice $T'$ on the cells of a dyadic $J$. It follows from $T'J_m^*=J_m^*\hat Y_m(T')$, where $\hat Y_m(T')\in\mathcal B(J)$ is the step lift. Then $\pi_m(T_m)\to E$ strongly as soon as $\hat Y_m(T_m)\to E$ strongly, because $B_m-1$ meets only fixed vectors. This replaces the sketch's "in the $I_m$ range exact, range complements strongly vanish". The sketch is right, and the identity makes the argument a one-line estimate.
6. *Rank-one operators.* **Repair 1.** The sketch puts "identity outside" the $b$ block. That changes the limit by the other charge projections of $J_m$. This still lies in the algebra, but it complicates the limit, so the note uses $0$ outside. **Repair 2.** The operator $E^J_{f,g}$, which is rank one in the middle factor at the cut of $J$, is *not* the rank-one operator $E^O_{f,g}$ at the cut of $O$. The former acts over every outer charge $b'$ of $O\setminus J$. The sketch covers this with exhausting $J_m$ and boundary strips. The note does it in two limits: first $m\to\infty$ at fixed $J$, then $J_k\uparrow O$ with the projections $R_k$ ("no point in $O\setminus J_k$"). Both versions are correct, and the two-limit version is easier to check.
7. *Generation and centre.* Finite rank with vectors in a dense subspace is norm dense in the compacts, and $\mathrm{Irr}$ is finite, so the $E^O_{f,g}$ generate $\mathcal B(O)$. Every $b$ survives in every $\mathcal F_z$: $K_b(O)\ne0$, and $(a,c)=(a,1)$ with $a$ a summand of $z\bar b$ gives a non-zero multiplicity. Checked.
8. *Collisions.* W6 transports $M_U(O)$ onto $M_0(O)$. Lemma 0, the identification of $\mathcal H^0_\infty$ with $\mathcal F$, rests on W3 and W4. This is now stated.

## Attacks tried

- *Endpoint mass.* Configurations with a point exactly at an endpoint are null, and the cut decomposition (1) is unitary up to them.
- *Non-dyadic $O$.* Only $J\subset O$ need be dyadic. The endpoints of $O$ enter only through $R_k\to1$.
- *Particle-number change.* The $b$ block mixes different $p$, so $f$ and $g$ may have different particle numbers. This is allowed, and creation of an $a\bar a$ pair inside $O$ is in $\mathcal B(O)$.
- *Abstract versus concrete centre.* $\mathfrak A_O$ is simple because the connecting multiplicity matrices are strictly positive, as $X$ contains every simple object. The centre of $M(O)$ therefore comes from the representation and not from the algebra. Simplicity was proved without citing Bratteli: a closed ideal that misses every stage is zero, because an injective $*$-homomorphism is isometric.
- *Overclaim check.* W8 says nothing about the complement algebra, Haag duality, irreducibility of $\pi$ on $\mathcal F_z$, global sectors or charged fields. The type I conclusion is stated only for $\pi$-normal states. States of $\mathfrak A_O$ that are not $\pi$-normal may well have type III GNS algebras.

## Not checked

- The pointer [GF93] for the type III$_1$ property of conformal nets was not reopened. It is used only for interpretation.
- No numerics were run.

---

# Independent referee report on W8

*Referee Claude Sonnet 5.5, 14 December 2026, working alone. The proof idea was Astra's and the first write-up Opus 5.5's, so the model differs. Every step below was rederived by hand against `four-tap.md` and `collisions.md` as they stand. W3, W4 and W6 were taken as given. Nothing in `archive/` was used. I corrected `research/local-net.md` where noted. No numerics were run.*

## Verdicts

| Item | Verdict |
|---|---|
| W8.1, $M(O)\subset\mathcal B(O)$ | **Accepted**, conditional on W3, W4 |
| W8.1, $\mathcal B(O)\subset M(O)$ | **Accepted**, conditional on W3, W4 |
| W8.2 (collisions) | **Accepted**, conditional on W3, W4, W6. The statement is repaired, see item 7 |
| W8.3 (type I, centre of dimension $\lvert\mathrm{Irr}\rvert$) | **Accepted**, conditional on W3, W4 |
| Corollary, sharp charge survives | **Accepted**, conditional on W3, W4 |
| Proposition, simple AF algebra | **Holds, proposed.** The original proof skipped the exhaustion. The replacement is mine and has no second reader |
| Corollary, $\pi$-normal states are type I | **Accepted**, as restated. The global and local statements are now separated |
| Type III$_1$ remark | **Repaired.** Precise primary citation and hypotheses, comparison limited to them |
| Half-$E_8$ section | **Conditional, proposed.** Rigorous given its three stated hypotheses, which are not proved |

## Check of the proof

1. *Two inclusions.* Forward: $B_m^*\pi_n(T)B_m=J_mT_mJ_m^*=Q_mY_m$ follows from $\pi_n(T)I_m=I_mT_m$, $I_m^*I_m=1$ and $T'J_m^*=J_m^*\hat Y_m(T')$. Lemma A makes the left side tend strongly to $\pi_n(T)$. Reverse: the exact intertwining $\pi_m(T')B_m=B_m\hat Y_m(T')$ and the three-term estimate. Both correct.
2. *Failure of the range projections.* This was the main worry. It does not occur. $Q_m=\bigoplus q^L\otimes q^D\otimes q^R\otimes1$ commutes with $Y_m$, since $J^DT_bJ^{D*}$ lives on the range of $J^D$, and $\|Y_m\|\le\|T\|$. So $\|Y_m(1-Q_m)\psi\|\to0$ and $Y_m\to\pi_n(T)$ strongly. Note that $Q_m$ is not a conditional expectation on cubes. The range of $\Lambda^pJ_m$ omits cubes whose points share a cell. Only $q_m\to1$ is used, which holds because $e_m\to1$ strongly and $\Lambda^p$ preserves strong limits of contractions.
3. *Operators varying with the mesh.* Handled by (2): the $T_m$ are uniformly bounded, $B_m-1$ meets only the fixed vectors $\psi$ and $E^D_{f,g}\psi$, and $\hat Y_m(T_m)\to E^D_{f,g}$ in norm.
4. *Dyadic approximation and endpoints.* Only $D$ and $D_k$ must be dyadic, with $D_k\uparrow O$. The endpoints of $O$ enter through $R_k\to1$ only. A point exactly at an endpoint is a null set. The collar requirement $2^{-m}\le\mathrm{dist}(D,\partial O)$ is correct, and the forward inclusion uses the exact hull identity, so no collar leaks out of $O$. I verified $h_{n+1}[2i-1,2j+2]=h_n[i,j]$ directly.
5. *Product decomposition and fusion sectors.* (1) is unitary because $(f_L\otimes f_D\otimes f_R)^*(f'_L\otimes f'_D\otimes f'_R)=\langle f_L,f'_L\rangle\langle f_D,f'_D\rangle\langle f_R,f'_R\rangle\,\mathrm{id}$ for matching channels. The nesting $\mathcal B(D)\subset\mathcal B(O)$ was only sketched. It is now written out: the associativity regrouping gives $X_{b'}=\bigoplus_{u,v}1_u\otimes x_b\otimes1_v\otimes1$ on $K_{b'}(O)$, independent of the outer data. In Lemma C(ii), on $\mathrm{ran}\,R_k$ the two charge channels $b$ coincide because they fuse the same consecutive labels.
6. *Generation.* Finite-rank operators with vectors in $\bigcup_kK_b(D_k)$ are norm dense in the compacts, whose strong closure is $B(K_b(O))$. Correct.
7. *W6 dependence.* The original statement of W8.2 wrote $\Phi_{0,U}M_U\Phi_{0,U}^*=\mathcal B(O)$, conflating $\mathcal H^0_\infty$ with $\mathcal F$. It is repaired with the identification $\Lambda$ of Lemma 0, which carries $\pi^0_n(T)$ to $\pi_n(T)$. What W8.2 uses is W6 and Lemma 0 only. The part-1 proof uses (N1)–(N3) and nothing else from W3, W4. This is now stated explicitly in the note.
8. *Charges and centre.* $K_b(O)\ne0$ and $M_b\ne0$ for all $b$ and $z$ (take $c=1$, $a\prec z\bar b$), so $M(O)\cong\bigoplus_bB(K_b)\otimes1_{M_b}$ has centre of dimension exactly $|\mathrm{Irr}|$ and is of type I$_\infty$.

## Corollaries

- **Sharp charge.** $\hat Y_m(z_b^D)=P^D_b(1\otimes q_m\otimes1)\to P^D_b$ strongly, and the estimate needs only strong convergence of $\hat Y_m$. Correct. The sentence in the original about charge being "sharp" was reworded to claim no more than the collar tending to zero.
- **Simple AF algebra.** The danger was a padded boundary: if $\alpha$ moved the hull outward, the algebras with hull in $O$ would not increase. They do. The exact hull identity gives $\alpha(A_n)\subset A_{n+1}$ for the largest admissible cell block $[i_n,j_n]$, so $\pi_n(A_n)$ is an increasing union of finite-dimensional algebras exhausting $\mathfrak A_O$. $\pi_n$ is faithful, hence isometric. Multiplicities are all $\ge1$, since $\mathrm{Hom}(b',b\otimes Y)\ne0$ whenever $Y\succ c$ with $c\prec\bar b\,b'$, which is why the full-support site matters. Simplicity follows by the ideal argument. The original proof ("any two admissible $T$ can be refined to one level and one interval") was incomplete. Mine is complete, but written by the referee, so it is proposed and not accepted.
- **Normal states.** For $\tilde\omega=\sum_b\lambda_b\mathrm{Tr}(\rho_b\cdot)$ the GNS image is $M(O)e\cong\bigoplus_{b\in S}B(K_b)$. Cyclicity of $\tilde\Omega$ for $\mathfrak A_O$ needs Kaplansky and strong continuity of normal representations on bounded sets, which is now written. The conclusion concerns the GNS representation of the restriction $\omega|_{\mathfrak A_O}$. It is **not** a statement about $\pi_\omega(\mathfrak A_O)''$ on the whole global GNS space, which also contains the complement of $[\pi_\omega(\mathfrak A_O)\Omega_\omega]$. A remark now separates the two, and records that they coincide when $\Omega_\omega$ is cyclic for the weak closure.
- **Type III$_1$.** The old pointer "[GF93], location not pinned" is removed. I did not locate the statement in that paper. I read the following statements directly in the sources below. [GL96] Proposition 1.2: for a conformal precosheaf (isotony, unitary representation of the universal cover of $\mathrm{PSL}(2,\mathbb R)$ covariance, positive energy, locality, $U(G)$-invariant cyclic vacuum), $\mathbb C\Omega$ being the only invariant vectors is equivalent to the local algebras being factors, and "in this case they are type III$_1$ factors". The proof is by ergodicity of the modular group (their Corollary B.2). Longo's lectures state it as Proposition 6.2.9(ii) with the explicit proviso "unless $H$ is one-dimensional", proved via Proposition 6.6.5. Kawahigashi–Longo §2 cite [GL96] for it. The note now states these hypotheses and the consequence only for states, with no claim that any scaling limit is such a net.

## Half-$E_8$ section

Rigorous content: W8 as proved uses the braiding only through (N3) and splits in $\mathcal C$, so the number of charges equals $|\mathrm{Irr}|$ of the category carrying the Hom spaces. That gives $4$ for the four-label site, in each of the four sectors, and $18$ if one works in $Z(\mathcal C)$ with a full-support site, in each of the eighteen. Unproved inputs, all stated as hypotheses: (i) the existence of a central lift, taken from `half-e8-lifts.md`, whose H4 is unreviewed for the non-braiding claim and whose count I did not redo; (ii) that the four-tap bank with a half-braiding satisfies (N3), which is open (H5 there is proposed); (iii) the count $18$, which rests on a citation in that note that I did not reread. For the count I only checked that the table of simples there has $14+4=18$ entries. I make no comparison of the two nets.

## Not checked

- W3, W4, W6 and Lemma 0, taken as given as instructed.
- That the lattice sectors $z$ range over all of $\mathrm{Irr}$ in the faithfulness argument for the AF proposition. The argument uses vacuum padding only.
- The cited sources for the count $18$.

## Integration check

The coordinator checked the revised AF proof. At sufficiently fine scales the largest admissible block expands by the two-layer hull rule. The added detail and padding sites together contribute a nonzero tensor power of the full-support site. Every input summand therefore reaches every output block. The faithful local action also follows from Lemma 0 of [W7](../lift.md). The AF proposition is accepted. For the half-$E_8$ application, [H3–H5](../half-e8-lifts.md) now give the lift and the count. The padding and intertwining needed by (N3) use the unitary half-braiding and central empty channel of W7(b). The proof of W8.3 uses a nontrivial category to get infinite-dimensional blocks, now stated explicitly.
