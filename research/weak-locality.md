# Virasoro relations from weak locality and single-mode bounds

*15 December 2026. [Referee report and scope](reviews/weak-locality.md). Opus 5.5 developed the outline of GPT-6.3 Astra and added (C). GPT-6.3 Astra reviewed the proof.*

**Question.** [R23](growing-range.md) forces the Virasoro brackets through local affiliation (N$_\Omega$), a smeared invariant domain (E) and density norms $O(N^a)$. Can affiliation, self-adjointness and the smeared domain be dropped, keeping only single-mode lattice bounds, lattice locality at range $o(N)$ and weak limits of local lattice observables?

## 1. Setting

Keep R1 §1 for $\mathcal H_N$, $J_N$, $\Lambda_N$, $\omega$, and $L^s_{m,N}=\sum_j\omega^{smj}\ell^s_{j,N}+\delta_{m,0}a^s_N$ with bounded self-adjoint $\ell^s_{j,N}$ and real $a^s_N$. No bound on $\|\ell^s_{j,N}\|$ is assumed. Write $\xi_N=\Lambda_N\xi$ and $\sigma_+x=x$, $\sigma_-x=-x$ on $\mathbb R/\mathbb Z$.

- **(L$_o$) Locality at range $o(N)$.** There are $R_N$ with $R_N/N\to0$ such that $[\ell^s_{j,N},\ell^{s'}_{l,N}]=0$ for cyclic distance $|j-l|>R_N$. Each $\ell^s_{j,N}$ commutes with every local observable supported outside the $R_N$-neighbourhood of $j$.
- **(V), (W)** as in R1. In particular $\mathcal D$ is dense and invariant under every single mode $L^s_m$. Nothing is assumed about smeared modes.
- **(B) Uniform single-mode bound.** There is $b\ge0$, independent of $\xi$, and for each $\xi\in\mathcal D$ a constant $C_\xi$ with $\|L^s_{m,N}\xi_N\|\le C_\xi(1+|m|)^b$ for all $m\in\mathbb Z$, all $N$ and both $s$.
- **(P) Vacuum and energy** as in R23. $\langle\xi,H\xi\rangle\ge0$ on $\mathcal D$ for $H=L^+_0+L^-_0$, a unit $\Omega\in\mathcal D$ has $L^s_i\Omega=0$ for $i\ge-1$, and $\ker H\cap\mathcal D=\mathbb C\Omega$.
- **(Y) Weak local observables.** There is $\varepsilon_0>0$ such that for every closed arc $K$ of length less than $\varepsilon_0$ there is an arc $J$ at positive distance from $K$ and a set $\mathcal Y(J)$ of bounded operators with these properties. Each $Y\in\mathcal Y(J)$ is the weak operator limit of $J_NY_NJ_N^*$ for a sequence of lattice observables $Y_N$ supported in the sites $\{j:j/N\in J\}$, and $\{Y\Omega:Y\in\mathcal Y(J)\}$ is total. No product, adjoint or algebra structure on $\mathcal Y(J)$ is assumed.
- **(C) Closure domains.** For real smooth $u,v$ supported in an arc of length less than $\varepsilon_0$, $L^s(u)\mathcal D\subset\operatorname{Dom}\overline{L^s(v)}$. Here $L^s(f)\xi=\sum_m\hat f_mL^s_m\xi$ and the bar is the closure of $L^s(v)|_{\mathcal D}$.

By (V) and lower semicontinuity of the norm, $\|L^s_m\xi\|\le C_\xi(1+|m|)^b$. So $L^s(f)\xi$ converges absolutely in $\mathcal H$ for smooth $f$, although it need not lie in $\mathcal D$. For real $f$ the adjoint relation of R1 Step 1 makes $L^s(f)|_{\mathcal D}$ symmetric, hence closable.

(C) follows from a per-vector product bound $\|L^s_mL^s_n\xi\|\le C'_\xi(1+|m|+|n|)^{b'_\xi}$ on $\mathcal D$, by truncating the inner mode on the vector (§4). That bound in turn follows from an energy bound $\|L^s_m\xi\|\le C(1+|m|)^b\|(\mathbf 1+H)^q\xi\|$ on $\mathcal D$, because $[H,L^s_n]=-nL^s_n$ by Step 2 below.

## 2. Result

**R24.** Assume (L$_o$), (V), (W), (B), (P), (Y) and (C). Then there are real $c^\pm\ge0$ such that on $\mathcal D$
$$[L^s_m,L^s_n]=(m-n)L^s_{m+n}+\frac{c^s}{12}(m^3-m)\delta_{m+n,0},\qquad[L^+_m,L^-_n]=0,\qquad c^s=2\|L^s_{-2}\Omega\|^2 .$$

The proof needs no affiliation, essential self-adjointness, smeared invariant domain, uniform density norm or prior Virasoro relations. The degree bound of Step 1 depends only on $b$.

## 3. Proof

Fix signs. Forms on $\mathcal D\times\mathcal D$ determine operators on $\mathcal D$ as in R1.

**Step 1. Finite degree.** Fix $\eta,\xi\in\mathcal D$ and signs $s,s'$. Put
$$K_N(m,n)=\langle\eta_N,[L^s_{m,N},L^{s'}_{n,N}]\xi_N\rangle=\sum_{j,l}\omega^{smj+s'nl}\kappa_N(j,l),\qquad\kappa_N(j,l)=\langle\eta_N,[\ell^s_{j,N},\ell^{s'}_{l,N}]\xi_N\rangle .$$
Since $(L^s_{m,N})^*=L^s_{-m,N}$, (B) gives $|K_N(m,n)|\le2C_\eta C_\xi(1+|m|)^b(1+|n|)^b$ uniformly in $N$. By R1 Step 1, $K_N(m,n)\to K(m,n)=\langle\eta,[L^s_m,L^{s'}_n]\xi\rangle$, which obeys the same bound.

Let $T_N$ be the measure $\sum_{j,l}\kappa_N(j,l)\,\delta_{(j/N,l/N)}$ on the torus $\mathbb T^2$. For smooth $\varphi=\sum\hat\varphi_{\mu\nu}e^{2\pi i(\mu x+\nu y)}$ one has $T_N(\varphi)=\sum_{\mu,\nu}\hat\varphi_{\mu\nu}K_N(s\mu,s'\nu)$. By dominated convergence $T_N(\varphi)\to T(\varphi):=\sum\hat\varphi_{\mu\nu}K(s\mu,s'\nu)$. If $\varphi=0$ where $|x-y|<\delta$, then $T_N(\varphi)=0$ once $R_N/N<\delta$, because $\kappa_N(j,l)=0$ for $|j-l|>R_N$. So $\operatorname{supp}T$ lies in the diagonal. The reflected coordinate of the minus chirality enters only through the Fourier indices $s\mu,s'\nu$.

Put $k=\lfloor b\rfloor+2$ and $p=2k$. For smooth $g$ on $\mathbb T^2$, integration by parts gives $|\hat g_{\mu\nu}|\le|2\pi\mu|^{-\alpha_1}|2\pi\nu|^{-\alpha_2}\|\partial_x^{\alpha_1}\partial_y^{\alpha_2}g\|_{L^1}$. Choosing $\alpha_i\in\{0,k\}$ according to whether the index vanishes, and using $k>b+1$,
$$|T(g)|\le C_b\,C_\eta C_\xi\sum_{\alpha_1,\alpha_2\in\{0,k\}}\|\partial_x^{\alpha_1}\partial_y^{\alpha_2}g\|_{L^1}. \tag{3.1}$$
Let $F(u)=(e^{2\pi iu}-1)^p$, so $|F^{(i)}(u)|\le C|u|^{p-i}$ for $|u|\le\tfrac12$ and $i\le p$. Let $\chi_\varepsilon(u)=\chi(u/\varepsilon)$ with $\chi=1$ on $[-1,1]$ and $\chi=0$ off $[-2,2]$. For smooth $\varphi$ put $\psi=F(x-y)\varphi$. Then $(1-\chi_\varepsilon(x-y))\psi$ vanishes where $|x-y|<\varepsilon$, so $T(\psi)=T(\chi_\varepsilon(x-y)\psi)$. By Leibniz, every derivative of order $|\alpha|\le2k$ of $\chi_\varepsilon(x-y)\psi$ is $O(\varepsilon^{p-|\alpha|})$ on a strip of area $4\varepsilon$ and vanishes off it. By (3.1), $|T(\psi)|=O(\varepsilon^{p-2k+1})=O(\varepsilon)$. Hence $F(x-y)T=0$.

Expanding $F$, the Fourier coefficients of $F(x-y)T$ are $\sum_{r=0}^p\binom pr(-1)^{p-r}K(s(\mu+r),s'(\nu-r))$. For $s'=s$ these are $p$-th differences of $K(m,n)$ along $m+n=\text{const}$. For $s'=-s$ they are $p$-th differences along $m-n=\text{const}$. Since $\eta,\xi$ were arbitrary and $p$ does not depend on them,
$$F_k(m)=[L^s_m,L^s_{k-m}],\qquad G_k(m)=[L^+_m,L^-_{m-k}]$$
are polynomials in $m$ of degree at most $d_0=p-1=2\lfloor b\rfloor+3$. Their coefficients $E_q(k)$ are fixed Lagrange combinations of $F_k(0),\dots,F_k(d_0)$, so they map $\mathcal D$ into $\mathcal D$. As forms, $|E_q(k)(\eta,\xi)|\le C_{\eta,\xi}(1+|k|)^b$.

**Step 2. Mixed brackets.** R1 Step 6 holds for any finite degree and uses only $i=0$ of (W). So $G_k\equiv0$, and $[L^{-s}_0,F^s_k(m)]=0$ by Jacobi on $\mathcal D$.

**Steps 3–4. Top coefficient and vacuum.** Let $d$ be the least degree bounding every $F_k$, suppose $d\ge4$, and let $A_k=E_d(k)$. R23 Steps 3 and 4 apply verbatim. They use only Jacobi on $\mathcal D$, (W), Step 2 and (P). They give $[L_j,A_k]=((2-d)j-k)A_{k+j}$ for $j\in\{0,\pm1\}$ and $A_k\Omega=0$ for all $k$.

**Step 5. Local extraction as forms.** For smooth $a,b$ define the form $\langle\eta,L(a)L(b)\xi\rangle:=\langle L(\bar a)\eta,L(b)\xi\rangle$, which needs only single modes. By Step 1 and the Fourier decay of $a,b$, the double sum $\sum_{m,n}\hat a_m\hat b_n\langle\eta,[L_m,L_n]\xi\rangle$ converges absolutely and may be rearranged. Take $g$ supported in an arc $I$, an arc $I'\supset\bar I$ of length less than $\varepsilon_0$, and $\eta_0$ supported in $I'$ with $\eta_0=1$ on $\operatorname{supp}g$. R23 Step 5, read as an identity of forms, gives
$$X:=\sum_{r=0}^d(-1)^{d-r}\tbinom dr[L(\eta_0e_r),L(ge_{-r})]=d!\,A(g),\qquad A(g)(\eta,\xi)=\sum_k\hat g_k\langle\eta,A_k\xi\rangle .$$
Splitting into real and imaginary parts, $X(\eta,\xi)=\sum_ic_i\langle L(u_i)\eta,L(v_i)\xi\rangle$ with $c_i\in\mathbb C$ and real $u_i,v_i$ supported in $I'$.

**Step 6. Weak locality.** Let $J,\mathcal Y(J)$ be given by (Y) for $K=\sigma_s\bar I'$, and let $Y=\text{w-lim}\,J_NY_NJ_N^*$. A weakly convergent sequence is bounded, so $\sup_N\|Y_N\|<\infty$. For real smooth $f$ supported in $I'$, the lattice smearing $L_N(f)=\sum_m\hat f_mL^s_{m,N}=\sum_jf(sj/N)\ell^s_{j,N}+\hat f_0a^s_N$ is bounded and self-adjoint. It commutes with $Y_N$ once $R_N/N$ is below the distance from $J$ to $K$, by (L$_o$). By (V), (B) and dominated convergence, $J_NL_N(f)\xi_N\to L(f)\xi$ in norm for $\xi\in\mathcal D$. Hence, for $\xi,\eta\in\mathcal D$,
$$\langle L(f)\xi,Y\eta\rangle=\lim\langle L_N(f)\xi_N,Y_N\eta_N\rangle=\lim\langle\xi_N,Y_NL_N(f)\eta_N\rangle=\langle\xi,YL(f)\eta\rangle. \tag{3.2}$$
Each limit pairs a norm-convergent vector, a uniformly bounded weakly convergent operator and a norm-convergent vector.

**Step 7. Two crossings.** Fix $i$ and write $u=u_i$, $v=v_i$, $\bar L=\overline{L(\cdot)|_{\mathcal D}}$. By (C), $L(v)\Omega\in\operatorname{Dom}\bar L(u)$ and $L(u)\zeta\in\operatorname{Dom}\bar L(v)$ for $\zeta\in\mathcal D$.

*At the vacuum.* Take $w_M\in\mathcal D$ with $w_M\to L(v)\Omega$ and $L(u)w_M\to\bar L(u)L(v)\Omega$. By (3.2), $\langle\zeta,YL(u)w_M\rangle=\langle L(u)\zeta,Yw_M\rangle$. In the limit, $\langle\zeta,Y\bar L(u)L(v)\Omega\rangle=\langle L(u)\zeta,YL(v)\Omega\rangle$.

*At $\zeta$.* Take $z_M\in\mathcal D$ with $z_M\to L(u)\zeta$ and $L(v)z_M\to\bar L(v)L(u)\zeta$. By (3.2), $\langle z_M,YL(v)\Omega\rangle=\langle L(v)z_M,Y\Omega\rangle$. In the limit, $\langle L(u)\zeta,YL(v)\Omega\rangle=\langle\bar L(v)L(u)\zeta,Y\Omega\rangle$.

Put $X\Omega=\sum_ic_i\bar L(u_i)L(v_i)\Omega$ and $X^\dagger\zeta=\sum_i\bar c_i\bar L(v_i)L(u_i)\zeta$. Then $\langle\zeta,YX\Omega\rangle=\langle X^\dagger\zeta,Y\Omega\rangle$. Symmetry of $L(u_i)$ on $\mathcal D$ extends to its closure, so $\langle\eta,X\Omega\rangle=X(\eta,\Omega)=d!\sum_k\hat g_k\langle\eta,A_k\Omega\rangle=0$ for all $\eta\in\mathcal D$, and $X\Omega=0$. Hence $X^\dagger\zeta\perp Y\Omega$ for every $Y\in\mathcal Y(J)$, and $X^\dagger\zeta=0$ by totality. Likewise $\langle X^\dagger\zeta,\zeta'\rangle=X(\zeta,\zeta')$ for $\zeta'\in\mathcal D$. So $A(g)=0$ as a form on $\mathcal D$.

**Step 8. Descent and centre.** A partition of unity by arcs shorter than $\varepsilon_0$ gives $A_k=0$ for all $k$, which contradicts the minimality of $d$. So $d\le3$, and R1 Step 3 gives $F_k(m)=(2m-k)L_k$ for $k\ne0$ and $F_0(m)=2mL_0+(m^3-m)B$. As in R23 Step 8, $B$ commutes with $H$, so $B\Omega=b\Omega$ by (P). Take $g$ real with $\hat g_0=1$ and $d=3$ in Step 5, so $X=6B$ as forms. Step 7 applied to $X-6b\mathbf 1$ crosses the scalar trivially and gives $B=b\mathbf 1$. Reality of $b$ and $c^s=12b=2\|L^s_{-2}\Omega\|^2$ follow from R1 Steps 5 and 7. $\square$

## 4. Hypotheses, weakenings and failures

- **(C) is the only product statement.** Truncating the inner mode on the vector shows that per-vector product growth implies (C). With $z_M=\sum_{|m|\le M}\hat u_mL_m\zeta$, $L(v)z_M$ converges in norm by the absolute convergence of $\sum_{m,n}|\hat u_m\hat v_n|\,\|L_nL_m\zeta\|$. (C) is strictly what Step 7 uses. It is needed at $\Omega$ in the order $(u,v)$ and at every $\zeta\in\mathcal D$ in the order $(v,u)$.
- **Coefficient bounds do not replace (C).** Polynomial bounds on $\langle L_nL_m\zeta,Y\Omega\rangle$ and $\langle Y^*\zeta,L_mL_n\Omega\rangle$ make both crossings valid as scalar identities. They give a linear functional on $\operatorname{span}\{Y\Omega\}$ that vanishes. Without (C) at $\zeta$ that functional need not be norm-continuous, and totality in norm then says nothing. A route relying on graph-norm density instead would need additional domain control.
- **Fixed finite differences and Jacobi do not supply (C).** Bounding $\|L(v)L_m\zeta\|$ via $[L(v),L_m]$ needs $\|L_jL_n\zeta\|$ for $j\le d_0$ and all $n$, and also $L_mL(v)\zeta$, which is again a product off $\mathcal D$. [R25](local-mode-bounds.md) obtains (C) on the energy eigenvector span by first proving locality for the bracket fields.
- **Uniform $b$.** If $b$ depends on the vector, Step 1 still makes each form polynomial, but the degree depends on the pair, and the minimal $d$ of Step 3 is undefined.
- **Uniformity in $N$.** (B) must hold on the lattice, uniformly in $N$, for the dominated convergence in Step 1 and Step 6. A bound on the limit modes alone does not transfer the diagonal support.
- **Range.** $R_N/N\to0$ is used only for the diagonal support and the commutation in Step 6. At range $\Theta(N)$ neither follows from support alone.
- **Positivity and uniqueness.** Positivity gives $A_k\Omega=0$ for $k>0$. Uniqueness of the zero-energy vector is used only for $B\Omega=b\Omega$.
- **Separation.** (Y) asks for cyclicity of weak limits from one complementary arc $J$ per short arc, with any positive gap. $J$ may be nearly the whole circle. No cyclicity for small arcs, no Haag duality and no products of the $Y$ are used.
- **Circularity.** No hypothesis mentions Virasoro relations, affiliation or self-adjointness. Verifying (C) through energy bounds is not circular as logic. The standard source of such bounds for Virasoro modes, however, is the Virasoro relations themselves. A Virasoro-free proof of (B), (C) and (Y) for any lattice family is open.
- **Scope.** As in R23, R24 concerns smeared modes on $\mathcal D$. It constructs no model, verifies (B), (C), (W) or (Y) for no lattice family, and gives no integration, net or identification of a CFT.

## References

- [virasoro.md](virasoro.md) (R1), Steps 1, 3, 5, 6, 7.
- [growing-range.md](growing-range.md) (R23), Steps 3, 4, 5, 8. R24 replaces its Step 1 and its Step 6.
