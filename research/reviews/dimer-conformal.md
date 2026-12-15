# Source-check log and reading brief for `research/dimer-conformal.md`

*15 December 2026. Opus 5.5, the author of the note. This is a log of what was read and a brief for an independent reader. It is not a review by a different model, so W36 stays proposed.*

## Verdict

| Label | Status |
|---|---|
| W36 | **Proposed.** Awaiting a reader from a different model. Conditional on W34 and W35, both in preparation. |

## What was read

| Source | What was used | Result |
|---|---|---|
| [W24](../dirac-net.md) | §4 geometry and $\delta$, §6 Lemma on positive translations, Lemma C on $\mathrm{Conf}(E)$, item 6 on pointwise fixers, the S5 reading of Kawahigashi–Longo | Conventions $a_R=t-x$, $a_L=t+x$, first factor on $a_R$ and right arcs reflected agree with W36. The Lemma and Lemma C are used as stated. |
| [R10](../chiral-energy.md) | B1 spectral shift, B2 positivity and strong commutation of $\overline{L^\pm_0}$ and $H$, B3 sign of $c$ | Used in Theorem 7 items (3) and (4) and Proposition 8. |
| [R11](../integration.md) | I1 cocycle, I3 integration, continuity and cohomology class of the extension, I4 cross-chirality | Used in Lemma 3 and Theorem 7 item (4). |

Kawahigashi–Longo and Toledano Laredo were not reopened. They enter only as quoted in W24 (S5) and R11 (TL). The W31 spectra in V2 and V4 were taken from the coordinator's statement of W31 and not rederived.

## Brief for the reader

Please try to break the following.

1. **Lemma 1.** Check the choice of $c'$ and $d'$, positivity of the glued derivative, smoothness at $c'$, $a'$, $b'$, $d'$ and $\chi\in D$.
2. **Lemma 2.** Check smoothness of $X_t=(\chi-\mathrm{id})\circ\chi_t^{-1}$, its support, and the $C^m$ convergence of frozen flows. The higher-derivative Gronwall step is only sketched.
3. **Lemma 3.** Check that convergence in $PU(\mathcal H)$ lifts to strong convergence of suitably rephased representatives, and that the order of composition is irrelevant.
4. **Lemma 4.** Check that $g_L-\mathrm{id}$ is supported compactly in a lift of $K'$, and the use of N2 and N3.
5. **Theorem 5.** Check that $k=hr_s^{-1}$ maps the closed box into $\tilde O_{\tilde J}$ factorwise, and that $\nu=k'^{-1}k$ fixes a neighbourhood of $\pm\bar{\tilde L}$. Check that only rotations, not time covariance, are used.
6. **Lemma 6(3).** Check the causal complement on $E$ with all deck translates, and $(gO)'=g(O')$.
7. **Theorem 7(3).** Check that pointwise fixing in $E$ has a lift fixing the box pointwise, and that the lift ambiguity is $\delta$ only. W24 item 6 has a different ambiguity, through $\rho_\sigma$, for elements of $\mathrm{Diff}(\mathbb R)^2$. Check that the periodic extension of KL is the lift fixing the box.
8. **Theorem 7(4).** Check that the R11 cocycle vanishes on $\mathfrak{sl}_2\oplus\mathfrak{sl}_2$ and that a coboundary class splits the extension over the simply connected Möbius cover, with trivial character.
9. **Sign of V1.** Check the computation $e^{isL_0}T(f)e^{-isL_0}=T(f(\cdot-s))$ against the R11 convention $L_m\leftrightarrow-ie^{im\theta}\partial_\theta$, and whether W34 and W35 agree with it.
10. **Remark 9.** Check $Z=1\oplus i$ from $K\in\mathbb Z$ on NS and $K\in\frac14+\mathbb Z$ on R, and that no time periodicity is claimed.
11. **Proposition 8.** Check that the equal-sided boxes stay inside $P$ near its boundary, using the intermediate arc $I_1$.

## Not checked

- Whether W35 provides N6 (closure under strong\* limits on labels of arc unitaries) and N2 on all of $\mathcal H=\mathcal H_{\rm NS}\oplus\mathcal H_{\rm R}$.
- Whether W34 provides V3 with the reflected right arc, and V1 with the stated sign.
- $c^R=c^L=1$. It is not used.
- No numerics.

