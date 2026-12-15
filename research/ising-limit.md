# Does the Ising cup tower reach the whole even Majorana Fock space?

*15 December 2026. F5. Opus 5.5 wrote the proof from a proposal by GPT-6.3 Astra. Astra reviewed it, fixed the direction of rotation and expanded the arc argument. [Reviews](reviews/ising-limit.md).*

**Question.** Take a chain of sizes $4\mid N_0<N_1<\cdots$ with ratios in a fixed compact range. One Ising cup-wavelet step per size inserts pure cups on the detail pairs of the F3 layout and then applies two layers of real $SO$ arc gates. Does every stable label on the even Neveu–Schwarz (NS) Temperley–Lieb (TL) space then go to the same label at the next size, with one phase and superpolynomial error? Is the limit the whole even Fock space over two Majorana branches, with no complement lost under the heat semigroup as in the paired tower [W44](variable-tower.md) item 7? Which arc algebras arise?

**Answer in brief.** Yes to all three, conditionally on F3.1, F3.2, F3.4 and F4.1 to F4.3.

1. *Modes.* The creators $\gamma(f_p)/\sqrt2$ with $0<p<n/2$ split into two branches, about $k=0$ and about $k=\pi$. The energies are exactly $2\sin k$, and translation multiplies each creator by a phase that is exactly linear in the offset (F5.1).
2. *Exact step.* The real bank $O'$ sends each coarse creator of offset at most $a-h$ on either branch to the fine creator with the same offset, with coefficient one. After cup insertion its Gaussian implementer sends every stable label word to the same word, with one phase and no error (F5.2).
3. *Norm comparison on all input states.* The circuit and the exact bank differ by a Gaussian $e^{q}$ with $\|q\|\le\frac14\|K\|_1$. So they differ by at most $\frac\pi8M\varepsilon_N$ in operator norm on the **whole** Fock space (F5.3, F5.4). The step error is summable.
4. *No complement.* Each exact step multiplies the angular distance of every mode from $\{0,\pi\}$ by at most $\rho_*<1$, so after $K_*(\delta,C)$ steps every vector is a combination of stable labels. The limit isometry from the label space is therefore unitary. The heat semigroup converges strongly and is continuous at $t=0$. The heat operators converge in trace norm, and real time and rotations converge strongly (F5.5).
5. *Arcs.* The W23 argument in self-dual form makes the collared arc C\*-algebra the even Clifford algebra of $L^2(I;\mathbb R^2)$. Through F4 this algebra is the TL arc algebra, the seam included (F5.6). The limit is the even part of the NS–NS vacuum sector of a two-branch Majorana field. It is **not** the full diagonal Ising theory. There is no $\sigma\bar\sigma$ sector, no Ramond (R) sector and no periodic spin field.

## 1. Setting

**Ring and modes.** Use F3 §1 at the NS twist, with $n\in4\mathbb N$, $H_n=-\sum_xP_x$ (seam included), $f^n_p(y)=n^{-1/2}e^{2\pi ipy/n}$ for $p\in\mathbb Z+\frac12$, and $\gamma(v)=\sum_yv(y)\gamma_y$. Put $a^*_n(p)=\gamma(f^n_p)/\sqrt2$ for $0<p<n/2$, so $a_n(p)=\gamma(f^n_{-p})/\sqrt2$. With $\mathbb N_{1/2}=\{\frac12,\frac32,\dots\}$ and $p<n/4$, the two **branches** have creators
$$b^*_{n,0}(p)=a^*_n(p),\qquad b^*_{n,\pi}(p)=a^*_n(n/2-p).$$
These are all $n/2$ modes, since $n/4\in\mathbb Z$ and no half-integer $p$ sits at $k=\pi/2$. Note $f^n_{n/2-p}(y)=(-1)^yf^n_{-p}(y)$.

**Labels.** $\mathcal H$ is the even Fock space with basis $\lambda=(S_0,S_\pi)$, where $S_0,S_\pi\subset\mathbb N_{1/2}$ are finite and $|S_0|+|S_\pi|$ is even. Put $E(\lambda)=\sum_{S_0}p+\sum_{S_\pi}p$ and $P(\lambda)=\sum_{S_0}p-\sum_{S_\pi}p$, and let $K$ and $\mathsf P$ be the diagonal operators with these eigenvalues. Write $T_n\lambda=\prod_{S_0\uparrow}b^*_{n,0}(p)\prod_{S_\pi\uparrow}b^*_{n,\pi}(p)\,\Omega_n$ if every offset is below $n/4$ (the *box*), and $T_n\lambda=0$ otherwise. A label is **stable** at $n$ if every offset is below $3n/16$. Let $P_n$ be the projection onto the stable labels. $\Omega_n$ is the NS vacuum.

