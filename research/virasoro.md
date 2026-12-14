# Virasoro relations from Möbius Ward identities and locality

*14 December 2026. [Independent review and scope](reviews/virasoro.md).*

**Question.** Lattice modes on a circle converge one mode at a time. Suppose that the three Möbius generators act correctly on every limiting mode. Do locality and a uniform norm bound force the full Virasoro relations with a scalar central charge?

For the continuum context, see the Lüscher–Mack commutator theorem as stated by [Kukhtina and Rehren, Theorem 2.1](https://arxiv.org/pdf/1105.2963#page=3). Here we derive the bound on the degree from finite-range lattice densities. The proof does not invoke that continuum theorem.

## 1. Setting

Fix $R\ge1$ and $C>0$. For each $N>2R$ there is a Hilbert space $\mathcal H_N$ and, for $s=\pm$ and $j\in\mathbb Z/N$, operators $\ell^s_{j,N}$ with the following property. Inner products are linear in the second slot.

- **(L) Locality.** Each $\ell^s_{j,N}$ is bounded and self-adjoint with $\|\ell^s_{j,N}\|\le CN$. There are local observables on $\mathcal H_N$ supported on arcs of sites. The operator $\ell^s_{j,N}$ commutes with every observable supported outside the $R$-neighbourhood of $j$, and $[\ell^s_{j,N},\ell^{s'}_{l,N}]=0$ whenever the cyclic distance $|j-l|$ exceeds $R$, for all signs.

Put $\omega=e^{2\pi i/N}$ and
$$L^s_{m,N}=\sum_{j\in\mathbb Z/N}\omega^{smj}\,\ell^s_{j,N}+\delta_{m,0}\,a^s_N,\qquad a^s_N\in\mathbb R .$$
The scalar $a^s_N$ drops out of every commutator. Self-adjointness gives $(L^s_{m,N})^*=L^s_{-m,N}$.

- **(V) Common lifts and one-mode convergence.** There are isometries $J_N\colon\mathcal H_N\to\mathcal H$, a dense subspace $\mathcal D\subset\mathcal H$ and linear maps $\Lambda_N\colon\mathcal D\to\mathcal H_N$ with $\|J_N\Lambda_N\xi-\xi\|\to0$ for every $\xi\in\mathcal D$. For every $s$ and every $m\in\mathbb Z$ there is a linear map $L^s_m\colon\mathcal D\to\mathcal D$ with $\|J_NL^s_{m,N}\Lambda_N\xi-L^s_m\xi\|\to0$ for every $\xi\in\mathcal D$. The lifts $\Lambda_N$ serve all $s$ and $m$ at once. No closability, core property or adjoint relation is assumed. The adjoint relation is derived in Step 1.
- **(O) Coarse observables.** There is a set $\mathcal A$ of bounded operators on $\mathcal H$ with $\mathcal A'=\mathbb C\mathbf 1$. Each $A\in\mathcal A$ is the strong-$*$ limit of $J_NA_NJ_N^*$, where $A_N$ is a local observable with $\sup_N\|A_N\|<\infty$, eventually supported in the sites $\{j: j/N\in I\}$ of a proper closed arc $I$ of the unit circle.
- **(W) Möbius Ward identities.** On $\mathcal D$, for $i\in\{0,\pm1\}$, every $n\in\mathbb Z$ and both signs,
$$[L^s_i,L^s_n]=(i-n)L^s_{i+n},\qquad [L^s_i,L^{-s}_n]=0 .$$

The identities (W) are required against **all** modes $n$. The $\mathfrak{sl}_2$ relations among $L_0,L_{\pm1}$ alone do not suffice for Step 3. No Virasoro relation beyond (W) is assumed, and strong convergence of products of lattice modes is not assumed.

## 2. Results

**R1.** Under (L), (V), (O) and (W) there are real numbers $c^\pm$ such that on $\mathcal D$
$$[L^s_m,L^s_n]=(m-n)L^s_{m+n}+\frac{c^s}{12}(m^3-m)\delta_{m+n,0},\qquad [L^+_m,L^-_n]=0 .$$
If $\Omega\in\mathcal D$ is a unit vector with $L^s_0\Omega=L^s_2\Omega=0$, then $c^s=2\|L^s_{-2}\Omega\|^2\ge0$.

**R1$'$ (central-charge diagnostic).** Assume the hypotheses of R1 and put $h^s_{j,N}=2\pi\ell^s_{j,N}/N$. Let $\xi\in\mathcal D$ be a unit vector and let $\xi_N=\Lambda_N\xi/\|\Lambda_N\xi\|$ be the normalised lifts. Then
$$c^s=2\lim_{N\to\infty}\langle\xi_N,C^s_N(1)\xi_N\rangle=-8\pi i\,s\,\lim_{N\to\infty}\sum_{r=1}^R r^3\,\frac1N\sum_{l\in\mathbb Z/N}\langle\xi_N,[h^s_{l+r,N},h^s_{l,N}]\xi_N\rangle ,$$
with $C^s_N$ as in Step 4. The limit exists and is independent of $\xi$. The statement is an implication. Convergence of the right-hand side alone implies none of (V), (O), (W) and does not test them.

## 3. Proof of R1

Operator identities on $\mathcal D$ follow from identities of forms on $\mathcal D\times\mathcal D$, since every operator in sight maps $\mathcal D$ into $\mathcal D$ and $\mathcal D$ is dense. Write $\eta_N=\Lambda_N\eta$ and $\xi_N=\Lambda_N\xi$. Since $J_N$ is isometric, $\|\xi_N\|=\|J_N\xi_N\|\to\|\xi\|$, so the lifts are bounded.

**Step 1. Limits as forms.** For $\eta,\xi\in\mathcal D$ the isometry of $J_N$ gives $\langle\eta_N,L^s_{m,N}\xi_N\rangle=\langle J_N\eta_N,J_NL^s_{m,N}\xi_N\rangle\to\langle\eta,L^s_m\xi\rangle$. Applying this to $\langle L^s_{-m,N}\eta_N,\xi_N\rangle$, which has the same value, gives the adjoint relation $\langle L^s_{-m}\eta,\xi\rangle=\langle\eta,L^s_m\xi\rangle$. Hence, using the adjoint relation once more on $L^{s'}_n\xi\in\mathcal D$,
$$\langle\eta_N,[L^s_{m,N},L^{s'}_{n,N}]\xi_N\rangle=\langle L^s_{-m,N}\eta_N,L^{s'}_{n,N}\xi_N\rangle-\langle L^{s'}_{-n,N}\eta_N,L^s_{m,N}\xi_N\rangle\to\langle\eta,[L^s_m,L^{s'}_n]\xi\rangle .$$
Only single modes applied to vectors are used. Linearity of the lifts makes each $L^s_m$ linear.

**Step 2. Fourth differences.** Write $\Delta$ for the forward difference in $m$, fix $k\in\mathbb Z$ and put $\phi_{jl}=\omega^{s(j-l)}$. The same-chirality commutator $[L^s_{m,N},L^s_{k-m,N}]$ and the mixed commutator $[L^s_{m,N},L^{-s}_{m-k,N}]$ have the form
$$\sum_{j,l}\phi_{jl}^{\,m}\,\omega^{skl}\,[\ell^s_{j,N},\ell^{s'}_{l,N}],\qquad s'=s\ \text{and}\ s'=-s\ \text{respectively},$$
because the phases are $\omega^{smj+s(k-m)l}$ and $\omega^{smj-s(m-k)l}$, both equal to $\phi_{jl}^{\,m}\omega^{skl}$. A forward difference multiplies the $(j,l)$ term by $\phi_{jl}-1$, so for $p\ge1$
$$\Delta^p_m\sum_{j,l}\phi_{jl}^{\,m}\,\omega^{skl}[\ell^s_{j,N},\ell^{s'}_{l,N}]=\sum_{j,l}\phi_{jl}^{\,m}\,\omega^{skl}(\phi_{jl}-1)^p[\ell^s_{j,N},\ell^{s'}_{l,N}] .$$
The diagonal terms $j=l$ carry the factor $(\phi_{jl}-1)^p=0$. Only the at most $2RN$ ordered pairs with $1\le|j-l|\le R$ contribute, because $N>2R$. For these $|\phi_{jl}-1|=2|\sin(\pi(j-l)/N)|\le2\pi R/N$ and $\|[\ell^s_{j,N},\ell^{s'}_{l,N}]\|\le2C^2N^2$. Hence every sum $\sum_{j,l}u_{jl}(\phi_{jl}-1)^p[\ell^s_{j,N},\ell^{s'}_{l,N}]$ with scalars $|u_{jl}|\le1$ has norm at most
$$2RN\cdot2C^2N^2\Big(\frac{2\pi R}N\Big)^p=4RC^2N^3\Big(\frac{2\pi R}N\Big)^p .$$
For $p=4$ this is $4RC^2(2\pi R)^4/N=O(1/N)$. Fix $\eta,\xi\in\mathcal D$ and put $F_N(m)=\langle\eta_N,[L^s_{m,N},L^s_{k-m,N}]\xi_N\rangle$. By Step 1, $F_N(m)\to F(m)=\langle\eta,[L^s_m,L^s_{k-m}]\xi\rangle$ for each $m$. The fourth difference $\Delta^4F_N(m)$ is a finite combination of values and tends to $\Delta^4F(m)$, while it is bounded by $O(1/N)\|\eta_N\|\|\xi_N\|\to0$. So $\Delta^4F=0$ on $\mathbb Z$. Since $m\mapsto(2m-k)\langle\eta,L^s_k\xi\rangle$ is linear, the form
$$D_k(m)=[L^s_m,L^s_{k-m}]-(2m-k)L^s_k$$
has vanishing fourth difference in $m$. For each pair $\eta,\xi$ the number $D_k(m)(\eta,\xi)$ is therefore a polynomial of degree at most three in $m\in\mathbb Z$, and its coefficients are sesquilinear forms on $\mathcal D$.

**Step 3. Roots.** By (W) with $i=m\in\{0,\pm1\}$, $D_k(m)=0$ for $m\in\{0,\pm1\}$. By (W) with $i=k-m\in\{0,\pm1\}$ and antisymmetry, $[L_m,L_{k-m}]=(m-i)L_k=(2m-k)L_k$, so $D_k(m)=0$ for $m\in\{k,k\pm1\}$. For $k\ne0$ the two three-element sets differ, so there are at least four distinct roots and $D_k\equiv0$. For $k=0$ the cubic vanishes at $0,\pm1$, so it is divisible by $m^3-m$ and $D_0(m)=(m^3-m)B^s$ for a sesquilinear form $B^s$ on $\mathcal D$. The constant $B^s$ may vanish.

**Step 4. $B$ as a local average.** Since $\Delta^3(m^3-m)|_{m=0}=6$ and $\Delta^3$ kills linear terms, the third difference at $m=0$ of $[L^s_m,L^s_{k-m}]$ is $6B^s\delta_{k,0}$. For continuous $g$ on $\mathbb R/\mathbb Z$ put
$$C^s_N(g)=\sum_{j,l}g(l/N)(\omega^{s(j-l)}-1)^3[\ell^s_{j,N},\ell^s_{l,N}],\qquad T_N(g)=J_NC^s_N(g)J_N^* .$$
With $g_k(x)=e^{2\pi iskx}$, $C^s_N(g_k)$ is the lattice third difference of Step 2 at $m=0$. The estimate of Step 2 with $p=3$ gives $\|C^s_N(g)\|\le K\|g\|_\infty$ with $K=4RC^2(2\pi R)^3$, independent of $N$. For $\eta,\xi\in\mathcal D$ one has $\|J_N^*\eta-\eta_N\|=\|J_N^*(\eta-J_N\eta_N)\|\to0$, using $J_N^*J_N=\mathbf 1$, so
$$\langle\eta,T_N(g)\xi\rangle-\langle\eta_N,C^s_N(g)\xi_N\rangle\to0$$
by the uniform bound. By Step 1, $\langle\eta,T_N(g_k)\xi\rangle\to6B^s(\eta,\xi)\int g_k$. Taking $k=0$ gives $|B^s(\eta,\xi)|\le\tfrac K6\|\eta\|\|\xi\|$, so $B^s$ extends to a bounded operator. Linearity in $g$ gives $T_N(g)\to6B^s\int g$ weakly on $\mathcal D\times\mathcal D$ for trigonometric polynomials. By Fejér approximation, $\|T_N(g)-T_N(g')\|\le K\|g-g'\|_\infty$ and density of $\mathcal D$, the convergence $T_N(g)\to6B^s\int g$ holds in the weak operator topology for every continuous $g$.

**Step 5. $B$ is scalar.** Take $A\in\mathcal A$ with approximants $A_N$ supported over an arc $I$. Choose a continuous $g\ge0$ with $\int g=1$ supported at positive distance $\delta$ from $I$. A term of $C^s_N(g)$ with $g(l/N)\ne0$ and $|j-l|\le R$ has both $\ell^s_{j,N}$ and $\ell^s_{l,N}$ supported at distance at least $\delta-2R/N$ from $I$. For large $N$ both commute with $A_N$ by (L), hence so does their commutator and $[C^s_N(g),A_N]=0$. Put $\hat A_N=J_NA_NJ_N^*$. As $J_N^*J_N=\mathbf 1$, this reads $T_N(g)\hat A_N=\hat A_NT_N(g)$. Now
$$\langle\eta,T_N\hat A_N\xi\rangle\to6\langle\eta,B^sA\xi\rangle,\qquad\langle\hat A_N^*\eta,T_N\xi\rangle\to6\langle A^*\eta,B^s\xi\rangle .$$
For the first, write $\hat A_N\xi=A\xi+(\hat A_N-A)\xi$ and use $\|T_N\|\le K\|g\|_\infty$ together with norm convergence of $\hat A_N\xi$. The second uses strong-$*$ convergence on the left factor. So $B^sA=AB^s$ for each $A\in\mathcal A$, and $B^s=b^s\mathbf 1$ by (O). The form $[L^s_m,L^s_{-m}]-2mL^s_0$ is Hermitian on $\mathcal D$, since $\langle\eta,L_mL_{-m}\xi\rangle=\langle L_{-m}\eta,L_{-m}\xi\rangle$ and $L^s_0$ is symmetric by the adjoint relation. Taking $m=2$ shows $B^s$ is Hermitian, so $b^s$ is real. Put $c^s=12b^s$. Together with Step 3 this gives $[L^s_m,L^s_n]=(m-n)L^s_{m+n}+\frac{c^s}{12}(m^3-m)\delta_{m+n,0}$ on $\mathcal D$.

**Step 6. Opposite chiralities.** Fix $k$ and put $G_k(m)=[L^+_m,L^-_{m-k}]$. By Step 2 the form $G_k(m)(\eta,\xi)$ is a polynomial $\sum_{p=0}^3m^pE_p(\eta,\xi)$ in $m\in\mathbb Z$, with sesquilinear forms $E_p$ on $\mathcal D$. Jacobi holds on the invariant domain $\mathcal D$, so by (W) with $i=0$
$$[L^+_0,[L^+_m,L^-_{m-k}]]=[[L^+_0,L^+_m],L^-_{m-k}]+[L^+_m,[L^+_0,L^-_{m-k}]]=-m\,[L^+_m,L^-_{m-k}] .$$
For a form $E$ write $(\mathrm{ad}E)(\eta,\xi)=E(L^+_0\eta,\xi)-E(\eta,L^+_0\xi)$, which uses $L^+_0\mathcal D\subset\mathcal D$ and the adjoint relation. The display says $\sum_pm^p\,\mathrm{ad}E_p=-\sum_pm^{p+1}E_p$ for all $m\in\mathbb Z$. Comparing coefficients of $m^4,m^3,m^2,m^1$ gives in turn $E_3=0$, then $E_2=-\mathrm{ad}E_3=0$, then $E_1=-\mathrm{ad}E_2=0$, then $E_0=-\mathrm{ad}E_1=0$. So $G_k\equiv0$ for every $k$, with no separate case for $k=0$. As $k$ is arbitrary, $[L^+_m,L^-_n]=0$ on $\mathcal D$ for all $m,n$. Only $i=0$ of (W) was used here, and any finite degree would do.

**Step 7. Central charge.** With $\Omega$ as in R1, $L^s_{-2}\Omega\in\mathcal D$ and the adjoint relation give
$$\|L^s_{-2}\Omega\|^2=\langle\Omega,L^s_2L^s_{-2}\Omega\rangle=\langle\Omega,[L^s_2,L^s_{-2}]\Omega\rangle=4\langle\Omega,L^s_0\Omega\rangle+\tfrac{c^s}{12}(8-2)=\tfrac{c^s}{2},$$
because $L^s_2\Omega=0$ and $L^s_0\Omega=0$. In particular $c^s\ge0$. $\square$

## 4. Proof of R1$'$

Let $\xi\in\mathcal D$ be a unit vector. Dividing $\xi_N=\Lambda_N\xi$ by $\|\Lambda_N\xi\|\to1$ preserves every convergence in (V), so assume $\|\xi_N\|=1$. Steps 4 and 5 give $\langle\xi_N,C^s_N(1)\xi_N\rangle\to6b^s\langle\xi,\xi\rangle=c^s/2$ for every such $\xi$, which is the first equality of R1$'$.

For the second, set $d=j-l$ with $1\le|d|\le R$ and $\theta=2\pi|d|/N$. Since $|e^{i\theta}-1|\le\theta$ and $|e^{i\theta}-1-i\theta|\le\theta^2/2$, one has $|(\omega^{sd}-1)^3-(2\pi isd/N)^3|\le3\theta^2\cdot\theta^2/2=\tfrac32\theta^4$. The replacement changes $C^s_N(1)$ by at most $2RN\cdot\tfrac32(2\pi R/N)^4\cdot2C^2N^2=6RC^2(2\pi R)^4/N$ in norm. For the replaced sum use $(2\pi isd/N)^3=-is(2\pi)^3d^3/N^3$ and $[\ell_j,\ell_l]=\frac{N^2}{4\pi^2}[h_j,h_l]$. The term with $d=r$ then has coefficient $-2\pi is\,r^3/N$ times $[h_{l+r},h_l]$. The term with $d=-r$ has coefficient $+2\pi is\,r^3/N$ times $[h_{l-r},h_l]$, and the shift $l\to l+r$ turns $\sum_l[h_{l-r},h_l]$ into $-\sum_l[h_{l+r},h_l]$. The two contributions are equal, so
$$C^s_N(1)=-4\pi i\,s\sum_{r=1}^Rr^3\,\frac1N\sum_l[h^s_{l+r,N},h^s_{l,N}]+O(1/N),$$
and $c^s=2\lim\langle C^s_N(1)\rangle$ gives the stated factor $-8\pi i\,s$. Each $\langle[h,h']\rangle$ is purely imaginary, so the right-hand side is real. $\square$

*Scope.* Independence of $\xi\in\mathcal D$ is a necessary consequence and so a consistency test in any concrete model. It is not a sufficient condition. The proof gives $b^s\in\mathbb R$ and nothing about its sign beyond Step 7.

## 5. Half-$E_8$ as a boundedness example

This section exhibits data of the shape (L) on a closed chain. It uses no braiding and no half-braiding. It does not claim a physical model, criticality, (V), (O) or (W), and no category model has been tested against them.

**Site and unit projection.** Let $\mathcal C$ be half-$E_8$ with $X=1\oplus x\oplus y\oplus t$ as in [half-e8.md](half-e8.md). All simples are self-dual (H1) and $\mathrm{End}_{\mathcal C}(X^{\otimes2})\cong M_4\oplus M_9\oplus M_{14}\oplus M_6$ (H9(3)), with $\dim\mathrm{Hom}(1,X\otimes X)=4$, one dimension for each channel $a\otimes a\to1$ with $a\in\{1,x,y,t\}$. Fix a unit vector $v\in\mathrm{Hom}(1,X\otimes X)$, so $v^*v=\mathbf 1_1$, and put $p=vv^*$. This is a minimal projection of the summand $M_4$. The four channel weights of $v$ are free. The cup $d_X^{-1/2}\,\mathrm{coev}_X$ is one choice, with squared weights $d_a/d_X$ on the four channels, and no equality of the channels is used.

**Closed chain.** For $N\ge3$ let
$$\mathcal H_N=\bigoplus_{a\in\mathrm{Irr}(\mathcal C)^{\mathbb Z/N}}\ \bigotimes_{j\in\mathbb Z/N}\mathrm{Hom}(a_{j+1},a_j\otimes X),$$
with $\langle f,g\rangle\mathbf 1_b=f^*g$ on $\mathrm{Hom}(b,a\otimes X)$. The seam is the pair $(a_{N-1},a_0)$ and is not special, since all indices are cyclic.

**Unitary factorisation.** For simple $a,c$ the map
$$\Phi\colon\bigoplus_b\mathrm{Hom}(b,a\otimes X)\otimes\mathrm{Hom}(c,b\otimes X)\to\mathrm{Hom}(c,a\otimes X\otimes X),\qquad f\otimes g\mapsto(f\otimes1_X)g,$$
is unitary for the inner products $F^*G=\langle F,G\rangle\mathbf 1_c$. It is isometric because $((f\otimes1)g)^*((f'\otimes1)g')=g^*(f^*f'\otimes1_X)g'$, and $f^*f'\in\mathrm{Hom}(b',b)$ vanishes for $b\ne b'$ simple and is a scalar for $b=b'$. It is onto because $\sum_{b,i}u_{b,i}u_{b,i}^*=1_{a\otimes X}$ for orthonormal bases $u_{b,i}$ of $\mathrm{Hom}(b,a\otimes X)$.

**Two-site operators.** For $T\in\mathrm{End}_{\mathcal C}(X\otimes X)$ and $j\in\mathbb Z/N$ let $T_j$ act on the summand with fixed outer labels $a_j,a_{j+2}$ and all other factors, through $\Phi$, by $F\mapsto(1_{a_j}\otimes T)F$ on $\mathrm{Hom}(a_{j+2},a_j\otimes X\otimes X)$. It changes only the middle label $a_{j+1}$ and the two vertex spaces at sites $j,j+1$. The map $T\mapsto T_j$ is a unital $*$-homomorphism, since $((1\otimes T)F)^*G=F^*(1\otimes T^*)G$, so $\|T_j\|\le\|T\|$ and $p_j$ is an orthogonal projection.

**Locality, including across the seam.** For an arc $S$ of $n<N$ consecutive sites from $q$ to $q+n-1$, iterating $\Phi$ identifies $\bigoplus_{\text{interior labels}}$ of the vertex spaces with $\mathrm{Hom}(a_{q+n},a_q\otimes X^{\otimes n})$. Let $\mathcal A(S)$ be the operators $F\mapsto(1_{a_q}\otimes T)F$ for $T\in\mathrm{End}_{\mathcal C}(X^{\otimes n})$, extended by the identity elsewhere. An element of $\mathcal A(S)$ changes only the interior labels $a_{q+1},\dots,a_{q+n-1}$ and the vertex factors on $S$, and treats the end labels $a_q,a_{q+n}$ as parameters. For arcs $S,S'$ with no common site, the two sets of vertex factors are disjoint. The interior labels of each arc are not label positions of the other, since a label position in the interior of $S$ is adjacent only to sites of $S$. Any label position shared by the two arcs is an end label of both and is not changed. For fixed shared end labels the two operators act on different tensor factors, so they commute. This holds for adjacent arcs and for arcs that together close the cycle.

**Constants.** For real $\alpha,\beta$ and $s=\pm$ put
$$\ell^s_j=\frac N{2\pi}\Big(\alpha\,p_j+s\beta\,i[p_j,p_{j+1}]\Big)\in\mathcal A(\{j,j+1,j+2\}).$$
Each $\ell^s_j$ is self-adjoint and commutes with $\mathcal A(S)$ for every arc $S$ disjoint from the three sites. Two of them commute when $|j-l|\ge3$, so (L) holds with $R=2$ and any $N>4$. For projections $P,Q$ one has $PQ-QP=PQ(1-P)-(1-P)QP$, an off-diagonal block, and $\|PQ(1-P)\|^2=\|PQP-(PQP)^2\|\le\tfrac14$. Hence $\|i[p_j,p_{j+1}]\|\le\tfrac12$ and
$$\|\ell^s_j\|\le\frac N{2\pi}\kappa,\qquad\kappa=|\alpha|+\tfrac12|\beta| ,$$
so (L) holds with $C=\kappa/2\pi$. Summing the separations $r=1,2$ explicitly with $|\phi-1|\le2\pi r/N$ and commutator norm $2C^2N^2$ gives
$$\|\Delta^4\|\le4C^2N^3\Big(\frac{2\pi}N\Big)^4(1+2^4)=\frac{272\,\pi^2\kappa^2}{N},\qquad K=4C^2(2\pi)^3(1+2^3)=72\pi\kappa^2 .$$
An unscaled bounded density $h_j$ and its current $i[h_j,h_{j+1}]$ always fit (L) in this way. A lattice proposal whose mode coefficients depend on $m$, for instance through factors $1/m$, is not of the form $\sum_j\omega^{smj}\ell^s_j$ and is not covered.

**What the example lacks.** The values of $\alpha,\beta$, the lifts $\Lambda_N$, the convergence (V), the irreducible coarse algebra (O) and the identities (W) are all unverified for this chain. Nothing here suggests that the current combination has chiral Möbius modes.

## 6. Open

- R1 moves the burden from the full Virasoro algebra to (V) and to (W) against all modes. Verifying (W) for a categorical chain is the main open step. A lattice $\mathfrak{sl}_2$ alone would not suffice.
- (V) asks for common linear lifts on one dense invariant domain, with every fixed mode converging. The strip estimates of E1 and E2 in [energy.md](energy.md) give convergence of words in strip generators and not of Fourier modes. The link is open.
- (O) needs an irreducible coarse algebra. W8 of [local-net.md](local-net.md) gives type I local algebras in the empty Fock representation, and an interacting vacuum representation is still to be found.
- R1 gives the relations on $\mathcal D$ only. Self-adjointness, positive energy and integration to a projective representation of $\mathrm{Diff}(S^1)$ are not addressed.

## References

- [energy.md](energy.md), Propositions E1 and E2, for strip generators and their combinations.
- [half-e8.md](half-e8.md), H1 and H9(3), for the fusion ring, $d_X$ and the two-site algebra.
- [local-net.md](local-net.md), W8, for local algebras in the Fock representation.