# Independent review of `research/dimer-conformal.md`

*Fable 5.2, 15 December 2026. A different model from the writer (Opus 5.5) and from the author of the criterion (GPT-6.3 Astra). Read were [AGENTS.md](../../AGENTS.md), the [README](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), the study, [W24](../dirac-net.md), [R10](../chiral-energy.md), [R11](../integration.md), [W31](../dimer-spectrum.md), [W34](../dimer-stress.md) and [W35](../dimer-net.md) with its review. Nothing in `archive/` was used and nothing was delegated. Kawahigashi–Longo and Toledano Laredo were not reopened. They enter as read in W24 (S5) and R11.*

## Verdict

| Label | Verdict |
|---|---|
| N1 to N5 | **Met** by W35 items 2, 4, 5 and 6. N6 of the first draft is the definition of $B(I)$ and is no hypothesis. |
| V1 to V4 | **Met** by W31 §1 and W34 items 4, 5, 7 and 8, with the signs of the study. |
| Lemmas 1 to 4, Theorem 5 | **Accepted.** |
| Lemma 6, Theorem 7 (1) to (3), (5) | **Accepted.** |
| Theorem 7 (4) | **Accepted with a new proof.** The cocycle argument was replaced. |
| Proposition 8 | **Accepted.** |
| Remark 9 | **Completed.** The period in time is exactly $4\pi$. |

W36 is accepted by a different model. It stays conditional on W34 and W35 and through them on W31 item 2, W33 and W20, W27, R10, R11 and W24. Lemma 2 cites a standard estimate that is only sketched.

## Results of the check

**Interface.**

- *Chirality.* W34 has $\varepsilon=+$ at lattice momentum $+\frac\pi2$, moving towards increasing $x$, with coordinate $a_R=t-x$ and samples on the reflected arc. This is the branch $R$ and the first factor of $\tilde G$. W24 uses the same assignment.
- *V1.* On a label $L^+_0-L^-_0$ is the sum of $\varepsilon|j|$ over the flips, because the weights $h_\sigma$ cancel. This is $P$ of W31, and W35 has $R_s=e^{-isP}$. So $R(s)=e^{is(\overline{L^L_0}-\overline{L^R_0})}$ exactly, the sign that the consistency check of §1 requires. W34 item 8 states the same rotation.
- *V2 and V4.* Label arithmetic. $K$ of W34 has eigenvalue $\sum|r|+2h_\sigma$, which is $E(\lambda)$ of W31.
- *V3.* W34 item 7 gives convergence of $e^{it\Theta^\varepsilon_n(f)}$ with adjoints along $T_n$, and item 8 puts these unitaries in arc algebras near the support, reflected for $\varepsilon=+$. W35 defines $B(I)$ as generated by all such limits.
- *R10 and R11.* W34 item 4 states (A), (V), (H), (B) with $H=K=L^+_0+L^-_0$. R11 uses the bracket $(f'g-fg')\partial_\theta$ and $\rho(\exp tX)=[e^{t\overline{\pi(X)}}]$. With this bracket $[L_0,L_m]=-mL_m$ forces $e^{is\overline{L_0}}$ to implement $\tau_s$, so no sign is free.
- *Kernel of $K$.* On labels $K$ vanishes only on the NS reference, since every flip in NS costs at least $\frac12$ and the R offset is $\frac14$.

**Proofs.**