**TL side.** $\mathcal K_n=\mathrm{Hom}(1,\sigma^{\otimes n})$ and $W_n\colon\mathcal K_n\to\mathcal F^+_n$ are as in F4.2 item 4. Fix the phase by $W_n\Omega^{\rm TL}_n=\Omega_n$, and put $T^{\rm TL}_n=W_n^*T_n$ and $K_n=\frac n{4\pi}(H_n-E^0_n)$ with $E^0_n$ the ground energy.

**One step.** $N=4a<M=4b$, $D=b-a$, $h=aD/4b<a/4$, $u=a/b$, and the layout, $O$, $I_{\rm det}$ and $\mathcal I_{\rm det}$ are those of F3 and F4. Here $J(O)$ is even by F4.1, $O'=OS_V^{-J}$, and $W=B^{\mathsf T}C$ is the real $SO$ circuit of F3.4 item 2 with $\varepsilon_N=\|W_{1/2}-O'_{1/2}\|\le N^{-A}$. Each block $g=e^X$ is implemented by $u_g=\exp(\frac14\sum X_{xy}\gamma_x\gamma_y)$, using the seam rule of [W43](variable-circuit.md) item 6 for blocks through the seam. Let $U_W$ be the product of the $u_g$. The steps are
$$V_N=U_WI_{\rm det}\colon\mathcal F^+_N\to\mathcal F^+_M,\qquad V^{\rm TL}_N=W_M^*U_WW_M\,\mathcal I_{\rm det}\colon\mathcal K_N\to\mathcal K_M .$$
The exact comparison is $\tilde V_N=U_{O'}I_{\rm det}$, where $U_{O'}$ is any even Gaussian implementer of $O'_{1/2}$.

**Chains.** As in W44 §1, take $N_{i+1}/N_i\in[1+\delta,C]$, $4\mid N_i$ and $N_0\ge N_*$, the threshold of F3.4. Put $\rho(u)=u\frac{5-u}{3+u}$, $\rho_*=\rho(\frac1{1+\delta})<1$ and $K_*=\lceil\log\frac43/\log\frac1{\rho_*}\rceil$.

**Inputs.** F3.1 (real orthogonal bank carrying $\Gamma_{\rm in}$ to $\Gamma^{\rm vac}_M$, $\det O_{1/2}=1$), F3.2 (decay), F3.4 (real $SO$ layers), F4.1 ($J$ even), F4.2 (dictionary, arcs, seam) and F4.3 (cup insertion). Reviewed inputs are [W42](variable-bank.md) item 3 (routing and contraction) and W43 items 1 to 4 and 6.

## 2. Results

**Lemma F5.1 (modes).**
1. $a_n(p)\Omega_n=0$ and $H_n=E^0_n+\sum_{0<p<n/2}2\sin\frac{2\pi p}n\,a^*_n(p)a_n(p)$. So $K_nT_n\lambda=E_n(\lambda)T_n\lambda$ with $E_n(\lambda)=\sum_{S_0\sqcup S_\pi}\frac n{2\pi}\sin\frac{2\pi p}n$, and on the box
$$\tfrac2\pi E(\lambda)\le E_n(\lambda)\le E(\lambda),\qquad E(\lambda)-E_n(\lambda)\le\tfrac{2\pi^2}{3n^2}\textstyle\sum p^3 .$$
2. $T_n\colon\mathcal H\to\mathcal F^+_n$ is a coisometry with $T_nT_n^*=1$. Every Fock basis vector of $\mathcal F^+_n$ is a box label.
3. Let $R_n$ be the even Gaussian of $\gamma_x\mapsto\gamma_{x+1}$, $\gamma_n=-\gamma_0$, with $R_n\Omega_n=\Omega_n$. Then $R_n^sT_n\lambda=(-1)^{s|S_\pi|}e^{-2\pi isP(\lambda)/n}T_n\lambda$. Also $W_n^*R_nW_n$ is the positive one-click rotation $r^{-1}$ up to a phase. The G3 bend $r$ moves the first strand to the end.

