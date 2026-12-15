# Charged highest spaces of the six-flavour model

*15 December 2026. T9. Opus 5.5, reviewed with repairs by GPT-6.3 Astra. [Reviews](reviews/tricritical-charges.md).*

**Question.** In T1, which vectors are killed by every positive current mode, before the number and spin zero-mode constraints are imposed? Can a local construction pair these vectors into the six diagonal tricritical scalars, each appearing once?

**Answer in brief.** In each chirality the positive-mode highest space is an orthogonal sum over the charges $\lambda$ of the global symmetry group $G$. Each summand is $V_\lambda$ tensored with a multiple of one irreducible $c=7/10$ Virasoro module. The six unitary weights are distinct modulo one, so fermion parity and the current Casimir of $\lambda$ determine that module. The first single fermion in the four-block gives exactly $L(7/10,3/80)$. Five of the six weights occur at the bottom of charge sectors, each for infinitely many $\lambda$, and the neutral colour triplet of weight $3/2$ would have to start at free energy two. Global neutrality pairs every $\lambda$ with its conjugate on the other branch, so the coset weights come out diagonal. At least five scalar types then appear infinitely often, and $(3/80,3/80)$ appears twice already at bidegree $(\frac12,\frac12)$. Three no-go statements and one design constraint follow. A proposed six-sector selection is discussed below. No local implementation is proved.

## 1. Setting

Use the following data from T1, namely $V=\mathbb C^2\otimes(\mathbb C^2\oplus\mathbb C)$, the eight matrices $X^a,Y^a,Z,W$, the NS sea, the branch Fock space $\mathcal F$ of one chirality with free grade $D$, the current modes $J^A_m$, the Sugawara sum $S_m$ and $L^{\rm cos}_m=L_m-S_m$. The four-block is $Z$, which carries spin and colour, and the two-block is $W$, which carries spin only. [T1](tricritical-currents.md)

Let $G=SU(2)_{\rm spin}\times SU(2)_{\rm col}\times U(1)_Z\times U(1)_W$ act on $V$, with $SU(2)_{\rm spin}$ acting on both blocks and $SU(2)_{\rm col}$ on the four-block. Its second quantisation $\Gamma(u)$ fixes the sea, since the sea fills every flavour at the same momenta, commutes with $D$ and has $\Gamma(u)J^A_m\Gamma(u)^*=J^{uAu^*}_m$. The generators of $G$ are the zero modes $J^A_0$. Write $\lambda=(j_3,j_c,q_Z,q_W)$ for an irreducible representation $V_\lambda$ of $G$ and put
$$
C_\lambda=\frac{j_3(j_3+1)}5+\frac{j_c(j_c+1)}4+\frac{q_Z^2}8+\frac{q_W^2}4 .
$$
This is the value of $\sum_Aa_A(J^A_0)^2$ on $V_\lambda$ with T1's coefficients $a_A$. The triplet Casimir is $\sum_a(J^a_0)^2=2j(j+1)$ in the normalisation $\sigma_a/\sqrt2$.

Let $\mathcal P\subset\mathcal D_{\rm fin}$ be the joint kernel of all $J^A_m$ with $m\ge1$, and $\overline{\mathcal P}$ its closure. T1 is the further restriction $J^A_0=0$.

## 2. Results

**Proposition 1 (structure).** $\overline{\mathcal P}=\bigoplus_\lambda V_\lambda\otimes M_\lambda$, where $M_\lambda=\operatorname{Hom}_G(V_\lambda,\overline{\mathcal P})$. On $V_\lambda\otimes M_\lambda$ the coset modes act on the second factor with $L^{\rm cos}_0=D-C_\lambda$. Each $M_\lambda$ is an orthogonal sum of irreducible unitary $L(7/10,h)$ with $h\in\{0,\frac1{10},\frac35,\frac32,\frac7{16},\frac3{80}\}$.

*Proof.* $\Gamma(G)$ maps the span of the positive modes to itself, hence preserves $\mathcal P$. The coset modes commute with every current (T1 §2), so they preserve $\mathcal P$ and commute with $G$. This gives the isotypic decomposition. On $\mathcal P$, every term $J^A_{-r}J^A_r$ with $r>0$ in $S_0$ vanishes, which leaves $S_0=\sum_Aa_A(J^A_0)^2=C_\lambda$. Each $M_\lambda$ is graded by $D$ with finite-dimensional grades, and $L^{\rm cos}_0=D-C_\lambda$ is bounded below. For complete reducibility as in T1 §3, take the orthogonal complement of the span of the highest-weight submodules, choose a homogeneous vector of least grade in it, and note that this vector is again highest weight. The Friedan–Qiu–Shenker list at $m=4$ restricts $h$. ∎

