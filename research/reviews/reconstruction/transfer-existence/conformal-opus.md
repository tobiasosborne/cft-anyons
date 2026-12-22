# Independent referee report on PR148.6–8

*22 December 2026 · Referee Claude Opus 5.6 (runtime model claude-opus-5-6). Study author GPT-6.3 Astra.*

Reviewed [the conformal module](../../../reconstruction/transfer-existence/conformal.md), all of §§1–3, at SHA-256
`2a2c462ed2462f3b7766c4df70c4abdcbb715815f84014afe4cca0d3370b332b`. The verdicts apply to those bytes only.

**Interface.** I took as given PR148.1–3 in `blocking.md` at `b66e5017a514d92206554d1c17b3f0a0354a2c6020ddd149412579ba6a2ab8bc` and PR148.4–5 in `limit.md` at `978d26be0979835307f397393d843788f66aa90496f26d00ca9038d459133806`. Their own reviews govern them. Only these parts of `limit.md` are used.

- The space $\mathcal H$ with its occupation basis and the energies (12).
- The explicit unitaries $W(f,g)$ of PR148.5 ⟨1⟩1 and the strong convergence of their finite products, with adjoints.
- PR148.5 ⟨1⟩2–4 and ⟨1⟩7, only for the statement that these are the **actual** limiting marks and that (14) is the actual transfer.

## Verdict by output

| Output | Verdict |
|---|---|
| PR148.6, local word and height algebras, exchange, regular grading | **Accepted.** |
| PR148.7, currents, preparation, irreducibility, braided copy | **Accepted with one wording repair (R1)** in ⟨1⟩4 ⟨2⟩1. |
| PR148.8, conformal nets, covariance of every charged letter, central charge, time and spin | **Accepted.** R2 supplies a missing remark on touching diamonds in ⟨1⟩6 ⟨2⟩2 and a shorter proof of locality. |

No counterexample was found and no finding blocks the author. The verdicts are conditional on the interface above.

## Does the argument import what it claims?

**No stress, chiral representation, current algebra or Hamiltonian is an input.** The currents (16) are linear in the recovered variables. The stress (20) is defined from them. The identity $H=L_0^++L_0^-$ is then proved from (12). It needs the linear dispersion $2\pi m$ and the ratio $A_m=2\pi\kappa m$, which PR148.4 derives from the face (5).

**What is supplied is the Gaussian class.** Compact lifts, no vortices, a quadratic cost and the stiffness $\kappa$ are chosen in PR148.1–2. Within that class the limit is a sum of compact free bosons, so conformality is verified by explicit computation. No general mechanism that forces conformality is exhibited. The step does not select the conformal theory either, by R3.

## Conventions, rederived

- **Letters.** With $M_f$ after $\tau_G$ on kets, $\tau_GM_h=e^{-i\int hG}M_h\tau_G$. This is (15). Hence $W(f,g)^*$ is a scalar times $W(-f,-g)$, and adjoints stay in every class of letters used here.
- **Commutator.** $[X(x),\Pi(y)]=i\delta(x-y)$ and $D^2=4\pi\kappa$ give $[J^s(h),J^{s'}(k)]=\delta_{s,s'}\frac i{2\pi}\int hk'$, which is (17).
- **Shift.** $e^{icP}$ sends the ket at $q$ to the one at $q-c$. This fixes the minus sign of $g$ in (19). Inserting (19) in (18) gives the density $-h'/(2\pi)$ on ray $s$ and zero on the other ray, in agreement with the commutator.
- **Energy.** $\frac12\sum_s(J_0^s)^2=p^2/(4\pi\kappa)+\pi\kappa w^2$ and $\frac12\big((J_0^+)^2-(J_0^-)^2\big)=pw$.
- **Exchange against spin.** For a charge $Q$ on one ray the exchange phase is $e^{i\pi Q^2}$ and $e^{2\pi iL_0}=e^{2\pi iQ^2/2}$. They agree, so the orientations of the braiding and of the rotation match.

## PR148.6, step by step

| Step | Check |
|---|---|
| ⟨1⟩1 | **Correct.** In A1 §1 the crossing is $c_{z,w}=e_{F(w)}$, a character of the grade for $\mathrm{Vec}_A$. A1 §2, result A1 item 4, gives $\tau_z=e_{\bar a}=\theta_z^{-1}$, so $\theta_z=e^{2\pi iab/d}$. "Right" and "left" are spatial positions. The spatially right charge is the first tensor factor, as in PR8 §2. |
| ⟨1⟩2 | **Correct.** In a chart of length one $G=g$. The left jump seen from the right is $2\pi\sigma'$, and the right jump seen from the left is zero. The ratio is $e^{2\pi ip_f\sigma'}$, which depends only on the residues. |
| ⟨1⟩3 | **Correct.** Translation by a turn multiplies the letter by $e^{2\pi ip_fw}$, evaluated after the shift, and moves $q$ by $-2\pi\sigma$. Both are trivial for neutral letters on every sector, and for height letters where $w\in\mathbb Z$. Separated letters then commute because $p_f\sigma'\in\mathbb Z$. |
| ⟨1⟩4 | **Correct.** $U$ commutes with every Borel function of $U^d$, and $U^d=W(df,0)$ up to a scalar is neutral. |
| ⟨1⟩QED | **Correct.** Conjugation by $V$ multiplies neutral letters by scalars. The $d$ character projections are weakly continuous, preserve $\mathcal B(I)$ and fix the neutral algebra. The multiplicity of $(0,b)$ is one, as for the regular algebra. |

