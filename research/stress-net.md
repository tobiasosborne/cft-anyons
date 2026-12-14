# The vacuum stress sector and its local algebras

*14 December 2026. [Independent review and scope](reviews/stress-net.md).*

**Question.** Suppose the strip, wave and first-mode hypotheses of [R8](bridge.md) or [R9](two-bounds.md) were proved and a vacuum vector existed. What conformal structure would follow, on which subspace, and what would still be missing?

## 1. Inputs

From [R10](chiral-energy.md) take $H\ge0$, $\mathcal E=\bigcap_r\operatorname{Dom}(\mathbf 1+H)^r$, operators $L^s_n\colon\mathcal E\to\mathcal E$ and $c^\pm\in\mathbb R$ obeying (A), (V), (H) and (B). R10 then gives $c^s\ge0$, the bound B3
$$\|L^s_m\xi\|\le2(1+\tfrac{c^s}{12})^{1/2}(1+|m|)^{3/2}\|(\mathbf 1+H)\xi\|,$$
and the conclusion of B4. The sum $T^s(f)=\sum_m\hat f_mL^s_m$, with $f(\theta)=\sum_m\hat f_me^{im\theta}$, maps $\mathcal E$ into $\mathcal E$ and is essentially self-adjoint there for real $f\in C^\infty(S^1)$. R8 and R9 supply these hypotheses, together with lifts $\Lambda_N$, $J_N\Lambda_N\xi\to\xi$, and one-mode convergence $J_NL^s_{m,N}\Lambda_N\xi\to L^s_m\xi$ (R8(1)). The exact sine identity of R8 Lemma 0 passes to commutator forms by one-mode convergence under either set of hypotheses. Its two sides at modes two and one differ in the limit by $(c^+-c^-)/2$ after the zero-mode terms cancel, so $c^+=c^-$.

## 2. The vacuum module (R12)

**Theorem R12.** Assume (A), (V), (H), (B), and let $\Omega\in\mathcal E$ be a unit vector with $L^s_n\Omega=0$ for $n\ge-1$ and $s=\pm$. Let $\mathcal W$ be the span of the vectors $w^+w^-\Omega$, where $w^s$ is a finite word in the $L^s_{-n}$ with $n\ge1$, and let $K=\overline{\mathcal W}$. Write $L(c,0)$ for the irreducible lowest-weight Virasoro module of central charge $c$ and weight $0$, and $\mathcal H(c,0)$ for its completion.

1. *Factorisation.* $L(c^s,0)$ is unitary. There is a unique unitary $U\colon\mathcal H(c^+,0)\otimes\mathcal H(c^-,0)\to K$ with $U(w^+v^+\otimes w^-v^-)=w^+w^-\Omega$, where $v^\pm$ are the lowest-weight vectors. Hence $H|_K$ has spectrum in $\mathbb N_0$ with finite-dimensional eigenspaces, $\ker(H|_K)=\mathbb C\Omega$, the weight-one space of each factor is $0$, and $e^{2\pi i\overline{L^s_0}}|_K=\mathbf 1$.
2. *Reduction.* For real $f\in C^\infty(S^1)$, $K$ reduces $\overline{T^s(f)}$, and $U^*\overline{T^+(f)}|_KU=\overline{T_{c^+}(f)}\otimes\mathbf 1$, likewise $\mathbf 1\otimes\overline{T_{c^-}(f)}$ for $s=-$.
3. *Nets.* Put $\mathcal A^s_K(I)=\{e^{i\overline{T^s(f)}}|_K:f\text{ real},\ \operatorname{supp}f\subset I\}''$. For $c^+,c^->0$, $U^*\mathcal A^+_K(I)U=\mathcal A_{\mathrm{Vir},c^+}(I)\otimes\mathbf 1$, $U^*\mathcal A^-_K(I)U=\mathbf 1\otimes\mathcal A_{\mathrm{Vir},c^-}(I)$, and $\mathcal A^+_K(I)\vee\mathcal A^-_K(J)$ is unitarily equivalent to $\mathcal A_{\mathrm{Vir},c^+}(I)\mathbin{\bar\otimes}\mathcal A_{\mathrm{Vir},c^-}(J)$.
4. *Degenerate case.* $c^s=0$ if and only if the $s$-factor is one-dimensional. The other factor is unaffected. Then $T^s(f)|_K=0$ and $\mathcal A^s_K(I)=\mathbb C$.

