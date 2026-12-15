# Every charged sector of the six-flavour model occurs once

*15 December 2026. T11. Opus 5.5 developed the conjecture by GPT-6.3 Astra, who reviewed the proof. [Reviews](reviews/tricritical-orbits.md).*

**Question.** In one chirality of T1, what is the multiplicity $\mu_\lambda$ of each charge $\lambda=(j_3,j_c,q_Z,q_W)$ in the positive-mode highest space of T9? Does a symmetry relate different charge sectors?

**Answer in brief.** $\mu_\lambda=1$ for every $\lambda$ allowed by the two centre parities and the level bounds $j_3\le\frac32$, $j_c\le1$, and $\mu_\lambda=0$ otherwise. Two shifts of the Fermi level of chosen species give unitaries that commute with every coset mode. They act on charges by a free $\mathbb Z^2$ action with six orbits. Each orbit carries one of the six tricritical weights, and its representative with $q_Z\in\{0,1\}$, $q_W=0$ has $\mu=1$ by a finite count with norms and no numerics. With global neutrality, the two-branch space is $\bigoplus_{\lambda}L(h_\lambda)\otimes L(h_\lambda)$ over all allowed $\lambda$, which consists of six free $\mathbb Z^2$ orbits. One point per orbit gives the six diagonal pairs of representations. This leaves their local fields undetermined. No local way of choosing that point is claimed.

## 1. Setting and inputs

The notation is that of [T1](tricritical-currents.md) and [T9](tricritical-charges.md). One branch has species $i=(s,c)$ in the four-block $Z$, with spin $s$ and colour $c$, and $i=(s,W)$ in the two-block. The levels are $t\in\mathbb Z+\frac12$, and $t<0$ is filled in $\Omega$. $\mathcal D_{\rm fin}$ is the span of finite-flip words. The currents obey $[J^A_m,J^B_n]=J^{[A,B]}_{m+n}+m\operatorname{Tr}_6(AB)\delta_{m+n,0}$. For each triplet, write $E,F,H$ for the currents of $\sigma_+,\sigma_-,\sigma_3$ in its embedding. Then $[E_m,F_n]=H_{m+n}+km\delta_{m+n,0}$, $[H_m,E_n]=2E_{m+n}$ and $[H_m,H_n]=2km\delta_{m+n,0}$, with $k=3$ for spin and $k=2$ for colour. On a vector of $G$-weight $m$ in a triplet, $H_0=2m$. $J^Z$ and $J^W$ have levels $4$ and $2$, and $J^Z_0=q_Z$, $J^W_0=q_W$.

We use three results of T9.
- T9 Proposition 1. $\overline{\mathcal P}=\bigoplus_\lambda V_\lambda\otimes M_\lambda$, the coset modes act on $M_\lambda$, and $S_0=C_\lambda$ there.
- T9 Lemma 2. $M_\lambda\cong L(\frac7{10},h_\lambda)\otimes\mathbb C^{\mu_\lambda}$ with $h_\lambda\equiv\frac{q_Z+q_W}2-C_\lambda\pmod1$, and $\mu_\lambda=\dim\operatorname{Hom}_G(V_\lambda,\mathcal P_{D=C_\lambda+h_\lambda})$. The centre gives $2j_3\equiv q_Z+q_W$ and $2j_c\equiv q_Z\pmod 2$.
- T9 Proposition 3. $\mu=1$ for $(\frac12,\frac12,1,0)$, at $D=\frac12$.

Let $\mathsf L$ be the set of $\lambda$ with $2j_3\equiv q_Z+q_W$, $2j_c\equiv q_Z\pmod2$, $0\le j_3\le\frac32$ and $0\le j_c\le1$.

**Relation to T9.** The representative $(1,0,0,0)$ lies above the neutral bottom. Proposition 6 below proves its multiplicity directly. It also supplies a proof for weight $\frac32$, which T9 tested numerically.

## 2. Results

**Lemma 1 (level bounds).** If $v\in\mathcal P$ is a highest-weight vector of spin $j$ for a triplet of level $k$, then $\|E_{-1}v\|^2=(k-2j)\|v\|^2$. Hence $\mu_\lambda=0$ unless $j_3\le\frac32$ and $j_c\le1$.