**Proposition F5.2 (exact step).** Let $1\le a<b$ and $c=\langle\Omega_M,\tilde V_N\Omega_N\rangle$.
1. $|c|=1$, and $\tilde V_NT_N\lambda=c\,T_M\lambda$ for every label with all offsets at most $a-h$, in particular on $\mathrm{ran}\,P_N$.
2. Let $\mathcal F_n(\theta)$ be the span of the box labels whose offsets all satisfy $2\pi p/n\le\theta$. Then $\tilde V_N\mathcal F_N(\theta)\subset\mathcal F_M(\rho(u)\theta)$, with particle number preserved.
3. Along a chain, the exact composite $\tilde V_{i+K_*\leftarrow i}$ maps $\mathcal F^+_{N_i}$ into $T_{N_{i+K_*}}P_{N_{i+K_*}}\mathcal H$.

**Lemma F5.3 (near-identity Gaussians).** Let $X\in SO(m)$, with $m$ even and $\varepsilon=\|X-1\|<2$. Then $X=e^K$ with $K$ real antisymmetric, $\|K\|\le\frac\pi2\varepsilon$, and $q=\frac14\sum K_{xy}\gamma_x\gamma_y$ satisfies $\|e^q-1\|\le\|q\|\le\frac14\|K\|_1\le\frac\pi8m\varepsilon$. Every even unitary on $\mathcal F^+_m$ implementing $X$ is a phase times $e^q$.

**Theorem F5.4 (one circuit step).** On the ratio range and for $N\ge N_*$ there is $|c'|=1$ with
$$\|V_N-c'\tilde V_N\|\le\tfrac\pi8M\varepsilon_N\quad\text{on all of }\mathcal F^+_N,\qquad\|V_NT_NP_N-cc'\,T_MP_N\|\le\tfrac\pi8C\,N^{1-A}.$$
The same bounds hold for $V^{\rm TL}_N$ with $T^{\rm TL}$ and another unit phase. $V^{\rm TL}_N$ is pure cup insertion followed by two layers of commuting unitaries in the TL algebras of disjoint arcs of fewer than $2\ell$ strands, $\ell=\lceil(\log N)^2\rceil$, the seam included.

**Theorem F5.5 (limit with no complement).** Let $\mathcal K$ be the Hilbert direct limit of $(\mathcal K_{N_i},V^{\rm TL}_i)$ with isometries $J_i$. Let $\lambda_i$ be the products of the step phases, $\tilde T_i=\lambda_iT^{\rm TL}_{N_i}$, $\eta_l=\frac\pi8 N_{l+1}\varepsilon_{N_l}$ and $\tau_i=\sum_{l\ge i}\eta_l=O(N_i^{1-A})$.
1. $J_i\tilde T_i\to\mathcal W$ strongly, and $\|(\mathcal W-J_i\tilde T_i)P_{N_i}\|\le\tau_i$. **$\mathcal W\colon\mathcal H\to\mathcal K$ is unitary.** Every vector of every $\mathcal K_{N_i}$ is reached, and $\mathcal W\emptyset=\lim J_i\lambda_i\Omega^{\rm TL}_{N_i}$.
2. *Heat.* For $t>0$, $J_ie^{-tK_{N_i}}J_i^*\to\mathcal We^{-tK}\mathcal W^*$ in trace norm. The limit semigroup is strongly continuous at $t=0$ on $\mathcal K$. As $n\to\infty$ through $4\mathbb N$ at fixed $t>0$, $\|e^{-tK_n}-T^{\rm TL}_ne^{-tK}T^{\rm TL*}_n\|_1\to0$ and
$$\mathrm{Tr}\,e^{-tK_n}\to\mathrm{Tr}_{\mathcal H}e^{-tK}=\tfrac12\Big[\prod_{p\in\mathbb N_{1/2}}(1+e^{-tp})^2+\prod_{p\in\mathbb N_{1/2}}(1-e^{-tp})^2\Big].$$
The spectrum of $K$ is $\mathbb Z_{\ge0}$. Each eigenvalue of multiplicity $\mu$ is the limit of exactly $\mu$ eigenvalues of $K_n$, counted with multiplicity.
3. *Real time and rotations.* $J_ie^{isK_{N_i}}J_i^*\to\mathcal We^{isK}\mathcal W^*$ strongly, uniformly for $s$ in compact sets. If the $s_i$ are even and $2\pi s_i/N_i\to\varphi$, then $J_ir^{-s_i}J_i^*\to\mathcal We^{-i\varphi\mathsf P}\mathcal W^*$ strongly, with the phase of $r$ fixed by the vacuum. For odd $s_i$ the factor $(-1)^{F_\pi}$ appears. So the one-click rotation tends to the parity of one branch.
4. $\mathcal H$, $K$ and $\mathsf P$ do not depend on the chain.