**Lemma 2 (residue).** The six weights are pairwise distinct modulo one. In units of $1/80$ they are $0,8,48,40,35,3$ modulo $80$. On the charge sector $(q_Z,q_W)$ the grade satisfies $D\equiv(q_Z+q_W)/2\pmod 1$. Hence $M_\lambda\cong L(7/10,h_\lambda)\otimes\mathbb C^{\mu_\lambda}$, where $h_\lambda$ is the unique listed weight congruent to $(q_Z+q_W)/2-C_\lambda$, and $M_\lambda=0$ if there is none. All highest-weight vectors of $M_\lambda$ lie at the single grade $D=C_\lambda+h_\lambda$, and $\mu_\lambda=\dim\operatorname{Hom}_G(V_\lambda,\mathcal P_{D=C_\lambda+h_\lambda})$.

*Proof.* Each flip contributes a half-odd integer to $D$, and the number of flips has the parity of the relative charge $q_Z+q_W$. ∎

The centre of $G$ adds two selection rules. $\Gamma(-1_{\rm spin})=(-1)^{q_Z+q_W}$ gives $2j_3\equiv q_Z+q_W$, and $\Gamma(-1_{\rm col})=(-1)^{q_Z}$ gives $2j_c\equiv q_Z\pmod2$.

**Proposition 3 (first single fermion).** The four vectors $c^*_{1/2,i}\Omega$ with $i$ in the four-block span $V_\lambda$ with $\lambda=(\frac12,\frac12,1,0)$. They lie in $\mathcal P$, and $M_\lambda\cong L(7/10,\frac3{80})$ with multiplicity exactly one. The same holds for the four holes, $\lambda^*=(\frac12,\frac12,-1,0)$, and on the opposite branch for both signs.

*Proof.* Every positive mode preserves charge and lowers $D$ by at least one, and $D=\frac12$ is the least grade of charge $(1,0)$. Hence these vectors lie in $\mathcal P$. They transform as spin $\frac12$ and colour $\frac12$, and $C_\lambda=\frac{12+15+10}{80}=\frac{37}{80}$, so $L^{\rm cos}_0=\frac12-\frac{37}{80}=\frac3{80}$. By Lemma 2 every highest-weight vector of $M_\lambda$ lies at $D=\frac12$. That grade of charge $(1,0)$ is spanned by these four vectors, which form one copy of $V_\lambda$, so $\mu_\lambda=1$. Conjugation and the other branch use the same count. ∎

**Proposition 4 (bottoms and infinite multiplicity).** Write $|q_Z|=4k+r$ with $0\le r\le3$, holes being conjugate to particles. The least grade of the four-block with charge $q_Z$ is $D=2k^2+r(k+\frac12)$, which exceeds $q_Z^2/8$ by $\frac r2-\frac{r^2}8$. Its $G$-content at that grade is $\Lambda^r(\mathbb C^2\otimes\mathbb C^2)$, giving $(0,0)$ for $r=0$, $(\frac12,\frac12)$ for $r=1,3$, and $(1,0)\oplus(0,1)$ for $r=2$. Similarly, write $|q_W|=2k'+\varepsilon$. The least grade of the two-block exceeds $q_W^2/4$ by $\varepsilon/4$, with spin $\varepsilon/2$. The bottom of each charge sector $(q_Z,q_W)$ is the product of these bottoms and lies in $\mathcal P$. Combining the spins and applying Lemma 2 gives the following.

| $r$ | $\varepsilon$ | $(j_3,j_c)$ at bottom | $h_\lambda$ |
|---|---|---|---|
| 0 | 0 | $(0,0)$ | $0$ |
| 0 | 1 | $(\frac12,0)$ | $\frac1{10}$ |
| 1, 3 | 0 | $(\frac12,\frac12)$ | $\frac3{80}$ |
| 1, 3 | 1 | $(0,\frac12)$, $(1,\frac12)$ | $\frac7{16}$, $\frac3{80}$ |
| 2 | 0 | $(1,0)$, $(0,1)$ | $\frac1{10}$, $0$ |
| 2 | 1 | $(\frac12,0)$, $(\frac32,0)$, $(\frac12,1)$ | $\frac35$, $0$, $\frac1{10}$ |

Each entry occurs once at its bottom, so $\mu_\lambda=1$ there by Lemma 2. The coset weight is the excess of the bottom grade over $C_\lambda$ and depends only on $(r,\varepsilon)$ and the spins. Hence the weights $0,\frac1{10},\frac35,\frac7{16},\frac3{80}$ each occur for infinitely many $\lambda$. For example, $\lambda=(0,0,0,\pm2)$ is a pair of two-block particles, or holes, with $L^{\rm cos}_0=0$ and $D=1$. The weight $\frac32$ never occurs at a bottom.

*Proof.* The grades are computed by filling levels. The bottom lies in $\mathcal P$ by the charge argument of Proposition 3. A bottom vector is highest weight for $L^{\rm cos}$, since positive modes kill it, so its coset weight is the excess. ∎

