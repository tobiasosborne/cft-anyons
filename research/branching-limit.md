# Heat and dynamics for the branching chain on the joint current kernel

*15 December 2026. T12. Written by Opus 5.5, reviewed with repairs by GPT-6.3 Astra. [Reviews](reviews/branching-limit.md).*

**Question.** Take the $f$-slot Hamiltonian of [T8](branching-coset.md) on a full neutral fusion ring, with the three-slot fusion cost of [T4′](tricritical-short.md) and the current filter of [T2](tricritical-filter.md). Does its positive-time heat converge in trace norm, and does it have a positive-energy limit dynamics on the NS joint kernel of the imposed currents? We do not identify that kernel as a coset. For half-$E_8$ the chain has $f=21$ slots.

**Answer in brief.** Yes, on finitely many input conditions that can be checked. The limit Hilbert space is the two-branch NS joint kernel $\mathcal K\otimes\mathcal K$ of [T10](branching-kernel.md), with the free grade $D$ as energy. Every step of T2, T4′ and T5 depends on the flavour count only through explicit constants, with three exceptions. With $f$ odd one needs $4\mid n$ and adjacent pairs of filled cells. The periodic exclusion needs $m$ or $R$ odd. The fusion locking needs only $d_b>\sqrt2$ (or the four-slot cost at $d_b=\sqrt2$). The fusion locking does not need the Frobenius–Schur sign. For half-$E_8$ all conditions hold. No genuine obstruction was found. The theorem is about label spaces and makes no claim about a net, local fields or a coset.

## 1. Inputs

