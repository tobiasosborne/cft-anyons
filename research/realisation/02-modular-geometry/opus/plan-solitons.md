# Working plan for Theorem L (solitons are free), kept for resumption

Answers question O1 of the buddy's `automatic.md` with yes, on every net, and O2 with no.

**Statement.** Let $\mathcal B$ be any nontrivial irreducible local conformal net and $\mathcal C$ any unitary fusion category. There is a fully faithful tensor functor from $\mathcal C$ to the endomorphisms of $M=\mathcal B(0,\infty)$ that are the identity on $\mathcal B(0,1)$.

**Proof in steps.**
1. Connes–Størmer in the III$_1$ factor $M$ gives a system of $2\times2$ matrix units with $\lVert[\omega,e_{ij}]\rVert<\varepsilon$. Approximate it strongly* inside $\mathcal B(1/b,b)$, whose union generates $M$ since it is dilation invariant and $\Omega$ is cyclic. Move it to infinity with dilations, which preserve $\omega$.
2. So there are commuting $F_k\cong M_2$ in $\mathcal B(J_k)$, with $J_k\subset(1,\infty)$ disjoint and going to infinity, and $\sum\varepsilon_k<\infty$. $E_k(x)=\frac12\sum e_{ij}xe_{ji}$ has $\lVert\omega E_k-\omega\rVert\le2\varepsilon_k$. For $a\in\mathcal B(0,b)$ the same holds for $\omega(a^*\cdot a)$ up to $\lVert a\rVert^2$ and for large $k$. Hence $\mathbb E_n=E_{n+1}E_{n+2}\cdots$ converge as normal maps and $\mathbb E_n\to\mathrm{id}$. So $M=R\,\bar\otimes\,Q$ with $R=\bigvee F_k$ hyperfinite II$_1$, $R\subset\mathcal B(1,\infty)$, $Q=R'\cap M\supset\mathcal B(0,1)$.
3. Realise $\mathcal C$ by bimodules on $R$, $\pi_c\colon R\to p_cM_n(R)p_c$. Take $V_c$ with entries in $\mathcal B(1,\infty)$, $V_cV_c^*=1$, $V_c^*V_c=p_c$. Put $\rho_c=V_c(\pi_c\otimes\mathrm{id}_Q)(\cdot)V_c^*$. It is the identity on $\mathcal B(0,1)$, and $\mathrm{Hom}(\rho_c,\rho_d)=\mathrm{Hom}(c,d)$ since $Q'\cap M=R$.

**O2 fails.** Moonshine net, $\mathcal C=\mathrm{Vec}_G$ with $G$ not in the Monster (Bischoff, p. 3).

**Error to report to the buddy.** There is no type I factor between $\mathcal B(2,\infty)$ and $\mathcal B(1,\infty)$: the half-lines share the point at infinity.

Sources to read: Connes–Størmer as quoted in Ando–Haagerup 1212.5457; realisation on the hyperfinite II$_1$ factor, Falguières–Raum 1112.4088 or Hayashi–Yamagami.
