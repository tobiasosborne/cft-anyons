# Every fusion category is a category of solitons of every net

**Question.** The buddy's note [automatic.md](../fable/automatic.md) isolates a first real condition on a category of endomorphisms of a half-line algebra. Its objects must be localisable away from the boundary point. It asks whether this can be met for every fusion category (O1), and whether it implies a local action with a fixed-point net (O2).

**Answer.** O1 yes, on every conformal net, by an elementary construction. O2 no. So solitonic realisation, like geometric modular action, is free of charge and selects nothing.

Written 29 December 2026. Status: proposed, unreviewed. The three levels L0, L1, L2 and the questions are due to the Fable prover of this pair.

## 1. Statement

**Data.** $\mathcal B$ is an irreducible local conformal net on the circle on a separable Hilbert space, not trivial, with vacuum $\Omega$ and $\omega=\langle\Omega,\cdot\,\Omega\rangle$. $M=\mathcal B(0,\infty)$. No split property, strong additivity or rationality is assumed. $\mathcal C$ is a unitary fusion category.

**Theorem L.** *There are a hyperfinite factor $R\subset\mathcal B(1,\infty)$ of type II$_1$ and a factor $Q\supset\mathcal B(0,1)$ with $M=R\,\bar\otimes\,Q$. There is a fully faithful unitary tensor functor $c\mapsto\rho_c$ from $\mathcal C$ to the normal finite-index endomorphisms of $M$, with*
$$\rho_c(y)=y\quad\text{for }y\in\mathcal B(0,1).$$

By A2 of [automatic.md](../fable/automatic.md) each $\rho_c$ extends by the identity to the left and is a soliton of the whole net, when $\mathcal B$ is strongly additive.