**Proposition 5 (neutral sectors).** If $q_Z=q_W=0$, only $h\in\{0,\frac1{10},\frac35,\frac32\}$ can occur. In particular $\frac3{80}$ and $\frac7{16}$ need $(q_Z,q_W)\ne(0,0)$, so $\lambda\ne\lambda^*$.

*Proof.* The centre rules force integral $j_3,j_c$. Then $C_\lambda\bmod1$ lies in $\{0,\frac15,\frac25\}+\{0,\frac12\}$, and $-C_\lambda\bmod 1$ never equals $\frac3{80}$ or $\frac7{16}$. ∎

**Proposition 6 (global neutrality).** Let $\mathcal P^\pm$ be the two branch spaces. The subspace of $\overline{\mathcal P^+}\otimes\overline{\mathcal P^-}$ killed by the diagonal zero modes $J^A_{+,0}+J^A_{-,0}$ is
$$
\bigoplus_\lambda (V_\lambda\otimes V_{\lambda^*})^G\otimes M^+_\lambda\otimes M^-_{\lambda^*}
\;\cong\;\bigoplus_\lambda L(h_\lambda)\otimes L(h_\lambda)\otimes\mathbb C^{\mu_\lambda\mu_{\lambda^*}} .
$$
The coset weights pair diagonally, since $C_{\lambda^*}=C_\lambda$ and the parities agree. Each of $(0,0),(\frac1{10},\frac1{10}),(\frac35,\frac35),(\frac7{16},\frac7{16}),(\frac3{80},\frac3{80})$ has infinite multiplicity. At bidegree $(\frac12,\frac12)$ the space is four-dimensional, with two copies of $(\frac3{80},\frac3{80})$ from $q_Z^+=\pm1$ and two of $(\frac1{10},\frac1{10})$ from $q_W^+=\pm1$.

*Proof.* The invariants of $V_\lambda\otimes V_\mu$ are one-dimensional if $\mu=\lambda^*$ and zero otherwise. Then apply Propositions 3 and 4. At bidegree $(\frac12,\frac12)$ each branch has a single flip, and invariance forces opposite charges. ∎

The $(\frac3{80},\frac3{80})$ vector with $q_Z^+=1$ is the $G$-singlet $\frac12\sum_{i\le4}c^*_{+,1/2,i}\,\tilde c_{-,i}\Omega$, where $\tilde c_{-,i}$ creates the conjugate hole at $|t|=\frac12$ on the other branch.

**Corollary 7 (three no-go statements).**
1. *Coset energy alone.* Any Hamiltonian acting on the neutral space of Proposition 6 as $L^{\rm cos,+}_0+L^{\rm cos,-}_0$ has every eigenvalue of infinite multiplicity. Indeed the five listed types already appear with infinite multiplicity. The only other possible energies are $3+\mathbb N_0$ from the weight $3/2$ pair. These too occur in every vacuum-module pair, since $L^{\rm cos}_{-k}\Omega$ has norm squared $c(k^3-k)/12>0$ for $k\ge2$. The kernel contains the charged vectors of $\lambda=(0,0,0,2k)$, so the physical vacuum is not unique and $e^{-tH}$ is not trace class. The kernel of the chiral coset energy is not the physical vacuum.
2. *Free energy.* With $D$ in place of $L^{\rm cos}_0$, the sector $V_\lambda\otimes M_\lambda$ sits at $C_\lambda+h_\lambda+\mathbb N_0$. The single fermion has energy $\frac12$, not $\frac3{80}$, and the spectrum is not that of two Virasoro $L_0$.
3. *Reflection.* Let a selection of pairs $(\lambda,\lambda^*)$ be invariant under the branch swap $(\lambda,\lambda^*)\mapsto(\lambda^*,\lambda)$, which is induced by spatial reflection. Then $(\frac3{80},\frac3{80})$ and $(\frac7{16},\frac7{16})$ have even multiplicity whenever the multiplicity is finite, by Proposition 5. A unique $(\frac3{80},\frac3{80})$ therefore requires breaking this symmetry of the selection or mixing the charge sectors.

All three statements concern continuum operators on $\overline{\mathcal P^+}\otimes\overline{\mathcal P^-}$. They are proved here.

## 3. The surviving candidate and locality

**Candidate.** On the $+$ branch take
$$\Sigma=\{0,\ (\tfrac12,\tfrac12,1,0),\ (\tfrac12,0,0,1),\ (0,\tfrac12,1,-1),\ (\tfrac12,0,2,1),\ (0,1,0,0)\},$$
with conjugates on the $-$ branch in Proposition 6. The first five are bottoms, with $\mu=1$ and weights $0,\frac3{80},\frac1{10},\frac7{16},\frac35$ by Propositions 3–4. The sixth can only have weight $\frac32$ at $D=2$. Its multiplicity is tested in §5. A multiplicity of one would give all six diagonal pairs once each, as a statement about representations alone. Literal projection onto spatial reflection invariants would not do this. Reflection interchanges the two chiral actions, so its fixed vectors need not be invariant under either action separately.

