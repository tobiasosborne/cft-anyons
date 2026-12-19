# What does the Ising cup wavelet resolve in a local bilinear?

*19 December 2026. PR98, by GPT-6.2 Sol. Proposed.*

**Question.** Does the actual doubling circuit of the Ising cup ring give size-independent scaling factors for local fields, with the dimensions determined from the lattice?

**Result.** Through order $n^{-2}$ in $\mathscr Q_2$, the image of the fixed-coefficient vacuum-centred Majorana bilinears on four fixed strands has dimension five. The ascending map on this image has one eigenline with eigenvalue $1/2$ and a four-dimensional eigenspace with eigenvalue $1/4$. The first line gives the Ising energy primary form. The second space contains its two chiral derivative forms and the two stress forms. The Virasoro action distinguishes them. The estimates on the actual finite circuits use positive heat on both sides.

## 1. The physical quotient

**Inputs.** Use the total-unit Ising cup rings of [F4.2](../ising-ring.md#2-results) and [F5 §1](../ising-limit.md#1-setting), in the even antiperiodic Majorana representation $\mathcal F_n^+$, for sufficiently large $n\in4\mathbb N$. Put $h_n=2\pi/n$ and $K_n=n(H_n-E_n^0)/(4\pi)$ for the physical Hamiltonian and its unit ground energy. Use the label maps $T_n$ and energies $E_n(\lambda)$ of [F5.1](../ising-limit.md#2-results). Thus $T_n$ sends each label in the box to a unit Fock basis vector and vanishes on the other labels. Write $E(\lambda)$ for the sum of its positive offsets. For all labels in the box, $2E(\lambda)/\pi\le E_n(\lambda)\le E(\lambda)$. By F5.5 the heat traces are uniformly bounded at every fixed positive time.

Choose a local doubling circuit $V_n\colon\mathcal F_n^+\to\mathcal F_{2n}^+$ given by [F3.4 item 2](../ising-wavelet.md#2-results) and F5.4 with approximation exponent $5$. By F5.2 its exact comparison $\widetilde V_n$ sends every label with offsets strictly less than $3n/16$ to the same fine label with one phase independent of the label. By F5.4, after an overall phase, $\|V_n-\widetilde V_n\|=O(n^{-4})$ on the whole coarse space. Let $Q_n$ project onto these coarse labels and set $C_n(X)=V_n^*XV_n$.

Let $\mathscr S$ be the vector space of bounded sequences $X=(X_n)$ of operators on the corresponding finite even spaces, with bounded meaning $\sup_n\|X_n\|<\infty$. For $d=1,2$ let $\mathscr N_d$ consist of sequences with
$$
 \big\|e^{-sK_n}X_n e^{-tK_n}\big\|_1=o(n^{-d})\qquad\text{for every } s,t>0.                 \tag{1}
$$
Write $\mathscr Q_d=\mathscr S/\mathscr N_d$. For a label pair $\lambda,\mu$ in the box, denote the matrix entry of $X_n$ in $T_n$ by $X_n[\lambda,\mu]$.

**Output PR98.1.** The operation $\mathcal A(X)_n=C_n(X_{2n})$ induces a linear map on $\mathscr Q_d$. If $\lambda,\mu$ are fixed labels, a sequence in $\mathscr N_d$ has $X_n[\lambda,\mu]=o(n^{-d})$.

**⟨1⟩1.** For any bounded fine sequence $X$, on both heat sides the compression error from replacing $V_n$ by $\widetilde V_n$ is $O_{s,X}(n^{-4})$ in trace norm.

**Proof.** Phases cancel under compression. The operator norm of the difference of the two compressions is at most $2\|X_{2n}\|\|V_n-\widetilde V_n\|$. Multiplying on the left costs at most the uniformly bounded trace norm of $e^{-sK_n}$ and on the right at most one, by nonnegativity in F5.1.

**⟨1⟩2.** For such a compression, cutting off to $Q_n$ on both sides costs $O_{s,t,X}(e^{-c_{s,t}n})$ in the same norm, with $c_{s,t}>0$.

**Proof.** Every label outside $Q_n$ has $E_n(\lambda)\ge (2/\pi)(3n/16)$ by F5.1. On the left tail split $e^{-sK_n}$ into two equal factors, bound $(1-Q_n)e^{-(s/2)K_n}$ by its operator norm and use the uniform trace norm for the other factor. Use the same estimate with $t$ on the right tail. Both compressions have norm at most $\|X_{2n}\|$.

**⟨1⟩3.** With $s'=2s/\pi$ and $t'=2t/\pi$, the trace norm of the doubly cut exact compression between coarse heats is at most $\|e^{-s'K_{2n}}X_{2n}e^{-t'K_{2n}}\|_1$.

**Proof.** On $Q_n$, $\widetilde V_n$ identifies the same labels on the two sizes. For any one of these labels,
$E_n(\lambda)\ge 2E(\lambda)/\pi\ge 2E_{2n}(\lambda)/\pi$. Consequently the diagonal left multiplier $e^{-sE_n(\lambda)+s'E_{2n}(\lambda)}$ and the corresponding right multiplier have norm at most one. The coarse matrix is obtained by restricting the heated fine matrix to these labels and applying the two multipliers.

**⟨1⟩QED.** The contraction $C_n$ sends bounded sequences to bounded sequences. Steps 1–3 send the null estimates (1) at $2n$ to (1) at $n$ since $d\le2$. For the fixed-label statement, the entry of the heated operator is the raw entry multiplied by $e^{-sE_n(\lambda)-tE_n(\mu)}$, bounded below by the corresponding positive factor using $E$ in place of $E_n$. The absolute entry of a matrix is at most its trace norm.

## 2. Two Taylor coefficients of a local word

**Inputs.** Keep §1. Mark strand zero and take the four strands $x=0,1,2,3$. By F4.2 item 5 their even words belong to the proper cup arc algebra. For odd linear combinations $f,g$ of Majoranas let $:fg:_n=fg-\langle\Omega_n,fg\Omega_n\rangle 1$, using the actual F5.1 vacuum. Let $\mathscr B\subset\mathscr S$ consist of the sequences of fixed complex linear combinations of $Z_{ab,n}=i:\gamma_a\gamma_b:_n$ for $0\le a<b\le3$. The coefficients are independent of $n$ and the vacuum centring is carried out at each size.

Denote the two branch signs by $\epsilon_0=-1$, $\epsilon_\pi=1$, and put $\nu_0(x)=1$, $\nu_\pi(x)=(-1)^x$. For $r$ in $\Lambda_n=\{r\in\mathbb Z+1/2: |r|<n/4\}$ let $\chi_{r,n}^\beta$ be the F5.1 branch creator at $r>0$ and the adjoint of the creator at $-r$ for $r<0$. Write $\chi_r^\beta$ for the corresponding operators on the full algebraic two-branch Fock space. In particular $\{\chi_r^\beta,\chi_q^\delta\}=\delta_{\beta\delta}\delta_{r+q,0}1$, and the physical labels have even total parity. Use the symbols
$$
 F_\beta(u)=\sum_{r\in\mathbb Z+1/2} e^{iru}\chi_r^\beta,
 \qquad \dot F_\beta(u)=\sum_{r\in\mathbb Z+1/2} ir e^{iru}\chi_r^\beta .
$$
They occur only in normal-ordered bilinear forms on the finite-label span. A form at angle zero is denoted by suppressing its angle. Define
$$
 \mathsf E=i:F_0F_\pi:,
 \quad\mathsf D_0=i:\dot F_0F_\pi:,
 \quad\mathsf D_\pi=i:F_0\dot F_\pi:,
 \quad\mathsf S_\beta=i:F_\beta\dot F_\beta: .                         \tag{2}
$$

**Output PR98.2.** At every pair of box labels each $X\in\mathscr B$ has the expansion
$$
 X_n[\lambda,\mu]
 =\frac2n c(X)\mathsf E[\lambda,\mu]
   +\frac{2h_n}n\mathsf J(X)[\lambda,\mu]
   +O_X\!\left(n^{-3}(1+E(\lambda)+E(\mu))^3\right),                 \tag{3}
$$
where $c(X)$ is a scalar and $\mathsf J(X)$ is a linear combination of the four forms $\mathsf D_0,\mathsf D_\pi,\mathsf S_0,\mathsf S_\pi$. The image of $\mathscr B$ in $\mathscr Q_1$ has dimension one. Its image in $\mathscr Q_2$ has dimension five, and the kernel of its projection to $\mathscr Q_1$ has dimension four. The same images are obtained if one allows arbitrary fixed finite sets of strand offsets.

**⟨1⟩1.** The inverse finite Fourier transform in F5.1 gives
$$
 \gamma_x=\sqrt{2/n}\sum_{\beta\in\{0,\pi\}}\sum_{r\in\Lambda_n}\nu_\beta(x)e^{i\epsilon_\beta h_n rx}\chi_{r,n}^\beta .                \tag{4}
$$

**Proof.** Invert the transform of F5 §1. The signed Fourier indices on branch $0$ are $r\in\Lambda_n$, and those on branch $\pi$ are $n/2-r$ modulo $n$. The inverse phases are $e^{-ih_nrx}$ and $e^{-ih_n(n/2-r)x}$ respectively. The normalisation in F5.1 is $\chi_{r,n}^\beta=\gamma(f_p^n)/\sqrt2$ at the corresponding index $p$.

**⟨1⟩2.** With $u_a=(-1)^a$, the coefficients for a basis word $Z_{ab}$ in (3) are
$$
\begin{split}
 c(Z_{ab}) &=u_b-u_a,\\
 \mathsf J(Z_{ab})
 &=\epsilon_0(au_b-bu_a)\mathsf D_0
   +\epsilon_\pi(bu_b-au_a)\mathsf D_\pi\\
 &\quad+\epsilon_0(b-a)\mathsf S_0
   +\epsilon_\pi u_a u_b(b-a)\mathsf S_\pi.                         \tag{5}
\end{split}
$$

**Proof.** Insert (4) into the normal-ordered word. The constant Fourier coefficient for equal branches multiplies a symmetric kernel of an antisymmetric normal-ordered pair and vanishes. For the two cross orientations reordering the fermions to put branch $0$ first gives the difference $u_b-u_a$. The term linear in $h_n$ in a single factor at offset $x$ is $\epsilon_\beta x$ times the derivative coefficient $ir$. On a same-branch word the derivative on the first factor is the negative of that on the second after reordering. On a cross-branch word with the $\pi$ factor first the same reordering moves a derivative on that factor to the second with a minus sign. These operations give the four coefficients (5).

**⟨1⟩3.** The remainder in (3) holds uniformly on the box. All the forms in (2) are finite on pairs of finite labels.

**Proof.** For a normal-ordered quadratic term to have a matrix entry, each of its two modes must occur in the union of the occupied sets of the two labels. In particular a diagonal pair of opposite signs contributes only if the corresponding positive mode is occupied. Off the diagonal two toggles determine at most two ordered terms. On the diagonal there are at most twice the number of occupied modes. These assertions follow by moving annihilators right with the CAR and removing the vacuum contraction. The same count applies in the full label space and the finite box. The positive offsets of contributing modes are at most $E(\lambda)+E(\mu)$, and the occupation count is at most twice that number. The bound $|e^{iz}-1-iz|\le z^2/2$ for real $z$ with $z=h_n(\epsilon_\beta ar+\epsilon_\delta bs)$ then gives (3), including the exterior factor $2/n$ from (4). It also gives polynomial bounds in $1+E(\lambda)+E(\mu)$ on all coefficients in (3).

**⟨1⟩4.** There is a representative $B^{\rm E}$ with coefficients $c(B^{\rm E})=1$, $\mathsf J(B^{\rm E})=0$. Each of the four linear-order forms in (2) also has a representative with vanishing constant coefficient.

**Proof.** Put $B^{\rm E}=(Z_{03}-3Z_{01})/4$. By (5) its constant coefficient is one and its linear coefficient vanishes. The entries in the following table follow from (5). All the listed constant coefficients vanish.

| Word | Linear coefficient |
|---|---|
| $(Z_{23}-Z_{01})/4$ | $\mathsf D_0-\mathsf D_\pi$ |
| $(Z_{02}-Z_{13})/4$ | $\mathsf D_0+\mathsf D_\pi$ |
| $(Z_{23}-Z_{01})/4-(Z_{03}-Z_{01})/2$ | $\mathsf S_0+\mathsf S_\pi$ |
| $(Z_{02}+Z_{13})/4$ | $-\mathsf S_0+\mathsf S_\pi$ |

Take sums and differences to get the individual forms. These representatives use four consecutive strands. Three strands supply at most three centred bilinears before taking the quotient.

**⟨1⟩5.** The four linear-order forms in (2) are independent, and $\mathsf E$ is nonzero.

**Proof.** For $p,q>0$ half-integers take the bra $\chi_p^0\chi_q^\pi\Omega$ and ket $\Omega$. The entries of $\mathsf E,\mathsf D_0,\mathsf D_\pi$ are $i,-p,-q$ respectively. Each stress entry there vanishes. The two pairs $(p,q)=(1/2,1/2),(3/2,1/2)$ distinguish the two derivative coefficients. For the bra $\chi_{1/2}^\beta\chi_{3/2}^\beta\Omega$, the only nonzero entry among the four linear-order forms is that of $\mathsf S_\beta$, equal to $-1$ by antisymmetrising the coefficient of the derivative.

**⟨1⟩6.** A sequence in $\mathscr B$ is in $\mathscr N_1$ exactly when $c(X)=0$, and in $\mathscr N_2$ exactly when $c(X)=0$ and $\mathsf J(X)=0$.

**Proof.** For a heated box matrix the sum over the absolute entries bounds the trace norm by the trace norm of rank-one matrix units. The F5.1 bound $E_n\ge 2E/\pi$ on the box makes every polynomial bound of step 3 summable with the two heat factors. To see the summability, absorb the polynomial into half of each exponential and use the finite heat trace of $E$ in F5.5. Thus a vanishing constant coefficient gives $O_{s,t}(n^{-2})$ after heat, and vanishing of both coefficients gives $O_{s,t}(n^{-3})$. Conversely PR98.1 gives the corresponding fixed-label little-oh condition for a null word. Multiplying the entry expansion first by $n$ and, after $c(X)=0$, by $n^2$, forces the two coefficients to vanish by steps 4–5.

**⟨1⟩QED.** The Taylor orders and their uniform remainder are steps 1–3. Step 6 identifies the kernels in the two physical quotients. The representatives and entries in steps 4–5 give rank one and rank four for the two successive coefficients. For arbitrary fixed offsets the same expansion and kernel argument apply, with the constants in step 3 allowed to depend on those offsets. The explicit four-strand representatives already realise every pair of coefficients.

## 3. The induced scaling map

**Inputs.** Keep §§1–2. Let $B^{\rm E}\in\mathscr B$ be the representative of §2 step 4. For $X\in\mathscr B$ take $X^{(1)}=c(X)B^{\rm E}$ and $X^{(2)}=X-X^{(1)}$. By PR98.2 their first possible nonzero coefficients in (3) have orders $n^{-1}$ and $n^{-2}$ respectively.

**Output PR98.3.** For every $X\in\mathscr B$ and $s,t>0$,
$$
 \left\| e^{-sK_n}
 \left(C_n(X_{2n})-\tfrac12 X^{(1)}_n-\tfrac14 X^{(2)}_n\right)e^{-tK_n}\right\|_1
 =O_{s,t,X}(n^{-3}).                                               \tag{6}
$$
The image of $\mathscr B$ in $\mathscr Q_2$ is invariant under the induced ascending operation. There it has exact eigenvalues $1/2$ and $1/4$ of multiplicity one and four respectively. On the quotient in $\mathscr Q_1$ it acts by $1/2$.

**⟨1⟩1.** On $Q_n$, the exact compression has (3) with the fine coefficients and the coarse labels.

**Proof.** By F5.2 the common phase in routing cancels from each bra and ket. The fixed fine labels in $Q_n$ also belong to the fine box. Thus the entries are those of $X_{2n}$ at precisely the same labels, to which (3) applies with $2n$ instead of $n$.

**⟨1⟩2.** The trace norm in (6) restricted to $Q_n$, with the exact compression, is $O_{s,t,X}(n^{-3})$.

**Proof.** The first coefficient in (3) is multiplied by $1/2$ upon replacing $n$ by $2n$. The second is multiplied by $1/4$ since $h_{2n}=h_n/2$. The representative $B^{\rm E}$ has no second coefficient by §2 step 4, so the two coefficients cancel exactly from the difference in (6). Bound the remaining entries by the remainder in (3) and sum their absolute values using the two heat factors as in §2 step 6.

**⟨1⟩QED.** The two terms discarded by the cut have exponentially small heated norm by §1 step 2, whose tail estimate applies to any uniformly bounded coarse sequence. The actual circuit error is $O(n^{-4})$ by §1 step 1. This proves (6). The difference in (6) is therefore in $\mathscr N_2$, and the dimension and independence statements of PR98.2 give the exact quotient action. Its $1/4$ eigenspace is the kernel of projection onto the image in $\mathscr Q_1$.

## 4. Identifying the fields

**Inputs.** Use the algebraic full two-branch Fock space and the symbols of §2. Put
$$
 L_m^\beta=\frac12\sum_{r\in\mathbb Z+1/2}(r+m/2):\chi_r^\beta\chi_{-m-r}^\beta:
 \qquad (m\in\mathbb Z).                                          \tag{7}
$$
Use these operators also on the even finite-label span. For forms of §2 depending on the two chiral angles, each commutator is a form evaluated between finite labels, with the adjoint acting on the bra. The time generator on the physical label space is $K$ from F5.5 and the spatial generator with the F5.5 even shifts is $\mathsf P$ from F5 §1.

**Output PR98.4.** The modes (7) give the two Majorana Virasoro actions with $c_0=c_\pi=1/2$, $L_0^0+L_0^\pi=K$ and $L_0^0-L_0^\pi=\mathsf P$. The cross form $\mathsf E$ satisfies the primary Ward identities with weights $(1/2,1/2)$ and has nonzero vacuum coupling to the corresponding highest-weight state. In the $1/4$ eigenspace of PR98.3, the forms $\mathsf D_0,\mathsf D_\pi$ are its two chiral derivatives, with Ward identities that couple back to $\mathsf E$. The forms $\mathsf S_0,\mathsf S_\pi$ have Fourier coefficients $2L_m^0,2L_m^\pi$ in the respective chiral angles. Their vacuum states at energy two lie in the stress descendants of the identity.

**⟨1⟩1.** The operators (7) act on finite labels, with adjoints paired by $m\mapsto-m$. Their commutator with a branch mode is
$$
 [L_m^\beta,\chi_r^\delta]=\delta_{\beta\delta}(r-m/2)\chi_{r-m}^\beta.       \tag{8}
$$

**Proof.** For a fixed $m$ the two creation indices can sum to $-m$ in only finitely many ways, and an annihilation index must hit a mode in the finite label after normal ordering. Taking the adjoint in (7) reverses the order and negates the two indices, giving $L_{-m}^\beta$. For the same branch the two CAR contractions in the commutator pick the first index at $r-m$ and at $-r$. Each supplies $(r-m/2)\chi_{r-m}^\beta/2$. Opposite branches commute with the even quadratic.

**⟨1⟩2.** The modes on each branch satisfy the Virasoro bracket with charge $1/2$. The two branches commute and their zero modes sum and subtract to the stated generators.

**Proof.**

**⟨2⟩1.** The expression $[L_m^\beta,L_l^\beta]-(m-l)L_{m+l}^\beta$ is a scalar on the full algebraic Fock space.

**Proof.** By (8) and the Jacobi identity its commutator with any mode on its branch vanishes, using
$$
 (r-l/2)(r-l-m/2)-(r-m/2)(r-m-l/2)=(m-l)(r-(m+l)/2).
$$
It commutes also with all modes of the other branch. Any such operator sends the vacuum to a scalar multiple of the vacuum by annihilation, and acts by that same scalar on every finite creation word.

**⟨2⟩2.** This scalar is $(m^3-m)\delta_{m+l,0}/24$.

**Proof.** Every term of $L_j^\beta$ changes energy by $-j$. Hence the scalar vanishes unless $m+l=0$. For $m>0$ and $l=-m$, apply the scalar to the vacuum and use $L_m^\beta\Omega=L_0^\beta\Omega=0$. The scalar is $\|L_{-m}^\beta\Omega\|^2$. Pair the two creation indices in (7). With representative $0<r<m-r$, the coefficient is $r-m/2$. The squared norm is the sum of their squares, equal to $\frac12\sum_{j=0}^{m-1}(j+1/2-m/2)^2=(m^3-m)/24$. Antisymmetry handles $m<0$, and $m=0$ gives zero.

**⟨2⟩QED.** The same-branch bracket follows from steps 1–2. Even quadratics on the other branch commute on finite labels by the graded CAR. At $m=0$ pair $r$ with $-r$ in (7) to get $\sum_{r>0}r\chi_r^\beta\chi_{-r}^\beta$. The F5 label definitions give $K$ and $\mathsf P$ as its sum and difference. The actions restrict to even parity.

**⟨1⟩3.** At angle zero, for each $m\in\mathbb Z$ and each $\beta\in\{0,\pi\}$,
$$
 \begin{split}
 [L_m^\beta-L_0^\beta,\mathsf E] &= \tfrac m2\mathsf E,\\
 [L_m^\beta-L_0^\beta,\mathsf D_\beta] &= \tfrac{3m}{2}\mathsf D_\beta+\tfrac{im^2}2\mathsf E .       \tag{9}
 \end{split}
$$
For $\delta\ne\beta$, $[L_m^\beta-L_0^\beta,\mathsf D_\delta]=(m/2)\mathsf D_\delta$.

**Proof.** Use (8) and reindex to obtain $[L_m^\beta,F_\beta(u)]=e^{imu}(-i\partial_u+m/2)F_\beta(u)$ in the bilinear form calculation. A commutator with the other branch vanishes. The cross product has zero vacuum contraction, so this gives the first identity. Differentiate the corresponding angle-dependent identity in $u_\beta$ and then set both angles to zero. The derivative of $e^{imu_\beta}$ contributes $m\mathsf D_\beta+im^2\mathsf E/2$, giving the second identity when the $L_0^\beta$ term is subtracted. A derivative on the other branch leaves that exponential untouched. Reindexing and differentiating are justified on matrix entries because §2 step 3 leaves only finitely many terms for any pair of finite labels, also after applying a mode from step 1.

**⟨1⟩4.** The coefficients of $\mathsf S_\beta(u)$ in the convention $e^{-imu}$ are $2L_m^\beta$.

**Proof.** In $i:F_\beta(u)\dot F_\beta(u):$ the coefficient for a pair $(r,q)$ is $-q$. At $r+q=-m$, replacing $-q$ by its antisymmetric part $(r-q)/2=r+m/2$ leaves the sum unchanged, by normal ordering and the CAR. The coefficient is then twice (7).

**⟨1⟩5.** The relevant lowest vacuum couplings distinguish the primary, the derivatives and the stresses.

**Proof.**

**⟨2⟩1.** The state $\xi=\chi_{1/2}^0\chi_{1/2}^\pi\Omega$ has weights $(1/2,1/2)$ and is killed by all positive modes of either branch.

**Proof.** For positive $m$, the commutator (8) on the branch creator at $1/2$ either has zero coefficient ($m=1$) or gives an annihilator that kills the state ($m>1$). The positive modes kill the vacuum and commute with the creator of the other branch. The weights follow from the number operators of ⟨1⟩2. The coupling to $\mathsf E$ is $i$ by §2 step 5.

**⟨2⟩2.** The derivative and stress forms have nonzero entries on two different pairs of descendant states at energy two.

**Proof.** By (8), $L_{-1}^0\xi=\chi_{3/2}^0\chi_{1/2}^\pi\Omega$, and $L_{-1}^\pi\xi=\chi_{1/2}^0\chi_{3/2}^\pi\Omega$, since $L_{-1}^\beta\Omega=0$ by (7). These states have respective weights $(3/2,1/2)$ and $(1/2,3/2)$. Their vacuum entries for the two derivative forms give the invertible matrix $-\frac12\left(\begin{smallmatrix}3&1\\1&3\end{smallmatrix}\right)$ by §2 step 5. The positive mode $L_1^\beta$ sends the associated derivative state back to $\xi$ by (8). The single-branch state $L_{-2}^\beta\Omega=-\chi_{1/2}^\beta\chi_{3/2}^\beta\Omega/2$ has weights $(2,0)$ or $(0,2)$, with the coupling supplied by ⟨1⟩4 and §2 step 5. The bracket in ⟨1⟩2 gives $L_1^\beta L_{-2}^\beta\Omega=0$ and $L_2^\beta L_{-2}^\beta\Omega=\Omega/4$.

**⟨2⟩QED.** Steps 1–2 give nonzero couplings to the highest-weight state of the cross form, its degree-one descendants, and the degree-two descendants of the vacuum. These statements use finite spectral components of point-insertion forms and do not require a point insertion to be a vector.

**⟨1⟩QED.** Steps 1–2 construct the Virasoro actions on the same labels that carry the F5 time and rotations. The Ward identities in step 3 and the Fourier identification in step 4 distinguish the cross energy primary, its two chiral derivatives and the two stresses in the quotient of PR98.3. Step 5 checks their nonzero physical components. Their dimensions emerge from the two powers in (3), and the chiral weights and their relations are then determined by the Virasoro actions.

## 5. Scope

- The vector-space quotient is defined through matrix elements weighted by physical heat. PR98.3 identifies a five-dimensional invariant subspace of it. Equation (6) is the corresponding finite-size estimate between the two heats. The finite circuit has growing width, and the invariant subspace is taken after passage to the quotient.
- For a proper-arc observable the OAR embedding obeys $\alpha_n(A)V_n=V_nA$ by [F5.6 item 3](../ising-limit.md#2-results), and hence $C_n(\alpha_n(A))=A$ exactly. PR98.3 ascends a fresh copy of the same centred local word at each finer size, with the same marked origin. The constant-coefficient microscopic words and the physical null relations specify the subspace on which the eigenvalues are computed.
- The $1/4$ eigenvalue alone gives the four-dimensional scaling space. The proof uses the label-space Virasoro modes and two-branch Ward identities to resolve it. The form $\mathsf E$ belongs to the even NS–NS tower. The derivative forms are cylinder derivatives and can also have matrix entries to the lowest energy-primary state. Their descendant identification uses (9) and the degree-one components in §4.
- The stress modes in (7) are computed directly from the CAR and have the same formula as in the reviewed [PR96 §2](wavelet-stress.md#2-intertwining-the-actual-circuit). PR98 uses only the reviewed F3–F5 inputs. It concerns a fixed set of bounded bilinears with heat estimates on both sides. PR96 compares physical bond-derived harmonics and their products in full output on fixed energy bands. The paired-chain calculation [W49 §§2–4](../ascending.md#2-comparing-fields-on-common-states) gives a separate fixed-label and two-heat comparison for a different field.