*Proof.* $E_{-1}^*=F_1$ on $\mathcal D_{\rm fin}$ and $F_1v=0$, so $\|E_{-1}v\|^2=\langle v,[F_1,E_{-1}]v\rangle=\langle v,(k-H_0)v\rangle$, and $H_0v=2jv$. ∎

**Lemma 2 (shift implementers).** For a species $i$ let $u_i$ be the one-particle unitary $e_{t,i}\mapsto e_{t+1,i}$, which fixes the other species. There is a unitary $R_i$ that maps $\mathcal D_{\rm fin}$ onto itself, with $R_ic(f)R_i^*=c(u_if)$ for all $f$ and $R_i\Omega=c^*_{1/2,i}\Omega$. For $j\ne i$, $R_iR_j=-R_jR_i$.

*Proof.* The map $c(f)\mapsto c(u_if)$ is a $*$-automorphism $\alpha$ of the CAR algebra. $\Omega_i'=c^*_{1/2,i}\Omega$ is annihilated by $c(u_ie)$ for every empty level $e$ of $\Omega$ and by $c^*(u_ie)$ for every filled one. A Fock vector is fixed up to phase by these conditions, so $\langle\Omega_i',\alpha(x)\Omega_i'\rangle=\langle\Omega,x\Omega\rangle$ for every CAR element $x$. Hence $x\Omega\mapsto\alpha(x)\Omega_i'$ is well defined and isometric. Its image contains every finite word on $\Omega_i'$, and these span $\mathcal D_{\rm fin}$ since $\Omega=c_{1/2,i}\Omega_i'$. For $j\ne i$ the two products implement the same automorphism, so they differ by a phase. On $\Omega$ they give $c^*_{1/2,j}c^*_{1/2,i}\Omega$ and $c^*_{1/2,i}c^*_{1/2,j}\Omega$. ∎

The two shifts used below are
$$
U_A=R_{(\uparrow,c\uparrow)}R_{(\downarrow,c\uparrow)},\qquad
U_B=R_{(\uparrow,c\uparrow)}R_{(\uparrow,c\downarrow)}R_{(\uparrow,W)} .
$$
$U_A$ raises every colour-up level of the four-block by one, and $U_B$ every spin-up level of both blocks. Write $S$ for the shifted set of species, $\sigma_i=1$ for $i\in S$ and $\sigma_i=0$ otherwise.

**Proposition 3 (flow of the modes).** On $\mathcal D_{\rm fin}$ the following identities hold for $U\in\{U_A,U_B\}$.
1. The $(i,j)$ bilinear of mode $m$ goes to the $(i,j)$ bilinear of mode $m-\sigma_i+\sigma_j$, except that $UN_iU^*=N_i-\sigma_i$ for the relative numbers.
2. For $U_A$ the colour triplet flows, $E_m\mapsto E_{m-1}$, $F_m\mapsto F_{m+1}$, $H_m\mapsto H_m-2\delta_{m,0}$, and $J^Z_m\mapsto J^Z_m-2\delta_{m,0}$. The spin currents and $J^W$ are fixed. For $U_B$ the spin triplet flows in the same way with $H_0\mapsto H_0-3$, $J^Z_0\mapsto J^Z_0-2$ and $J^W_0\mapsto J^W_0-1$. The colour currents are fixed.
3. $UL^{\rm cos}_mU^*=L^{\rm cos}_m$ for every $m$.

*Proof.* (1) For $m\ne0$ or $i\ne j$ the bilinear needs no normal ordering, and conjugation term by term reindexes $t$. For $N_i$, both sides have the same commutator with every $c_{s,j}$ and $c^*_{s,j}$. Two such operators differ by a scalar, since $\mathcal D_{\rm fin}$ is generated from the unique vacuum. The scalar follows from $UN_iU^*\,U\Omega=0$. (2) is (1) read in each block. $E$ moves a spin-down or colour-down particle into the shifted species.