**Implementation questions.**
- *Subtraction.* On $\mathcal P$ the needed subtraction is $S^\pm_0$, the per-branch Sugawara zero mode, which is the integral of a local current-square density. A cross-branch Casimir is not needed. T3 gives local lattice representatives of $L^{\rm cos}$ on the vacuum core only. Their convergence on charged sectors is not checked. [T3](tricritical-stress.md)
- *Design constraint (proved).* A translation-invariant, reflection-even quadratic penalty $\sum_{y,y'}a_{y-y'}j_yj_{y'}$ of range $2R$ has mode weights $w(\theta m)$, an even trigonometric polynomial of degree $2R$. Bernstein's inequality gives $|w(\theta m)-w(0)|\le 2R^2\theta^2m^2\|w\|_\infty$. A penalty of strength $\Lambda$ on a fixed positive mode with $w(0)=0$ therefore needs a prefactor of at least $\Lambda n^2/(8\pi^2R^2m^2\|w\|_\infty)$. T2's weight $\cos^{2R}$ cannot leave the zero modes free.
- *Positive-mode selection (candidate).* Replace T2's weight by $(1-\cos\kappa)\cos^{2R}\kappa$, a gradient of the filtered currents, and its prefactor $n$ by $n^3$. This keeps the support at $O(R)$ sites and the positivity structure of T2 (1), and leaves the zero modes free. Its stable-label error is amplified by $n^2$, which is harmless against T2's $O(n^{-511})$. The proof is not written.
- *Charge selection (open).* Selecting $\Sigma$ needs functions of the branch zero modes. T4 (8) approximates each zero mode on fixed labels by a sum of local densities. The entire sum has support around the ring. A selector vanishing exactly on $\Sigma$ is a polynomial of high degree in them, which on the lattice is a many-body sum of growing weight. No local positive implementation is known. [T4](tricritical-fib.md#5-exclusion-of-the-even-periodic-band)
- *Seam.* T2 and T4 exclude the periodic band by zero-mode squares. If those penalties are dropped, that exclusion argument no longer applies, and the Ramond positive-mode highest space is not classified here.

## 4. Comparison of charge counts

| Construction | Zero-mode constraints per branch | Charge labels left | Scalars |
|---|---|---|---|
| T1, T4, T4′ | all eight $J^A_{\pm,0}=0$ | $\lambda=0$ only | $(0,0)$ once |
| This note, branch-local | none | $\mathbb Z^2\times$ finite spins | every $\lambda$, not paired |
| Global neutrality | eight diagonal $J^A_{+,0}+J^A_{-,0}$ | $\lambda$ with partner $\lambda^*$ | each $(h,h)$ infinitely often |
| Candidate $\Sigma$ | as above, plus the choice of $\Sigma$ | six | once each if the last multiplicity is one |

In T4′ the global number is the conserved total occupation of the Fibonacci slots. That the global spin and colour groups commute with the triple fusion projector is plausible, since the projector acts only on the ordered $\tau$ word, but it is not checked. [T4′](tricritical-short.md)

## 5. Diagnostics

The [finite checks](../tests/test_tricritical_charges.py) check the residue arithmetic and the table of Proposition 4 in exact fractions. They also build the branch Fock space with flips at $|t|\le\frac32$, which is exact for $D\le2$, and compute in floating point the kernel of all $J^A_m$ with $1\le m\le D$. They decompose that kernel by the spin and colour Casimirs. The computed multiplicities follow.
- $(D,q_Z,q_W)=(\frac12,1,0)$: one copy of $(\frac12,\frac12)$.
- $(1,1,-1)$: one copy each of $(0,\frac12)$ and $(1,\frac12)$.
- $(2,0,0)$: one copy each of $(0,0),(1,0),(1,1),(0,1)$.

The last line shows one new highest-weight copy of $\lambda=(0,1,0,0)$ at $D=2$, of weight $\frac32$. The other three copies are coset descendants at levels two, one and one. Within this note the evidence for $\mu=1$ at $\frac32$ is numerical. [T11](tricritical-orbits.md) proves the count and classifies all NS charges. The argument uses no branching theorem.

## Scope

The results hold for one NS chirality, the continuum Fock space and the eight directions of T1. Propositions 1–6 and Corollary 7 depend only on T1 and Friedan–Qiu–Shenker. This leaves open the general multiplicities, the R sector, a lattice selection of $\Sigma$ and the construction of local fields of the diagonal model. Chiral coset weights are not physical vacua. Only $\Omega$ has $D=0$.