**Theorem F5.6 (arc algebras).** Let $\mathcal E=L^2(\mathbb T;\mathbb C^2)$ with pointwise conjugation, basis $e_{\beta,j}$ for $\beta\in\{0,\pi\}$ and $j\in\mathbb Z+\frac12$, and $\Pi$ the projection onto $\{e_{0,j}\colon j<0\}\cup\{e_{\pi,j}\colon j>0\}$. Take the half-integer Fourier frame $e_{\beta,j}(x)=e^{2\pi ijx}e_\beta$. The assertions hold along every chain above.
1. The one-particle limit $\mathfrak K$ of $(\ell^2_{\rm NS}(N_i),S_i)$ with $S_i=W_{1/2}P$ for the circuit at that step and $P$ the retained-slot injection is identified with $\mathcal E$ by a unitary $W_1$ that commutes with conjugation and sends the limiting annihilator projection to $\Pi$. The collared arc spaces go to $L^2(I;\mathbb C^2)$.
2. The norm closure of the collared images of $\mathrm{Cl}_+(E_s(I))$ is $\mathrm{Cl}_+(L^2(I;\mathbb R^2))$, the even Clifford (real CAR) algebra. The limit state is the Fock state of basis projection $\Pi$.
3. For proper arcs, $\mathrm{TL}(A)=W_n^*\mathrm{Cl}_+(A)W_n$ through the seam (F4.2 item 5). $\alpha_N=\mathrm{Ad}(U_W)\circ\theta_{\rm det}$ restricts to arc algebras with $\alpha_N(T)V_N=V_NT$. Under $\mathcal W$ the TL arc algebras act on $\mathcal K\cong\mathcal H$ as $\pi(\mathrm{Cl}_+(L^2(I;\mathbb R^2)))$, and their weak closures are $\pi(\cdots)''|_{\mathcal H}$.

So $(\mathcal K,\Omega_\infty,\text{arc algebras},e^{isK},e^{-i\varphi\mathsf P})$ is unitarily the even NS–NS vacuum sector of a right-moving and a left-moving Majorana field on the circle.

## 3. Proofs

**F5.1.** Put $c_k=(2n)^{-1/2}\sum_ye^{-iky}\gamma_y$. Then $c_k^*=c_{-k}$, $\{c_k,c_l^*\}=\delta_{kl}$ and $\gamma_x=\sqrt{2/n}\sum_ke^{ikx}c_k$. Antiperiodic orthogonality gives $\sum_xi\gamma_x\gamma_{x+1}=2i\sum_ke^{-ik}c_kc_k^*$. Pairing $\pm k$ with $0<k<\pi$ gives $\mathrm{const}-4\sum_{0<k<\pi}\sin k\,c_k^*c_k$. With $H_n=-\frac n2-\frac12\sum i\gamma\gamma$ and $c_k^*=a^*_n(p)$ for $k=2\pi p/n$, this is item 1. The constant is $E_n^0=-n/2-\csc(\pi/n)$ by summing the positive sines. The bounds follow from $\sin x\ge\frac2\pi x$ on $[0,\frac\pi2]$ and $x-\sin x\le x^3/6$, since the branch $\pi$ has $\sin(\pi-x)=\sin x$. The vacuum is in $\mathcal F^+_n$ (F4.2 item 4), and the creators are odd, so even words are in $\mathcal F^+_n$. The box labels are the full occupation basis, which gives item 2. For item 3, $R_n\gamma(v)R_n^*=\gamma(v(\cdot-1))$ and $f_p(y-1)=e^{-2\pi ip/n}f_p(y)$. On branch $\pi$ the index $n/2-p$ gives $-e^{2\pi ip/n}$. The shift with one sign has determinant $(-1)^{n-1}(-1)=1$, so $R_n$ is even. Both $R_n$ and $W_nr^{-1}W_n^*$ conjugate $P_x$ to $P_{x+1}$ for all $x$, the seam included, by F4.2 item 3. The $P_x$ generate $B(\mathcal F^+_n)$, so the two agree up to a phase. $\square$

