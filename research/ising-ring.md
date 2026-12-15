# Is the Ising cup wavelet index even, and is the cup ring a Majorana ring?

*15 December 2026. F4. Opus 5.5 wrote the proofs from a proposal by GPT-6.3 Astra, who reviewed the text. [Reviews](reviews/ising-ring.md), which also lists the defects found in the [F3 draft](ising-wavelet.md).*

**Question.** Can the even index of the [F3](ising-wavelet.md) bank be read directly from the two real twists? How do the Majorana ring, cup insertion and overlap bound transfer to the $d=\sqrt2$ Temperley–Lieb (TL) ring?

**Answer in brief.** Yes, all three.

1. On the periodic fibre the constant and alternating vectors are real and are carried coarse to fine with coefficient $1$. Complete the covariance on that plane by the dimerised deformation with even bonds stronger. The deformation preserves the plane and acts there with the same orientation at every size, so $\det O_1=+1$. With the parity identity proved in [W45](variable-routes.md) item 1, $J(O)$ is even for every $a<b$.
2. Let $\sigma$ be the Ising object. Then $s_x=2P_x-1$ on the open bonds of $K_n=\mathrm{Hom}(1,\sigma^{\otimes n})$ obey the even Clifford relations, and $K_n$ is the even Neveu–Schwarz (NS) Fock space. The seam bond equals $s_1s_3\cdots s_{n-3}$, which is exactly the antiperiodic Majorana seam. A normalised cup insertion equals the insertion of a Majorana pair in its cup state, up to a phase.
3. The squared vacuum overlap is at least one minus the expected number of wrong empty modes, and that number is $\frac18\|\Gamma_1-\Gamma_2\|_2^2$.

Together with F3.2 and F3.4, this gives a TL statement for the Ising chain at width $O((\log N)^2)$ (F4.5).

## 1. Setting

Keep the notation of F3 §1 and [W42](variable-bank.md) §1, with $N=4a<M=4b$ and $D=b-a$. Strands of a ring are $0,\dots,n-1$ and bond $x$ joins $x$ and $x+1$. Bond $n-1$ is the seam. Majoranas obey $\gamma_{x+n}=-\gamma_x$ (NS) or $\gamma_{x+n}=\gamma_x$ (R), and $P_x=\frac12(1+i\gamma_x\gamma_{x+1})$. Covariances are $\Gamma_{xy}=\langle i\gamma_x\gamma_y\rangle$ off the diagonal, with diagonal zero.

**Fibres.** As in [W43](variable-circuit.md) §1 put $X_\gamma=\sum_j\gamma^jX_{x,y+jM}$. Write $O_{1/2}=O_{-1}$ for the NS fibre and $O_1=O_{+1}$ for the R fibre, as in F3. By W42 item 3 every column of $O$ has stretched-exponential decay, since by (R1)–(R3) it is a phase times a column of $Q$, a conjugate of one, or $\sqrt2$ times its real or imaginary part. So all sums below converge absolutely.

**Zero plane.** On $n$ strands put $u_0=n^{-1/2}(1,\dots,1)$ and $u_1(y)=n^{-1/2}(-1)^y$. Put also $e=(u_0+u_1)/\sqrt2$ and $o=(u_0-u_1)/\sqrt2$, which are uniform on even and on odd strands. They span the kernel $Z_n$ of the periodic hopping matrix, the modes with $\sin k=0$.