## PR148.7, step by step

| Step | Check |
|---|---|
| ⟨1⟩1 | **Correct.** $J_m^s=(\sqrt{2A_m}/\sqrt2D)(a_c+is\,a_s)$ and $2A_m=mD^2$. |
| ⟨1⟩2 ⟨2⟩1 | **Correct.** With $P=1+H$, the operator $J^s(h)$ is symmetric on $\mathcal E$, maps $\mathcal E$ to itself, and satisfies the bound of E1 §3 Step 6 on itself and on $[P,J^s(h)]=-\sum m\hat h_mJ_m^s$. |
| ⟨1⟩2 ⟨2⟩2–QED | **Correct.** $W_M^*HW_M=H+\sum_sJ^s(\bar\rho_{s,M})+\frac12\sum_s\int\bar\rho_{s,M}^2$. The $k$th power passes to the limit between graph orders $k$ and zero. Closedness of $(1+H)^k$ gives $W\mathcal E\subset\mathcal E$, and adjoints are letters. |
| ⟨1⟩3 | **Correct.** $p_f=0$ and $\sigma=0$, so the letter is neutral. The winding part agrees since $\int xh'(sx)\,dx=-s\int h(sx)\,dx$. Convergence of generators on a common core gives convergence of the exponentials. |
| ⟨1⟩4 ⟨2⟩1 | **Repair R1.** The cutoff must equal one on a **neighbourhood** of $\operatorname{supp}F$. Equality on the support alone is not enough, since $F$ may have positive order. |
| ⟨1⟩4 ⟨2⟩2–QED | **Correct.** Real coefficients suffice after differentiation at zero, because the complex span is dense in each degree. |
| ⟨1⟩5 | **Correct.** One letter with integrals $p$ and $2\pi w$ carries the fibre at $(0,0)$ unitarily onto the fibre at $(p,w)$. Faithfulness uses commutation of neutral letters with **all** charged letters of a separated arc. |
| ⟨1⟩6 ⟨2⟩1 | **Correct.** $\|a_M\|^2=O(1/\log M)$ in the weighted norm. The limit $M\to\infty$ comes after the cutoff limit at fixed $M$. The constant test is included, so $J_0^\pm$ is recovered. |
| ⟨1⟩6 ⟨2⟩2–QED | **Correct.** The pair $(p+2\pi\kappa w,\,p-2\pi\kappa w)$ determines $(p,w)$. Matrix elements are differentiated between finite vectors, so no unbounded operator is applied to the output of the commutant. |
| ⟨1⟩7 ⟨2⟩1 | **Correct.** $U_x$ has grade $-x$, so $\rho_x$ on the vacuum space is the residue $-x$. This is the dual labelling of PR8 §2. |
| ⟨1⟩7 ⟨2⟩2 | **Correct.** $T_{x,y}\rho_x\rho_y(A)=U_{x+y}^*AU_yU_x=\rho_{x+y}(A)T_{x,y}$. Both triple products are $U_{x+y+z}^*U_zU_yU_x$, so the associator is trivial. |
| ⟨1⟩7 ⟨2⟩QED | **Correct.** With $x$ on the right, $U_xU_y=c_{-x,-y}U_yU_x=c_{x,y}U_yU_x$, hence $T_{y,x}=c_{x,y}T_{x,y}$. The exchange that is the identity when the first charge is on the right, as in A75 §2, is therefore the image of $c_{x,y}$ and not of its inverse. |

