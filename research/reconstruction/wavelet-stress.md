# Do the physical Ising stress modes intertwine the cup refinement?

*19 December 2026. PR96. Proposed.*

**Answer.** The actual local Ising cup circuit asymptotically intertwines the stress modes built from its bond Hamiltonian. For each fixed product, the error is $O(n^{-2})$ in the full output norm on a fixed energy band. The second harmonic gives a nonzero level-two vector and an unscaled gap upper bound of order $1/n$ by a direct CAR calculation. The operator norm of the same refinement error on the whole coarse space grows at least linearly along doublings for one of the modes.

## 1. The bond and the two Fourier symbols

**Inputs.** Use the total-unit Ising cup rings $K_n^{\rm TL}=\operatorname{Hom}(1,\sigma^{\otimes n})$ for $n\in4\mathbb N$, $n\ge8$. Use the unitary of [F4.2 items 3–5](../ising-ring.md#2-results) to work on the even Neveu–Schwarz Fock space $\mathcal F_n^+$, including at the seam. On the full Fock space the Majoranas satisfy $\{\gamma_x,\gamma_y\}=2\delta_{xy}$ for $0\le x,y<n$, and extend by $\gamma_{x+n}=-\gamma_x$. In these coordinates the physical interaction and time are
$$
 h_x=-\tfrac12(1+i\gamma_x\gamma_{x+1}),\qquad
 H_n=\sum_xh_x,\qquad K_n=\tfrac n{4\pi}(H_n-E_n^0),
$$
where $\Omega_n$ is the F4.2 ground state in $\mathcal F_n^+$ and $E_n^0$ its energy. Write $\omega_n$ for its vector state. Set $\theta_n=2\pi/n$ and
$$
 \psi_{p,n}=(2n)^{-1/2}\sum_x e^{i\theta_npx}\gamma_x,
 \qquad p\in(\mathbb Z+\tfrac12)\bmod n.
$$
For $0<p<n/2$ these are the F5 creators. Put $:X:_n=X-\omega_n(X)1$ for a quadratic expression. For $k,m\in\mathbb Z$, take the local energy and current modes and their chiral combinations
$$
\begin{aligned}
 E_{k,n}&=\tfrac n{4\pi}\sum_x e^{ik\theta_n(x+1/2)}(h_x-\omega_n(h_x)1),\\
 P_{k,n}&=\tfrac{in}{8\pi}\sum_x e^{ik\theta_n(x+1)}[h_x,h_{x+1}],\\
 L^{0,n}_m&=\tfrac12(E_{-m,n}+P_{-m,n}),\qquad
 L^{\pi,n}_m=\tfrac12(E_{m,n}-P_{m,n}).
\end{aligned}                                                    \tag{1}
$$

**Output PR96.1.** With $u=\theta_n(p-k/2)$, the summand coefficients of $:\psi_{p,n}\psi_{k-p,n}:_n$ in $E_{k,n}$ and $P_{k,n}$ are respectively $\frac n{4\pi}\sin u$ and $\frac n{4\pi}\sin u\cos u$, summed once over all $p\bmod n$. They obey the continuity identity $[K_n,E_{k,n}]=\frac n\pi\sin(\pi k/n)P_{k,n}$. The modes in (1) preserve $\mathcal F_n^+$, satisfy $(L^{\beta,n}_m)^*=L^{\beta,n}_{-m}$, and have $L^{0,n}_0+L^{\pi,n}_0=K_n$. There is an absolute $C$ with $\|L^{\beta,n}_m\|\le Cn^2$ for all $m,n$.

**⟨1⟩1.** The full CAR and its rotation generator give
$$
 \psi_{p,n}^*=\psi_{-p,n},\qquad
 \{\psi_{p,n},\psi_{q,n}\}=\delta_{p+q,0\bmod n},\qquad
 [H_n,\psi_{p,n}]=2\sin(\theta_np)\psi_{p,n}.                     \tag{2}
$$

**Proof.** The Fourier transform of the Majorana CAR gives the first two identities. The commutator with $\gamma(f)$ is $-i\sum_x(f(x+1)\gamma_x-f(x)\gamma_{x+1})$ for an antiperiodic $f$. In the second term reindex with the antiperiodic sign on both factors. For $f(x)=e^{i\theta_npx}$ the coefficient becomes $-i(e^{i\theta_np}-e^{-i\theta_np})=2\sin(\theta_np)$. The F4.2 vacuum is a ground state in the full Fock representation. Equation (2) makes all negative-$p$ modes with $-n/2<p<0$ annihilate it.

**⟨1⟩2.** The stated Fourier coefficients hold.

**Proof.** Invert (2)'s Fourier transform, $\gamma_x=\sqrt{2/n}\sum_p e^{-i\theta_npx}\psi_{p,n}$. In the first sum of (1), summing over $x$ enforces $p+q=k\bmod n$ and the centred phase is $e^{iu}$ at $q=k-p$. In the second, use $[h_x,h_{x+1}]=-\gamma_x\gamma_{x+2}/2$ by the CAR, including at the seam. Its centred phase is $e^{2iu}$. A normally ordered quadratic product changes sign when its factors are swapped, by subtracting the scalar CAR. Thus antisymmetrising the exponentials gives coefficients $\frac n{4\pi}\sin u$ and $\frac n{8\pi}\sin(2u)$. The vacuum subtraction for $P_{k,n}$ is zero. For $k\notin n\mathbb Z$ this follows from $p+q=k$ and the annihilation conditions in step 1. For $k\in n\mathbb Z$ the contraction sums a multiple of $\sin(2\theta_np)$ over one half of the frequencies, and $p\mapsto n/2-p$ reverses that sine on the positive half. This proves both formulas.

**⟨1⟩3.** The continuity identity holds.

**Proof.** The commutator with $K_n$ multiplies the quadratic term of step 2 by $\tfrac n{2\pi}(\sin(\theta_np)+\sin(\theta_n(k-p)))=\tfrac n\pi\sin(\pi k/n)\cos u$ by (2). The scalar normal ordering commutes with $K_n$, and the multiplier vanishes whenever that normal-ordering scalar is nonzero. Apply the two symbols of step 2.

**⟨1⟩QED.** The sums (1) use even terms. Their adjoints reverse the harmonic. The current cancels in the zero-mode sum and the energy subtraction there is the ground energy. The bond and adjacent commutator have bounded norms on each ring, so the $n$ terms and the prefactor $n$ give the global bound. Steps 2–3 identify the symbols and continuity equation.

## 2. Intertwining the actual circuit

**Inputs.** Let $T_n\colon\mathcal H\to\mathcal F_n^+$ be the label map of [F5 §1](../ising-limit.md#1-setting). The space $\mathcal H$ is the even part of the two-branch NS Fock space. For positive half-integer $r$ the label creators at size $n$ are $\psi_{r,n}$ and $\psi_{n/2-r,n}$, respectively. Let $\mathcal D_R$ span the labels all of whose offsets are at most $R$, let $Q_R$ be its projection and let $\mathcal D=\bigcup_R\mathcal D_R$. The stable window is $|r|<3n/16$. The limit energy $K$ on a label is the sum of its positive offsets, as in F5.1 and F5.5. Define $\chi_r^\beta$ on the full algebraic Fock space to be the creator for $r>0$ and the adjoint of $\chi_{-r}^\beta$ for $r<0$, with $\beta=0,\pi$. On $\mathcal D$ put
$$
 L_m^\beta=\tfrac12\sum_{r\in\mathbb Z+1/2}(r+m/2):\chi_r^\beta\chi_{-m-r}^\beta:,           \tag{3}
$$
with normal order relative to the label vacuum.

Let the sizes increase by ratios in a compact interval $[1+\delta,C_0]$ for $\delta>0$. Use the exact comparison $\widetilde V_{M\leftarrow N}$ and actual cup circuit $V_{M\leftarrow N}$ of [F5.2–4](../ising-limit.md#2-results). On stable label vectors the first sends $T_N$ to $T_M$ up to a common phase. The second differs from the first up to a common phase by $O_A(N^{1-A})$ on the whole even input space. Use the fixed polylogarithmic-width circuit construction from [F3.4 item 2](../ising-wavelet.md#2-results) and [W43 items 3–4](../variable-circuit.md#2-results). Its error bound holds for every $A$, with the threshold allowed to depend on $A$.

**Output PR96.2.** Let $B_n$ be any fixed product of the modes in (1), and $B$ the corresponding product in (3). For every fixed $R$, as the sizes increase,
$$
 \|(B_nT_n-T_nB)Q_R\|=O_R(n^{-2}),\qquad
 \|(B_M V_{M\leftarrow N}-V_{M\leftarrow N}B_N)T_NQ_R\|=O_R(N^{-2}).                          \tag{4}
$$
The constants may depend on the product and the ratio interval. The second estimate holds on each fixed lattice energy band $1_{[0,E]}(K_N)$, with an $E$-dependent constant. In the actual circuit's direct limit, with F5.5 maps $J_n,\mathcal W$, it follows that $J_n B_n J_n^*\mathcal W\xi\to\mathcal W B\xi$ for $\xi\in\mathcal D$ at rate $O_\xi(n^{-2})$.

**⟨1⟩1.** For a label with $q$ creators and maximal offset $R$, a mode with $n\ge16(1+R+|m|)$ acts by at most $2q+|m|$ terms. Its output labels have offsets at most $R+|m|$ in the same two branches, with even total parity.

**Proof.** In §1 step 2 a term with an annihilator must hit one of the $q$ occupied modes of the label after normal ordering. Either of its two indices can be the negative of that mode. The equation $p+(k-p)=k\bmod n$ puts its partner within $|k|=|m|$ of it after reversing the sign, hence within $R+|m|$ of the same Fermi point. For a pair of creators, both frequencies lie in $(0,n/2)$. Their sum is $k$ when $k>0$ and $n+k$ when $k<0$, so both lie within $|k|$ of $0$ or $n/2$ respectively, with at most $|k|$ ordered choices. At $k=0$ only the occupied frequencies contribute. Every quadratic term preserves parity. The stated size makes all these frequency offsets stable and distinct except when the CAR itself identifies them.

**⟨1⟩2.** At fixed $m$, each coefficient from step 1 differs from its limit in (3) by at most $C n^{-2}(1+R+|m|)^3$, including those vanishing on the opposite branch.

**Proof.** On branch $0$ put $p=r$, and on branch $\pi$ put $p=n/2-r$, with signed offsets and indices read modulo $n$. On the branch belonging to the tested mode, its summand becomes $\frac n{8\pi}\sin z(1+\cos z)$ and the second offset is $-m-r$, where $z=\theta_n(r+m/2)$. On the other branch its summand is $\frac n{8\pi}\sin z'(1-\cos z')$, with $z'=\theta_n(r-m/2)$ and second offset $m-r$. Use $|\sin z-z|\le |z|^3/6$ and $|1-\cos z|\le z^2/2$. Under the label identification the CAR products act with the same signs at both sizes, since the finite modes have the same ordering of creators and share the vacuum normal ordering. This identifies the leading coefficient as $(r+m/2)/2$ on the indicated branch.

**⟨1⟩3.** For any fixed sequence of $s$ modes and input radius $R$, there is a fixed $R'$ and a matrix $b_n\colon\mathcal D_R\to\mathcal D_{R'}$ such that $B_nT_n=T_n b_n$ there and $\|(b_n-B)Q_R\|=O_R(n^{-2})$.

**Proof.** Take $R'=R+\sum_{j=1}^s|m_j|$. Step 1 puts each successive output in the finite span for the radius enlarged by the corresponding harmonic. Step 2 gives the estimate for each map between these finite spans, since each basis has fixed finite cardinality. The matrices are uniformly bounded on these spans. Telescope the product of matrices, keeping the intermediate radii. This uses all output labels of the lattice product.

**⟨1⟩4.** The second estimate of (4) holds for the actual circuit and is summable along the size chain.

**Proof.** For the exact comparison let $c$ be its phase on stable labels. Then $(B_M\widetilde V-\widetilde V B_N)T_N Q_R=cT_M(b_M-b_N)Q_R$ by step 3 and the exact routing at radii $R,R'$. Let $c'$ be the unit phase of F5.4. Replacing $c'\widetilde V$ by $V$ costs at most $(\|B_M\|+\|B_N\|)O_A(N^{1-A})=O_A(N^{2s+1-A})$, by §1 QED and $M\le C_0N$. Take $A\ge2s+3$. The choice of $A$ in this estimate changes only the threshold for the circuit bound. The ratio lower bound makes $\sum_N N^{-2}$ along the chain finite.

**⟨1⟩QED.** By [F5.1 item 1](../ising-limit.md#2-results), the lattice energies are at least $2/\pi$ times the label energies. Thus $1_{[0,E]}(K_N)$ lies in $T_N\mathcal D_{\pi E/2}$. Along the actual tower, [F5.5 item 1](../ising-limit.md#2-results) gives $\|J_n^*\mathcal W\xi-\lambda_n T_n\xi\|=O_A(n^{1-A})$ on any fixed finite label space with the F5 phase $\lambda_n$. Apply the global $O(n^{2s})$ bound from §1 and then step 3. Use F5.5 again on the finite output $B\xi$ to obtain the direct-limit conclusion.

## 3. The limiting conformal generators

**Inputs.** Keep §§1–2. For smooth $f(\vartheta)=\sum_m\widehat f_m e^{im\vartheta}$ put $\Theta_n^\beta(f)=\sum_m\widehat f_m L^{\beta,n}_m$ and $\Theta^\beta(f)=\sum_m\widehat f_m L^\beta_m$ on $\mathcal D$.

**Output PR96.3.** The two limiting mode families are commuting Virasoro actions with $c_0=c_\pi=1/2$ and $L^0_0+L^\pi_0=K$. Equation (4) holds for a single smooth smearing. For real $f$, the lattice unitaries generated by $\Theta_n^\beta(f)$ converge on transported vectors to the unitaries generated by the closure of $\Theta^\beta(f)$. This convergence is strong and uniform for bounded times, also for adjoints. If the smearing is compactly supported in an open proper arc of its chiral time-zero coordinate, the implementers belong to the corresponding F5 local algebra.

**⟨1⟩1.** On finite words, $[L_m^\beta,\chi_s^\beta]=(s-m/2)\chi^\beta_{s-m}$, and the difference $[L_m^\beta,L_l^\beta]-(m-l)L_{m+l}^\beta$ is scalar.

**Proof.** Temporarily use the full algebraic Fock space, with the same quadratic formula (3). The CAR in its commutator with $\chi_s$ give contributions from $r=s-m$ and $r=-s$, with coefficients that add to $s-m/2$. Jacobi and the identity
$$
 (s-l/2)(s-l-m/2)-(s-m/2)(s-m-l/2)=(m-l)(s-(m+l)/2)
$$
show that the stated difference commutes with every $\chi_s$ of that branch. The other branch commutes with these even quadratic operators by the graded CAR. Commuting with all annihilators forces the difference to send the vacuum to a scalar multiple of it. Commuting with all creators gives the same scalar on every finite word.

**⟨1⟩2.** The scalar is $\tfrac1{24}(m^3-m)\delta_{m+l,0}$, the adjoint partner is $L_{-m}^\beta$, and the two zero modes sum to the physical limit time generator $K$.

**Proof.** At $m=0$ pair $r$ with $-r$ in (3). This yields the offset number operator on its branch, so the sum is $K$ of F5.5. At any $m$, each quadratic term shifts energy by $-m$ and reversing the factors in the adjoint gives the partner at $-m$. The scalar in step 1 vanishes if $m+l\ne0$ by energy shift. For $m>0$, $L_m\Omega=0$ by the negative shift and the scalar at $l=-m$ is $\|L_{-m}\Omega\|^2$. The orthogonal pair-creation words have one representative $0<r<m-r$, with coefficient $r-m/2$ after combining the two orders. Thus their squared norm is $\frac12\sum_{j=0}^{m-1}(j+1/2-m/2)^2=(m^3-m)/24$. This gives the scalar for negative $m$ by antisymmetry, and the zero case vanishes. Restrict the even operators to $\mathcal D$.

**⟨1⟩3.** The real smearings are essentially self-adjoint on $\mathcal D$ and define the integrated chiral generators there.

**Proof.** To check [R10 §1](../chiral-energy.md#1-hypotheses), the number-preserving part of $L_m$ has quadratic forms given by the terms $(p-m/2)(\chi_{p-m}\chi_{-p})$ with $p,p-m>0$. Bound $|p-m/2|\le C_m\sqrt{p(p-m)}$, since $p,p-m\ge1/2$ and differ by $m$. Cauchy–Schwarz and $\sum_{p>0}p\|\chi_{-p}^\beta\xi\|^2\le\langle\xi,K\xi\rangle$ bound the form by $C_m\|(1+K)^{1/2}\eta\|\|(1+K)^{1/2}\xi\|$. The finitely many pair terms obey the same bound after increasing $C_m$. By step 2 a vector of energy $e$ maps to energy $e-m$, which bounds the operator by $C'_m(1+e)$ on this eigenspace. Distinct input energies have orthogonal images. Summing and taking energy truncations extends the mode bounds and the brackets to the smooth domain $\bigcap_j\operatorname{Dom}(1+K)^j$, with loss of one energy power for each fixed mode by the same shift. Apply R10 B3–B4 and [R11 I3](../integration.md#2-theorem-r11) for real smearings and integration on the two covers. The linear energy bound for a smearing and energy truncation make $\mathcal D$ a core for the closure.

**⟨1⟩4.** For a fixed label radius $R$, the single-smearing errors in (4) are $O_{R,f}(n^{-2})$ and $O_{R,f}(N^{-2})$ respectively.

**Proof.** For $|m|\le n/32$ and sufficiently large $n$ depending on $R$, §2 steps 1–2 bound the single-mode comparison on $\mathcal D_R$ by $C_Rn^{-2}(1+|m|)^4$. They apply to every basis label there. The same count and the linear coefficient in (3) give $\|L_mQ_R\|\le C_R(1+|m|)^2$ for all $m$. For $|m|>n/32$, use this last bound and the global $Cn^2$ of §1 QED, both bounded by $C_R'n^{-2}(1+|m|)^4$. Sum with $|\widehat f_m|$. For the exact intersize comparison sum the small modes $|m|\le N/32$ using the argument of §2 step 4, with all outputs stable at both sizes. For larger $|m|$, use the global bound $C_{C_0}N^2$ on the two finite operators and rapid decay of the Fourier coefficients. Finally $\|\Theta_n^\beta(f)\|=O_f(n^2)$, so the same circuit comparison as §2 step 4 applies.

**⟨1⟩QED.** Apply [W34 Lemma T](../dimer-stress.md#2-results) to the core comparison in step 4 and the self-adjoint closures from step 3. This proves convergence of unitaries along the $T_n$ and therefore along the actual F5.5 embeddings, first on the fixed labels and then on all vectors by boundedness. The real smearing samples $f$ in the coordinates $-\theta_n x$ for $\beta=0$ and $\theta_n x$ for $\beta=\pi$, with the offsets in (1). For compact support inside a proper arc, only bonds and adjacent commutators within a shrinking collar occur. By [F5.6 item 3](../ising-limit.md#2-results) their exponentials belong to the collared arc for all large sizes. In the tower representation the observable embedding agrees with $J_n A_nJ_n^*$ on $J_n\mathcal F_n^+$ for each such exponential $A_n$. The projections onto these ranges converge strongly to $1$, so the strong limit of those embedded unitaries belongs to the arc's weak closure.

## 4. The second harmonic and the norm obstruction

**Inputs.** Keep §1. For the operator-norm comparison also use §2 on doublings $N\mapsto2N$.

**Output PR96.4.** The vector $E_{2,n}\Omega_n$ lies in the even unit ring, with nonzero norm tending to $1/2$ and $K_n$-energy tending to $2$. Its chiral component $L_{-2}^{0,n}\Omega_n$ has the same limit under the wavelet identifications. The unscaled gap above the simple ground satisfies $\Delta_n<8\pi/n$. On the doubling sequence,
$$
 \|L_{-2}^{0,2N}V_{2N\leftarrow N}-V_{2N\leftarrow N}L_{-2}^{0,N}\|\ge cN
                                                                    \tag{5}
$$
for some $c>0$ and all sufficiently large $N$.

**⟨1⟩1.** The only pair in $E_{2,n}\Omega_n$ consists of the modes $1/2$ and $3/2$.

**Proof.** Both factors must create, so the unordered pair of distinct positive half-integers has sum $2$ by §1 step 2. The two orders in that formula give
$$
 E_{2,n}\Omega_n=-\tfrac n{2\pi}\sin(\pi/n)\psi_{1/2,n}\psi_{3/2,n}\Omega_n,
 \qquad P_{2,n}\Omega_n=\cos(\pi/n)E_{2,n}\Omega_n.                  \tag{6}
$$
The pair has norm one by (2). For $E_{1,n}$ the only possible creator pair repeats the index $1/2$ and vanishes. The change $p\mapsto n/2-p$ gives the corresponding conclusions for $-1,-2$ on the other branch. By §2 these two even pair states converge with the physical stress representatives, and (6) has the level-two norm in §3 step 2.

**⟨1⟩2.** The pair in (6) gives the claimed finite-size gap upper bound.

**Proof.** Apply (2) to this product on the ground vector. Its unscaled energy difference is $2(\sin(\pi/n)+\sin(3\pi/n))>0$, so it is orthogonal to the ground. Since $\sin x<x$ for $x>0$ here, its energy is below $8\pi/n$. Its $K_n$ energy is this difference times $n/(4\pi)$ and tends to $2$. Only the F4 vacuum and the commutator on the two creators enter this estimate.

**⟨1⟩3.** A stable two-particle matrix entry gives a lower bound of order $N$ for the exact refinement error in (5).

**Proof.** For each $N$ take $p_N$ a half-integer nearest $N/8$. At size $n=N,2N$ use the unit vectors
$$
 \xi_n=\psi_{p_N,n}\psi_{n/2-1/2,n}\Omega_n,\qquad
 \eta_n=\psi_{p_N+2,n}\psi_{n/2-1/2,n}\Omega_n.
$$
The labels are stable at both sizes for large $N$, with one creator on each branch. From the coefficient of $L^{0,n}_{-2}$ in §1 step 2, the commutator with $\psi_{p_N,n}$ has coefficient
$$
 a_n(p_N)=\tfrac n{4\pi}\sin(\theta_n(p_N+1))(1+\cos(\theta_n(p_N+1)))
$$
on $\psi_{p_N+2,n}$, by the two CAR contractions. In the commutator with the spectator the shifted index $n/2+3/2$ annihilates the vacuum. The term in which $L^{0,n}_{-2}$ acts on the vacuum has four creators by (6) and is orthogonal to $\eta_n$. Thus $a_n(p_N)$ is exactly the entry between $\xi_n$ and $\eta_n$. The exact step carries both labels with one phase, so the magnitude of the corresponding entry of the intertwining difference is $|a_{2N}(p_N)-a_N(p_N)|$. Its ratio to $N$ tends to a strictly positive constant. Indeed for $n=bN$ and $p_N/N\to\rho=1/8$, the limit of $a_n(p_N)/N$ is $\frac\rho2(\sin u/u)(1+\cos u)$ where $u=2\pi\rho/b$. Both factors are positive and strictly decreasing between $u=\pi/8$ and $u=\pi/4$. For the first factor this follows from $u\cos u-\sin u<0$ by differentiation.

**⟨1⟩QED.** Replacing the exact refinement up to phase by the actual circuit changes the norm estimate by $O_A(N^{3-A})$ by §1 QED and F5.4. Choose $A>3$ and combine with step 3. Steps 1–2 give the other conclusions.

## 5. Changing the local lattice density

**Inputs.** In §§1–2 use $n\ge16$ and keep the same circuit. For an integer $a\in[1,6]$ put $h_x^{(a)}=-i\gamma_x\gamma_{x+a}/2$ and let $D_{k,n}^{(a)}$ be the sum of its vacuum-subtracted translates with prefactor $n/(4\pi)$ and weight $e^{ik\theta_n(x+a/2)}$. Define
$$
 \widehat H_n=\sum_x\left(\tfrac98 h_x^{(1)}-\tfrac1{24}h_x^{(3)}\right),\qquad
 \widehat K_n=\tfrac n{4\pi}(\widehat H_n-\langle\Omega_n,\widehat H_n\Omega_n\rangle),
 \qquad \widehat E_{k,n}=\tfrac98D_{k,n}^{(1)}-\tfrac1{24}D_{k,n}^{(3)}.                  \tag{7}
$$

**Output PR96.5.** The original rescaled Hamiltonian has an intersize error at least $cN^{-2}$ on one fixed label across a doubling, for every isometry comparing the two spaces. The interaction (7) is local with the same vacuum and limit time on the even NS ring. It improves fixed-label rescaled-energy errors to $O(n^{-4})$ and its heat converges in trace norm in the same tower. A separate local chiral representative is
$$
 \widehat P_{k,n}=\tfrac{87}{128}D_{k,n}^{(2)}-\tfrac3{32}D_{k,n}^{(4)}
                         +\tfrac1{384}D_{k,n}^{(6)}.                                    \tag{8}
$$
With (7) and (8) in place of $E,P$ in (1), the sum of the zero modes is $\widehat K_n$ and the estimates (4) hold at order $n^{-4}$ for fixed mode products. These assertions concern the unit puncture.

**⟨1⟩1.** At the original scale, the two-offset label $\lambda=(\{1/2\},\{1/2\})$ has rescaled energy $1-\pi^2/(6n^2)+O(n^{-4})$.

**Proof.** F5.1 gives $e_n(\lambda)=\frac n\pi\sin(\pi/n)$. Every other positive label energy is at least $2$ in the limit by the even NS label rule. At finite size F5.1 bounds its energy below by $4/\pi$. Therefore for large $N$ the closest point of $\operatorname{spec} K_{2N}$ to $e_N(\lambda)$ is $e_{2N}(\lambda)$. By Taylor expansion their distance is $\pi^2/(8N^2)+O(N^{-4})$. For any isometry $U\colon\mathcal F_N^+\to\mathcal F_{2N}^+$ apply the spectral-distance bound for $K_{2N}-e_N(\lambda)$ to $UT_N\lambda$.

**⟨1⟩2.** Equation (7) preserves the vacuum and improves the rescaled dispersion to fourth order.

**Proof.** A telescoping product of adjacent bilinears gives $\gamma_x\gamma_{x+a}$ as an even arc operator on $a+1$ strands by F4.2 item 5, with the same translated word through the seam. The commutator (2) for the corresponding translate sum has $\sin(a\theta_np)$ in place of $\sin(\theta_np)$. The one-particle dispersion of (7) is therefore $2\phi(\theta_np)$ where
$$
 \phi(u)=\tfrac98\sin u-\tfrac1{24}\sin(3u)=\sin u(1+\sin^2u/6)=u-3u^5/40+O(u^7).
$$
It is positive on $(0,\pi)$ and invariant under $u\mapsto\pi-u$. Thus the F5 labels still diagonalise the Hamiltonian by commuting it through each creator, giving strictly positive energy on every nonempty label. The original vacuum remains the simple ground. The improved rescaled energy on a label of energy $E$ has error at most $Cn^{-4}\sum p^5\le Cn^{-4}E^5$, with $p$ running over that label's positive offsets. For all box labels the improved energy is at least $2E/\pi$, since $\phi(u)\ge\sin u$ for $0\le u\le\pi/2$.

**⟨1⟩3.** The second, current-like representative (8) improves the chiral-mode approximation.

**Proof.** The calculation of §1 step 2 gives the coefficient $\frac n{4\pi}\sin(au)$ for $D_{k,n}^{(a)}$. Retaining $P$ of (1) with the improved energy would give $\frac n{8\pi}(\phi(u)+\sin u\cos u)=\frac n{4\pi}(u-u^3/3+O(u^5))$ on the branch near $u=0$. In (8) the combined symbol is $\phi(u)\kappa(u)$ for $\kappa(u)=\frac98\cos u-\frac18\cos(3u)$ by the product-to-sum identity. We have $\kappa(u)=1+O(u^4)$ near zero and $\kappa(\pi-u)=-\kappa(u)$. Consequently the symbol $\frac n{8\pi}\phi(u)(1\pm\kappa(u))$ has the correct linear coefficient on its own branch and error at most $C n^{-4}(1+R+|m|)^5$ on both branches of a fixed label span. The finite-word count and intermediate radii in §2 steps 1–3 are unchanged. The new operators still have global norm $O(n^2)$, so §2 step 4 gives $O(N^{-4})$ with $A\ge 2s+5$ for a product of length $s$. The zero-mode sum cancels (8) exactly and is (7). Equation (8) is a local representative for the limiting chirality splitting. Its role in this proof uses the symbol estimates.

**⟨1⟩QED.** The label estimate of step 2 gives the same real-time limit by the bounded propagator argument of [F5.5 item 3](../ising-limit.md#2-results). At any $t>0$ the difference of the finite and target heat on the box is bounded in trace norm by $C_t n^{-4}\sum_\lambda E(\lambda)^5 e^{-2tE(\lambda)/\pi}$, finite by the F5.5 heat trace at a smaller positive time. Apply the finite-rank approximation in the proof of F5.5 item 2 to pass to the same tower. Step 1 gives the original dispersion obstruction, independently of the wavelet approximation. Step 3 gives the improved stress estimates using the separate representatives.

## 6. Relation to the other constructions

- The Ising Majorana bilinears with centred smearing and the fixed-offset Virasoro action occur in Koo–Saleur §3.1, equations (3.4)–(3.20). The additional comparison here is with the actual F5 local gates and their whole-space approximation to the exact bank. [Koo–Saleur, *Representations of the Virasoro algebra from lattice models*, arXiv pp. 15–17](https://arxiv.org/pdf/hep-th/9312156#page=15)
- Osborne–Stottmeister use a local wavelet for Theorem 4.6 in the standard $c=0$ Fock representation. Corollary 4.7 also treats the induced Bogoliubov automorphisms in admissible quasi-free representations. Theorem 4.11 uses the momentum cutoff for fixed modes in the nonzero-$c$ representations. Remark 4.14 singles out the NS Möbius modes for a wavelet argument. Theorem 4.16 and Corollary 4.17 treat smeared modes and their unitary groups in $\pi_\pm$, using wavelets on the smearing functions and the momentum cutoff on the fermions. The discussion of error estimates starts on p. 53. Their setup and cutoffs differ from the F5 circuit. [Osborne–Stottmeister, Theorem 4.6 and Corollary 4.7](https://arxiv.org/pdf/2107.13834v3#page=46) · [Theorem 4.11 and Remark 4.14](https://arxiv.org/pdf/2107.13834v3#page=49) · [Theorem 4.16 and Corollary 4.17, pp. 52–53](https://arxiv.org/pdf/2107.13834v3#page=52) · [Error estimates, p. 53](https://arxiv.org/pdf/2107.13834v3#page=53)
- The analogous paired complex-fermion estimates combine the full-output fixed-product bound of [W34 items 1–2](../dimer-stress.md#2-results) with the actual two-band circuit estimate of [W32 item 3](../dimer-tower.md#2-results). W34 assumes the free bond dictionary and that each penalty annihilates both bands. The stress action on those labels is independent of the estimate excluding low energies off the bands. The latter estimate matters for physical completeness as in [W32 item 5](../dimer-tower.md#2-results).
- The gap test in §4 uses a nonzero excitation from the physical density and its energy under the actual Hamiltonian. For other bonds, [PR1 §2](principle.md#2-a-criterion-for-any-unitary-input) tests the positive-time vacuum wave response, energy regularity and local preparation along with spectral control. An isometry of states and observable algebras alone supplies none of those tests for a chosen bond. [L94](../uniform-inverse.md#1-the-common-vacuum-theorem) starts with the continuum theory and its dynamics. PR96 uses the single-strand site $\sigma$ and treats the neutral even NS ring.