**Corollary.** *A fusion category of finite-index solitons of a holomorphic net need not come from a finite-index subnet.* Take the moonshine net and $\mathcal C=\mathrm{Vec}_G$ for a finite group $G$ that does not embed in the Monster. Theorem L realises $\mathcal C$ by solitons. A subnet as in L2 would give an action of $G$ on the net by [Bischoff](https://arxiv.org/abs/1608.00253), Theorem 1.3, p. 2. The same source, p. 3, notes that there is none, because the automorphism group is the Monster.

## 2. Inputs

- **I1.** $M$ is a factor of type III$_1$. [Guido–Longo–Wiesbrock](https://arxiv.org/abs/hep-th/9703129), Corollary 1.8, p. 11, applied to the dual net, which has the same half-line algebras by Corollary 1.5, p. 9, and its remark. The modular group $\sigma$ of $(M,\omega)$ is given by dilations, p. 5. $\Omega$ is cyclic and separating for the interval algebras, p. 4. All interval algebras are isomorphic to $M$ by covariance.
- **I2.** Theorem of Connes and Størmer, as quoted in [Ando–Haagerup](https://arxiv.org/abs/1212.5457), Theorem 4.17, p. 32. In a $\sigma$-finite factor of type III$_1$, for faithful normal states $\varphi,\psi$ and $\varepsilon>0$ there is a unitary $u$ with $\lVert u\varphi u^*-\psi\rVert<\varepsilon$.
- **I3.** [Falguières–Raum](https://arxiv.org/abs/1112.4088), Theorem 4.1, p. 18. Every finite tensor C\*-category with simple unit is a category of finite-index bimodules over the hyperfinite II$_1$ factor $R$, as a full subcategory. A finite-index $R$-bimodule is given by a unital normal homomorphism $\pi\colon R\to pM_n(R)p$ with a projection $p\in M_n(R)$. Morphisms $\pi\to\pi'$ are the $T\in p'M_{n',n}(R)p$ with $T\pi(z)=\pi'(z)T$, and the product of $\pi$ and $\pi'$ is $(\pi\otimes\mathrm{id})\circ\pi'$, up to the order convention.
- **I4.** Textbook facts. In a $\sigma$-finite type III factor nonzero projections are equivalent. Takesaki's theorem on conditional expectations. Every normal state of $M$ is a vector state.

For $\psi\in M_*$ and $e\in M$ write $[\psi,e]=\psi(e\,\cdot)-\psi(\cdot\,e)$. A *system* is a set $(e_{ij})_{i,j=1,2}$ of matrix units with $e_{11}+e_{22}=1$.

## 3. Lemma L1, almost central matrix units far out

*For all $\varepsilon>0$ and $b>0$ there are $b<b'<b''$ and a system in $\mathcal B(b',b'')$ with $\lVert[\omega,e_{ij}]\rVert<\varepsilon$ for all $i,j$.*

⟨1⟩1. There is a system $(f_{ij})$ in $M$ with $\lVert[\omega,f_{ij}]\rVert<\varepsilon/2$.
**Proof.** $M$ is isomorphic to $M_2\otimes P$ with a factor $P$. Let $\psi=\tau\otimes\psi_P$ with $\tau$ the normalised trace and $\psi_P$ faithful and normal. Then $[\psi,m]=0$ for $m\in M_2$. By I2 choose $u$ with $\lVert\omega-u^*\psi u\rVert<\varepsilon/4$, where $(u^*\psi u)(x)=\psi(uxu^*)$, and put $f_{ij}=u^*m_{ij}u$ for the matrix units $m_{ij}$.

⟨1⟩2. $\bigcup_{\beta>1}\mathcal B(\beta^{-1},\beta)$ is a \*-algebra that is strongly\* dense in $M$.
**Proof.** Its weak closure is invariant under dilations, hence under $\sigma$, and $\Omega$ is cyclic for it. By Takesaki's theorem there is an $\omega$-preserving expectation of $M$ onto it, implemented by the projection onto the closure of its orbit of $\Omega$, which is $1$. So it is $M$.

⟨1⟩3. There are systems $(e^{(n)}_{ij})$ in $\mathcal B(\beta_n^{-1},\beta_n)$ with $e^{(n)}_{ij}\to f_{ij}$ in the strong\* topology.
**Proof.**
 ⟨2⟩1. There are projections $p_n\in\mathcal B(\beta_n^{-1},\beta_n)$ with $p_n\to f_{11}$ strongly. **Proof.** By Kaplansky choose self-adjoint contractions $h_n\to f_{11}-f_{22}$ and let $p_n$ be the spectral projection of $h_n$ for $[0,\infty)$. The point $0$ is not in the spectrum of the limit.
 ⟨2⟩2. There are partial isometries $w_n$ in the same algebras with $w_nw_n^*\le p_n$, $w_n^*w_n\le1-p_n$ and $w_n\to f_{12}$ strongly\*. **Proof.** Choose contractions $x_n\to f_{12}$ strongly\* and put $y_n=p_nx_n(1-p_n)$. Then $y_n^*y_n\to f_{22}$. Let $w_n=y_n\,g(|y_n|)$ with $g(t)=1/t$ for $t>1/2$ and $0$ otherwise. The function is continuous at the spectral values $0$ and $1$ of the limit. The adjoints converge in the same way.
 ⟨2⟩3. Let $g_n=1-w_nw_n^*-w_n^*w_n$. If $g_n\ne0$ choose $k_n$ in the algebra with $k_nk_n^*+k_n^*k_n=g_n$ and $k_n^2=0$, otherwise $k_n=0$. Then $v_n=w_n+k_n$ satisfies $v_n^2=0$ and $v_nv_n^*+v_n^*v_n=1$, and $v_n\to f_{12}$ strongly\*. **Proof.** The algebra is a factor of type III, so $g_n$ is a sum of two equivalent projections. $w_n$ and $k_n$ have orthogonal ranges and supports, all within the respective corners. $g_n\to0$ strongly and $\lVert k_n\xi\rVert,\lVert k_n^*\xi\rVert\le\lVert g_n\xi\rVert$.
 ⟨2⟩4. **QED.** **Proof.** Put $e^{(n)}_{12}=v_n$ and generate the system.

⟨1⟩4. For some $n$, $\lVert[\omega,e^{(n)}_{ij}]\rVert<\varepsilon$ for all $i,j$.
**Proof.** $\lVert[\omega,d]\rVert\le\omega(dd^*)^{1/2}+\omega(d^*d)^{1/2}$ for $d=e^{(n)}_{ij}-f_{ij}$, and this tends to zero.

⟨1⟩5. **QED.**
**Proof.** Apply to the system of ⟨1⟩4 a dilation by $\lambda>b\beta_n$. It preserves $\omega$, hence the norms, and maps $\mathcal B(\beta_n^{-1},\beta_n)$ onto $\mathcal B(\lambda\beta_n^{-1},\lambda\beta_n)$.

## 4. Lemma L2, a tensor factor at infinity

*The first sentence of Theorem L holds.*

⟨1⟩1. There are intervals $J_k=(b'_k,b''_k)$ with $1<b'_1$, $b''_k<b'_{k+1}$ and $b'_k\to\infty$, and factors $F_k\cong M_2$ in $\mathcal B(J_k)$ with systems satisfying $\lVert[\omega,e^k_{ij}]\rVert\le\varepsilon_k$ and $\sum_k\varepsilon_k<\infty$. They commute with each other.
**Proof.** L1 and locality.

⟨1⟩2. $E_k(x)=\frac12\sum_{ij}e^k_{ij}xe^k_{ji}$ is the conditional expectation of $M$ onto $F_k'\cap M$ that is the normalised trace on $F_k$. The $E_k$ commute, and $\lVert\omega\circ E_k-\omega\rVert\le2\varepsilon_k$.
**Proof.** The first claims are direct. $|\omega(e^k_{ij}\,xe^k_{ji})-\omega(xe^k_{ji}e^k_{ij})|\le\varepsilon_k\lVert x\rVert$, and $\frac12\sum_{ij}e^k_{ji}e^k_{ij}=1$. There are four terms.

⟨1⟩3. For $a\in\mathcal B(0,b)$ let $\psi_a=\omega(a^*\cdot a)$. If $J_k\subset(b,\infty)$, then $\lVert\psi_a\circ E_k-\psi_a\rVert\le2\lVert a\rVert^2\varepsilon_k$. The $\psi_a$, for all $b$, span a norm dense subspace of $M_*$.
**Proof.** $a$ commutes with $F_k$, so $a^*E_k(x)a=E_k(a^*xa)$. Use ⟨1⟩2. Every normal state is $\langle\xi,\cdot\,\xi\rangle$ with $\xi\in\mathcal H$, and $\xi$ is a limit of vectors $a\Omega$.

⟨1⟩4. For every $n$ the sequence $E_{n+1}E_{n+2}\cdots E_m$ converges, as $m\to\infty$, pointwise weak\* to a normal unital completely positive map $\mathbb E_n$ on $M$. It is a conditional expectation onto $S_n=\bigcap_{k>n}F_k'\cap M$, and $\mathbb E_n(x)\to x$ weak\* as $n\to\infty$.
**Proof.**
 ⟨2⟩1. $\psi\circ E_{n+1}\cdots E_m$ is a Cauchy sequence in $M_*$ for every $\psi\in M_*$. **Proof.** For $\psi=\psi_a$ consecutive terms differ by $(\psi_a\circ E_{m+1}-\psi_a)\circ E_{n+1}\cdots E_m$, of norm at most $2\lVert a\rVert^2\varepsilon_{m+1}$ for large $m$. The maps are contractions, so ⟨1⟩3 gives the general case.
 ⟨2⟩2. $\mathbb E_n$ exists, is normal, maps into $S_n$ and is the identity there. **Proof.** It is the adjoint of the limit map on $M_*$. For $k>n$ and $m\ge k$ the image of $E_{n+1}\cdots E_m$ commutes with $F_k$, since the $E$'s commute.
 ⟨2⟩3. $\mathbb E_n(x)\to x$. **Proof.** For $a\in\mathcal B(0,b)$ and $n$ large $\lVert\psi_a\circ\mathbb E_n-\psi_a\rVert\le2\lVert a\rVert^2\sum_{k>n}\varepsilon_k$. Use density.
 ⟨2⟩4. **QED.** **Proof.** ⟨2⟩1 to ⟨2⟩3.

⟨1⟩5. Let $R=(\bigcup_kF_k)''$ and $Q=S_0=R'\cap M$. Then $M=R\vee Q$, and $R$ and $Q$ are factors.
**Proof.** $F_1\vee\dots\vee F_n$ is a finite type I factor contained in $S_n$ with relative commutant $S_0$ there. So $S_n=F_1\vee\dots\vee F_n\vee Q$. By ⟨1⟩4 $\bigcup_nS_n$ is weak\* dense in $M$. The centre of $R$ commutes with $R$ and with $Q$, so it is in the centre of $M$. The same holds for $Q$.

⟨1⟩6. $\mathbb E_0(z)=\tau(z)1$ for $z\in R$, with a normal tracial state $\tau$. $R$ is the hyperfinite II$_1$ factor.
**Proof.** On $F_1\vee\dots\vee F_n$ the map $E_1\cdots E_n$ is the normalised trace. By normality $\mathbb E_0(R)\subset\mathbb C1$, and $\tau$ is a normal trace on $R$. $R$ is an infinite-dimensional factor generated by an increasing sequence of matrix algebras.

⟨1⟩7. The map $z\otimes q\mapsto zq$ extends to an isomorphism $R\,\bar\otimes\,Q\to M$.
**Proof.** Let $\psi$ be a faithful normal state of $Q$. $\chi=\psi\circ\mathbb E_0$ is a normal state of $M$ with $\chi(zq)=\tau(z)\psi(q)$, as $\mathbb E_0$ is a $Q$-bimodule map. The representation of the factor $M$ given by $\chi$ is normal and faithful. Restricted to the algebra generated by $R$ and $Q$ it is that of $\tau\otimes\psi$, whose weak closure is $R\,\bar\otimes\,Q$.

⟨1⟩8. **QED.**
**Proof.** $R\subset\mathcal B(1,\infty)$ by ⟨1⟩1. So $\mathcal B(0,1)$ commutes with $R$ and lies in $Q$. With ⟨1⟩5 to ⟨1⟩7 all claims are proved.

## 5. Proof of Theorem L

⟨1⟩1. Realise $\mathcal C$ by homomorphisms $\pi_c\colon R\to p_cM_{n_c}(R)p_c$ as in I3, with $R$ as in L2. For $c\ne0$ there is $V_c\in M_{1,n_c}(\mathcal B(1,\infty))$ with $V_cV_c^*=1$ and $V_c^*V_c=p_c$.
**Proof.** $p_c$ is a nonzero projection in $M_{n_c}(\mathcal B(1,\infty))$, a $\sigma$-finite factor of type III. It is equivalent to the first diagonal matrix unit.

⟨1⟩2. $\rho_c(x)=V_c\,(\pi_c\otimes\mathrm{id}_Q)(x)\,V_c^*$ is a normal unital endomorphism of $M=R\,\bar\otimes\,Q$ with $\rho_c(y)=y$ for $y\in\mathcal B(0,1)$.
**Proof.** $\pi_c\otimes\mathrm{id}_Q$ maps $M$ into $p_cM_{n_c}(M)p_c$. For $y\in\mathcal B(0,1)\subset Q$ it gives $p_c(1\otimes y)$, and $y$ commutes with the entries of $V_c$ by locality. So $\rho_c(y)=V_cp_cV_c^*\,y=y$.

⟨1⟩3. $t\mapsto V_d^*tV_c$ is a bijection from $\operatorname{Hom}(\rho_c,\rho_d)$ onto $\operatorname{Hom}(\pi_c,\pi_d)$.
**Proof.** $T=V_d^*tV_c$ satisfies $T(\pi_c\otimes\mathrm{id})(x)=(\pi_d\otimes\mathrm{id})(x)T$ for $x\in M$, and every such $T\in p_dM_{n_d,n_c}(M)p_c$ arises. For $x\in Q$ this says that the entries of $T$ commute with $Q$. As $Q$ is a factor, $Q'\cap(R\,\bar\otimes\,Q)=R$. For $x\in R$ it says that $T$ intertwines $\pi_c$ and $\pi_d$.

⟨1⟩4. $\rho$ is a tensor functor, with $\rho(T)=V_dTV_c^*$.
**Proof.** $\rho_c\rho_d(x)=W\,((\pi_c\otimes\mathrm{id})\circ\pi_d\otimes\mathrm{id}_Q)(x)\,W^*$ with $W=V_c\,(\pi_c\otimes\mathrm{id}_Q)(V_d)$, applied entrywise. $W$ is a coisometry onto $1$ with support the projection of the product bimodule. So $WV_{c\otimes d}^*$ is a unitary intertwiner from $\rho_{c\otimes d}$ to $\rho_c\rho_d$. Naturality and coherence are those of the bimodules, by the bijection in ⟨1⟩3.

⟨1⟩5. The endomorphisms $\rho_c$ have finite index.
**Proof.** They have conjugates $\rho_{\bar c}$ and solutions of the conjugate equations, by ⟨1⟩3 and ⟨1⟩4.

⟨1⟩6. **QED.**
**Proof.** L2 and ⟨1⟩2 to ⟨1⟩5.

## 6. What it means

- The solitons of Theorem L act on a tensor factor that sits at infinity. They do nothing on $\mathcal B(0,b_1')$ and something irregular further out. What UR0′ needs is an action that looks the same at every place, a gauge symmetry. The condition at one point cannot express this.
- The only category that a net accepts for nothing is everything that acts on the hyperfinite II$_1$ factor. So the category of solitons of any single net, holomorphic or not, contains every unitary fusion category. It carries no information on which nets realise which centre.
- For the final step from L1 to L2 the missing property is homogeneity: a finite-index subalgebra $P\subset M$ carried into itself by all Möbius maps that carry the half-line into itself.
