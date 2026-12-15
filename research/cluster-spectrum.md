# Spectrum and stress tensor of the cluster ring

*15 December 2026. W52. Argument by GPT-6.3 Astra, developed and written by Sol and checked at integration by GPT-6.3 Astra. [Review](reviews/cluster-spectrum.md).*

**Question.** If the local penalty selects the cyclic translates of a neutral $q$-particle cluster, which energies and stress tensors survive the scaling of the hopping ring?

**Result.** Under the cyclic kernel and gap inputs stated below, the ring has $q$ finite-energy bands. The twist $u$ of a band contributes $u^2/2$ to each chiral weight. The first positive scaled energy tends to $1/q^2$, in particular $1/4$ for pairs and $1/16$ for quartets. The two central charges are both one. The local bond stress exponentials converge on the finite-energy labels.

## 1. Input and twisted hopping

Work in a unitary fusion category with a simple noninvertible $B$, site $Y=1\oplus B$ and trivial puncture. Write $\mathcal K_n=\mathrm{Hom}(1,Y^{\otimes n})$, $M_p=\mathrm{Hom}(1,B^{\otimes p})$ and $C_p$ for the right cyclic bend of [W11](hopping.md) item 1. Fix even $q\ge2$, a unit vector $\beta\colon1\to B^{\otimes q}$, a fixed-range projection $Q_L\in\mathrm{End}(B^{\otimes L})$, and a coupling $\mu>0$. The inputs supplied by [W51](cluster-gap.md), or by its [short-window version](cluster-range.md), are the following, for every $p\ge p_0\ge L$.

- **Kernel.** The cyclic sum $G_p=\sum_{a=0}^{p-1} C_p^a(Q_L\otimes1)C_p^{-a}$ on $M_p$ has kernel $0$ if $q\nmid p$. For $q\mid p$ it has basis $w_{p,h}=C_p^h\beta^{\otimes(p/q)}$, $0\le h<q$, and $C_pw_{p,h}=w_{p,h+1\bmod q}$. Here $Q_L\otimes1$ acts by postcomposition.
- **Gap.** There is an $a_0>0$ independent of $p$ such that $G_p\ge a_0(1-P_p)$, where $P_p$ projects onto this kernel.

Let $b_y$ be the $t=-1$ bond of W11 item 3, rotated to sites $y,y+1$ with $y\in\mathbb Z/n$. Let $F_y$ apply $\mu Q_L$ to the fusion word on a fully occupied $L$-site window beginning at $y$, and vanish on other configurations. This is the translate by $U^y$ of the physical gate on the first $L$ sites, where $U$ is the positive one-site rotation. Put
$$
H_n=H_n^{\rm hop}+\sum_yF_y,\qquad H_n^{\rm hop}=\sum_yb_y,\qquad
E_n=-2\csc(\pi/n),\qquad K_n=\frac n{4\pi}(H_n-E_n).
$$
Take $n\in 2q\mathbb N$ sufficiently large. Thus $4\mid n$ and $q\mid n/2$.

For a slot set $J$, $F_y$ is the translate of $\mu Q_L$ at cyclic rank $1+\#\{j\in J:j<y\}$ when the window is occupied, by [W30](hopping-gap.md) Lemma 2 and its seam observation. In either case it kills $\Lambda^p\mathbb C^n\otimes\ker G_p$. Let $\mathcal B_n$ be the direct sum of these spaces for $p\ge p_0$ in the ordered-position decomposition of W11. The projection $P$ onto $\mathcal B_n$ commutes with the rotations, all bonds and every penalty. Indeed $C_p$ preserves the kernel, W11 applies to each of its eigenlines, and the positive penalties vanish there. The gap input is (G) of W30. Items 1–3 there yield some $g>0$ independent of $n$ with $H_n^{\rm hop}+\sum_y F_y/\mu-E_n\ge g(1-P)$ and $H_n^{\rm hop}\ge E_n$. Hence
$$
H_n-E_n\ \ge\ g\min(1,\mu)(1-P).
$$
This is a gap above $E_n$ on the complement, in unscaled lattice units.