**Step 1. Grading.** Since $\mathcal E$ is invariant and the two actions commute on it, every word in negative modes of both chiralities applied to $\Omega$ equals some $w^+w^-\Omega$. The relation $[L^s_0,L^s_{-n}]=nL^s_{-n}$ and $L^s_0\Omega=0$ make $w^+w^-\Omega$ an eigenvector of $L^\pm_0$ with eigenvalues the levels $(p,q)$. By (A) the $L^s_0$ are symmetric on $\mathcal E$, so vectors with different $(p,q)$ are orthogonal.

**Step 2. Factorised inner products.** Let $\dagger$ be the anti-linear anti-automorphism $L_n\mapsto L_{-n}$ of the enveloping algebra. Repeated use of (A) on $\mathcal E$ gives
$$\langle w_1^+w_1^-\Omega,w_2^+w_2^-\Omega\rangle=\langle\Omega,(w_1^-)^\dagger X^+w_2^-\Omega\rangle,\qquad X^+=(w_1^+)^\dagger w_2^+ .$$
If the $+$ levels differ, both sides vanish by Step 1. Otherwise $X^+$ has degree $0$. By Poincaré–Birkhoff–Witt, write it as a sum of ordered monomials with negative modes on the left, then zero modes and the central element, then positive modes. A degree-zero monomial containing a nonzero mode contains a positive one, which kills $\Omega$. The remainder is a polynomial in $L^+_0$ and $c^+$ and acts on $\Omega$ as a scalar. So $X^+\Omega=\langle\Omega,X^+\Omega\rangle\Omega$. As $X^+$ commutes with $w^-_2$ on $\mathcal E$,
$$\langle w_1^+w_1^-\Omega,w_2^+w_2^-\Omega\rangle=\langle w_1^+\Omega,w_2^+\Omega\rangle\,\langle w_1^-\Omega,w_2^-\Omega\rangle .$$

**Step 3. The chiral factor.** Let $M_s$ be the Verma module of central charge $c^s$ and weight $0$, with Shapovalov form normalised by $(v,v)=1$. The map $wv\mapsto w\Omega$ from $M_s$ to $\mathcal H$ is well defined, since $M_s$ is free over the negative part of the algebra. By Step 2 it carries $(\cdot,\cdot)$ to the inner product. The form is therefore positive semi-definite, and by Cauchy–Schwarz the kernel of the map is its radical $R_s$. The radical is a submodule by contravariance. Each vector has finitely many levels, so polynomials in $L_0$ isolate its homogeneous components. Any proper submodule $S$ is therefore graded with $S_0=0$, and for $x\in S_n$, $y\in(M_s)_n$ one has $(y,x)=(v,y^\dagger x)$ with $y^\dagger x\in S_0=0$. So $R_s$ is the maximal proper submodule and the image $V^s=\operatorname{span}\{w^s\Omega\}$ is isometric to $L(c^s,0)$. It is unitary, $L_{-1}v$ has squared norm $2h=0$, and level spaces are finite-dimensional.