(3) The same comparison of commutators gives $UL_mU^*=L_m-N_{S,m}+\frac{|S|}2\delta_{m,0}$, where $N_{S,m}=\sum_{i\in S}J^{(ii)}_m$. For $m\ne0$ the expectation of the difference on $U\Omega$ vanishes since those terms move a mode to a different level. At $m=0$ the constant comes from $D(U\Omega)=\frac{|S|}2U\Omega$. Next apply the flow of (2) to the Sugawara sums. For a triplet of level $k$, $\sum_aJ^aJ^a=\frac12HH+EF+FE$. Under $E_m\mapsto E_{m-1}$, $F_m\mapsto F_{m+1}$, $H_m\mapsto H_m-k\delta_{m,0}$, the ordering in the $EF$ sum differs from normal ordering only at $F_0$, which gives $-[E_m,F_0]=-H_m$. In the $FE$ sum it differs only at $E_{-1}$, which gives $[F_{m+1},E_{-1}]=-H_m+k\delta_{m,0}$. The $HH$ sum gives $-kH_m+\frac{k^2}2\delta_{m,0}$. Dividing by $2(k+2)$,
$$
S^{\rm trip}_m\mapsto S^{\rm trip}_m-\tfrac12H_m+\tfrac k4\delta_{m,0}.
$$
A number direction of level $k$ with $J_0\mapsto J_0-s$ gives $S_m\mapsto S_m-\frac skJ_m+\frac{s^2}{2k}\delta_{m,0}$. All sums act finitely on $\mathcal D_{\rm fin}$, as in T1 §2. For $U_A$ the total change of $S_m$ is $-\frac12(H^c_m+J^Z_m)+(\frac12+\frac12)\delta_{m,0}$. Since $N_S=\frac12(J^Z+H^c)$ is the colour-up number and $|S|=2$, this equals the change of $L_m$. For $U_B$ the change is $-\frac12(H^s_m+J^Z_m+J^W_m)+(\frac34+\frac12+\frac14)\delta_{m,0}$. This equals $-N_{S,m}+\frac32\delta_{m,0}$, since $N_S$ is the spin-up number and $|S|=3$. ∎

**Proposition 4 (sector bijection).** Define on charges
$$
A:(j_3,j_c,q_Z,q_W)\mapsto(j_3,\,1-j_c,\,q_Z+2,\,q_W),\qquad
B:(j_3,j_c,q_Z,q_W)\mapsto(\tfrac32-j_3,\,j_c,\,q_Z+2,\,q_W+1).
$$
For every $\lambda\in\mathsf L$, $U_A$ restricts to a unitary $M_\lambda\to M_{A\lambda}$ intertwining all coset modes, and $U_B$ similarly to $M_\lambda\to M_{B\lambda}$. Hence $\mu_{A\lambda}=\mu_\lambda=\mu_{B\lambda}$ and $h$ is constant on orbits.

*Proof.* Identify $M_\lambda$ with the vectors of $\mathcal P$ that are spin-highest of weight $j_3$, colour-lowest of weight $-j_c$, and of charge $(q_Z,q_W)$. These vectors are the image of one fixed weight vector of $V_\lambda$ under $\operatorname{Hom}_G(V_\lambda,\mathcal P)$, and the coset modes preserve them. Let $\xi$ be such a vector and $m\ge1$. By Proposition 3, $U_A^*J_mU_A$ is a mode of index at least one, except $U_A^*F_1U_A=F_0$, and $F_0\xi=0$. Hence $U_A\xi\in\mathcal P$. Also $E_0U_A\xi=U_AE_1\xi=0$, $H_0U_A\xi=U_A(H_0+2)\xi$, and $J^Z_0U_A\xi=U_A(J^Z_0+2)\xi$. So $U_A\xi$ is colour-highest of weight $1-j_c$, spin-highest of weight $j_3$, and of charge $(q_Z+2,q_W)$. These vectors represent $M_{A\lambda}$. The same argument applied to $U_A^*$ gives the inverse, from colour-highest to colour-lowest. Proposition 3 (3) gives the intertwining. For $U_B$, exchange the roles of spin and colour. ∎

If $j_c>1$, the image would be colour-highest of negative weight, hence zero. This gives a second proof of Lemma 1.

**Lemma 5 (orbits).** $A$ and $B$ preserve $\mathsf L$ and generate a free action of $\mathbb Z^2$ on it. Each orbit meets $\{q_Z\in\{0,1\},\,q_W=0\}$ exactly once. There are six orbits, with representatives