**F5.2.** By (R1) of F3, $O$ acts on coarse vectors as $G_MQG_N^{-1}$, and $f^n_p=G_ne^n_{p+n/4}$. W42 item 3 in Fermi coordinates gives $Qe^N_{\varepsilon a+j_F}=e^M_{\varepsilon b+j_F}$ for $|j_F|\le a-h$. For $\varepsilon=+1$ this is $Of^N_p=f^M_p$ (branch 0). For $\varepsilon=-1$ it is $Of^N_{-N/2+j_F}=f^M_{-M/2+j_F}$, and $f^N_{N/2-p}=f^N_{-N/2-p}$, so this is branch $\pi$ with $j_F=-p$. $O'=O$ on coarse columns, which lie off $V$. Now $I_{\rm det}X=\theta(X)I_{\rm det}$ for even $X$ (F4.3 item 1). Words of even length are even, and $U_{O'}\gamma(v)U_{O'}^*=\gamma(O'v)$, so
$$\tilde V_NT_N\lambda=\prod\tfrac{\gamma(O'Pf)}{\sqrt2}\,U_{O'}I_{\rm det}\Omega_N=c\,T_M\lambda .$$
Here $U_{O'}I_{\rm det}\Omega_N=c\,\Omega_M$ because $I_{\rm det}\Omega_N$ is the Gaussian of covariance $\Gamma_{\rm in}$ (F4.3), $O'\Gamma_{\rm in}O'^{\mathsf T}=\Gamma^{\rm vac}_M$ (F3.1 and F3.4 item 1), and pure Gaussians are fixed by their covariance (F4.4). The ordering is the same on both sides, so no sign enters. This is item 1.

For item 2, $O'$ sends the annihilator space onto the annihilator space (F3.1 item 2), so it sends creators to combinations of creators. The contraction clause of W42 item 3 bounds the angular distance of every image component from the Fermi points by $\rho(u)$ times that of the input. The gauge $G_n$ moves $\kappa$ to $k=\kappa-\frac\pi2$ at both sizes, so the Dirac Fermi points $\pm\frac\pi2$ are $k=0,-\pi$. Expanding the product of creators gives item 2. For item 3, the box has $\theta<\pi/2$, $\rho$ increases on $(0,1)$, so every step contracts by at most $\rho_*$. After $K_*$ steps $\theta<\frac34\cdot\frac\pi2=\frac{3\pi}8$, which is offset below $3n/16$. $\square$

**F5.3.** The eigenvalues are $e^{\pm i\phi_j}$ with $|\phi_j|\le\frac\pi2|e^{i\phi_j}-1|\le\frac\pi2\varepsilon<\pi$, so the principal logarithm $K$ is real antisymmetric. In a real basis bringing $K$ to blocks $\phi_j\begin{pmatrix}0&-1\\1&0\end{pmatrix}$, $q=-\frac12\sum_j\phi_j\gamma'_{2j-1}\gamma'_{2j}$ with $\|\gamma'\gamma'\|=1$. So $\|q\|\le\frac12\sum|\phi_j|=\frac14\|K\|_1\le\frac m2\cdot\frac12\cdot\frac\pi2\varepsilon$. Also $[q,\gamma_z]=\gamma(K\delta_z)$, so $e^q$ implements $e^K$. Since $q$ is anti-Hermitian, $e^q-1=\int_0^1e^{sq}q\,ds$ has norm at most $\|q\|$. If $u$ is even and implements $X$, then $ue^{-q}$ commutes with every $\gamma_x\gamma_y$. These generate $B(\mathcal F^+_m)$ (F4.2 item 2 for the Majorana chain), so $ue^{-q}$ is a phase. $\square$

**F5.4.** By the seam rule each $u_g$ implements the NS fibre of its block, so $U_W$ implements $W_{1/2}$. Then $U_WU_{O'}^*$ is even and implements $X=W_{1/2}O'^{\mathsf T}_{1/2}$ with $\|X-1\|=\varepsilon_N$. Apply F5.3 with $m=M$, then F5.2 item 1, and use $M\le CN$. For TL, F4.3 item 2 applied once per inserted cup gives $W_M\mathcal I_{\rm det}=\mu I_{\rm det}W_N$ with $|\mu|=1$. So $W_MV^{\rm TL}_NW_N^*=\mu V_N$. Each $u_g$ lies in $\mathrm{Cl}_+$ of its arc, which is $W_M\,\mathrm{TL}(\mathrm{arc})W_M^*$ by F4.2 item 5. That also holds through the seam, because the seam rule uses $\gamma_M=-\gamma_0$. Blocks have fewer than $2\ell$ strands by F3.4. $\square$

**F5.5, item 1.** A label stable at $N_i$ is stable later, since $3N/16$ grows. Exactly as in W44 item 4, the operator bound of F5.4 on $\mathrm{ran}\,P_N$ makes $J_l\tilde T_lP_{N_i}$ Cauchy with tail $\tau_i$. So $\mathcal W$ exists and is isometric on the dense union of the $\mathrm{ran}\,P_{N_i}$. For surjectivity take a unit vector $\xi\in\mathcal K_{N_i}$ and $k=i+K_*$. By F5.4, $V_{k\leftarrow i}\xi$ is within $\sum_{l=i}^{k-1}\eta_l\le\tau_i$ of a unit multiple of $W_{N_k}^*\tilde V_{k\leftarrow i}W_{N_i}\xi$. By F5.2 item 3 that vector is $\tilde T_k\psi$ with $\psi\in\mathrm{ran}\,P_{N_k}$ and $\|\psi\|=1$, because $T$ is isometric on the box. Since $\|J_k\tilde T_k\psi-\mathcal W\psi\|\le\tau_k$, we get $\mathrm{dist}(J_i\xi,\mathrm{ran}\,\mathcal W)\le2\tau_i$. Every vector of $\mathcal K$ is a limit of such $J_i\xi$ with $i\to\infty$, so the closed range is everything.

*Item 2.* On $\mathcal K_{N_i}$, $e^{-tK_{N_i}}\tilde T_i=\tilde T_ie^{-tK^{(i)}}$, where $K^{(i)}$ has eigenvalues $E_{N_i}(\lambda)$. For a finite combination $\psi$ of labels, $J_i^*\mathcal W\psi=\tilde T_i\psi+O(\tau_i)$, and $E_{N_i}(\lambda)\to E(\lambda)$ by F5.1. All operators are contractions and $\mathcal W$ is unitary, so strong convergence extends to $\mathcal K$. Continuity at $0$ holds because $e^{-tK}$ is a strongly continuous contraction semigroup on all of $\mathcal H$. For the trace, $e^{-tK_n}-T_ne^{-tK}T_n^*$ is diagonal in the box labels with entries $e^{-tE_n}-e^{-tE}$. Its trace norm is at most $\sum_{\rm box}|e^{-tE_n(\lambda)}-e^{-tE(\lambda)}|$, plus nothing outside the box, since $T_n$ annihilates it. Each term tends to $0$ and is at most $2e^{-\frac{2t}\pi E(\lambda)}$, which is summable. Dominated convergence gives the trace-norm and trace limits. For the comparison on the common Hilbert space, approximate $e^{-tK}$ in trace norm by finite sums of rank-one operators on fixed labels. On each term both vectors converge by item 1, and all comparison maps are contractions, so the embedded heats converge in trace norm too. The product formula is the even projection of the two-branch Fock trace. $E(\lambda)$ is a sum of an even number of half-integers, hence an integer. Every positive integer $l$ occurs by choosing offsets $1/2,l-1/2$ on the two different branches. The eigenvalue statement follows from the same diagonal form and the uniform lower bound $2E/\pi$, since $E_n(\lambda)$ increases to $E(\lambda)$ label by label and labels of energy at most $E$ are finitely many.

*Item 3.* $|e^{isE_n}-e^{isE}|\le|s|\,(E-E_n)$, and the argument of item 2 applies. For rotations use F5.1 item 3 with $s_iP(\lambda)/N_i\to\varphi P(\lambda)/2\pi$ on each label. *Item 4.* The labels and their energies are defined without reference to a chain. $\square$

**F5.6.** The following spells out the one-particle argument of [W23](fermi-net.md) in the real form. Use the Fourier identification $\Phi_n$ on the entire finite one-particle space, taking $f_j^n$ to $e_{0,j}$ and $f_{n/2+j}^n$ to $e_{\pi,j}$ for $|j|<n/4$. It preserves conjugation since $n$ is even. The annihilator subspace goes to the indicated signs of $j$. For an exact step put $S_i^0=O'_{1/2}P$. By F5.2 and conjugation, after $K_*$ successive exact steps every input vector is in the stable frequency window. From then on the images in the common Fourier frame stay constant. Define
$$D_i^0=\lim_{k\to\infty}\Phi_{N_k}S^0_{k\leftarrow i}.$$
These real isometries intertwine the annihilator projections exactly.

For the actual circuit, $\Phi_{N_k}S_{k\leftarrow i}$ converges in operator norm for each fixed $i$. To see this, keep the circuit up to a later stage $l$, then use only exact maps. The resulting images are constant for $k\ge l+K_*$ and the cost of the replacement is at most $\Delta_l=\sum_{j\ge l}\varepsilon_{N_j}\to0$. Call the limits $D_i$. They agree on the inductive system, commute with conjugation and satisfy $\|D_i-D_i^0\|\le\Delta_i$. Their union is dense since each fixed Fourier vector is an exact image at all large stages, to within $\Delta_i$ for the actual maps. This gives the asserted unitary $W_1$. On any vector transported from a fixed stage, comparison at the later stage $l$ with $D_l^0$ shows that the limiting annihilator projection is $\Pi$.

For supports, take a radius $b_i$ in circle units dominating the layout displacement and the two layer widths at step $i$, and also at least $1/N_i$. By W42 and F3.4 we may take $b_i=O((\log N_i)^2/N_i)$. Put $h_i=\sum_{j\ge i}b_j$ and let $E_i(I)$ consist of sites whose closed $h_i$-neighbourhood lies inside $I$. Then $S_iE_i(I)\subset E_{i+1}(I)$. Every transported vector from this inward collar stays in one compact subset of $I$. For a smooth antiperiodic scalar function $g$, the two sample vectors
$$N_i^{-1/2}g(y/N_i),\qquad N_i^{-1/2}(-1)^y g(y/N_i)$$
go under $D_i$ to $g e_0,g e_\pi$ in the limit. Indeed for any finite Fourier sum this follows from exact stable routing and $\Delta_i\to0$, and the discarded Fourier tail costs at most twice its absolute sum. Taking $g$ supported away from the compact support proves one inclusion by orthogonality. Taking $g$ compactly supported in $I$ proves density there. This yields exactly $L^2(I;\mathbb C^2)$ and, by conjugation, its real part.

A real isometry of one-particle spaces preserves the Clifford relations and induces a faithful morphism on finite even polynomials. To see the norm assertion, include a real orthonormal basis of the support in a basis at the next stage. The corresponding Majorana monomials remain trace-orthogonal on the full Fock space. Restriction to its even sector is faithful on every proper arc because an omitted Majorana commutes with every even polynomial on the arc and interchanges the two sectors. This also applies to the infinite Fock representation on each finite-dimensional real subspace. By $\|\gamma(v)\|\le\sqrt2\|v\|$, density of one-particle images gives norm density of finite even polynomials in the arc algebra. F4.2 and F4.3 identify these embeddings with the TL arc maps and their vector intertwiners. The global even Clifford algebra on the full finite Fock space has two blocks. The connecting homomorphism on it need not descend to the quotient retaining just one block.

Finally take a fixed even polynomial lifted from stage $i$ and evaluate its matrix elements between two fixed labels at stage $k$. Replace its finitely many transported one-particle vectors in the $\Phi_{N_k}$ frame by fixed Fourier truncations of their $D_i$ limits. The norm error tends to zero as the truncation increases by the preceding estimate and a telescoping product. For fixed truncation all matrix elements agree exactly with the corresponding Fock matrix elements once the modes and labels are in the box. Item F5.5 identifies the limit vectors and the empty label. This proves the claimed representation, state and weak closures. $\square$

## 4. Scope

- **Dependencies.** F5.1, F5.2 items 1–2 and F5.3 depend only on F3.1, F4.2, F4.3 and reviewed W42. F5.2 item 3, F5.4 and F5.5 add F3.2, F3.4 and F4.1. F5.6 uses the W23 sampling argument on both branches.
- **Why no complement here.** The unit-charge cup space is the full even NS space, insertion is exactly Gaussian and every detail strand carries a cup. So $S_V^{-J}$ with even $J$ preserves the input state, and the exact bank acts on the whole space. W44 compares only labels with no particle on $V$, and its categorical block test leaves non-label states. Neither happens here.
- **Physical projection.** The TL space is $\mathcal F^+$ only. Odd fields, single Majoranas, are absent. Two endpoint operators compose only inside a connected hull arc. For disjoint arcs $I,J$, $\mathrm{Cl}_+(L^2(I\cup J))$ is strictly larger than the algebra generated by $\mathrm{Cl}_+(L^2(I))$ and $\mathrm{Cl}_+(L^2(J))$. Only connected TL arcs are assigned.
- **Not the diagonal Ising theory.** The two branches have equal fermion parity and half-integer moding. The $\sigma\bar\sigma$ sector needs the R twist, and F4 shows that the R Majorana chain is not the total-unit TL ring. No spin field is constructed.
- **Not claimed.** Norm convergence of evolved observables (the W25 analogue), the generation of double-cone algebras, Virasoro generators from the lattice, duality or factor type, the R sector, ratios near $1$ or $\infty$, and sizes below $N_*$.
- **Phases.** $W_n$, $I_g$, the $u_g$ and every step are fixed up to phases. All phases are absorbed into $\lambda_i$, and only one phase per step is used.

## 5. Check of F3.4 (real two layers)

Line-by-line against W43 items 3 and 4 with $Q''=O'$ real, F3.4 holds. $F_c$ and $A=\Lambda F\Lambda$ are real symmetric, so $\Pi$ is real. $SO(2r)$ is transitive on $r$-planes, because the stabiliser $O(r)\times O(r)$ contains determinant $-1$. So $b_m\in SO$, and periodic extension keeps it there. $D$ is real, and its polar factor $C$ is real orthogonal and periodic by uniqueness. $R_y$ with $y\in W_k\cap(c_{k-1},c_k]$ flips $\det b_k$ and $\det C_k$. A second reflection at $y'\in W_k\cap(c_k,c_{k+1}]$ (nonempty, $r\ge1$) restores $b_k$ and flips $C_{k+1}$. The product $B^{\mathsf T}C$ and the widths are unchanged. The determinant over one period is $\prod\det C_m=\det W_{1/2}=\det O'_{1/2}=1$, using the seam rule, $\|W^{\mathsf T}O'-1\|<2$, F3.1 and the NS cycle of $4D$ detail strands with one sign. So the $-1$ blocks pair up inside a period. The inherited assumptions are listed below.
1. $s_0<2$ (W43 item 4, $a=1/s_0>\frac12$).
2. $N\ge N_*$ so that $\theta'(r+1)\le\frac1{144}$.
3. $M\ge2\ell$, which gives $L\ge2$ blocks per period and proper arcs.
4. (H1) for $O'$ from F3.2, with $K$ enlarged by $\sqrt2e^{c3^a}$ for the cup offset and by $e^{c(|J|g)^a}$ for the shift.
5. (H2) with $V$ the detail stream, gaps bounded on the ratio range.
6. $J$ even (F4.1, and the exact value $J=-1-s_D$ recorded in the F3 review).
7. $S_V^{-J}$ for even $J$ preserves $\Gamma_{\rm in}$, since pairs go to pairs in stream order and the wrap sign is $(-1)^2$.

No defect was found.

## References

- [F3](ising-wavelet.md) F3.1, F3.2, F3.4, layout. [F4](ising-ring.md) F4.1–F4.4. [W42](variable-bank.md) item 3. [W43](variable-circuit.md) items 1–4, 6. [W44](variable-tower.md) items 4, 7, 9. [W23](fermi-net.md) Theorems 1–3, Proposition 4, §4. [G3](vacuum-circle.md) for $r$.
- Standard facts used without a source check: the Bogoliubov implementer $e^{\frac14\gamma^{\mathsf T}K\gamma}$, simplicity of Clifford and self-dual CAR algebras, real Schur form, and Pfaffian formulas for quasi-free states.

## Diagnostics

Floating-point scratch scripts, not committed. They prove nothing.

- Jordan–Wigner at $n=12$, NS: $\gamma(f_p)\Omega=0$ for $-n/2<p<0$, and $\gamma(f_p)\Omega/\sqrt2$ has energy $E^0+2\sin(2\pi p/n)$ for $0<p<n/2$. The translation phase $e^{-2\pi ip/n}$ was confirmed for all $p$.
- Bank of the F3 test at $(a,b)=(1,2),(2,3),(3,7),(7,9),(4,8),(5,8),(6,10)$. Routing of every coarse mode with offset at most $a-h$ on both branches holds to $3\cdot10^{-14}$. The worst ratio of angular contraction to $\rho(u)$ is $0.75$–$0.97$.
- Many-body: at $(1,2)$ and $(2,3)$ the exact Gaussian $U_O$ applied to inserted stable label words gave $c\,T_M\lambda$ with one common phase, to $5\cdot10^{-15}$ (2 and 8 labels).
- F5.3: for random $K$ at $m=12$, $\|e^q-1\|$ on $\mathcal F^+$ was $0.138$ against $\frac14\|K\|_1=0.143$ at $\|K\|=0.1$. The bound is nearly attained, so the factor $m$ is genuine.
- Not tested: any circuit, any chain, F5.5 beyond the exact step, and F5.6.