**Step 4. The unitary.** By Step 2 the bilinear assignment $(w^+v^+,w^-v^-)\mapsto w^+w^-\Omega$ preserves inner products on the algebraic tensor product, so it descends and extends to $U$. It is onto $K$ by definition, and it intertwines the modes. The listed spectral facts hold on $L(c,0)\otimes L(c',0)$ and pass to $K$. If $c^s=0$, then $\|L^s_{-n}\Omega\|^2=\tfrac{c^s}{12}(n^3-n)=0$ for $n\ge1$, so $V^s=\mathbb C\Omega$. Conversely $V^s=\mathbb C\Omega$ forces $c^s=2\|L^s_{-2}\Omega\|^2=0$. This gives item 4.

**Step 5. Reduction of the closed fields.** $K$ is the orthogonal sum of the finite-dimensional eigenspaces $\mathcal W_k=\ker(H-k)\cap\mathcal W$, so the projection $P_K$ commutes with $H$, and $P_K\mathcal E\subset\mathcal E_K:=\mathcal E\cap K$. Band partial sums $\mathbf 1_{[0,n]}(H)\xi$ of $\xi\in\mathcal E_K$ lie in $\bigoplus_{k\le n}\mathcal W_k$ and converge in every graph norm of $(\mathbf 1+H)^r$. With (B) this gives $L^s_m\xi=\sum_kL^s_m\xi_k\in K$, since $L^s_m\mathcal W_k\subset\mathcal W_{k-m}$, and then $T^s(f)\mathcal E_K\subset\mathcal E_K$ by B3. For $x\in\mathcal E\cap K^\perp$ and $y\in\mathcal E_K$ symmetry gives $\langle y,T^s(f)x\rangle=\langle T^s(f)y,x\rangle=0$. Hence $P_KT^s(f)x=T^s(f)P_Kx$ on $\mathcal E$. Let $A$ be the self-adjoint closure from B4. Then $P_KA\subset AP_K$, so $K$ reduces $A$, and $A|_K$ is self-adjoint on $K$ with core $\mathcal E_K$, since $P_K$ maps approximating sequences from $\mathcal E$ into $\mathcal E_K$. The band cut-offs and B3 show that $\mathcal W$ is also a core. By Carpi [C, §2.4, p.10], $T_c(f)$ is essentially self-adjoint on any core for $L_0$, so $L(c^+,0)\odot L(c^-,0)=U^*\mathcal W$ is a core for $\overline{T_{c^+}(f)}\otimes\mathbf 1$. Two self-adjoint operators that agree on a common core coincide, which proves item 2.

**Step 6. Nets.** The exponentials commute with $P_K$, so the von Neumann algebra they generate on $\mathcal H$ compresses to the one generated by their restrictions. Item 2 gives $e^{i\overline{T^+(f)}}|_K=U(e^{i\overline{T_{c^+}(f)}}\otimes\mathbf 1)U^*$. Carpi's definition (28) [C, p.10] of $\mathcal A_{\mathrm{Vir},c}(I)$ is exactly the algebra generated by these exponentials, and $(M\otimes\mathbf 1)\vee(\mathbf 1\otimes N)=M\mathbin{\bar\otimes}N$. CKLW [CKLW, §3.3, p.22] record that $\mathcal A_{\mathrm{Vir},c}$ is an irreducible conformal net, diffeomorphism-covariant through the Goodman–Wallach integration, and [CKLW, Ex. 8.4, p.62] identify it with the net of the vertex operator algebra $L(c,0)$. $\square$

*Consequence.* Unitarity of $L(c^s,0)$ restricts $c^s$ to $\{0\}\cup\mathcal D\cup[1,\infty)$, where $\mathcal D=\{1-6/((m+2)(m+3)):m\ge1\}$ is the discrete series recorded in [C, eq. (22), p.9].

## 3. Localisation in an OAR realisation (R13)

**Additional hypotheses.** Site $j$ sits at angle $\theta j$, $\theta=2\pi/N$, and $\mathfrak A_N(D)$ is the algebra of sites $D$.

- **(O1) Intertwining.** There are unital $*$-homomorphisms $\rho_N=\pi_\infty\circ\alpha^N_\infty$ of the lattice algebras into $B(\mathcal H)$ with $\rho_N(T)J_N=J_NT$.
- **(O2) Localisation.** There are von Neumann algebras $\mathcal M(I)$ on $\mathcal H$ for open arcs $I$, with $\rho_N(\mathfrak A_N(D))\subset\mathcal M(I)$ whenever the arc of $D$ lies in $I$. It suffices that this hold for all large $N$ for sets in a fixed compact subarc, allowing a collar of vanishing width.
- **(U) Uniform modes.** For each $\xi\in\mathcal E$ there are $C_\xi$ and $b_\xi$ with $\|L^s_{m,N}\Lambda_N\xi\|\le C_\xi(1+|m|)^{b_\xi}$ for all $m\in\mathbb Z$ and all large $N$.

**Proposition R13.** Assume R8 or R9, together with (O1), (O2), (U). Let $f$ be real and smooth with $\operatorname{supp}f\subset I$, and let $t$ be real. Then $\rho_N(e^{itT^s_N(f)})\to e^{it\overline{T^s(f)}}$ strongly, where $T^s_N(f)=\sum_m\hat f_mL^s_{m,N}$. Hence $e^{it\overline{T^+(f)}}\in\mathcal M(I)$ and $e^{it\overline{T^-(f)}}\in\mathcal M(rI)$, with $r(\theta)=-\theta$.

*Proof.* (a) *Lattice smearing.* At fixed $N$, $\|L^s_{m,N}\|$ is bounded in $m$, so the sum converges in norm. Exchanging sums and using $\sum_m\hat f_m\omega^{smj}=f(s\theta j)$ gives
$$T^s_N(f)=\sum_jf(s\theta j)\,\ell^s_{j,N}+\hat f_0a^s_N .$$
Each $\ell^s_{j,N}=\tfrac\kappa2(h_j-sq_j)$ is self-adjoint and acts on sites $j,j+1,j+2$. So $T^s_N(f)$ is a self-adjoint element of $\mathfrak A_N(D_N)$, where $D_N$ lies within $3\theta$ of $s\operatorname{supp}f$.

(b) *Convergence on lifts.* Split the sum at $|m|=M$. The tail is at most $\sum_{|m|>M}|\hat f_m|C_\xi(1+|m|)^{b_\xi}$ on the lattice, by (U), and is bounded likewise by B3 in the continuum. Both tails are uniform in $N$ and small for large $M$. The finitely many remaining terms converge by the one-mode limit in §1. So $J_NT^s_N(f)\Lambda_N\xi\to T^s(f)\xi$.

(c) *Resolvents.* Put $X_N=\rho_N(T^s_N(f))$ and $\xi_N=J_N\Lambda_N\xi$. By (O1), $X_N\xi_N=J_NT^s_N(f)\Lambda_N\xi\to T^s(f)\xi$. For $z\notin\mathbb R$ and $\eta=(T^s(f)-z)\xi$,
$$(X_N-z)^{-1}\eta-(\overline{T^s(f)}-z)^{-1}\eta=(X_N-z)^{-1}\big[(T^s(f)-z)\xi-(X_N-z)\xi_N\big]+\xi_N-\xi\to0,$$
because the resolvent is bounded by $|\operatorname{Im}z|^{-1}$. By B4, $\mathcal E$ is a core, so these $\eta$ are dense, and the uniform bound extends the convergence to all of $\mathcal H$. Strong resolvent convergence gives strong convergence of $e^{itX_N}=\rho_N(e^{itT^s_N(f)})$ by Trotter's theorem.

(d) *Localisation.* For large $N$ the arc of $D_N$ lies in $I$ for $s=+$ and in $rI$ for $s=-$, so (O2) puts $\rho_N(e^{itT^s_N(f)})$ in that algebra. Von Neumann algebras are strongly closed. $\square$

**Remarks.**

- *Compressed route.* The same computation with $J_N^*J_N=\mathbf 1$ gives $J_Ne^{itT_N}J_N^*\to e^{it\overline T}$. With (O1), $\rho_N(e^{itT_N})=J_Ne^{itT_N}J_N^*+\rho_N(e^{itT_N})(\mathbf 1-J_NJ_N^*)$, and $J_NJ_N^*\to\mathbf 1$ strongly is automatic, since $\|(\mathbf 1-J_NJ_N^*)\xi\|\le\|\xi-J_N\Lambda_N\xi\|$ on the dense set $\mathcal E$. Compression alone does not suffice. $J_NXJ_N^*$ need not lie in any $\mathcal M(I)$, and without (O1) nothing identifies the limit with a represented local element.
- *Why one-mode convergence is not enough.* Each $L^s_{m,N}$ is a sum over all sites. A fixed trigonometric polynomial vanishing on an open arc must vanish identically. Locality needs the full Fourier sum, uniformly in $N$, and B3 controls only the continuum tail. For $m\ne0$, $\|L^s_{m,N}\|\le N^2(C+2C^2)/(4\pi)$. Since $\|\Lambda_N\xi\|$ is bounded, (U) is therefore automatic for $|m|\ge\varepsilon N$ with $b=2$. Its content is a uniform bound in the window $0<|m|<\varepsilon N$.
- *A consequence on $\mathcal H$.* If the $\mathcal M(I)$ are local, then stress exponentials with disjoint localisations commute on all of $\mathcal H$. [R11](integration.md) independently gives strong commutation between opposite chiralities for all supports. The point here is membership in the ambient local algebras.

## 4. Scope

Assume R8 or R9 and a unit vector of zero total energy. On the cyclic subspace $K$, the resulting vacuum stress net is exactly the product of two Virasoro nets with the same central charge. Its invariant vacuum line is unique in $K$. With (O1), (O2) and (U) the represented stress algebras on $\mathcal H$ belong to the indicated scaling-limit algebras. Passing to $K$ identifies the stress net, even though $K$ need not reduce the ambient algebras.

The hypotheses have yet to be verified on a lattice model. They do not select a vacuum, a value of $c$, a primary field or a sector. On $\mathcal H$ the action of [R11](integration.md) is projective on the universal covers. Descent, vacuum uniqueness on the whole space, covariance of $\mathcal M$, equality with the stress algebras, Haag duality, the time-slice axiom and modular invariance remain separate questions.

**Half-$E_8$ comparator.** If both chiralities attain the value $c=8$ of [H7](half-e8-channel.md) and a vacuum exists, then $K\cong\mathcal H(8,0)\otimes\mathcal H(8,0)$ and $\|L^s_{-2}\Omega\|^2=4$. The net $\mathcal A_{\mathrm{Vir},8}$ has infinite $\mu$-index [CKLW, §3.3, p.22], so it is not completely rational and does not carry the modular data of the double. The comparator contains weight-one $\mathfrak{su}(2)$ and $\mathfrak f_4$ currents, whereas $L(8,0)$ has no nonzero vector at weight one. Thus recovering even the vacuum representation of that extension requires additional fields. Intrinsic modular data fix $c$ only modulo $8$, and the value $c=8$ alone cannot identify the double.

## References

- [C] S. Carpi, [On the representation theory of Virasoro nets](https://arxiv.org/pdf/math/0306425#page=10), Commun. Math. Phys. 244 (2004). §2.4, eq. (22) and p.9 for the allowed values, p.10 for essential self-adjointness on any core for $L_0$ (via Buchholz–Schulz-Mirbach), definition (28), and Goodman–Wallach integration (29)–(30).
- [CKLW] S. Carpi, Y. Kawahigashi, R. Longo, M. Weiner, [From vertex operator algebras to conformal nets and back](https://arxiv.org/pdf/1503.01260v4#page=22), Mem. AMS (2018). §3.3, p.22 for the Virasoro nets and their $\mu$-index, (36), p.20 for tensor products and Ex. 8.4, p.62.
- [R10](chiral-energy.md) B3, B4. [R8](bridge.md) items 1 and 4, Step 1. [R9](two-bounds.md) §3. [E1](energy.md) Step 6.