| representative $\lambda$ | $C_\lambda$ | $h_\lambda$ | grade $C_\lambda+h_\lambda$ |
|---|---|---|---|
| $(0,0,0,0)$ | $0$ | $0$ | $0$ |
| $(1,1,0,0)$ | $\frac9{10}$ | $\frac1{10}$ | $1$ |
| $(1,0,0,0)$ | $\frac25$ | $\frac35$ | $1$ |
| $(0,1,0,0)$ | $\frac12$ | $\frac32$ | $2$ |
| $(\frac32,\frac12,1,0)$ | $\frac{17}{16}$ | $\frac7{16}$ | $\frac32$ |
| $(\frac12,\frac12,1,0)$ | $\frac{37}{80}$ | $\frac3{80}$ | $\frac12$ |

*Proof.* The parities are preserved, since $2(1-j_c)\equiv2j_c$ and $3-2j_3\equiv1+2j_3\pmod2$. The bounds are preserved by the reflections. $A$ and $B$ commute, and $A^aB^b$ moves $(q_Z,q_W)$ by $(2a+2b,b)$. This is zero only for $a=b=0$, so the action is free. Choose $b=-q_W$ and then the unique $a$ with $q_Z+2a+2b\in\{0,1\}$. For $q_Z=q_W=0$ the parities force integral spins, which gives four representatives. For $q_Z=1$ they give $j_c=\frac12$ and $j_3\in\{\frac12,\frac32\}$. The weights follow from T9 Lemma 2. ∎

**Proposition 6 (six multiplicities).** $\mu_\lambda=1$ at each representative of Lemma 5.

*Proof.* By T9 Lemma 2, $\mu_\lambda$ is the multiplicity of $V_\lambda$ in $\mathcal P_D$, the grade-$D$ part of charge $(q_Z,q_W)$ with $D=C_\lambda+h_\lambda$. Let $\mathcal F_D$ be the corresponding Fock grade. By adjointness, $\mathcal P_D$ is the orthogonal complement in $\mathcal F_D$ of $\mathcal N_D=\sum_{m\ge1}\sum_AJ^A_{-m}\mathcal F_{D-m}$. The multiplicity is therefore the multiplicity in $\mathcal F_D$ minus that in $\mathcal N_D$.