- **(I1) Fusion data.** $\mathcal C$ is a unitary fusion category with standard spherical duals and the trivial puncture. $b$ is a simple, self-dual and noninvertible object with $d=d_b>\sqrt2$. If $d=\sqrt2$, replace $q_3$ by the four-slot $q_4$ of [W28′](dimer-range.md) throughout.
- **(I2) Flavour data.** These are integers $m\ge2$, $s\ge1$ and $r_1,\dots,r_s\ge1$, with $R=\sum r_i$ and $f=mR$. The flavour space is $V=\mathbb C^m\otimes\bigoplus_i\mathbb C^{r_i}$ with a fixed orthonormal basis, one ordered $Y=1\oplus b$ slot per basis vector. T8 §1 reads $(m;\mathbf r)$ off $\mathcal C$. Only the integers and the chosen flavour basis enter its current part. The fusion term uses the object and its cup.
- **(I3) Periodic criterion (P).** As in [T10.2](branching-kernel.md#3-the-periodic-zero-modes) assume $m$ or $R$ odd.
- **(I4) Observable embeddings only.** A unitary lift of $Y$ to $Z(\mathcal C)$ with central vacancy, as in [W18](periodic-bank.md).
- **(I5) Sizes.** $4\mid n$ for the spectral statements, and doublings $n=2^jn_0$ with $4\mid n_0$ large for the tower.

**Half-$E_8$.** $b=a=x$, with $d=[3]=1+2\cos(\pi/15)\approx2.9563>\sqrt2$ by [H1](half-e8.md) and [W28′ item 6](dimer-range.md). Then $(m;\mathbf r)=(3;1,3,3)$, $R=7$ and $f=21$ by T8 §4. Both $m$ and $R$ are odd. The lift $1\oplus(2,1)$ with central vacancy is the only one ([H10](generator.md)).

The **imposed algebra** $\mathfrak g_{\rm imp}$ is that of [T10 §1](branching-kernel.md#1-setting). It consists of the diagonal row $\mathfrak{su}(m)$, and for each block the column $\mathfrak{su}(r_i)$ and the number $N_i=1_m\otimes P_i$. For half-$E_8$ its dimension is $8+0+8+8+3=27$. Fix a basis of $\mathfrak g_{\rm imp}$ that is orthonormal for $\operatorname{Tr}_V$ and adapted to its diagonal part $\mathfrak h$. The convention of T8 §2(3) is orthogonal but not normalised. The explicit constant in §3(c) refers to the orthonormal choice here. Any fixed positive rescaling of the directions changes comparison constants only.

## 2. Hamiltonian

Write $N=fn$ for the number of slots. The ring is $\mathscr K_n=\operatorname{Hom}(1,Y^{\otimes N})\cong\bigoplus_p\Lambda^p(\mathbb C^n\otimes V)\otimes M_p$, with $M_p=\operatorname{Hom}(1,b^{\otimes p})$ ([W11](hopping.md), [T4 §2](tricritical-fib.md#2-local-orbital-action-on-the-neutral-ring)). Take hopping $H_n$ by $f$ slots with amplitude $-1$ and exterior signs, and put $E_n=-2f\csc(\pi/n)$ and $D_n=n(H_n-E_n)/4\pi$. Let $Q_n$ be the filtered current penalty of T2 §1 over the chosen basis of $\mathfrak g_{\rm imp}$, centred on the NS reference. Its radius $\rho_n$ is the least odd integer at least $4096\log n$. (We write $\rho_n$ for T2's $R$, which is used here for $\sum r_i$.) Let $B_n$ be the sum of the $N$ slot translates of $q_3$ on three consecutive occupied slots. For fixed $\mu>0$,
$$
K_n=D_n+nQ_n+\frac{\mu n}{4\pi}B_n .
$$
This is the trial of T8 §2 with the T4′ fusion term. In slots, its range is $f(4\rho_n+1)=O(\log n)$.

## 3. Result

Write $\mathcal K$ for the Hilbert closure of the one-branch NS kernel of all nonnegative modes of $\mathfrak g_{\rm imp}$ ([T10 §1](branching-kernel.md#1-setting)), and $\mathcal H_{\rm phys}=\mathcal K\otimes\mathcal K$ inside the even NS labels $\mathcal H^+_{\rm NS}$. Write $D_{\rm phys}=D|_{\mathcal H_{\rm phys}}$, and $T_n$ for the stable label map of T4 on $\chi_p^+$.

Let $A_1$ be the sum over $p\ge p_0$ of $1\otimes T_p$ on the count blocks, where $T_p$ is the sum of all cyclic translates of the chosen word projection. Let $P_{\rm phys}$ project onto $\mathcal H_{\rm phys}$ and $P_n=T_n^*T_n$ onto the stable NS labels. Write $\widetilde K_n=K_n-\min\operatorname{spec}K_n$. Use $J_n$ for the canonical maps of the Hilbert tower of T5.

**Theorem T12.** Assume (I1)–(I3) and (I5).

- **(a) Positivity and locality.** $K_n\ge D_n\ge0$. The total of the local term norms is $O(n^3\rho_n)$, with a constant depending on $f$ and $\dim\mathfrak g_{\rm imp}$.
- **(b) Word locking.** There are $c,c'>0$ independent of $n$ with $H_n+B_n-E_n\ge c(1-P)$ and $\ge c'A_1$. Here $P$ projects onto the two dimer words $\eta_p$ and $\zeta_p=C\eta_p$ for even $p\ge p_0$, and is zero for odd $p$ and for $p<p_0$. Also $B_nP=0$, and $P$ reduces $K_n$. For half-$E_8$, $p_0=42$.
- **(c) Periodic exclusion.** On every stable periodic word in each branch, the imposed diagonal zero modes satisfy $\sum_{A\in\mathfrak h}|J^A_{\varepsilon,0}|^2\ge c_*-O(n^{-510})$, with
$$c_*=\max\Big(\mathbf 1[m\text{ odd}]\,\tfrac{R}{4m},\ \mathbf 1[R\text{ odd}]\,\tfrac{m}{4R}\Big).$$
For half-$E_8$, $c_*=7/12$. Unit vectors with $\langle K_n\rangle\le E$ have squared periodic weight at most $(c_*^{-1}+o(1))E/n$ on the stable labels, and $O(E/n)$ on the unstable ones.
- **(d) Spectrum and heat.** The ordered eigenvalues of $K_n$ converge at each fixed index to those of $D_{\rm phys}$, with missing eigenvalues interpreted as $+\infty$ if the limit space is finite dimensional. Spectral projections at cutoffs off that spectrum converge in trace norm on labels. For every $t>0$,
$$\big\|e^{-tK_n}-T_nP_{\rm phys}e^{-tD}P_{\rm phys}T_n^*\big\|_1\to0 .$$
- **(e) Ground state.** The ground state is eventually unique and its scaled energy tends to $0$. Its vector tends in norm, up to phase, to the NS sea with $\chi^+$. The heat statement survives subtraction of the ground energy.
- **(f) Tower and dynamics** (add (I4)). The T5 doubling wavelet with $f$ slots gives isometries $V_n$ with $\|V_nT_n-c_nT_{2n}P_n\|=O_A(n^{-A})$. The phase $c_n$ has modulus one and is common to all stable NS labels. Along a doubling tower one gets $W\colon\mathcal H_{\rm phys}\to\mathcal K_\infty$ and a GNS representation of the inductive limit for the limiting ground state. The heat limit has support $P_\infty=WW^*$, of infinite codimension. The maps $J_ne^{is\widetilde K_n}J_n^*$ converge strongly on $P_\infty\mathcal K_\infty$ to $We^{isD_{\rm phys}}W^*$, uniformly for $s$ in compacts. Embedded cell rotations converge to $We^{ix(D^--D^+)}W^*$.

**Corollary under T10.1.** For $s\ge2$ the first positive limiting level is $2$, with multiplicity $2\cdot s(s-1)/2$. For half-$E_8$ this multiplicity is $6$, and the level is $\mathcal K_2\otimes\mathbb C\Omega\oplus\mathbb C\Omega\otimes\mathcal K_2$. Since the imposed Sugawara zero modes vanish there, $D=L_0^{\rm cos}$ on the single-branch kernel. The theorem itself uses only the free grade $D$ and $\mathcal K_0=\mathbb C\Omega$. The latter is automatic, since the NS Fock grade zero is $\mathbb C\Omega$.

## 4. Dependence of the proof on the flavour count

Each item cites the reviewed step and records how the flavour count enters.

1. **Orbital action.** One-slot translation on the $(p,\lambda)$ block is $\Lambda^p(s_{N,\gamma})\otimes1$ with $\gamma=(-1)^{p-1}\lambda$. Its $f$-th power is $\Lambda^p(s_{n,\gamma}\otimes1_V)\otimes1$, the cell translation, for every $f$ (T4 §2, W11). Hopping by $f$ slots is $-(s_{N,\gamma}^f+s_{N,\gamma}^{-f})$. Its spectrum is $f$ copies of the $n$-point twist grid. So $H_n\ge E_n$ by W30 Lemma 1 per copy, and $D_n\ge0$.
2. **(a).** The T2 §2 computation is per direction and per flavour pair. It gives $|\mathfrak g_{\rm imp}|\cdot O(n^3\rho_n)$ with term norms $O(f^2)$. The $N$ terms of $B_n$ add $O(n^2)$ after scaling.
3. **(b).** [W28](dimer-gap.md) items 2 and 4 and [W28′](dimer-range.md) item 7 apply to any simple self-dual $b$, and give (G) of [W30](hopping-gap.md) for $q_3$. For half-$E_8$ take block length $7$. Since $d^3>25$, the block gap is at least $1/8$, and $p_0=b^2-b=42$. The (G) gap is $c_{\rm loc}(1-2\varepsilon_{28})/2$, where $c_{\rm loc}$ is the least positive eigenvalue of the three-slot sum on $x^{\otimes l}$ for $l=14,15,16$. **This number is not evaluated here.** It is positive by finite dimensionality. The transfer to hopping by $f$ slots is that of T4′ §2. Use the deep arc $|k|<\pi/(4f)$ on the $N$-slot grid ($\pi/84$ for half-$E_8$), where a hole costs at least $\sqrt2$. Use $N/2=fn/2$ slot rotations for the two cuts. On bounded counts, $H_n-E_n\ge2f\csc(\pi/n)-2p_0\to\infty$. W30's constants then depend on $f$ only through the arc. No commutation among the $q_3$ translates is used. The commuting family $A_1$, $1-P$ and $H_n-E_n$ consists of word operators $\bigoplus 1\otimes T_p$ and the kernel projection of $T_p$, both of which commute with $C$, together with $d\Gamma\otimes1$ on each $(p,\lambda)$ block.
4. **Bend fibres without the Frobenius–Schur sign.** W28 item 2 gives $\zeta_p=\lambda v_1^p\beta$ and $C\zeta_p=\eta_p$ for either sign $\lambda=\pm1$. Hence $C$ swaps $\eta_p$ and $\zeta_p$, and $\chi_p^\pm\propto\eta_p\pm\zeta_p$ have bend eigenvalues $\pm1$. At even $p$, $\chi^+$ carries the antiperiodic and $\chi^-$ the periodic orbital twist. The assumption of indicator $+1$ in T10 §3 is therefore not needed.
5. **Complementary heat** (T4′ §3 with W37). On $1-P$, $K_n\ge n(c_1A_1+c_2(1-P)+c_3(H_n-E_n))$. In the comparison trace at fixed bend eigenvalue the orbital factor is bounded by the $f$-th power of [W37 Lemma A](dimer-character.md), namely $\Xi_{12\pi t c_3}^f$ for the coefficient $nc_3$ here. Choose $l\ge p_0$ with $f\log(2+d^2)/l<c_2t/2$. For half-$E_8$ the left side is $\approx49.9/l$. W37 Lemma B then bounds the word trace by $d^l(2+d^2)^{fn/l}$. The total is at most $(fn+1)\,\Xi^f_{12\pi tc_3}\,d^l e^{-tc_2n/2}\to0$, so no dimension bound on $M_p$ is needed. Bounded-energy vectors have $\|(1-P)\psi\|^2\le E/(c_2n)$.
6. **Labels on $P$.** The fusion term vanishes on $P$, so the action is orbital. The vector $\chi_p^+$ carries the NS labels and $\chi_p^-$ the R labels. Stable labels have at least $n/9$ deep modes per flavour, so $p\ge fn/9$ for sufficiently large $n$ (the $n/9$ count holds for $n\ge72$). Both references hold $fn/2$ particles, which is even exactly when $4\mid fn$. This is where odd $f$ needs $4\mid n$ (§5).
7. **(c).** T4 (7) is exact for $2\rho_n<n$ and flavour-blind. A diagonal $A$ takes the value $\operatorname{Tr}(A\,\mathrm{diag}\,q)$ on a stable R word, where $q_x\in\mathbb Z+\tfrac12$, up to $O(fn\cdot n^{-512})$. The diagonal part $\mathfrak h$ of $\mathfrak g_{\rm imp}$ is the space of all additive matrices $u_\alpha+v_c$ on the $m\times R$ grid. Orthogonal projection onto it is the two-way decomposition, so
$$\|\Pi_{\mathfrak h}q\|^2=\frac{\sum_\alpha\rho_\alpha^2}{R}+\frac{\sum_c\kappa_c^2}{m}-\frac{T^2}{mR}\ \ge\ \max\Big(\frac{\sum_c\kappa_c^2}{m},\frac{\sum_\alpha\rho_\alpha^2}{R}\Big),$$
with row sums $\rho$, column sums $\kappa$ and total $T$. When $m$ is odd every $\kappa_c$ is half-odd, so the right side is at least $R/4m$. When $R$ is odd every $\rho_\alpha$ is half-odd, giving at least $m/4R$. Then $nQ_n\ge\tfrac n2\sum_{\varepsilon,A\in\mathfrak h}(J^A_{\varepsilon,0})^2$. These modes are exactly diagonal in the labels and commute with the stable R projection, which gives the bound. Unstable words have free energy at least $c n$ for a fixed $c>0$ (T2 §4).
8. **(d), (e).** T2 §§3 and 5 and T4 §6 apply verbatim to $\mathcal H_{\rm phys}$. The quasimode error is $C_fn^{-511}$ per mode, from $O(f^2n)$ active bilinears. The free heat trace is the product over $2f$ flavour branches, with $2^{2f}$ from the R zeros. A subsequential limit lies in the grade-wise joint kernel by positivity and adjoint label convergence. The two branch constraints act on separate even factors, so that kernel is $\mathcal K\otimes\mathcal K$. Uniqueness of the vacuum and the positive first level use only $\mathcal K_0=\mathbb C\Omega$ and the half-integer grading. No identification of $\mathcal K$ is used.
9. **(f).** In T5 §2 replace six by $f$ throughout.
   - Each eight-cell group fills its fifth and sixth cells, next to each other, giving $2f$ consecutive slots and $f$ cups.
   - A block of $w$ groups inserts $2fw$ labels (an even number) and has $|B|=4fw$ old slots. The sparse probability is at most $\exp(2k-(1-e^{-1})4fw/9)$.
   - Each doubling inserts $fn/2$ labels. The ideal insertion on each pattern extends it exactly. The new normalisation of their sum differs by $O(d^{-p/2})$. The controlled insertion contributes the separate $2d^{-k}$ error per block of T5, with $k=\lfloor\lceil(\log n)^2\rceil/16\rfloor$.
   - The exterior defect is at most $2fn$ times the scalar defect.
   - Moving the pair block of degree $2f$ past old slots gives sign $+1$.

   The orbital bank is $U\otimes1_V$ with $U$ the exact W42 bank. It routes each stable orbital with coefficient one, and $\Lambda(U)a^\#(\phi)\Lambda(U)^*=a^\#(U\phi)$. So $\Lambda(U)$ multiplies every stable NS label by the single phase $c_n$ of the reference wedge. This holds for all flavours at once and never compares the NS and R phases. T5 §3 then gives $W$, the GNS identification, the support of the heat, real time and rotations. The rotations use branch charge zero, which comes from $\sum_iN_i$. The errors $O_A(n^{-A})$ and the angular collars $O((\log n)^2/n)$ are summable along doublings. W18 and the half-$E_8$ lift of H10 supply the unital embeddings. $\square$

## 5. Does odd $f$ cause trouble?

There are two places, and both are handled.

- If $n\equiv2\bmod4$, the reference count $fn/2$ is odd. The NS sea then misses the even dimer words. Indeed $P=0$ at odd $p$ and the antiperiodic fibre $\chi^+$ exists only at even $p$. The construction needs $4\mid n$, and doubling preserves this.
- A single filled cell has odd degree $f$. Moving it past old labels would give a sign depending on the label. The two adjacent filled cells used here avoid any such sign.

Nothing else depends on the parity of $f$. In particular, the parity criterion (P) concerns $m$ and $R$ and not $f$.

## 6. Not claimed and open

- No conformal net, local algebra or stress field on $\mathcal H_{\rm phys}$. The analogue of T5 §4 needs local representatives of generators of $\mathcal K$, including the extra weight-two fields $T_{ij}$ of T10. None is constructed.
- $\mathcal K$ is not identified with the coset vacuum module beyond grade two. The needed all-grade step is stated in T10 §4.
- The (G) constant $c_{\rm loc}$ for half-$E_8$ and the W30 constants are not evaluated. T10 tests the $21$-flavour kernel through grade two. No lattice spectrum was computed at this size.
- For $m$ and $R$ both even, (c) fails as a mechanism (T10.2(3)), and the theorem does not apply.
- The coefficients depend on size and the current term has range $O(\log n)$. No fixed-range or nearest-neighbour statement is made.