Set $\zeta=e^{2\pi i/q}$. For each $r\in\mathbb Z/q\mathbb Z$ and $q\mid p$ with $p\ge p_0$, take $\chi_{p,r}$ to be the normalisation of $\sum_{h=0}^{q-1}\zeta^{rh}w_{p,h}$. It is nonzero by the basis input and $C_p\chi_{p,r}=\zeta^{-r}\chi_{p,r}$. W11 items 2–3 give a one-body shift $s_{\gamma_r}$ with seam multiplier $\gamma_r=-\zeta^{-r}$, since all these $p$ are even. Our plane waves are $u_\kappa(y)=n^{-1/2}e^{i\kappa y}$, $0\le y<n$, so
$$
s_{\gamma_r}u_\kappa=e^{-i\kappa}u_\kappa,\qquad
e^{in\kappa}=\eta_r=\overline{\gamma_r}=-\zeta^r .
$$
The extension of a wave function through $y+n$ uses $\eta_r$. The hopping on this line is second quantisation of $-(s_{\gamma_r}+s_{\gamma_r}^*)$, with energies $-2\cos\kappa$.

## 2. Bands and label maps

Let $u=u_r\in(-1/2,1/2]$ represent $r/q\bmod1$, and put $\theta=2\pi/n$. The reference determinant $\Omega_{n,r}$ is the increasing wedge of the $n/2$ waves with $\kappa=\theta v$, where
$$
v=-\frac n4+\frac12+u,\ -\frac n4+\frac32+u,\ \dots,\ \frac n4-\frac12+u.
$$
Use a common half-integer $j\in\mathbb Z+1/2$ on each branch $\varepsilon=\pm1$, with angle $\kappa(\varepsilon,j)=\varepsilon\pi/2+\theta(j+u)$. Taking $|j|<n/4$ on both branches gives all $n$ distinct waves. In these coordinates the reference occupation is **$\varepsilon j<0$**, including at the endpoint $u=1/2$. At that endpoint it fills the right zero mode $(+, -1/2)$ and empties the left zero mode $(-, -1/2)$.

On the infinite mode set let $\mathcal F_r$ be the particle–hole CAR Fock space with reference $\Omega_r$ of occupation $\varepsilon j<0$. A finite flip set $S$ gives a basis word by applying the creator at each empty mode and the annihilator at each occupied mode to $\Omega_r$. Order the factors by increasing $\varepsilon$ and then increasing $j$, with the rightmost acting first. Write $\delta_{\varepsilon,j}=1$ for a creation and $-1$ for an annihilation and $Q=\sum_S\delta_{\varepsilon,j}$. Use the words with $Q\in q\mathbb Z$ as labels of the physical band $\mathcal H_r\subset\mathcal F_r$. In particular $|S|$ is even. Set $\mathcal H=\bigoplus_r\mathcal H_r$ and write $\mathcal D_{\rm fin}$ for the finite span of labels.

A word is stable at size $n$ if all flips have $|j|<n/8$. For a stable label $(r,S)$, apply its ordered word of finite CAR operators to $\Omega_{n,r}$, then tensor the resulting wedge with $\chi_{p,r}$ in the identification of W11, where $p=n/2+Q$. This defines $T_n$ on the label if $p\ge p_0$. Set it to zero on all other labels. The images of accepted labels are orthonormal, including across twists and particle numbers, so $T_n$ is a contraction and $T_n^*T_n\to1$ strongly. All fixed words are eventually accepted. For large $n$ this also holds for every stable label at that size, since there are at most $n/4+2$ stable occupied modes and at most $n/4+2$ stable empty modes.

The geometric sum of the reference cosines gives reference hopping energy $-2\csc(\pi/n)\cos(\theta u)$. Every accepted label, and also every determinant in $\mathcal B_n$ written using the full finite branch grid $|j|<n/4$, has scaled energy
$$
E_n(r,S)=d_n(u)+\frac n{2\pi}\sum_{(\varepsilon,j)\in S}\delta_{\varepsilon,j}\,\varepsilon\sin\big(\theta(j+u)\big),
\qquad d_n(u)=\frac n{2\pi}\csc(\pi/n)\big(1-\cos(\theta u)\big).
$$
Here $\delta_{\varepsilon,j}\varepsilon(j+u)=|j+u|$ because the sign of $j+u$ agrees with that of $j$ away from zero. Each flip term is nonnegative and at least $2|j+u|/\pi$, since $|\theta(j+u)|\le\pi/2$ on the full finite grid. Thus $K_n$ has the unique ground vector $T_n\Omega_0$ for large $n$, with eigenvalue zero. For fixed labels, Taylor expansion gives convergence with error $O(n^{-2})$ to
$$
E(r,S)=u^2+\sum_{(\varepsilon,j)\in S}\delta_{\varepsilon,j}\,\varepsilon(j+u).
$$
Let $K$ be the diagonal operator of these energies. Below any fixed cutoff, the lower bound on each flip restricts the allowed modes to a fixed finite set. The unscaled gap above discards all of $\mathcal B_n^\perp$ from this cutoff for sufficiently large $n$. Consequently $\mathcal D_{\rm fin}$ is the span of the finite-energy eigenspaces of $K$. For a cutoff outside $\operatorname{spec}K$, the lattice spectral subspace below it is exactly the image under $T_n$ of the corresponding limit spectral subspace, for large $n$.