- $(0,0,0,0)$. $\mathcal F_0=\mathbb C\Omega$.
- $(\frac12,\frac12,1,0)$. This is T9 Proposition 3.
- $(1,0,0,0)$ and $(1,1,0,0)$, at neutral $D=1$. $\mathcal F_1$ consists of one particle at $\frac12$ and one hole at $-\frac12$ in the same block. $Z\otimes Z^*$ gives $(0,0)+(1,0)+(0,1)+(1,1)$, and $W\otimes W^*$ gives $(0,0)+(1,0)$. $\mathcal N_1$ is spanned by the vectors $J^A_{-1}\Omega$, whose Gram matrix is $\operatorname{Tr}_6(A^*B)$ and so nondegenerate. They carry $(1,0)+(0,1)+2(0,0)$. What remains is one $(1,0)$ and one $(1,1)$.
- $(\frac32,\frac12,1,0)$, at $D=\frac32$ and charge $(1,0)$. The flip number is odd. One flip at $\frac32$ gives $(\frac12,\frac12)$. Three flips at $\pm\frac12$ give $\Lambda^2Z\otimes Z^*=((1,0)+(0,1))\otimes(\frac12,\frac12)$ and $Z\otimes W\otimes W^*=(\frac12,\frac12)\otimes((0,0)+(1,0))$. Each of the last two contains one $(\frac32,\frac12)$, so $\mathcal F_{3/2}$ has two. $\mathcal N_{3/2}=\sum_AJ^A_{-1}\mathcal F_{1/2}$, and $\mathcal F_{1/2}$ is one copy $w$ of $(\frac12,\frac12)$ in $\mathcal P$. Only the spin currents reach $(\frac32,\frac12)$, and they do so at most once. Lemma 1 gives $\|E^s_{-1}w\|^2=(3-1)\|w\|^2>0$ for spin-highest $w$. This vector has spin weight $\frac32$, and $\mathcal F_{3/2}$ has no spin above $\frac32$. So it lies in $(\frac32,\frac12)$, and one copy remains.
- $(0,1,0,0)$, at neutral $D=2$. In $\mathcal F_2$ the copies of $(0,1)$ come from three sources. There are two from a $Z$ particle–hole pair at energies $(\frac12,\frac32)$ or $(\frac32,\frac12)$, one from $\Lambda^2Z\otimes\Lambda^2Z^*$ and two from $(Z\otimes Z^*)\otimes(W\otimes W^*)$, through $(0,1)\otimes(0,0)$ and $(1,1)\otimes(1,0)$. $W$ pairs and $\Lambda^2W\otimes\Lambda^2W^*$ have no colour. That makes five. Write $\mathcal F_1=\operatorname{span}\{J^A_{-1}\Omega\}\oplus\mathcal P_1$. Then
$$
\mathcal N_2=\operatorname{span}\{J^A_{-2}\Omega,\ J^A_{-1}J^B_{-1}\Omega\}+\sum_AJ^A_{-1}\mathcal P_1 .
$$
In the first span, $J^A_{-1}J^B_{-1}-J^B_{-1}J^A_{-1}=J^{[A,B]}_{-2}$, so only the adjoint and $S^2(\text{adjoint})$ appear. They contain $(0,1)$ three times, represented by $Y_{-2}\Omega$, $Y_{-1}J^Z_{-1}\Omega$ and $Y_{-1}J^W_{-1}\Omega$. $S^2$ of the colour triplet has colour $0$ and $2$ only. For one colour component $Y=Y^3$ these three vectors are pairwise orthogonal, with squared norms $4$, $8$ and $4$. This uses $[Y_2,Y_{-1}]=0$, $[Y,Z]=[Y,W]=0$, $\operatorname{Tr}_6(YZ)=\operatorname{Tr}_6(ZW)=0$, $\operatorname{Tr}_6(Y^2)=2$, $\operatorname{Tr}_6(Z^2)=4$ and $\operatorname{Tr}_6(W^2)=2$. In the second summand, adjoint$\,\otimes\,((1,0)+(1,1))$ contains $(0,1)$ once, from $(1,0)\otimes(1,1)$. Take an equivariant orthonormal image $v^{ab}$ of $T^a\otimes T^b$ in the $(1,1)$ copy of $\mathcal P_1$, and set $\phi^b=\sum_aX^a_{-1}v^{ab}$. Then
$$
\|\phi^b\|^2=\sum_{a,a'}\langle v^{a'b},(3\delta_{aa'}+X^{[T^{a'},T^a]}_0)v^{ab}\rangle=(3+4)\sum_a\|v^{ab}\|^2>0 .
$$
Here $4$ is the adjoint Casimir $\sum_c\operatorname{ad}(T^c)^2=2\cdot1\cdot2$, since $\sum_{a,a'}\operatorname{Tr}(T^{a'}[[T^{a'},T^a],T^a])=4\sum_a\operatorname{Tr}(T^aT^a)$. The vacuum vectors have $L^{\rm cos}_0=0$ and $\phi^b$ has $L^{\rm cos}_0=\frac1{10}$. $L^{\rm cos}_0$ is symmetric on $\mathcal D_{\rm fin}$, so the four vectors are independent. Hence $\mathcal N_2$ holds exactly four copies of $(0,1)$, and one remains. ∎

**Theorem 7 (branching).** In one NS chirality,
$$
\overline{\mathcal P}\;\cong\;\bigoplus_{\lambda\in\mathsf L}V_\lambda\otimes L(\tfrac7{10},h_\lambda),
$$
each summand once. Here $h_\lambda$ is the weight of the orbit of $\lambda$ in Lemma 5, and $\mu_\lambda=0$ for $\lambda\notin\mathsf L$.

*Proof.* Outside $\mathsf L$ use the centre rules and Lemma 1. Inside, combine Propositions 4 and 6 with Lemma 5. ∎

For example, $(\frac12,0,0,1)=B(1,0,-2,0)=BA^{-1}(1,1,0,0)$ has weight $\frac1{10}$, and $(0,\frac12,1,-1)=B^{-1}A(\frac32,\frac12,1,0)$ has weight $\frac7{16}$, as in T9 Proposition 4. $(0,0,2,0)=A(0,1,0,0)$ has weight $\frac32$ at $D=2$.

**Proposition 8 (two branches).** Let $\mathcal N$ be the neutral space of T9 Proposition 6.
1. $\mathcal N\cong\bigoplus_{\lambda\in\mathsf L}L(h_\lambda)\otimes L(h_\lambda)$, each $\lambda$ once. Each weight $h$ labels one $\mathbb Z^2$ orbit, and so occurs once per orbit point.
2. On the two-branch Fock space, the paired shifts $\mathcal U_A=U_A^+(U_A^-)^{-1}$ and $\mathcal U_B=U_B^+(U_B^-)^{-1}$ commute exactly. Via the extremal-vector identifications of Proposition 4 they carry the multiplicity spaces $M^+_\lambda\otimes M^-_{\lambda^*}$ to $M^+_{A\lambda}\otimes M^-_{(A\lambda)^*}$, and similarly for $B$, intertwining the two chiral coset actions. This is a statement on multiplicity spaces, without applying the raw shifts to singlet lines.
3. On one branch, $U_AU_B=-U_BU_A$. Replacing $U_B$ by $U_B\,i^{J^Z_0}$ removes the sign without changing the action on coset modes.
4. Any operator on $\mathcal N$ that for every $\lambda$ maps its summand isometrically onto that of $A\lambda$, or of $B\lambda$, has no nonzero invariant vector.

*Proof.* (1) T9 Proposition 6 with $\mu_\lambda\mu_{\lambda^*}=1$. Note $\lambda^*\in\mathsf L$ and $h_{\lambda^*}=h_\lambda$. (2) $A^{-1}\lambda^*=(A\lambda)^*$, and $U_A^*$ maps colour-highest to colour-lowest, as in Proposition 4. By Lemma 2, two single-species shifts commute if the species coincide and anticommute otherwise, also across branches. $\mathcal U_A$ has four factors and $\mathcal U_B$ six. Of the $24$ pairs, exactly two involve the same species, $(\uparrow,c\uparrow)$ on each branch. So the sign is $(-1)^{22}=1$. (3) There are $2\cdot3-1=5$ anticommuting pairs. Also $U_Ai^{J^Z_0}U_A^*=i^{J^Z_0-2}=-i^{J^Z_0}$, and $i^{J^Z_0}$ commutes with every current and coset mode. (4) An invariant vector has equal norm on all sectors of an orbit, and every orbit is infinite. ∎

On multiplicity spaces use a compatible choice of extremal vectors. For $A$ take lowest colour on the positive branch and highest colour on the negative one. After the paired shift restore these choices by the corresponding horizontal Weyl rotations. For $B$ do the same for spin. The colour rotations commute with the spin-up shifts and the spin rotations commute with the colour-up shifts by Proposition 3. The two restored moves therefore commute. Equivalently, on each orbit one can fix intertwiners with a common copy of $L(h)\otimes L(h)$, choose a unit vector on every singlet line and translate the labels. The resulting bilateral translations have no invariant vector. These identifications of multiplicities do not make the original Fock shifts act on $\mathcal N$.

## 3. Open claims

- The paired shifts do not commute with the diagonal zero modes $J^A_{+,0}+J^A_{-,0}$, so they do not preserve $\mathcal N$ as operators. Item (2) of Proposition 8 acts through the multiplicity spaces. Whether a natural unitary on $\mathcal N$ itself, or on a lattice, implements the $\mathbb Z^2$ action is open.
- Whether a local lattice operator selects one point per orbit, or realises the quotient, is open. Nothing here alters the no-go statements of T9 Corollary 7.
- The Ramond sector is not treated.

## 4. Diagnostics

No numerics enter the proofs. As a consistency check, T9's Fock kernel helper, run outside the suite, gives: $(D,q_Z,q_W)=(1,0,0)$: one $(1,0)$ and one $(1,1)$. $(\frac32,\pm1,0)$: one each of $(\frac12,\frac12)$ and $(\frac32,\frac12)$. $(1,2,0)$: one each of $(0,1)$ and $(1,0)$. $(\frac32,2,1)$: one each of $(\frac12,0)$, $(\frac12,1)$ and $(\frac32,0)$. $(2,2,0)$: one each of $(0,0)$, $(1,0)$ and $(1,1)$. The charge $(0,0,2,0)=A(0,1,0,0)$ of weight $\frac32$ appears at $D=2$ as predicted. Every listed copy fits Theorem 7, either as a new highest-weight vector or as a coset descendant one grade above one.

## Scope

The results cover one NS chirality of the continuum Fock space of T1 and the neutral two-branch space of T9. They depend on T1 and on T9 Proposition 1, Lemma 2, Proposition 3 and Proposition 6, with the discrete-series input used in T9. The lattice realisation of the shifts, the Ramond sector and local nets on charged sectors are left open.