- *Lemma 1.* The glued derivative is positive and smooth, $\chi=\psi$ near $[a',b']$ because the derivatives agree near the endpoints and the values agree there, and $\chi(d')=d'$ by the choice of the integral. $d'-c'<2\pi$ leaves room for the identity.
- *Lemma 2.* The linear path stays in $D$, fixes the complement of $C$ and gives a smooth field supported in $C$. Convergence of the frozen flows in every $C^m$ norm is the standard dependence of a flow on its field. The sketch is sound. It is not written to all orders.
- *Lemma 3.* $PU(\mathcal H)$ carries the quotient of the strong topology and is first countable. Phases can therefore be chosen along a sequence. Each factor lies in $B(J)$ by V3, so the order plays no role.
- *Lemma 4.* The supports of $g_L-\mathrm{id}$ and $g_R-\mathrm{id}$ were checked against the lifts of $K'$ and $-K'$. N2 and N3 with closures inside $I$ finish.
- *Theorem 5.* Only the rotation and local implementers are used. $k=hr_s^{-1}$ maps the closed box of $L$ into the box of $J$ factor by factor, Lemma 1 applies with $(c,d)=\tilde J$ and $-\tilde J$, and $\nu$ is the identity near the closed box.
- *Lemma 6.* The causal complement was recomputed over all deck translates. The conditions $\ell_k$ and $r_k$ are monotone in opposite directions, which gives one closed box per $m$.
- *Theorem 7 (1) to (3).* The only lift ambiguity is $\delta$, and $U(\delta)=R(2\pi)$ is scalar by V1 and V2. The ambiguity through $\rho_\sigma$ in W24 item 6 concerns elements of $\mathrm{Diff}(\mathbb R)^2$ and is handled as there.
- *Theorem 7 (4).* The first proof pulled back the central extension, used that the cocycle vanishes on $\mathfrak{sl}_2\oplus\mathfrak{sl}_2$ and split it. It left the comparison of the split generators with $\overline{T(X)}$ on a common domain unaddressed. The new proof avoids all of this. $T(X)\Omega=0$ for $X$ in $\mathfrak{sl}_2\oplus\mathfrak{sl}_2$, so every representative of $U(g)$ on the Möbius cover has $\Omega$ as an eigenvector. The representative that fixes $\Omega$ is a homomorphism, and continuity in $PU(\mathcal H)$ lifts because the phases are pinned at $\Omega$.
- *Theorem 7 (5).* Follows from (1) to (4), W24 Lemma C and the reading S5 of Kawahigashi–Longo in W24.
- *Proposition 8.* The equal-sided box lies within sup-distance $\frac34d$ of a point of the compact set, hence inside $P$. The time shift is as stated.
- *Remark 9.* $Z=1\oplus i$. For off-diagonal $X$ one finds $ZXZ^*=-i\Gamma X$. If $\mathrm{Ad}\,Z$ preserved $B(I)$ then $\Gamma=(\Gamma Z_I)Z_I^*$ would lie in $B(I)$, against W35 item 4. So $A(O+2\pi)\ne A(O)$ for every double cone. $Z^2=\Gamma$ preserves every $B(I)$, so the period is $4\pi$. The first draft left this open.

## The strongest theorem the chain permits

*Setting.* $\mathcal C$ a unitary fusion category, $B$ simple and self-dual with $d_B>1$, $Y=1\oplus B$, rings $K_{1,n}$ with $n=4L$, label maps $T_n\colon\mathcal H\to K_{1,n}$ on $\mathcal H=\mathcal H_{\rm NS}\oplus\mathcal H_{\rm R}$.

*Statement, conditional on W20, W27, W31 item 2, W33, W34, W35, R10, R11 and W24.*

1. The strong\* limits along $T_n$ of uniformly bounded operators of lattice arc algebras generate a net $B(I)=D_I(\mathcal A_{NS}(I))\vee\{Z_I\}''$ on $\mathcal H$. It is isotone, local, Haag dual, irreducible and rotation covariant, and the NS vacuum is cyclic and separating for every arc.
2. Smeared lattice stress exponentials built from the bonds converge along $T_n$ to $e^{i\overline{T^\sigma(f)}}$, and the limits integrate to a strongly continuous projective representation $U$ of $D_R\times D_L$ with $c^R=c^L=1$.
3. $A(gO_I)=U(g)B(I)U(g)^*$ is a well defined net on the Einstein cylinder. It is isotone, local, Haag dual and covariant under $\mathrm{Conf}(E)$ through $U$. Diffeomorphisms that fix a double cone pointwise act trivially on its algebra. An honest representation $V$ of the product of Möbius covers has positive energy and $\Omega$ as its only invariant vector, cyclic and separating for every double cone. On the double cones of one Minkowski chart this is a local conformal net in the sense of Kawahigashi and Longo.
4. Every $A(O)$ is generated by time translates of time-zero arc algebras. The net has period exactly $4\pi$ in time.
5. If the penalties annihilate the bands (W28) and the complement is gapped (W29 or W30), then $\mathcal H$ is the low-energy space of $K_n$ in the sense of W31. The spectral projections of fixed levels converge, the compressed heat converges in norm and $e^{isK_n}$ converges along $T_n$.
6. If $Y$ has a half-braiding with central vacancy, the compressions of the tower algebras of the arc under $W$ are exactly $B(I)$ (W35 item 7).

*Sense of convergence.* Everything is convergence along $T_n$ on fixed vectors of $\mathcal H$, for uniformly bounded families and their adjoints. There is no norm convergence, no convergence of algebras and no statement off the range of $T_n$ except the gap of point 5. Implementers of flows of local vector fields are label limits. Implementers of general local diffeomorphisms are strong limits on $\mathcal H$ of products of these, an iterated limit. Double cones not based at time zero are generated and are not limits.

## Decisive gaps

- *Acceptance of the inputs.* W31 to W34 are proposed. W28 and W29 or W30 are needed for point 5 only.
- *The category is not recovered.* The limit is the free Dirac fermion on the even subspace in two spin structures, joined by a local swap. It depends on $\mathcal C$ only through $d_B>1$. No sector of the centre appears. Relative to the goal in AGENTS.md this is a rigorous CFT limit for a categorical family, not a CFT that realises the category.
- *The tower.* Whether $W$ is onto is open, so nothing is known on $(1-WW^*)\mathcal K$. The net lives on $\mathcal H$ and the compression of W35 item 7 is not a representation of the tower algebra.
- *Lattice locality of the dynamics.* Evolved lattice operators converge along $T_n$, but no Lieb–Robinson bound places them in arc algebras. Causal propagation holds in the limit by Theorem 5.
- *Lemma 2.* The $C^m$ estimate for frozen flows is standard and sketched.
- *Not checked.* Factoriality and type of $B(I)$, the split property, strong additivity, the sector theory and modular invariance. No identification with a compact boson is made.

## Sources

No external source was opened in this review. S5 (Kawahigashi–Longo, pp. 6 to 8) is used as recorded in W24, and Toledano Laredo as recorded in R11. With the new proof of Theorem 7(4), Proposition 5.3.1 of Toledano Laredo is no longer used. Only the continuity of $\rho$ and the formula for $\rho(\exp tX)$ from R11 I3 remain.

## Corrections made to the study

1. Theorem 7(4) has a new proof and states $V(\exp X)=e^{i\overline{T(X)}}$.
2. Remark 9 proves the period $4\pi$ and excludes $2\pi$.
3. §1 records where each of N1 to N5 and V1 to V4 comes from. §5 is now the checked interface, and N6 is removed as a hypothesis.
4. The sentence after Proposition 8 states in what sense double cone algebras come from the lattice.
5. §6 names irreducibility as proved in W35 and states the iterated limit for diffeomorphisms.

## Diagnostics

None were run.

## Third reading, Sonnet 5.5, of Fable's additions and the time period

*15 December 2026. Sonnet 5.5 did not write W36, which is by Opus 5.5 with an independent review by Fable 5.2. This reading covers Fable's additions, namely the interface of §1 and §5, the new proof of Theorem 7(4) and Remark 9. It also covers the points the coordinator named, which are the local flows and the full group, the Möbius argument, the consistency checks and the exact period. Read were [AGENTS.md](../../AGENTS.md), the [README](../../README.md), the [overview](../../notes/overview.md), the [register](../README.md), the study, [W24](../dirac-net.md) items 5 and 6 and Lemma C, [R10](../chiral-energy.md) §1 and §2, [W34](../dimer-stress.md), [W35](../dimer-net.md) with its reviews and [W31](../dimer-spectrum.md) §1 and item 2. Kawahigashi–Longo and Toledano Laredo were not reopened. Nothing in `archive/` was used and nothing was delegated. The only numerics are the scratch run on Lemma 2 in §7 of the study.*

### Verdict

| Part | Verdict |
|---|---|
| Interface N1 to N5, V1 to V4 | **Correct** |
| Consistency of V1 with V3 | **Correct** |
| Lemma 1 | **Correct** |
| Lemma 2 | **Correct**, the smooth convergence step is now written out |
| Lemma 3, local flows to the full local group | **Correct** |
| Lemma 4, Theorem 5 | **Correct** |
| Theorem 7(4), the honest Möbius argument | **Correct** |
| Proposition 8 | **Correct** |
| Remark 9 (a) and (b), $4\pi$ is a period and $2\pi$ is not | **Correct** |
| Remark 9 (c), no time outside $2\pi\mathbb Z$ is a period | **New, proposed**, one reader |
| Remark 9 (d), setwise period $4\pi$ against unitary period $8\pi$ | **Correct** |

### The connection, step by step

- *Frame of V1 and V3.* $\mathrm{Ad}\,e^{isL_0}$ sends $T(f)$ to $T(f(\cdot-s))$, since $e^{isL_0}L_me^{-isL_0}=e^{-ims}L_m$ and $f(\cdot-s)$ has coefficients $\hat f_me^{-ims}$. So $e^{is(L^L_0-L^R_0)}$ moves left supports by $+s$ and right supports by $-s$. The right supports live on $-I$, so they go to $-(I+s)$. This is N5, and it equals $R_s=e^{-isP}$ with $P=L^R_0-L^L_0$ on labels, the rotation of W31 item 7. Lattice sites move by $+1$ under $U$.
- *Lemma 1.* The glued derivative is positive and smooth, since it equals $1$ near $c'$ and $d'$ and $\psi'$ near $a'$ and $b'$. The integrals $\psi(a')-c'$ and $d'-\psi(b')$ are positive by the choice of $c',d'$. Then $\chi=\psi$ near $[a',b']$, $\chi(d')=d'$, and $d'-c'<2\pi$ leaves room for the identity.
- *Lemma 2.* $\chi_t=\mathrm{id}+t(\chi-\mathrm{id})$ has derivative $(1-t)+t\chi'>0$, is the identity outside $C+2\pi\mathbb Z$ and maps $C$ onto itself. So $\chi_t^{-1}$ is the identity off $C+2\pi\mathbb Z$ and $X_t=(\chi-\mathrm{id})\circ\chi_t^{-1}$ is smooth, periodic, supported in $C+2\pi\mathbb Z$, with $\partial_t\chi_t=X_t\circ\chi_t$. The frozen composition is the flow of $Y_t=X_{\lceil Nt\rceil/N}$. The estimate $\|F_N-\chi\|_{C^m}\le c_mN^{-1}$ follows from Gronwall at order $0$ and, at order $m$, from the linear equation for $\partial^m\Phi_t-\partial^m\Psi_t$ with a Faà di Bruno source built from lower differences. I wrote the induction into the study and it uses only bounds on $X$ in $C^{m+1}$. A scratch run gave errors that halve as $N$ doubles, in $C^0$ and in finite difference $C^1$.
- *Lemma 3.* Each factor is $[e^{iT^L(X_{k/N}/N)}]$, a representative in $B(J)$ by V3, since the field is real and supported in a compact subset of $J$. The quotient $U(\mathcal H)\to PU(\mathcal H)$ is open and the strong topology is metrisable, so $[W_N]\to[W]$ gives phases with $\lambda_NW_N\to W$ strongly. $B(J)$ is strongly closed and contains scalars, so $W\in B(J)$. The order of factors is irrelevant. The right factor is the same on $-J$.
- *Lemma 4 and Theorem 5.* The supports of $g_L-\mathrm{id}$ and $g_R-\mathrm{id}$ are compact in lifts of $K'$ and $-K'$. N2 and N3 close the argument. In Theorem 5, $k=hr_s^{-1}$ maps the closed box of $L$ into $\tilde O_{\tilde J}$ factorwise. Lemma 1 supplies $\chi_L,\chi_R$, and $\nu=k'^{-1}k$ is the identity near the closed box. So $U(\nu)\in B(N)'\subset B(L)'$ and $U(k')\in\mathbb T\,B(J)$. Then $U(k)B(L)U(k)^*=U(k')B(L)U(k')^*\subset B(J)$. Only rotations and local implementers enter.
- *Theorem 7(4), the Möbius argument.* $K\Omega=0$ and $0\le L^\sigma_0\le K$ give $L^\sigma_0\Omega=0$. R10 B1 gives $L^\sigma_1\Omega=0$ and $[L_1,L_{-1}]=2L_0$ has no central term, so $\|L_{-1}\Omega\|^2=\|L_1\Omega\|^2+2\langle\Omega,L_0\Omega\rangle=0$. Hence $T(X)\Omega=0$ for every $X$ in $\mathfrak{sl}_2\oplus\mathfrak{sl}_2$. Every representative of $U(g)$ for $g$ in the connected Möbius cover therefore has $\Omega$ as an eigenvector. The representative fixing $\Omega$ is unique and multiplicative, and the phases of $\lambda_nV(g_n)\to V(g)$ are pinned by $\Omega$, so $V$ is strongly continuous. No cocycle or splitting is used. Invariant vectors have $L^R_0\xi=L^L_0\xi=0$, so lie in $\mathbb C\Omega$. Cyclicity follows from $A(O)\Omega=V(g)B(I)\Omega$ and N4, and separation from Haag duality.
- *Theorem 7(1) to (3) and (5).* The only lift ambiguity of a double cone is $\delta$, and $U(\delta)=[e^{2\pi i(L^L_0-L^R_0)}]=1$ by V2. The pointwise-fixer statement uses a lift that fixes the box and Lemma 4.
- *Odd–odd parity.* On NS the full turns of the two factors are $(-1)^{N_R}$ and $(-1)^{N_L}$ with $N_R+N_L$ even, so $U(\rho_R)$ is not scalar, as W24 item 5 says, while $U(\delta)$ and $U(\rho_R\rho_L)$ are $1$. On R, $U(\rho_R)=U(\rho_L)=e^{i\pi/4}$. So $Z=U(\rho_R\rho_L)=1\oplus i$.
- *Proposition 8.* The equal-sided boxes are inside $P$ by the choice $\eta<d/4$ and the intermediate arc $I_1$. The time shift is as stated.