## PR148.8, step by step

| Step | Check |
|---|---|
| ⟨1⟩1 | **Correct.** The opposite-sign part is bounded by $\sqrt{e(e-m)}$ on energy $e$, and the remaining $m+1$ terms by $C_m(1+e)$. |
| ⟨1⟩2 | **Correct.** The two squared norms are $mq_s^2$ and $\frac12\sum_{j=1}^{m-1}j(m-j)=(m^3-m)/12$, with no cross term. Subtracting $2m\cdot q_s^2/2$ leaves the printed scalar. |
| ⟨1⟩3 | **Correct.** (A), (V), (H) and (B) of R10 §1 hold on the same $\mathcal E$. The factor $2\pi$ converts turns to radians. The lift acts on the whole joint space, so its multiplier is common to all residues. The deck $(1,-1)$ gives $e^{2\pi ipw}=\theta_{a,b}$. |
| ⟨1⟩4 | **Correct.** The shifted square is $L_m+\sum_j\rho_{m-j}J_j+\frac12\sum_j\rho_{m-j}\rho_j$. Its sum against $\hat h_m$ is (22). |
| ⟨1⟩5 | **Correct.** $k_t$ is a compact test on the line, and $-k_t'/(2\pi)$ is the change of density. The operator term $iJ^s(\dot k_t)=2\pi iJ^s(h\bar\rho_{s,t})$ cancels that of $2\pi iV_t^*[L^s(h),V_t]$. What remains is one scalar on the joint space, so $U_tWU_t^*$ is a constant phase times the moved letter. The sign agrees with $U_tJ^s(k)U_t^*=J^s(k\circ\psi_t^{-1})$, which follows from $[L_m,J_n]=-nJ_{m+n}$. |
| ⟨1⟩6 ⟨2⟩1 | **Correct.** $D\times D$ is generated by flows, as cited in R11 §3 I4. For $I_-=-I_+$ the inverse of (18) returns exactly the letters of §1. |
| ⟨1⟩6 ⟨2⟩2 | **Correct, with a missing remark.** Diamonds may touch, and the printed endpoint argument needs strict inequalities. Every letter has compact support in an open diamond, so shrink both diamonds first. R2 proves the statement directly. |
| ⟨1⟩6 ⟨2⟩3 | **Correct.** Differences of density with integral zero have compact primitives in the same interval. The partition pieces are neutral letters living on one ray. |
| ⟨1⟩6 ⟨2⟩QED | **Correct.** On the height space $V$ permutes the residues cyclically and equates the scalars of PR148.7 ⟨1⟩6. |
| ⟨1⟩7 | **Correct.** The multipliers of the mollifier are bounded by one and converge modewise. The finite span is a core by R10 B3 and spectral truncation. Only weak commutation on that core is used. |
| ⟨1⟩QED | **Correct.** The scalar $C=\pi r/6$ equals $2\pi c/12$ at $c=r$. This is a consistency check of (12), (14) and (21). |

## Inputs checked against their sources