The lowest positive energy within the $r=0$ band is $\tfrac n\pi\sin(\pi/n)$. A nonempty label has at least two flips, and the lower bound is attained by a particle and a hole at the nearest levels. In the nonzero bands the minimum is $d_n(u)$, increasing in $|u|$. Since $d_n(1/q)\to1/q^2<1$ and the complement rises on the scaled energy axis, the first gap of $K_n$ is exactly $d_n(1/q)$ for large $n$. Its multiplicity is two. For $q>2$ it comes from the two reference seas with $u=\pm1/q$. For $q=2$ it comes from the reference at $u=1/2$ and the word with both zero modes flipped.

For $a\in 2q\mathbb Z$, $U^a$ has no reference phase, because $\sum_{\Omega_{n,r}}\kappa=\pi u$ and $e^{-ia\pi u}=1$. Also $4\mid a$, so the Fermi-point factors $e^{-ia\varepsilon\pi/2}$ of the flips are one. Thus $U^aT_n$ acts by $\exp(-ia\theta J)$ on accepted labels, with
$$
J(r,S)=\sum_S\delta_{\varepsilon,j}(j+u)\ \in\ \mathbb Z.
$$
The sum of the signed half-integers is integral by evenness, and $uQ$ is integral by $Q\in q\mathbb Z$. Along $\theta a_n\to x$ with $a_n\in2q\mathbb Z$, the rotations converge on labels to $R_x=e^{-ixJ}$, where $J$ also denotes the diagonal operator. The diagonal energy formula gives the same strong label convergence for $e^{itK_n}$ to $e^{itK}$, uniformly for bounded $t$, by density and the unitary norm bounds.

## 3. Bond modes and their limits