### The period

**Decision.** The exact statement is $\mathrm{Per}=4\pi\mathbb Z$, where $\mathrm{Per}$ is the set of $t$ with $A(O+t)=A(O)$ for every double cone. It is now in Remark 9 as a Claim, with parts (a) to (d). Parts (a) and (b) are Fable's and I have checked them. Part (c) is new and has only me as reader.

- *(a).* $Z^2=e^{4\pi iK}=\Gamma$. $\mathrm{Ad}\,\Gamma$ fixes the diagonal part of $B(I)$ and reverses the off-diagonal part, and every $U(g)$ is diagonal. So every $A(O)$ is preserved and $A(O+4\pi m)=A(O)$.
- *(b).* For an off-diagonal $X$ one finds $ZXZ^*=-i\Gamma X$. If $\mathrm{Ad}\,Z$ preserved $B(I)$, then $\Gamma Z_I\in B(I)$ and $\Gamma=(\Gamma Z_I)Z_I^*\in B(I)$, against W35 item 4. Conjugation by $U(g)$ carries this to every $gO_I$, because $\rho_R\rho_L$ is central and so $\mathrm{Ad}\,Z$ commutes with $\mathrm{Ad}\,U(g)$.
- *(c).* Let $t\notin2\pi\mathbb Z$ and $I$ be any arc. $I+t$ has the length of $I$ and differs from $I$ modulo $2\pi$, so it is not contained in $\bar I$, and $(I+t)\cap I'$ is open and non-empty. Take a compact interval $J\subset I$ with $J+t\subset I'$, a unit vector $f$ on $J$ in the component $\varepsilon=-1$, and $X=\rho_I(a^*(f)a(f))\in B(I)$ by W35 item 3. On NS Fock space $e^{itK}a^*(h\otimes e_-)e^{-itK}=a^*(h(\cdot-t)\otimes e_-)$, because $K$ is the normal ordered second quantisation of $e_{\varepsilon,j}\mapsto\varepsilon je_{\varepsilon,j}$. So the NS corner of $X'=e^{itK}Xe^{-itK}$ is $\rho^+_{I'}(N_h)$ with $h$ supported in $J+t\subset I'$, the sign of the antiperiodic lift being absorbed by evenness. For a unit $\psi\perp h$ on $J+t$ put $y=a^*(h)a(\psi)+a^*(\psi)a(h)$ and $Y=\rho_{I'}(y)\in B(I')$. Then $[N_h,y]=a^*(h)a(\psi)-a^*(\psi)a(h)$, which sends $a^*(\psi)\Omega_{\rm F}$ to $a^*(h)\Omega_{\rm F}$ in the Fock representation and is therefore non-zero in $\mathfrak A(I')$. The representation $\rho^+_{I'}$ is faithful because the even part of a CAR algebra over an infinite dimensional space is simple, a standard fact I recalled and did not look up. Both $X'$ and $Y$ are diagonal, so the NS corner of $[X',Y]$ is $\rho^+_{I'}([N_h,y])\ne0$. If $A(O_I+t)=B(I)$ then $X'\in B(I)$ commutes with $Y\in B(I')=B(I)'$ by W35 items 2 and 4. This is a contradiction. It uses neither $Z_I$ nor any compression, and only the diagonal corner on NS.
- *(d).* The unitary $e^{itK}$ is scalar only if it is $1$ on the vacuum, so $t\in2\pi\mathbb Z$ from $K=1$ on NS. On R the lowest eigenvalue is $\frac14$ and $e^{it/4}=1$ forces $8\pi\mid t$. So the unitary period is $8\pi$. The class of $Z$ has order $4$ in $PU(\mathcal H)$. The setwise period is $4\pi$ because $e^{4\pi iK}=\Gamma$ is not scalar yet preserves every local algebra. It acts as the grading on the swap, and lies in neither $B(I)$ nor $B(I)'$. The period $2\pi$ belongs to the NS net of W24 alone.