| Input | Hypotheses and use |
|---|---|
| E1 §3 Step 6 | Needs $P\ge1$, $\mathcal E=\bigcap\operatorname{Dom}P^s$, a symmetric $B$ with $B\mathcal E\subset\operatorname{Dom}P$ and $\|Bx\|+\|[P,B]x\|\le C\|Px\|$. Met. The lattice hypotheses of E1 are not needed. |
| R10 §§1–3 | Needs only (A), (V), (H), (B) on $\mathcal E$. Met. The conditional input R8 is not used. |
| R11 §§1–3 | Conditional on R10 and on Toledano Laredo. I read the hypotheses (5.2.1)–(5.2.4) of [Theorem 5.2.1, p. 11](https://arxiv.org/pdf/math/0106195#page=11), with [Corollary 2.2, p. 4](https://arxiv.org/pdf/math/0106195#page=4), [Proposition 5.2.4(i), p. 12](https://arxiv.org/pdf/math/0106195#page=12) and [footnote 2, p. 10](https://arxiv.org/pdf/math/0106195#page=10). They are met with $A=1+H$. |
| A1 §2, item 4 | Gives $\tau_z=\theta_z^{-1}$. Met. |
| PR8 §2, with A75 §2 | Used for the exchange convention only. No hypothesis of PR8 on gaps, heat or stresses is invoked, and none of its conclusions on index or exhaustion follows here. |

## Findings for the author

1. **PR148.7 ⟨1⟩4 ⟨2⟩1, required wording.** Write "equal to one on a neighbourhood of the support of $F$". See R1.
2. **PR148.8 ⟨1⟩6 ⟨2⟩2, clarification.** Shrink the two diamonds around the compact supports first, or cite R2.
3. **Opening paragraph, disclosure.** R11 is conditional on the external theorem above and on the generation of $D$ by flows, which that paper cites from Thurston and Epstein. Name these as inherited external inputs.
4. **PR148.6 ⟨1⟩1, clarification.** Say that right and left are spatial, and that the right charge is the first tensor factor.
5. **Scope, output of PR148.8.** State that $\kappa$ and the cyclic presentation of $A$ are supplied and affect the theory. See R3.
6. **Links.** `README.md` of the study is linked in the header and was absent at the time of review.

Findings 2–6 are not mathematical gaps.

## Repairs and supplements

### R1. Arc displacements are dense

**Inputs.** A nonempty proper open arc $I\subset\mathbb R/\mathbb Z$. Coefficients $\hat h_m=\int_0^1h(x)e^{-2\pi imx}dx$ for real $h\in C_c^\infty(I)$. A vector $v\in\ell^2(\mathbb N_{\ge1})$ with $\sum_{m\ge1}\bar v_m\sqrt m\,\hat h_{-m}=0$ for all such $h$.

**Output.** $v=0$. Hence the complex span of the sequences $(\sqrt m\,\hat h_{-m})_{m\ge1}$ is dense in $\ell^2(\mathbb N_{\ge1})$. This is PR148.7 ⟨1⟩4 ⟨2⟩1.

**⟨1⟩1.** $F=\sum_{m\ge1}\bar v_m\sqrt m\,e^{2\pi imx}$ is a distribution on the circle whose Fourier coefficients vanish for $m\le0$. It vanishes on $I$.

**Proof.** Its coefficients are $O(\sqrt m)$ and pair absolutely with those of a smooth function. For real $h\in C_c^\infty(I)$ the pairing is the sum in the hypothesis. Extend to complex $h$ by linearity.

**⟨1⟩2.** For $|z|\ne1$ let $c_z(x)=(1-ze^{-2\pi ix})^{-1}$ and $\Phi(z)=\langle F,c_z\rangle$. Then $\Phi(z)=\sum_{m\ge1}\bar v_m\sqrt m\,z^m$ for $|z|<1$ and $\Phi(z)=0$ for $|z|>1$.

**Proof.** In $C^\infty$ one has $c_z=\sum_{k\ge0}z^ke^{-2\pi ikx}$ for $|z|<1$ and $c_z=-\sum_{k\ge1}z^{-k}e^{2\pi ikx}$ for $|z|>1$. Pair term by term and use ⟨1⟩1.

**⟨1⟩3.** Let $x_0\in I$. Near $z_0=e^{2\pi ix_0}$ there is an analytic function equal to $\Phi(z)$ wherever $|z|\ne1$.

**Proof.** Choose a smooth $\chi$ that is zero near $x_0$ and one on a neighbourhood of the complement of $I$. Then $(1-\chi)c_z\in C_c^\infty(I)$, so $\Phi(z)=\langle F,\chi c_z\rangle$ by ⟨1⟩1. On $\operatorname{supp}\chi$ the modulus of $1-ze^{-2\pi ix}$ is bounded below for $z$ near $z_0$. Thus $z\mapsto\chi c_z$ is analytic there with values in $C^\infty$.

**⟨1⟩4. QED.** By ⟨1⟩2 the function of ⟨1⟩3 vanishes at the points with $|z|>1$, hence near $z_0$. The power series in ⟨1⟩2 therefore vanishes on a nonempty open subset of the disk, and all its coefficients are zero.

### R2. Exchange and locality on arbitrary spacelike diamonds

**Inputs.** Letters $W_i=W(f_i,g_i)$, $i=1,2$, of PR148.1 on the joint space, of any grades, with $p_i=\int f_i$ and $2\pi\sigma_i=\int g_i'$. Write one coordinate. Let $\rho_{i,s}$ be the densities in (18) and $q_{i,s}=\int\rho_{i,s}$. Use (3), (15) and (18), with $D^2=4\pi\kappa$ and any $\kappa>0$.

**Output.** (a) Suppose $u-v\in(0,1)$ for $u\in\operatorname{supp}\rho_{1,+}$, $v\in\operatorname{supp}\rho_{2,+}$, and $u-v\in(-1,0)$ for $u\in\operatorname{supp}\rho_{1,-}$, $v\in\operatorname{supp}\rho_{2,-}$. Then $W_1W_2=e^{2\pi ip_1\sigma_2}W_2W_1$. (b) Word letters in spacelike separated diamonds of the cylinder commute on the joint space. Height letters there commute on the height space. Closures of the diamonds may touch.

**⟨1⟩1.** $G_i(x)=\int N(x-y)g_i'(y)\,dy$, where $N(v)=\sum_{j\in\mathbb Z}(1_{v+j>0}-1_{j>0})$. For $v\notin\mathbb Z$ one has $N(v)=\lceil v\rceil$ and $N(v)+N(-v)=1$.

**Proof.** Insert $g_i(x+j)=\int1_{y<x+j}g_i'(y)\,dy$ and $2\pi\sigma_i=\int g_i'$ in (3). For each $v$ the sum is finite. For $v\notin\mathbb Z$, $v+j>0$ means $j\ge1-\lceil v\rceil$. Finally $\lceil v\rceil+\lceil-v\rceil=1$.

**⟨1⟩2.** $W_1W_2=e^{i\Phi}W_2W_1$ with $\Phi=\iint N(x-y)\big[f_1(x)g_2'(y)-f_2(x)g_1'(y)\big]dx\,dy$.

**Proof.** Apply (15) to both orders. The letters $W(f_1+f_2,g_1+g_2)$ agree. Use ⟨1⟩1.

**⟨1⟩3.** Under the hypothesis of (a), $\Phi=\pi\,(q_{1,+}+q_{1,-})(q_{2,+}-q_{2,-})$.

> **⟨2⟩1.** With $\tilde\rho_{i,-}(x)=\rho_{i,-}(-x)$, the bracket in ⟨1⟩2 is
> $$\pi\big[(\rho_{1,+}+\tilde\rho_{1,-})(x)(\rho_{2,+}-\tilde\rho_{2,-})(y)-(\rho_{2,+}+\tilde\rho_{2,-})(x)(\rho_{1,+}-\tilde\rho_{1,-})(y)\big].$$
>
> **Proof.** By (18), $f=\frac D2(\rho_++\tilde\rho_-)$ and $g'=\frac D{2\kappa}(\rho_+-\tilde\rho_-)$. Also $D^2/(4\kappa)=\pi$.
>
> **⟨2⟩2.** The terms with two equal rays contribute $\pi(q_{1,+}q_{2,+}-q_{1,-}q_{2,-})$.
>
> **Proof.** Exchange $x,y$ in the second product. The kernel becomes $N(x-y)-N(y-x)$, for $\rho_{1,+}(x)\rho_{2,+}(y)$ with sign plus and for $\tilde\rho_{1,-}(x)\tilde\rho_{2,-}(y)$ with sign minus. On both pairs of supports $x-y\in(0,1)$, so this kernel is one by ⟨1⟩1.
>
> **⟨2⟩3.** The terms with opposite rays contribute $\pi(q_{1,-}q_{2,+}-q_{1,+}q_{2,-})$, wherever the supports lie.
>
> **Proof.** After the same exchange the kernel is $N(x-y)+N(y-x)$, for $\tilde\rho_{1,-}(x)\rho_{2,+}(y)$ with sign plus and for $\rho_{1,+}(x)\tilde\rho_{2,-}(y)$ with sign minus. It equals one off the null set $x-y\in\mathbb Z$ by ⟨1⟩1.
>
> **⟨2⟩QED.** Add ⟨2⟩2–3.

**⟨1⟩4.** (a) holds.

**Proof.** By (18), $q_{i,+}+q_{i,-}=2p_i/D$ and $q_{i,+}-q_{i,-}=4\pi\kappa\sigma_i/D$. Insert these in ⟨1⟩3.

**⟨1⟩5.** Let $O_1,O_2$ be spacelike separated diamonds on the cylinder. After one deck shift of $O_2$, all differences of points of $O_1$ and $O_2$ lie in $(0,1)$ on the first ray and in $(-1,0)$ on the second.

**Proof.** Let $(\Delta_+,\Delta_-)$ be a difference for fixed lifts. Spacelike separation says $(\Delta_+-n)(\Delta_-+n)<0$ for all $n\in\mathbb Z$. So $\Delta_+\notin\mathbb Z$, and by connectedness $\Delta_+\in(k,k+1)$ for one $k$. Taking $n=k$ and $n=k+1$ gives $\Delta_-\in(-k-1,-k)$. Shift $O_2$ by $k(1,-1)$.

**⟨1⟩6. QED.** The deck shift translates both profiles by $k$ turns. This does not change word letters on the joint space, or height letters on the height space, by PR148.6 ⟨1⟩3. Apply ⟨1⟩5 and (a). For word letters $p_1\in d\mathbb Z$, $\sigma_2\in\mathbb Z$. For height letters $p_1,\sigma_2\in\mathbb Z$. Multiply the phases over the coordinates. No diffeomorphism and no positive distance between the diamonds was used.

**Use.** (b) replaces PR148.8 ⟨1⟩6 ⟨2⟩2, without R11. Part (a) also shows that charged letters keep the exchange $c_{z,z'}$ of PR148.6 at unequal times.

### R3. Conformality does not select the stiffness or the central charge

**Inputs.** The construction of PR148.2–5 with any $\kappa>0$ in place of $d/(2\pi)$, as in S2 of the [review of PR148.4–5](limit-opus.md), part (a) and steps ⟨1⟩1–3.

**Output.** (a) PR148.6–8 hold for every $\kappa>0$. (b) In one coordinate the lowest value of $H$ on the residue $(0,1)$ is $1/(4\pi\kappa)$, so different $\kappa$ give different theories. (c) The central charge depends on the chosen presentation of $A$.

**⟨1⟩1.** (a) holds.

**Proof.** By S2, (12) and the convergence of the letters hold with this $\kappa$. PR148.6 does not contain $\kappa$. In PR148.7–8 it enters only through $D^2=4\pi\kappa$ and $A_m=2\pi\kappa m$. Both identities used, $2A_m=mD^2$ and $\frac12\sum_s(J_0^s)^2=p^2/(4\pi\kappa)+\pi\kappa w^2$, hold for every $\kappa>0$. The pair $J_0^\pm$ still determines $(p,w)$.

**⟨1⟩2.** (b) holds.

**Proof.** On this residue $w\in\mathbb Z$ and $p\in1+d\mathbb Z$, so $|p|\ge1$ since $d\ge2$. The minimum of $p^2/(4\pi\kappa)+\pi\kappa w^2$ plus oscillator energy is attained at $p=1$, $w=0$ with no excitation.

**⟨1⟩3.** (c) holds.

**Proof.** By PR148.8 the central charge is the number $r$ of cyclic factors. For $A\cong\mathbb Z/6\cong\mathbb Z/2\times\mathbb Z/3$ the two presentations give $r=1$ and $r=2$.

**⟨1⟩4. QED.** Steps ⟨1⟩1–3.

## Scope to carry forward

- **Established, on the interface above.** For $\mathrm{Vec}_A$ with $A\ne1$ finite abelian and trivial associator, the recovered transfer is the time evolution of local conformal word and height nets on the cylinder. All letters, charged ones included, move covariantly. Their exchange, fusion, twist and residues are those of $Z(\mathrm{Vec}_A)$.
- **A braided copy, not exhaustion.** The simple labels embed with all their arrows. That these are all localised sectors is not proved. Haag duality, strong additivity, the split property, the two-interval index and complete rationality are not proved here, so the counting in PR8 §3 cannot be cited.
- **The category is not recovered from the inclusion.** The regular grading is identified in this construction. The inverse statement of PR8 D5 is not checked.
- **Auxiliary choices.** Compact lifts, no vortices, Gaussian costs, $\kappa$, the bulk subtraction and the cyclic presentation.
- **No finite categorical site.** $\mathcal K_L$ is infinite dimensional. No finite-range interaction, no PR1 condition and no case of PR0 follows.
- **No other category.** Nothing is shown for a nontrivial associator or a nonabelian fusion ring.

## Omissions

I did not referee PR148.1–5 again, the study's README or PR149. Thurston and Epstein were not read. No numerics, scripts, builds or tests were run beyond hashing and extracting the text of the Toledano Laredo paper.

**Signed.** Claude Opus 5.6 (claude-opus-5-6), 22 December 2026, for the exact study hash above. R1–R3 are the referee's own additions and need a check by a different model.