**Dimerised family.** Put $t_x=1+(-1)^x\tau$ and let $\epsilon_x$ be $1$ except for the seam, where it is the chosen twist. With $x'=x+1\bmod n$ use
$$B(\tau)=\sum_x t_x\epsilon_x(E_{x,x'}-E_{x',x}),\qquad H(\tau)=-\tfrac12\sum_x t_x\epsilon_x\,i\gamma_x\gamma_{x'}.$$
This counts both bonds even at $n=2$ and includes the twist exactly once. Thus $H(0)=H_n+\tfrac n2$. When $iB$ is invertible the ground covariance is $\Gamma=-i\,\mathrm{sign}(iB)$. This convention is the one of F3 §1, and the test of F3 checks it.

**Ising disk.** Let $\mathcal C$ be a unitary fusion category with simple objects $1,\psi,\sigma$ and Ising fusion rules $\sigma\sigma=1+\psi$, $\sigma\psi=\sigma$, $\psi\psi=1$. The Frobenius–Schur sign $\nu=\pm1$ of $\sigma$ is free, so this covers Ising and $SU(2)_2$. Take $R\colon1\to\sigma\sigma$ with $R^*R=d=\sqrt2$ and zigzag $(R^*\otimes1)(1\otimes R)=\nu$. Let $K_n=\mathrm{Hom}(1,\sigma^{\otimes n})$ for even $n$. Put $P_x=d^{-1}RR^*$ on strands $x,x+1$ for $x\le n-2$, and $P_{n-1}=r^{-1}P_{n-2}r$ with $r$ the one-click rotation. This is the total-unit TL ring of [G3](vacuum-circle.md) with $u=\sigma$, with Hamiltonian $-\sum_xP_x$ up to the factor $d$. Write $s_x=2P_x-1$.

**Insertions.** For $0\le g\le n$ let $\mathcal I_g=1_{\sigma^g}\otimes d^{-1/2}R\otimes1_{\sigma^{n-g}}\colon K_n\to K_{n+2}$. The relabelling $\phi(x)=x$ for $x<g$ and $\phi(x)=x+2$ for $x\ge g$ gives a homomorphism $\theta_g\colon\gamma_x\mapsto\gamma_{\phi(x)}$ of Clifford algebras. Write $\beta=i\gamma_g\gamma_{g+1}$ for the new pair.

## 2. Results

**Theorem F4.1 (periodic determinant).** For all $1\le a<b$:

1. $O_1$ is real orthogonal. It maps $u_0^N,u_1^N$ on the coarse strands to $u_0^M,u_1^M$.
2. Let $\tilde\Gamma_n$ be $\Gamma^{\rm vac}_n$ on $Z_n^\perp$ and $eo^{\mathsf T}-oe^{\mathsf T}$ on $Z_n$, so $\langle u_0,\tilde\Gamma_nu_1\rangle=-1$ for every $n$. Then $\mathrm{Pf}\,\tilde\Gamma_n=+1$ and $O_1\tilde\Gamma_{\rm in}O_1^{\mathsf T}=\tilde\Gamma_M$, with $\tilde\Gamma_{\rm in}$ being $\tilde\Gamma_N$ plus cup blocks.
3. $\det O_1=\det O_{1/2}=+1$. Hence $J(O)$ is even.

**Theorem F4.2 (Clifford quotient).** Let $n\ge2$ be even.

1. On $K_n$ one has $s_x^2=1$, $s_xs_{x+1}=-s_{x+1}s_x$ for $x\le n-3$, and $s_xs_y=s_ys_x$ for $|x-y|\ge2$ among $x,y\le n-2$.
2. The open bonds $s_0,\dots,s_{n-2}$ act irreducibly on $K_n$, and $\dim K_n=2^{n/2-1}$. The aligned product $s_0s_2\cdots s_{n-2}$ is $+1$.
3. The seam satisfies $s_{n-1}=s_1s_3\cdots s_{n-3}$.
4. There is a unitary $W_n\colon K_n\to\mathcal F_n^+$ with $W_nP_xW_n^*=P_x$ for **all** $x$, the seam included, at the NS twist. Here $\mathcal F_n^+$ is the eigenspace $\Gamma_n=+1$ of $\Gamma_n=\prod_m i\gamma_{2m}\gamma_{2m+1}$ in the Fock space. $W_n$ is unique up to a phase. It carries the unique TL ground vector to the NS Majorana vacuum $\Omega_n$, up to a phase.
5. For an arc $A$ of consecutive strands, cyclically, $W_n^*\,\mathrm{Cl}^{\rm even}(A)\,W_n$ is the algebra generated by the $P_x$ with both ends of $x$ in $A$.

**Theorem F4.3 (cup insertion).** Let $n$ be even and $0\le g\le n$.

1. There is an isometry $I_g\colon\mathcal F_n^+\to\mathcal F_{n+2}^+$, unique up to a phase, with $\beta I_g=I_g$ and $I_gX=\theta_g(X)I_g$ for all even $X$. It sends the pure Gaussian state of covariance $\Gamma$ to the pure Gaussian state whose covariance is $\Gamma$ on the relabelled strands, the cup block on $(g,g+1)$ and zero between them.
2. $W_{n+2}\mathcal I_g=\lambda_gI_gW_n$ with $|\lambda_g|=1$.

**Proposition F4.4 (wrong empty modes).** Let $\psi_1,\psi_2$ be pure Gaussian states of $m$ Majoranas with covariances $\Gamma_1,\Gamma_2$. Then
$$|\langle\psi_1,\psi_2\rangle|^2\ \ge\ 1-\tfrac18\|\Gamma_1-\Gamma_2\|_2^2\ \ge\ 1-\tfrac m8\|\Gamma_1-\Gamma_2\|^2 .$$

**Corollary F4.5 (Ising cup wavelet).** Under F3.2 and F3.4 fix $1<s_0<2$, the ratio range of F3.2, $A>0$ and $\ell=\lceil(\log N)^2\rceil$. For $N\ge N_0$ there are two layers, each a product of commuting unitaries in the TL algebras of disjoint arcs of fewer than $2\ell$ strands of the $M$-strand Ising ring, such that their product $V$ satisfies
$$\big|\big\langle\Omega^{\rm TL}_M,\ V\,\mathcal I_{\rm det}\,\Omega^{\rm TL}_N\big\rangle\big|^2\ \ge\ 1-\tfrac12MN^{-2A}.$$
Here $\mathcal I_{\rm det}$ inserts a normalised cup on every detail pair of the F3 layout, and $\Omega^{\rm TL}_n$ is the G3 ground vector.

## 3. Proofs

**F4.1, item 1.** At the R fibre the coarse window $(-a,3a]$ contains the Fermi modes $j=a$ and $j=3a$. W42 item 3 with $j_F=0$ gives $Qe^N_a=e^M_b$ and $Qe^N_{3a}=e^M_{3b}$, both with coefficient $1$. By (R1), $O$ acts on coarse vectors as $G_MQG_N^{-1}$, and $f^n_p=G_ne^n_{p+n/4}$. So $O_1f^N_0=f^M_0$ and $O_1f^N_{N/2}=f^M_{M/2}$, and these are $u_0$ and $u_1$.

F3's run pairing $j\mapsto2a-j$ fixes $j=a$ and $j=3a$ at the R fibre instead of exchanging the runs. Remove the two Fermi modes. The reduced runs are run 0 on $j\in(-a,a)$ and run 1 on $j\in(a,3a)$, together with the fine indices in $(-b,b)$ and $(b,3b)$. Conjugation exchanges them, since $j\mapsto n/2-j$ maps $(-a,a)$ onto $(a,3a)$. F3's computation of the coarse images then applies verbatim with $j'=-j\in(-a,a)$. By W42 item 1 the run-0 images of the coarse modes other than $j=a$ and of $\iota\mathcal D_0$ fill fine run 0 without $e^M_b$, and (R3) gives the conjugate. So $O_1$ maps the reduced run 0, its conjugate and $Z_N$ onto three mutually orthogonal spaces that together exhaust $\mathbb C^M$. Each map is unitary and the whole commutes with conjugation. $\square$

**F4.1, item 2.** $B(\tau)$ commutes with translation by two strands. On $v(2m)=\xi e^{i\theta m}$, $v(2m+1)=\eta e^{i\theta m}$ it acts by
$$\begin{pmatrix}\xi\\\eta\end{pmatrix}\mapsto\begin{pmatrix}(u-we^{-i\theta})\eta\\-(u-we^{i\theta})\xi\end{pmatrix},\qquad u=1+\tau,\ w=1-\tau .$$
So $iB$ has eigenvalues $\pm|u-we^{i\theta}|\ge2\tau$. At the R twist $\theta\in4\pi\mathbb Z/n$, and the sector $\theta=0$ is $Z_n=\mathrm{span}\{e,o\}$, where $B(\tau)=2\tau(eo^{\mathsf T}-oe^{\mathsf T})$. Off $\theta=0$ the eigenvalues are at least $2|\sin(\theta/2)|>0$ for every $\tau\in[0,1]$. Define $\hat\Gamma(\tau)$ as $eo^{\mathsf T}-oe^{\mathsf T}$ on $Z_n$ and $-i\,\mathrm{sign}(iB(\tau))$ on $Z_n^\perp$. For $2\times2$ blocks $-i\,\mathrm{sign}(iK)=K/|K|$, so $\hat\Gamma(\tau)$ is the ground covariance for $\tau>0$. It is real antisymmetric with $\hat\Gamma^2=-1$, and it depends continuously on $\tau\in[0,1]$. Its Pfaffian lies in $\{\pm1\}$ and is therefore constant. At $\tau=1$ the only bonds are the even ones, $\hat\Gamma(1)_{2m,2m+1}=1$ and $\mathrm{Pf}=1$. At $\tau=0$, $\hat\Gamma(0)=\tilde\Gamma_n$, since $-i\,\mathrm{sign}(iB(0))=\Gamma^{\rm vac}_n$ on $Z_n^\perp$. From $e=(u_0+u_1)/\sqrt2$ and $o=(u_0-u_1)/\sqrt2$ one gets $eo^{\mathsf T}-oe^{\mathsf T}=-(u_0u_1^{\mathsf T}-u_1u_0^{\mathsf T})$. The orientation is the same at every $n$. This is the point where both $N$ and $M$ must be deformed with the even bonds stronger.

For transport, the $-i$ eigenspace of $\tilde\Gamma_{\rm in}$ is reduced coarse run 0, plus $\iota\mathcal D_0$, plus $\zeta_N=(e-io)/\sqrt2$. The first two go onto reduced fine run 0, which is $\{\sin k<0\}$, by item 1. Since $\zeta_n$ has the same coefficients in $u_0,u_1$ for every $n$, item 1 gives $O_1\zeta_N=\zeta_M$. As $O_1$ is real, it carries $\tilde\Gamma_{\rm in}$ to $\tilde\Gamma_M$. The cups give $\mathrm{Pf}\,\tilde\Gamma_{\rm in}=\mathrm{Pf}\,\tilde\Gamma_N$, as in F3, because an adjacent pair commutes past any index. $\square$

**F4.1, item 3.** $\mathrm{Pf}(O\Gamma O^{\mathsf T})=\det O\,\mathrm{Pf}\,\Gamma$ and item 2 give $\det O_1=1/1$. At NS the same argument runs without a zero plane. There $\theta\in4\pi(\mathbb Z+\frac12)/n$ never vanishes, so $iB(\tau)$ is invertible on all of $[0,1]$ for every even $n$, and $\mathrm{Pf}\,\Gamma^{\rm vac}_n=1$. F3.1 item 2 transport is the run argument at a fibre with no Fermi mode. So $\det O_{1/2}=1$.

For parity, W45 item 1 shows that for $M$-periodic unitaries with stretched-exponential decay the winding of $t\mapsto\det X_{e^{2\pi it}}$ equals $-J(X)$. Its proof uses only Parseval, so it applies to $O$. Since $O$ is real, $f(t)=\det O_{e^{2\pi it}}$ satisfies $f(-t)=\overline{f(t)}$. Hence the change of $\arg f$ over $[\frac12,1]$ equals that over $[0,\frac12]$, and $e^{i\pi J}=f(\frac12)/f(0)=\det O_{1/2}/\det O_1=1$. $\square$

**F4.2, item 1.** $P_x$ is a projection since $R^*R=d$. Disjoint bonds commute by the interchange law. For adjacent bonds, $(1\otimes R^*)(R\otimes1)=\nu$ gives $P_xP_{x+1}P_x=d^{-2}\nu^2P_x=\frac12P_x$. Both sides act on strands $x,x+1,x+2$. Fusing those three strands gives $K_n\cong\bigoplus_c\mathrm{Hom}(1,\sigma^{x}c\,\sigma^{n-x-3})\otimes\mathrm{Hom}(c,\sigma^3)$, and only $c=\sigma$ occurs, with $\dim\mathrm{Hom}(\sigma,\sigma^3)=2$. On that factor $P_x$ and $P_{x+1}$ are rank-one projections, one for each channel $1$ or $\psi$ of their pair. The relation forces their ranges to meet at angle $\pi/4$. In a basis where $s_x=\mathrm{diag}(1,-1)$ this makes $s_{x+1}$ off-diagonal, so $s_xs_{x+1}=-s_{x+1}s_x$. Equivalently, the Jones–Wenzl projector $f^{(3)}=1-d(e_1+e_2)+e_1e_2+e_2e_1$ at $d^2=2$, with $e=dP$, vanishes on $K_n$. $\square$

**F4.2, items 2 and 4.** Let $\mathcal A$ be the algebra presented by item 1 on $n-1$ generators. Reordering gives a spanning set of $2^{n-1}$ ordered monomials. The map $s_x\mapsto i\gamma_x\gamma_{x+1}$ sends $\mathcal A$ onto the even Clifford algebra, since $\gamma_x\gamma_y$ telescopes. That algebra has dimension $2^{n-1}$, because the monomials $\gamma_S$ are trace-orthogonal on Fock space. For $S\ne\emptyset$ some $\gamma_z$ anticommutes with $\gamma_S$. It commutes with $\Gamma_n$ and has the dimension of $B(\mathcal F^+_n)\oplus B(\mathcal F^-_n)$. So $\mathcal A\cong B(\mathcal F_n^+)\oplus B(\mathcal F_n^-)$, both blocks of size $2^{n/2-1}$, with $\Gamma_n\mapsto\pm1$.

Fusion paths give $\dim K_n=2^{n/2-1}$. The running charge is $\sigma$ after odd steps and $1$ or $\psi$ after even steps. The last is fixed to $1$, which leaves $n/2-1$ free binary choices. A unital representation of $\mathcal A$ on $K_n$ is therefore one irreducible block. Which block follows from the aligned product. $s_{2m}=+1$ on channel $1$ and $-1$ on channel $\psi$ of the aligned pair $(2m,2m+1)$. In the fusion basis of aligned pairs the total charge $1$ forces an even number of $\psi$, so $s_0s_2\cdots s_{n-2}=+1$. Thus $K_n\cong\mathcal F_n^+$. The $s_x$ are self-adjoint, so the isomorphism is a $*$-isomorphism between full matrix algebras of the same size. It is therefore implemented by a unitary $W_n$, unique up to a phase by Schur's lemma.

**F4.2, item 3.** The conjugation $r^{-1}P_xr$ gives $P_{x+1}$ for every $x$ cyclically. It is planar isotopy, input (P) of G3. The phase of $r$ and the sign $\nu$ cancel in $r^{-1}(\cdot)r$. Hence $\prod_ms_{2m+1}=r^{-1}\big(\prod_ms_{2m}\big)r=1$, and $s_{n-1}=s_1s_3\cdots s_{n-3}$. On the Majorana side, with $\gamma_n=\epsilon\gamma_0$,
$$\prod_{m}i\gamma_{2m+1}\gamma_{2m+2}=\epsilon\,i^{n/2}\gamma_1\cdots\gamma_{n-1}\gamma_0=-\epsilon\,\Gamma_n .$$
On $\mathcal F_n^+$ the seam bond $i\gamma_{n-1}\gamma_n$ is $s_1s_3\cdots s_{n-3}$ exactly when $\epsilon=-1$, that is NS. Item 4 for the seam follows. Every $P_x$ is intertwined, so $W_n$ intertwines the Hamiltonians. The TL ground vector is unique by G3 item 3, and the NS vacuum lies in $\mathcal F_n^+$. To see the last point, note that at NS the one-body gap of $H(\tau)$ is open on $[0,1]$ (F4.1 item 3). So the Fock ground state is unique and continuous in $\tau$. Its $\Gamma_n$ eigenvalue is constant, and it is $+1$ at $\tau=1$. $\square$

**F4.2, item 5.** The even Clifford algebra of a consecutive set is generated by its adjacent products, by telescoping $\gamma_x\gamma_y=(\gamma_x\gamma_{x+1})\cdots(\gamma_{y-1}\gamma_y)$. Across the seam use $\gamma_n=-\gamma_0$, which only changes signs. Then apply item 4. $\square$

**F4.3, item 1.** $\theta_g(X)$ commutes with $\beta$ and $\Gamma_{n+2}$ for even $X$. Moreover $\Gamma_{n+2}=\theta_g(\Gamma_n)\beta$, by moving the even factor $\gamma_g\gamma_{g+1}$ into place. So $X\mapsto\theta_g(X)$ represents the even Clifford algebra on $\{\beta=1\}\cap\mathcal F_{n+2}^+$ with $\theta_g(\Gamma_n)=1$. This space has dimension $2^{n/2-1}$, because $\beta$ anticommutes with the even element $i\gamma_{g+1}\gamma_{\phi(0)}$. By items 2 and 4 of F4.2 for the Majorana chain, the representation is equivalent to $\mathcal F_n^+$, and $I_g$ is the intertwiner, unique up to a phase. For the Gaussian statement, old–old entries are preserved because $\theta_g$ intertwines. The new pair has $\langle\beta\rangle=1$. A mixed bilinear $Y$ anticommutes with $\beta$, so $\langle Y\rangle=\langle\beta Y\beta\rangle=-\langle Y\rangle=0$. The covariance squares to $-1$, so the state is the pure Gaussian state of that covariance by the proof of F4.4. $\square$

**F4.3, item 2.** First, $\mathcal I_g\mathcal I_g^*=d^{-1}RR^*=P'_g$ on the new pair, and $\mathcal I_g^*\mathcal I_g=1$. For open bonds $x\ne g-1$, the interchange law gives $\mathcal I_gs_x=s'_{\phi(x)}\mathcal I_g$, since $\phi(x),\phi(x)+1$ are again adjacent. For the bridged bond $x=g-1$ with $1\le g\le n-1$, the snake identity on four strands is
$$e'_g\,e'_{g-1}e'_{g+1}\,\mathcal I_g=\mathcal I_g\,e_{g-1}.$$
Its two zigzags give $\nu^2=1$, and no loop closes. With $e=dP$ and $d^2=2$ this reads $\mathcal I_gP_{g-1}=2P'_gP'_{g-1}P'_{g+1}\mathcal I_g$. On the Majorana side put $\alpha=i\gamma_{g-1}\gamma_g$ and $c=i\gamma_{g+1}\gamma_{g+2}$. Both anticommute with $\beta$ and commute with each other. On $\{\beta=1\}$ one has $P'_g\alpha I_g=P'_gcI_g=0$ and $\alpha c=i\gamma_{g-1}\gamma_{g+2}$. So $2P'_gP'_{g-1}P'_{g+1}I_g=\frac12(1+\alpha c)I_g=\theta_g(P_{g-1})I_g$, the same relation.

Let $\tilde I=W_{n+2}^*I_gW_n$. Then $\mathcal I_g$ and $\tilde I$ are isometries with the same range $\mathrm{ran}\,P'_g$. For each open bond $x$ both satisfy $Ys_x=t_xY$, with the same operator $t_x$ on $K_{n+2}$. Put $T=\mathcal I_g^*\tilde I$. It is unitary, since $\mathcal I_g\mathcal I_g^*\tilde I=\tilde I$. It satisfies $\mathcal I_gTs_x=t_x\tilde I=\mathcal I_gs_xT$, so $T$ commutes with every open $s_x$. These act irreducibly by F4.2 item 2, so $T=\lambda$. For $g=0$ or $g=n$ there is no bridged open bond, and the remaining $n-1$ open bonds already act irreducibly. The seam is never used. It follows from the open bonds by item 3 on both sides. $\square$

**F4.4.** Let $R_1$ project onto the $-i$ eigenspace of $\Gamma_1$, so $R_1=\frac12(1+i\Gamma_1)$. For $v\in\mathrm{ran}\,R_1$ put $\gamma(v)=\sum v_x\gamma_x$. Then
$$\langle\psi,\gamma(v)^*\gamma(v)\psi\rangle=\langle v,(1-i\Gamma)v\rangle$$
in any state $\psi$ of covariance $\Gamma$. One also has $\gamma(v)^2=v^{\mathsf T}v=0$, because $\mathrm{ran}\,R_1\perp\overline{\mathrm{ran}\,R_1}$. So $a_k=\gamma(v_k)/\sqrt2$, over an orthonormal basis of $\mathrm{ran}\,R_1$, are $m/2$ canonical annihilators, and $\psi_1$ spans the kernel of $\mathcal N=\sum a_k^*a_k$. Since $\mathcal N\ge1-|\psi_1\rangle\langle\psi_1|$,
$$1-|\langle\psi_1,\psi_2\rangle|^2\le\langle\psi_2,\mathcal N\psi_2\rangle=\tfrac12\mathrm{tr}\,R_1(1-i\Gamma_2)=\tfrac14\big(m+\mathrm{tr}\,\Gamma_1\Gamma_2\big)=\tfrac18\|\Gamma_1-\Gamma_2\|_2^2 ,$$
using $\mathrm{tr}\,\Gamma_j=0$ and $\|\Gamma_j\|_2^2=m$. The same computation with $\Gamma_2=\Gamma_1$ shows that a state with $\Gamma^2=-1$ is annihilated by every $a_k$, so it is the pure Gaussian state. $\square$

**F4.5.** By F4.1 the index is even, so F3.4 applies. The shift $S_V^{-J}$ moves whole cups. At NS each wrapped cup takes the sign $(-1)^2$. The cycle on the $4D$ detail strands with one sign flip has determinant $(-1)^{4D-1}(-1)=1$. So $O'=OS_V^{-J}$ is real, has $\det O'_{1/2}=1$ and carries $\Gamma_{\rm in}$ to $\Gamma^{\rm vac}_M$. Take the $SO$ layers of F3.4 with $\|O'_{1/2}-W\|\le N^{-A}$. Implement each block by its parity-even Gaussian unitary, and let $U$ be the product. F4.4 with $\Gamma_2-\Gamma_1=W\Gamma_{\rm in}W^{\mathsf T}-O'\Gamma_{\rm in}O'^{\mathsf T}$, of norm at most $2N^{-A}$, gives $|\langle\Omega_M,U\psi_{\rm in}\rangle|^2\ge1-\frac M8(2N^{-A})^2$. By F4.3 item 1, applied once per detail pair, $\psi_{\rm in}$ is $I_{\rm det}\Omega_N$ up to a phase. By F4.2 item 4, $\Omega_N=W_N\Omega^{\rm TL}_N$ and $\Omega_M=W_M\Omega^{\rm TL}_M$ up to phases. By F4.3 item 2, $W_M^*I_{\rm det}W_N=\mathcal I_{\rm det}$ up to a phase. Put $V=W_M^*UW_M$. By F4.2 item 5 every block of $V$ lies in the TL algebra of its arc. $\square$

## 4. Scope and open points

- **Scope.** F4.1 for every $a<b$, using only reviewed W42 items 1 to 3 and W45 item 1. F4.2 and F4.3 for every even $n$ and every gap, under G3 input (P) and the Ising fusion rules. F4.4 in general. Neither $4\mid n$ nor the sign $\nu$ enters the dictionary.
- **Conditional.** F4.5 rests on F3.2 and on the real $SO$ transfer of W43 in F3.4, both reviewed. It concerns the vacuum at the NS twist only.
- **Open.** Composition of steps. States above the vacuum and the R sector. For the R sector, F4.2 item 3 with $\epsilon=+1$ shows that the periodic Majorana seam is $-s_1s_3\cdots s_{n-3}$ on $\mathcal F^+_n$. That seam is not the TL seam, so the R Majorana chain is not the total-unit TL ring. Whether it is a twisted or $\psi$-charged TL sector is not addressed.
- **Phases.** $W_n$, $I_g$ and the $\lambda_g$ are fixed only up to phases. Only moduli of overlaps are claimed.

## References

- [W42](variable-bank.md) items 1 to 3 for runs and routing. [W45](variable-routes.md) item 1 for winding $=-J$. [W43](variable-circuit.md) §1 for fibres.
- [G3](vacuum-circle.md) input (P), item 3 for uniqueness of the TL ground vector, and §1 for the ring.
- [F3](ising-wavelet.md) for the bank, the layout and F3.2 and F3.4.
- Ising fusion rules, the Clifford algebra structure and the Jones–Wenzl recursion are standard and are used here only in the forms derived above.

## Diagnostics

Floating-point scratch scripts. They are not committed and prove nothing.

- **Zero plane.** At R, $\langle u_0,\hat\Gamma(\tau)u_1\rangle=-1$ for $\tau\in\{10^{-7},0.5\}$ at $n=8,12,16$. The Pfaffians of $\tilde\Gamma_n$, of $\hat\Gamma(0.3)$ at both twists and of NS $\Gamma^{\rm vac}_n$ are all $+1$. For $(a,b)=(1,2),(2,3),(3,7),(7,9),(4,8),(5,8),(4,5),(6,10)$, $O_1$ from the F3 test is real orthogonal. It maps $u_0,u_1$ to $u_0,u_1$, carries $\tilde\Gamma_{\rm in}$ to $\tilde\Gamma_M$ to $10^{-6}$ (limited by the $\tau=10^{-7}$ construction), and has $\det=1$.
- **Ising disk.** In the matching representation at $d=\sqrt2$, with the Gram quotient, the dimensions are $2,8,32$ at $n=4,8,12$. Item 1, $\prod s_{2m}=1$ and the seam identity hold to machine precision. The spectrum of $-\sum P_x$ equals that of the NS Majorana chain on $\Gamma_n=+1$, and differs from the R one. The NS vacuum has $\Gamma_n=+1$.
- **Insertion.** For $n=4,8$ and every gap $0\le g\le n$: $\mathcal I_g$ is an isometry, $\mathcal I_g\mathcal I_g^*=P'_g$, the open bonds and the bridged bond satisfy the stated relations, and $|\langle\Omega^{\rm TL}_{n+2},\mathcal I_g\Omega^{\rm TL}_n\rangle|^2$ equals the Gaussian overlap of $\Omega_{n+2}$ with the cup-inserted $\Omega_n$ to $10^{-10}$. Values: $0.8291$ at $n=4$, $0.8164$ at $n=8$.
- **F4.4.** For random even Gaussian rotations of the $n=8$ NS vacuum, the overlap exceeded $1-\frac18\|\Gamma_1-\Gamma_2\|_2^2$ at four scales.