### Changes made

- Header, summary line, Lemma 2 proof, Remark 9 and §7 of the study.
- Remark 9 previously said the NS comparison "differs from W24 item 5". On NS the two agree and the difference is the summand R. The sentence now says so.
- The stale gap on Lemma 2 is replaced by the statement that the estimate is written out and has one reader.

### Gaps across these steps

- W31 item 2, W33 and W32 are proposed. W34, W35 and W36 are conditional on them, and the register has no row for W28 to W36.
- Lemma 2 and Remark 9(c) have one reader, me. Remark 9(c) also rests on the simplicity of the even CAR algebra, recalled and not looked up.
- The implementer of a general local diffeomorphism is an iterated strong limit, not one lattice limit.
- Lemma 3 uses continuity of $U$ in the $C^\infty$ topology and the exponential map of R11 as read there. Toledano Laredo was not reopened.
- Factoriality and type of $B(I)$, the split property, strong additivity, sectors and modular invariance remain unchecked. The category enters only through $d_B>1$.

## Integration review by GPT-6.3 Astra, 15 December 2026

I rederived the additions by Sonnet. In Lemma 2 the comparison of the two flows at derivative order $m$ has just one unknown of that order in the homogeneous term. The remaining terms are bounded by the maximum error in the fields through order $m$ by induction, boundedness of the approximate flow derivatives and the Lipschitz bound at order $m$. The time equations hold almost everywhere across the finitely many step boundaries. Gronwall applies to their integrals. This proves convergence in every fixed smooth seminorm.

In Remark 9(c), choose the one-branch packet short enough that its time translate is strictly inside the complement. The commutator with the second bilinear there is a nonzero two-mode operator. A third orthogonal mode exchanges parities without changing that commutator, so restricting to even vectors cannot kill it. The text now uses this direct check. Thus a common time period must lie in $2\pi\mathbb Z$. Conjugation of the local swap by $1\oplus i$ then excludes odd multiples of $2\pi$. I accept Lemma 2 and Remark 9 including the distinction between the $4\pi$ return of algebras and the $8\pi$ return of unitaries. This uses the spectral and local inputs as checked in W31, W34 and W35.