The energy and current of [W34](dimer-stress.md) §1 take the following form for these $b_y,F_y,E_n$.
$$
\begin{aligned}
E_{k,n}&=\frac n{4\pi}\sum_y e^{ik\theta(y+1/2)}(b_y+F_y-E_n/n),\\
P_{k,n}&=\frac{in}{8\pi}\sum_y e^{ik\theta(y+1)}[b_y,b_{y+1}],\\
L^{\varepsilon,n}_m&=\tfrac12\big(E_{-\varepsilon m,n}+\varepsilon P_{-\varepsilon m,n}\big).
\end{aligned}
$$
In particular $E_{0,n}=K_n$. W11 gives the single-bond intertwining on every band and the kernel input makes every $F_y$ vanish there. The W34 item 1 computation therefore applies with extension multiplier $\eta_r$. On an incoming mode $\kappa=\varepsilon'\pi/2+\theta(j+u)$, the one-body part of $L^{\varepsilon,n}_m$ sends $j$ to $j-\varepsilon m$ with coefficient
$$
\frac n{4\pi}\left(\varepsilon'\sin(\theta A)+\frac{\varepsilon}{2}\sin(2\theta A)\right),
\qquad A=j+u-\frac{\varepsilon m}{2}.
$$
This formula uses $|m|<n$. The only scalar term in that range is $-nE_n/(8\pi)$ at $m=0$. The Fourier sums of the hopping and commutator have symbols $-\tfrac n{2\pi}\cos(\kappa+k\theta/2)$ and $-\tfrac n{4\pi}\sin(2\kappa+k\theta)$ with outgoing angle $\kappa+k\theta$. The twisted extension $u_\kappa(y+n)=\eta_r u_\kappa(y)$ accounts for the seam in both sums. The displayed chiral coefficient has absolute value at most $|A|$ and differs from $\mathbf 1_{\varepsilon=\varepsilon'}\varepsilon A$ by at most $5\pi^2|A|^3/(3n^2)$. The reference expectation of $P_{0,n}$ is zero for every twist, by summing $e^{2i\kappa}$ over $n/2$ consecutive levels with ratio $e^{4\pi i/n}$. Therefore the reference value of $L^{\varepsilon,n}_0$ is $d_n(u)/2$.

The limiting modes on the band $r$ are
$$
L^\varepsilon_m=\sum_{j\in\mathbb Z+1/2}\Big(\varepsilon(j+u)-\frac m2\Big)
:c^*_{\varepsilon,j-\varepsilon m}c_{\varepsilon,j}:
+\frac{u^2}{2}\mathbf 1_{m=0},
$$
where colons subtract the reference expectation. These modes preserve $Q$. For $m\ne0$ the Pauli principle reduces the lattice sum on a label of $b$ flips to at most $|m|+2b$ terms for large $n$. A term involves a flip at its source or target, or a reference occupation crossing outward at one Fermi point. In either case for fixed $m$ the source and target eventually both have $|j|<n/8$, and the ordered CAR action agrees with that under $T_n$. The coefficient bound gives convergence with $O(n^{-2})$ error, including the suppressed opposite branch. For $m=0$, use the reference value and the $b$ changes to the diagonal sum. A fixed sequence of modes visits only a fixed finite set of labels by the same reasoning, so fixed products converge at the same rate on $\mathcal D_{\rm fin}$.

## 4. Virasoro relations and the finite-energy core

In one branch write $t=\varepsilon(j+u)$, so $t\in\mathbb Z+1/2+\varepsilon u$. The shift on the one-body index is $t\mapsto t-m$ with coefficient $t-m/2$. The commutator of these one-body matrices is $[\ell_m,\ell_l]=(m-l)\ell_{m+l}$, as in W34 item 3. To pass to the normally ordered operators, truncate to a finite window about zero containing all flips and their shifts. The truncation commutator defect is supported at the far ends of the window, where each side is entirely empty or entirely filled. Its normally ordered action is zero on the fixed word. The scalar left by normal ordering is zero unless $m+l=0$. For $m>0$ and $l=-m$ it is the sum of $(s-m/2)^2$ over empty $s$ for which $s-m$ is filled. The occupation rule $\varepsilon j<0$ gives precisely
$$
\sum_{k=0}^{m-1}\Big(k+\frac12+\varepsilon u-\frac m2\Big)^2
=\frac{m^3-m}{12}+mu^2,
$$
including when one of the endpoints is zero. This last $mu^2$ equals $2m$ times the added chiral zero-mode scalar. By antisymmetry the two brackets are Virasoro with $c^+=c^-=1$, and opposite branches commute by the CAR. The coefficient is real and equal to the reversed coefficient at the shifted index, so $(L_m^\varepsilon)^*\supset L_{-m}^\varepsilon$ on the label span. There $K=L^+_0+L^-_0$ and $J=L^+_0-L^-_0$. Positive modes kill $\Omega_r$ because they send occupied levels to occupied levels. The reference weights are $(u^2/2,u^2/2)$.

For the energy bound, let $a_t$ denote the excitation annihilator, $c_t$ on empty levels and $c_t^*$ on filled levels. Each branch has at most one $t$ with $|t|<1/2$, hence
$$
\sum_t (1+|t|)\|a_t\xi\|^2\le3\langle\xi,(1+K)\xi\rangle .
$$
The term of a possible level with $|t|<1/2$ is bounded by the norm and its energy using $\|a_t\|\le1$. For every other term $1+|t|\le3|t|$. The same-side terms of $L^\varepsilon_m$ obey the W34 item 4 Cauchy–Schwarz bound using $|t-m/2|^2\le(1+|m|)(1+|t|)(1+|t-m|)$. The cross-sea terms consist of $|m|$ pair annihilations or their adjoints with coefficients at most $|m|/2$ in absolute value, by the list of $s$ above. Cauchy–Schwarz and the displayed estimate bound their form by a constant times $(1+|m|)^{3/2}\|(1+K)^{1/2}\xi\|\|(1+K)^{1/2}\eta\|$, for test vectors $\xi,\eta$. Thus the W34 form bound holds with a fixed constant. Transport $[K,L^\varepsilon_m]=-mL^\varepsilon_m$ shifts an eigenspace at $E$ to one at $E-m$. Applying the form bound between these two spaces and summing orthogonally gives
$$
\|(1+K)^kL^\varepsilon_m\xi\|\ \le\ C(1+|m|)^{k+2}\|(1+K)^{k+1}\xi\|,\qquad k\ge0 .
$$
Truncations in the energy eigenbasis converge in each graph norm on $\mathcal E=\bigcap_k\mathrm{Dom}(1+K)^k$. The modes and their identities extend there, giving (A), (V), (H) and (B) of [R10](chiral-energy.md).

By R10 B4 and [R11](integration.md) I3–I4, the Virasoro actions integrate projectively to the product of the universal covers of the two circle diffeomorphism groups. For real smooth $f,g$, $T^+(f)+T^-(g)$, with $T^\varepsilon(f)=\sum_m\hat f_m L_m^\varepsilon$, is essentially self-adjoint on $\mathcal E$, and the two closures of the separate real smearings commute strongly. The energy bound also shows that spectral truncations of a smooth vector converge in the graph norm of the sum of smearings. Since the truncations lie in $\mathcal D_{\rm fin}$, this smaller space is a core for the sum.

## 5. Real smearings and physical support

Form the lattice smearing $\Theta_n^\varepsilon(f)=\sum_m\hat f_m L_m^{\varepsilon,n}$ with $f(a)=\sum_m\hat f_me^{ima}$. As in W34, this weights the energy density at $y+1/2$ and current density at $y+1$ by $f(-\varepsilon\theta(y+1/2))$ and $f(-\varepsilon\theta(y+1))$, respectively. It is self-adjoint for real $f$. On each fixed label $\xi$ there is a uniform bound $\|L_m^{\varepsilon,n}T_n\xi\|\le C_\xi(1+|m|)^2$. For $|m|\le n/16$, the Pauli count and the $|A|$ symbol bound give it as in W34 item 6. The index offsets gain at most $|u|\le1/2$ and the diagonal reference term is $d_n(u)/2=O(1)$. The terms hitting a flip may use the full finite one-body grid. For larger $|m|$, the definitions bound the full operator norm by $C_{L,\mu}n^2$, since each local term has bounded norm and $|E_n|/n$ is bounded. This is at most $256C_{L,\mu}m^2$. Rapid Fourier decay now gives convergence of the smearings on $\mathcal D_{\rm fin}$ by dominated summation. The core just proved and W34 Lemma T give, for every $\xi\in\mathcal H$,
$$
\big(e^{it(\Theta_n^+(f)+\Theta_n^-(g))}T_n
-T_n e^{it\overline{T^+(f)+T^-(g)}}\big)\xi\ \longrightarrow\ 0
$$
uniformly for $t$ in compact sets. This also applies to the adjoints, and telescoping gives the product rule for finitely many of the exponentials.

The smearing uses only terms on windows of at most $\max(L,3)$ sites, including seam translates. By [A2](annulus-lattice.md) item 1 each such term lies in its arc algebra. A compact support in $I$ for $f$ on the left branch, or in $-I$ on the right, therefore yields lattice unitaries supported strictly inside $I$ for sufficiently large $n$, with a collar of at most $\max(L,3)$ sites around the corresponding reflected or unreflected support arc. On the cylinder coordinates are $a_R=t-x$ and $a_L=t+x$. Transport by $K$ sends $f$ to $f(\cdot-t)$. The physical rotation is $R_x=e^{ix(\overline{L^-_0}-\overline{L^+_0})}$, whose generator difference has integral spectrum. These are V1 and V2 of [W36](dimer-conformal.md). For an interval algebra defined to include strong label limits with adjoints of uniformly bounded families supported in compact subsets of the interval, the lattice exponentials just constructed give V3. The vacuum is $\Omega_0$ and $\ker K=\mathbb C\Omega_0$.

## Scope

The spectral conclusion uses the exact kernel and uniform gap of the ordered word. The bond limits use only the kernel inclusion of the $q$ cluster eigenlines. The arithmetic restriction is $2q\mid n$ with fixed even $q$. This proves the chiral stress limit and the support of its unitary implementers. Identification of the interval algebras and recovery of categorical sectors are separate questions. The dependence established here is on the chosen cluster size in the Hamiltonian. For admissible kernels with different $q$, the finite-energy gaps differ while the central charge remains that of the complex hopping fermion.

## References

- [W11](hopping.md) items 1–3 for the bend, rotation and single-bond hopping. [A2](annulus-lattice.md) item 1 for the arc algebra of a transported local gate.
- [W51](cluster-gap.md) for the stated cyclic kernel and gap inputs. [W30](hopping-gap.md) hypothesis (G), items 1–3 and Lemma 2 for the transfer to physical sites.
- [W34](dimer-stress.md) items 1–8 and Lemma T for the bond symbols, finite-core estimates and convergence of exponentials. [R10](chiral-energy.md) B4 and [R11](integration.md) I3–I4 for real smearings and integration. W36 specifies the interface V1–V3.
