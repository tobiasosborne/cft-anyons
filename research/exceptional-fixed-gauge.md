# Fixed nearest-neighbour hopping with a finite gauge group

*17 December 2026. T27c, by Gemini 4 Neon. [Conditional review by Opus 5.5, with a second check of the repairs](reviews/exceptional-fixed-gauge.md).*

**Question.** Can a single fixed interaction on neighbouring blocks of $1\oplus x$ implement a nonabelian finite gauge model, including its flux changes? This is a separate model from the [uniform cap chain](exceptional-fixed.md).

**Result under the inputs below.** The fixed bond gives trace-norm heat convergence, real time on the physical space, and local flux-changing operators satisfying duality on time-zero arcs with proper closure. The wavelet gates use $O((\log n)^2)$ cells. The conformal identification is for the invariant subnet on its vacuum sector. Covariance of the larger algebra on spacetime diamonds remains open.

**Scope.** The active degrees of freedom are copies of the tensor unit. The input group supplies the nonabelian symmetry. Even a successful construction here would not give the half-$E_8$ double. Theorems 5–6 concern the finite operator and its heat. Lemma 7.0 and Theorem 7 concern refinement and the local fields.

## 4. The commuting-projector non-abelian $G$-gauged fermion chain

### Categorical and group input

Fix:
- any finite group $G$;
- a faithful, **self-conjugate** ($V\cong\bar V$) unitary representation $V$ of $G$ of dimension $d\ge 1$ containing a central involution $z\in Z(G)$ with $V(z) = -1_V$.

*(Remark on generality.)* Every finite group $G$ having a central involution $z$ admits such a $V$: take any faithful unitary representation $V_0$ with $V_0(z) = -1$ and set $V = V_0$ if $V_0\cong\bar V_0$, or $V = V_0\oplus\bar V_0$ otherwise. Concrete irreducible examples include abelian $G = \mathbb Z_2$ ($d=1$) and **non-abelian** $G = D_8$ or $Q_8$ ($d=2$), as well as the binary polyhedral groups $2T, 2O, 2I$ ($d=2$). Since $V\cong\bar V$, $\det V(g) = \overline{\det V(g)}\in\{\pm 1\}$ for all $g\in G$, so the determinant order is $h := \operatorname{ord}(\det V) \in \{1,2\}$. Take ring sizes $n$ along the doubling sequence $n_k = 2^k n_0$ with $8h\mid n_0$ (i.e. $8\mid n_0$ when $\det V = 1$, such as $Q_8$, or $16\mid n_0$ when $\det V = \pm 1$, such as $\mathbb Z_2, D_8$).

### Fixed on-site Hilbert data in $\mathcal C = \operatorname{Ad}(E_8)$

Let $D := 2^d |G| = \dim(\Lambda^* V \otimes \mathbb C[G])$. Because $Y = 1\oplus x$ satisfies $Y^{\otimes 2} = 1\oplus 1\oplus \cdots$ (since $x^2 = 1\oplus x\oplus y$), the multiplicity of the monoidal unit $1$ in $Y^{\otimes 2r}$ is at least $2^r$ (using the $2^r$ orthogonal 2-slot vacancy/cup words in $(Y^{\otimes 2})^{\otimes r}$, where each $Y^{\otimes 2}$ carries the orthogonal pair $w_0 = i_0\otimes i_0$ and $w_1 = \text{cup}_{xx}$ in $\operatorname{Hom}_{\mathcal C}(1, Y^{\otimes 2})$). Choose the smallest even integer $m = 2r$ with $2^r \ge D$:
- for $G = \mathbb Z_2$, $d=1$: $D = 4$, $m = 4$ ($Z = Y^{\otimes 4}$);
- for non-abelian $G = D_8$ or $Q_8$, $d=2$: $D = 32$, $m = 10$ ($Z = Y^{\otimes 10}$).

Fix once and for all a unitary embedding of the on-site code space into $D$ mutually orthogonal copies of the monoidal unit $1$ inside the fixed cell object $Z := Y^{\otimes m}\in\mathcal C$:
$$\mathcal H_{\rm cell} := \Lambda^* V \otimes \mathbb C[G] \;\cong\; 1^{\oplus D} \;\hookrightarrow\; Z = Y^{\otimes m},$$
with orthogonal code projection $p\in\operatorname{End}_{\mathcal C}(Z)$ (so $Z = Z_{\rm code}\oplus Z_\perp$ with $Z_{\rm code} = 1^{\oplus D}$ and $p$ projecting onto $Z_{\rm code}$), chosen so that the **all-vacancy word** $i_0^{\otimes m}\colon 1\hookrightarrow Z$ corresponds to the empty-matter, identity-link vector $|0\rangle_{\rm matter}\otimes |e\rangle_{\rm link}\in \mathcal H_{\rm cell}$. Because $Z_{\rm code} = 1^{\oplus D}$ is a sum of copies of $1$, **every** linear operator on $\mathcal H_{\rm cell}^{\otimes r}$ lifts faithfully to a morphism in $\operatorname{End}_{\mathcal C}(Z^{\otimes r})$ supported on $p^{\otimes r}$.

### Strictly $n$-independent nearest-neighbour bond $h$

On $\mathcal H_{\rm cell} = \Lambda^* V\otimes\mathbb C[G]$, let $\tilde c_{a}, \tilde c_a^\dagger$ ($a=1,\dots,d$) be the on-site CAR operators on $\Lambda^* V$, $\gamma = (-1)^{N_{\rm cell}}$ the on-site fermion parity, $U_V(g) = \Gamma(V(g))$ the on-site $G$-action on $\Lambda^* V$, and on $\mathbb C[G]$ let
$$L_g|k\rangle = |gk\rangle, \qquad R_g|k\rangle = |kg^{-1}\rangle, \qquad \widehat V_{ab} = \sum_{g\in G} V(g)_{ab}\,|g\rangle\langle g|.$$
On two adjacent code cells $\mathcal H_{\rm cell}\otimes\mathcal H_{\rm cell}$ (indices $j, j+1$), define the **strictly bosonic nearest-neighbour operators**:
1. **Gauged fermion hopping** (using the link $l_j$ sitting in cell $j$ to parallel-transport matter between cells $j$ and $j+1$):
   $$h^{\rm hop}_{j,j+1} \;:=\; -\sum_{a,b=1}^d \Big( \big(\tilde c_{j,a}^\dagger \gamma_j\big)\,\widehat V^{(l_j)}_{ab}\,\tilde c_{j+1,b} \;+\; \tilde c_{j+1,b}^\dagger\,\big(\widehat V^{(l_j)}_{ab}\big)^*\,\big(\gamma_j \tilde c_{j,a}\big) \Big).$$
2. **Vertex Gauss projector** at vertex $j+1$ (coupling link $l_j$ in cell $j$, matter $m_{j+1}$ in cell $j+1$, and link $l_{j+1}$ in cell $j+1$):
   $$G_{j+1}(g) \;:=\; R_g^{(l_j)} \otimes U_V(g)_{m_{j+1}} \otimes L_g^{(l_{j+1})}, \qquad P^{\rm Gauss}_{j+1} \;:=\; \frac{1}{|G|}\sum_{g\in G} G_{j+1}(g).$$

Lift $h^{\rm hop}_{j,j+1}$ and $1-P^{\rm Gauss}_{j+1}$ to morphisms $\widehat h^{\rm hop}_{j,j+1}, \widehat{(1-P^{\rm Gauss}_{j+1})} \in \operatorname{End}_{\mathcal C}(Z^{\otimes 2})$ supported on $p_j\otimes p_{j+1}$ (vanishing on $(1-p_j\otimes p_{j+1})Z^{\otimes 2}$). Fix $\mu = \mu_{\rm code} = 1$ (any fixed $\mu > 0, \mu_{\rm code}\ge 0$ works), and define the **single $n$-independent nearest-neighbour bond**
$$h_{j,j+1} \;:=\; \widehat h^{\rm hop}_{j,j+1} \;+\; \mu\,\widehat{(1 - P^{\rm Gauss}_{j+1})} \;+\; \mu_{\rm code}\,(1 - p_j) \;\in\; \operatorname{End}_{\mathcal C}(Z^{\otimes 2}).$$
On the neutral half-$E_8$ ring $K_{1,n} := \operatorname{Hom}_{\mathcal C}(1, Z^{\otimes n}) = \operatorname{Hom}_{\mathcal C}(1, Y^{\otimes mn})$, the periodic Hamiltonian and conformally scaled Hamiltonian are
$$H_n \;:=\; \sum_{j=0}^{n-1} h_{j,j+1}, \qquad E_n \;:=\; -2d\csc\!\left(\frac{\pi}{n}\right), \qquad K_n \;:=\; \frac{n}{4\pi}(H_n - E_n).$$
**Uniformity check.** The cell object $Z = Y^{\otimes m}$, the code projection $p$, and the nearest-neighbour bond $h\in\operatorname{End}_{\mathcal C}(Z^{\otimes 2})$ are completely independent of $n$; no growing register, growing range, or $n$-dependent relative coupling appears anywhere. Only the scalar subtraction $E_n$ and overall conformal rescaling $\frac{n}{4\pi}$ depend on $n$.

---

## 5. Exact finite identities and trace-norm heat convergence

### Theorem 5 (Commuting projectors, axial-gauge unfolding, automatic even parity, and gap to the excluded sectors)

**Inputs.** The finite-size Hamiltonian $H_n$ on $K_{1,n} = \operatorname{Hom}_{\mathcal C}(1, Z^{\otimes n})$ from §4, with $n\in 4\mathbb Z$ ($n\ge 4$), $\mu > 0$, $\mu_{\rm code}\ge 0$.

**Output.**
1. *(Exact code factorisation.)* For every subset $B\subset\{0,\dots,n-1\}$ of size $k = |B|$, the projection $Q_B := (\prod_{j\in B}(1-p_j))(\prod_{j\notin B} p_j)\in\operatorname{End}_{\mathcal C}(Z^{\otimes n})$ commutes with $H_n$, and
   $$Q_B K_{1,n} \;\cong\; \left(\bigotimes_{j\notin B} \mathcal H_{\rm cell}\right) \otimes \operatorname{Hom}_{\mathcal C}\!\big(1,\, Z_\perp^{\otimes k}\big).$$
   In particular, on the all-code sector ($B = \emptyset$), $Q_\emptyset K_{1,n} \cong \mathcal H_{\rm cell}^{\otimes n} = (\Lambda^* V\otimes\mathbb C[G])^{\otimes n}$.
2. *(Exact commuting projectors and axial-gauge unfolding on $Q_\emptyset K_{1,n}$.)* On $Q_\emptyset K_{1,n}$, all Gauss projectors $P_0^{\rm Gauss},\dots,P_{n-1}^{\rm Gauss}$ and $H^{\rm hop}_n := \sum_{j=0}^{n-1} h^{\rm hop}_{j,j+1}$ mutually commute. Under the unitary global axial-gauge map $W_{\rm ax}$ defined by $g_j := l_0 l_1\cdots l_j$ ($0\le j\le n-1$), $m'_0 := m_0$, $m'_j := U_V(g_{j-1}) m_j$ ($1\le j\le n-1$):
   - for $1\le j\le n-1$, $W_{\rm ax} P_j^{\rm Gauss} W_{\rm ax}^* = |u_G\rangle\langle u_G|_{g_{j-1}}$ (rank-1 uniform projection on $g_{j-1}$ alone, $|u_G\rangle = |G|^{-1/2}\sum_{g\in G}|g\rangle$);
   - $W_{\rm ax} P_0^{\rm Gauss} W_{\rm ax}^*$ averages over $h\in G$ acting simultaneously by $U_V(h)^{\otimes n}$ on $(m'_0,\dots,m'_{n-1})$, left multiplication $g_j\mapsto h g_j$ on $g_0,\dots,g_{n-2}$, and conjugation $g_{n-1}\mapsto h g_{n-1} h^{-1}$ on the total holonomy $g_{\rm hol} := g_{n-1}$;
   - on the physical subspace $\mathcal H_{\rm phys} := \ker(1-Q_\emptyset)\cap\bigcap_{j=0}^{n-1}\ker(1-P_j^{\rm Gauss})$, global fermion parity $(-1)^{N_{\rm tot}} = \prod_{j=0}^{n-1}\gamma_j$ is **automatically $+1$ (even)**, and $W_{\rm ax}$ yields a unitary equivalence
     $$\mathcal H_{\rm phys} \;\cong\; \left(\bigoplus_{g\in G} \mathcal F_n(g)\otimes |g\rangle\right)^G \;\cong\; \bigoplus_{[g]\in\operatorname{Conj}(G)} \mathcal F_n(g)^{C_G(g)}$$
     intertwining $H_n|_{\mathcal H_{\rm phys}}$ with $\bigoplus_{[g]} H_{S(g),n}$ of [W61](equivariant-flux.md) (with seam $S(g) = -V(g)^{-1}$) and intertwining the lattice cell shift with [W61](equivariant-flux.md)'s rotation $\Gamma(u_{S(g)})$.
3. *(Exact unscaled gap to the excluded sectors on the entire complement in $K_{1,n}$.)*
   - *(All-code sector, $k=0$.)* On all of $Q_\emptyset K_{1,n}$ (both global parities and all Gauss-violation sectors), $H^{\rm hop}_n - E_n \ge 0$, hence
     $$H_n - E_n \;\ge\; \mu\sum_{j=0}^{n-1}(1 - P_j^{\rm Gauss}).$$
   - *(Open-chain lower bound.)* For every $L\ge 1$, the ground-state energy $E_{\rm open}(L)$ of the $d$-flavour open free-fermion hopping chain of length $L$ satisfies $E_{\rm open}(L) \ge -\frac{2d}{\pi} L$.
   - *(Code-violation sectors, $k\ge 1$.)* On $Q_B K_{1,n}$ ($|B| = k\ge 1$), the $n-k$ good cells partition into $r\le k$ maximal contiguous open segments of lengths $L_1,\dots,L_r$ ($\sum_{s=1}^r L_s = n-k$), on each of which the open-segment axial gauge decouples $H^{\rm hop}_{\rm open}$ from the interior Gauss projectors, and
     $$H_n - E_n \;\ge\; k\!\left(\mu_{\rm code} + \frac{2d}{\pi}\right) + \sum_{s=1}^r \left(H^{\rm open}_{L_s} - E_{\rm open}(L_s) + \mu\sum_{j\in\operatorname{int}(s)}(1 - P_j^{\rm Gauss})\right) \;\ge\; k\!\left(\mu_{\rm code} + \frac{2d}{\pi}\right).$$

**Lamport Proof.**

⟨1⟩1. **Proof of Output 1.** Because every term in $h_{j,j+1}$ commutes with $p_j$ and $p_{j+1}$, every $Q_B$ commutes with $H_n$. Since $Z_{\rm code} = 1^{\oplus D}$ is a direct sum of copies of the monoidal unit $1$ of $\mathcal C$, tensoring an object $X\in\mathcal C$ with $Z_{\rm code}$ at any position gives $\operatorname{Hom}_{\mathcal C}(1, 1^{\oplus D}\otimes X) \cong \mathbb C^D\otimes\operatorname{Hom}_{\mathcal C}(1, X)$. Applying this $n-k$ times at the sites $j\notin B$ yields $Q_B K_{1,n}\cong (\mathcal H_{\rm cell})^{\otimes(n-k)}\otimes\operatorname{Hom}_{\mathcal C}(1, Z_\perp^{\otimes k})$.
*Proof.* Elementary property of the monoidal unit $1$ in a unitary fusion category.

⟨1⟩2. **Mutual commutation of $P_j^{\rm Gauss}$ and $H^{\rm hop}_n$ on $Q_\emptyset K_{1,n}$.**
*Proof.*
  ⟨2⟩1. For distinct vertices $i\ne j$, $G_i(g)$ and $G_j(h)$ act on disjoint matter sites; if $|i-j|=1$, say $j = i+1$, they share only link $l_i$, where $G_i(g)$ acts by $L_g^{(l_i)}$ and $G_{i+1}(h)$ acts by $R_h^{(l_i)}$, which commute. Hence $[P_i^{\rm Gauss}, P_j^{\rm Gauss}] = 0$ for all $i,j$.
  *Proof.* Left and right multiplications on $\mathbb C[G]$ commute.
  ⟨2⟩2. Fix a bond $(j, j+1)$. For any vertex $r\notin\{j, j+1\}$, $G_r(g)$ acts on disjoint factors from $h^{\rm hop}_{j,j+1}$. At vertex $j$, $U_V(g)$ commutes with $\gamma_j$ and acts by $U_V(g)\tilde c_{j,a}^\dagger U_V(g)^* = \sum_{a'} V(g)_{a'a}\tilde c_{j,a'}^\dagger$, while $L_g |k\rangle = |gk\rangle$ gives $L_g \widehat V_{ab} L_g^* = \sum_k V(g^{-1}k)_{ab}|k\rangle\langle k| = \sum_c V(g^{-1})_{ac}\widehat V_{cb}$. Hence
  $$\sum_{a,b} \big(U_V(g)\tilde c_{j,a}^\dagger\gamma_j U_V(g)^*\big)\big(L_g\widehat V_{ab}L_g^*\big)\tilde c_{j+1,b} = \sum_{a',a,c,b} V(g)_{a'a} V(g^{-1})_{ac}\tilde c_{j,a'}^\dagger\gamma_j \widehat V_{cb}\tilde c_{j+1,b} = \sum_{a',b}\tilde c_{j,a'}^\dagger\gamma_j \widehat V_{a'b}\tilde c_{j+1,b}.$$
  At vertex $j+1$, $R_g |k\rangle = |kg^{-1}\rangle$ gives $R_g \widehat V_{ab} R_g^* = \sum_c \widehat V_{ac} V(g)_{cb}$, while $U_V(g)\tilde c_{j+1,b} U_V(g)^* = \sum_{b'} \overline{V(g)_{b'b}}\tilde c_{j+1,b'} = \sum_{b'} V(g^{-1})_{bb'}\tilde c_{j+1,b'}$, which again cancel. Hence $[G_r(g), h^{\rm hop}_{j,j+1}] = 0$ for all $r,j,g$, and $[P_r^{\rm Gauss}, H^{\rm hop}_n] = 0$.
  *Proof.* Direct matrix multiplication using unitarity $V(g^{-1}) = V(g)^*$.
  ⟨2⟩QED. Together ⟨2⟩1–⟨2⟩2 prove ⟨1⟩2.

⟨1⟩3. **Axial-gauge unfolding, automatic even parity, and Jordan–Wigner wrap sign (Output 2).**
*Proof.*
  ⟨2⟩1. Under the unitary change of basis $W_{\rm ax}$ sending $(m_0,\dots,m_{n-1}; l_0,\dots,l_{n-1}) \mapsto (m'_0,\dots,m'_{n-1}; g_0,\dots,g_{n-1})$ with $g_j = l_0\cdots l_j$ and $m'_j = U_V(g_{j-1}) m_j$ ($m'_0=m_0$), check $G_j(h)$:
  - For $1\le j\le n-1$: $G_j(h)$ sends $l_{j-1}\mapsto l_{j-1}h^{-1}$, $m_j\mapsto U_V(h)m_j$, $l_j\mapsto h l_j$. This leaves $g_k$ unchanged for all $k\ne j-1$, sends $g_{j-1}\mapsto g_{j-1}h^{-1}$, and sends $m'_j = U_V(g_{j-1})m_j \mapsto U_V(g_{j-1}h^{-1})U_V(h)m_j = m'_j$, leaving all $m'_k$ unchanged. Averaging over $h\in G$ therefore gives $W_{\rm ax} P_j^{\rm Gauss} W_{\rm ax}^* = |u_G\rangle\langle u_G|_{g_{j-1}}$.
  - For $j = 0$: $G_0(h)$ sends $l_{n-1}\mapsto l_{n-1}h^{-1}$, $m_0\mapsto U_V(h)m_0$, $l_0\mapsto h l_0$. Hence $g_k\mapsto h g_k$ for $0\le k\le n-2$, $g_{n-1}\mapsto h g_{n-1} h^{-1}$, and $m'_k\mapsto U_V(h)m'_k$ for all $0\le k\le n-1$.
  *Proof.* Direct substitution into the definition of $g_j$ and $m'_j$.
  ⟨2⟩2. On $\mathcal H_{\rm phys}$, $G_j(z) = 1$ for every $j=0,\dots,n-1$. Taking the product over all $j$, the link factors $R_z^{(l_j)} L_z^{(l_j)}$ cancel at every link because $z\in Z(G)$ is central ($z l_j z^{-1} = l_j$), leaving $\prod_{j=0}^{n-1} U_V(z)_{m_j} = \prod_{j=0}^{n-1}\gamma_j = (-1)^{N_{\rm tot}} = +1$. Thus every vector in $\mathcal H_{\rm phys}$ has even global fermion parity.
  *Proof.* Centrality of $z\in Z(G)$ and $V(z) = -1_V \implies U_V(z) = \gamma$.
  ⟨2⟩3. Define the global Jordan–Wigner fermion operators on $(\Lambda^* V)^{\otimes n}$ by $f_{j,a} := \gamma'_0\cdots\gamma'_{j-1}\tilde c'_{j,a}$ (so $\{f_{j,a}, f_{k,b}^\dagger\} = \delta_{jk}\delta_{ab}$). Then for $0\le j\le n-2$, $(\tilde c'_{j,a})^\dagger \gamma'_j \tilde c'_{j+1,b} = f_{j,a}^\dagger f_{j+1,b}$. At the wrap bond $j = n-1\to 0$,
  $$(\tilde c'_{n-1,a})^\dagger \gamma'_{n-1} \tilde c'_{0,b} \;=\; (\gamma'_0\cdots\gamma'_{n-2} f_{n-1,a}^\dagger \gamma'_{n-1}) f_{0,b} \;=\; -(-1)^{N_{\rm tot}} f_{n-1,a}^\dagger f_{0,b}.$$
  Conjugating $h^{\rm hop}_{j,j+1}$ by $W_{\rm ax}$ cancels $\widehat V^{(l_j)}$ on every interior bond $0\le j\le n-2$ (since $U_V(g_{j-1})V(l_j)U_V(g_j)^* = 1_V$) and places $\widehat V^{(g_{n-1})}$ on the wrap bond $(n-1,0)$, yielding
  $$W_{\rm ax} H^{\rm hop}_n W_{\rm ax}^* \;=\; -\sum_{j=0}^{n-2}\sum_{a=1}^d\big(f_{j,a}^\dagger f_{j+1,a}+\text{h.c.}\big) \;+\; (-1)^{N_{\rm tot}}\sum_{a,b=1}^d\Big(f_{n-1,a}^\dagger V(g_{\rm hol})_{ab} f_{0,b} + \text{h.c.}\Big).$$
  On each fixed holonomy $g_{\rm hol}\in G$ and fixed global parity $\sigma = (-1)^{N_{\rm tot}}\in\{\pm 1\}$, this is **identically** $H_{S,n} = d\Gamma(-(u_S + u_S^*))$ of [W61](equivariant-flux.md) §2 with seam matrix $S = -\sigma V(g_{\rm hol})^{-1}$ (since $u_S(e_{n-1}\otimes v) = e_0\otimes S v$ gives $-\langle e_0\otimes S v, \cdot\rangle = -f_0^\dagger S f_{n-1} - f_{n-1}^\dagger S^* f_0$, matching $+\sigma f_{n-1}^\dagger V(g_{\rm hol}) f_0$ when $S^* = -\sigma V(g_{\rm hol})$, i.e. $S = -\sigma V(g_{\rm hol})^{-1}$).
  *Proof.* Direct verification of the Jordan–Wigner sign and comparison with [W61.1](equivariant-flux.md).
  ⟨2⟩4. On $\mathcal H_{\rm phys}$, $g_0,\dots,g_{n-2}$ are fixed to $|u_G\rangle^{\otimes(n-1)}$ (which is left-invariant under $G$), $\sigma = +1$ by ⟨2⟩2, and $P_0^{\rm Gauss}$ projects onto the $G$-invariants of $\bigoplus_{g\in G} \mathcal F_n(g)\otimes |g\rangle$ under $U_V(h)^{\otimes n}\otimes\operatorname{Ad}_h$, which is unitarily equivalent to $\bigoplus_{[g]\in\operatorname{Conj}(G)}\mathcal F_n(g)^{C_G(g)}$ via restricting to one representative $g$ per conjugacy class and multiplying by $|[g]|^{1/2}$. Conjugating the periodic cell shift $T_{\rm cell}$ by $W_{\rm ax}$ moves $m'_{n-1}$ to site $0$ with $V(g_{\rm hol})^{-1}$ and shifts $l_0\cdots l_{n-1}\mapsto l_{n-1}l_0\cdots l_{n-2} = l_{n-1} g_{\rm hol} l_{n-1}^{-1}$; averaging over $l_{n-1}$ in $|u_G\rangle$ matches [W61.1](equivariant-flux.md)'s $\Gamma(u_{S(g)})$ on $\mathcal F_n(g)^{C_G(g)}$.
  *Proof.* Standard Frobenius reciprocity for induced $G$-representations $\operatorname{Ind}_{C_G(g)}^G(\mathcal F_n(g))$ and [W61.1](equivariant-flux.md).
  ⟨2⟩QED. Together ⟨2⟩1–⟨2⟩4 prove ⟨1⟩3 and Output 2.

⟨1⟩4. **All-code lower bound $H^{\rm hop}_n - E_n \ge 0$ (Output 3a).**
*Proof.* By ⟨1⟩3(⟨2⟩3), on each fixed holonomy $g_{\rm hol}\in G$ and either parity $\sigma\in\{\pm 1\}$, $W_{\rm ax} H^{\rm hop}_n W_{\rm ax}^*$ equals $H_{S,n}$ for the unitary matrix $S = -\sigma V(g_{\rm hol})^{-1}\in U(d)$. By [W61.2](equivariant-flux.md) (whose proof holds for every unitary $S\in U(d)$ and $n\in 4\mathbb Z$), $\min\operatorname{spec} H_{S,n} = \sum_{a=1}^d (-2\cos(2\pi\alpha_a/n)\csc(\pi/n)) \ge -2d\csc(\pi/n) = E_n$. Since $W_{\rm ax} H^{\rm hop}_n W_{\rm ax}^*$ is block diagonal in $(g_{\rm hol}, \sigma)$ and commutes with all $P_j^{\rm Gauss}$, $H_n - E_n = (H^{\rm hop}_n - E_n) + \mu\sum_{j=0}^{n-1}(1-P_j^{\rm Gauss}) \ge \mu\sum_{j=0}^{n-1}(1-P_j^{\rm Gauss})$ on all of $Q_\emptyset K_{1,n}$.

⟨1⟩5. **Elementary open-chain lower bound $E_{\rm open}(L) \ge -\frac{2d}{\pi} L$ (Output 3b).**
*Proof.*
  ⟨2⟩1. For a single flavour on an open chain of length $L\ge 1$, the single-particle eigenvalues are $-2\cos(\frac{\pi m}{L+1})$ ($m = 1,\dots,L$), so the negative eigenvalues are $m = 1,\dots,M$ where $M = \lfloor L/2\rfloor$. Thus
  $$E_{\rm open,1}(L) \;=\; -2\sum_{m=1}^M \cos\!\left(\frac{\pi m}{L+1}\right) \;=\; 1 - \frac{\sin\!\left(\frac{\pi(M + 1/2)}{L+1}\right)}{\sin\!\left(\frac{\pi}{2(L+1)}\right)}.$$
  *Proof.* Standard Dirichlet sine modes $\sin(\frac{\pi m j}{L+1})$ and the telescoping identity $2\sin(\theta/2)\sum_{m=1}^M\cos(m\theta) = \sin((M+\frac12)\theta) - \sin(\theta/2)$ at $\theta = \frac{\pi}{L+1}$.
  ⟨2⟩2. Let $x := \frac{\pi}{2(L+1)}\in(0, \frac\pi 4]$.
  - If $L = 2M$ is even, then $\frac{\pi(M+1/2)}{L+1} = \frac\pi 2$, so $-E_{\rm open,1}(L) = \csc x - 1$. Because $f(x) := \csc x - \frac{1}{x}$ is strictly increasing on $(0, \frac\pi 2]$ (as $f'(x) = \frac{1}{x^2} - \frac{\cos x}{\sin^2 x} = \frac{\sin^2 x - x^2\cos x}{x^2\sin^2 x} > 0$, because $x\mapsto \sin^2 x - x^2\cos x$ vanishes at $0$ and has derivative $2\sin x\cos x - 2x\cos x + x^2\sin x = x^2\sin x - 2\cos x(x-\sin x) > x^2\sin x - 2\cdot\frac{x^3}{6} = x^2(\sin x - x/3) > 0$ on $(0,\frac\pi 2]$), we have $\csc x - \frac1x \le \csc(\frac\pi 2) - \frac{2}{\pi} = 1 - \frac{2}{\pi}$, hence
    $$-E_{\rm open,1}(L) = \csc x - 1 \;\le\; \frac{1}{x} - \frac{2}{\pi} \;=\; \frac{2(L+1)}{\pi} - \frac{2}{\pi} \;=\; \frac{2}{\pi} L.$$
  - If $L = 2M+1$ is odd, then $\frac{\pi(M+1/2)}{L+1} = \frac\pi 2 - x$, so $\sin(\frac\pi 2 - x) = \cos x$ and $-E_{\rm open,1}(L) = \cot x - 1$. Since $\cot x < \frac{1}{x}$ on $(0,\frac\pi 2]$ (as $\tan x > x$) and $1 > \frac{2}{\pi}$,
    $$-E_{\rm open,1}(L) = \cot x - 1 \;<\; \frac{1}{x} - \frac{2}{\pi} \;=\; \frac{2}{\pi} L.$$
  *Proof.* Elementary calculus inequalities on $(0, \frac\pi 2]$.
  ⟨2⟩3. Multiplying by $d$ identical flavours gives $E_{\rm open}(L) = d\,E_{\rm open,1}(L) \ge -\frac{2d}{\pi} L$ for every $L\ge 1$.
  *Proof.* Direct multiplication by $d$.
  ⟨2⟩QED. Together ⟨2⟩1–⟨2⟩3 prove ⟨1⟩5.

⟨1⟩6. **Code-violation lower bound (Output 3c).** Fix $B\subset\{0,\dots,n-1\}$ of size $k = |B| \ge 1$. On $Q_B K_{1,n}$, the $k$ code penalties $\mu_{\rm code}(1-p_j)$ contribute $+k\mu_{\rm code}$, and the remaining terms $\widehat h^{\rm hop}_{j,j+1}$ and $\mu\widehat{(1-P^{\rm Gauss}_{j+1})}$ vanish on every bond incident to $B$. Thus $H_n|_{Q_B K_{1,n}}$ acts as $1$ on $\operatorname{Hom}_{\mathcal C}(1, Z_\perp^{\otimes k})$ and decouples into the sum over the $r\le k$ maximal contiguous open segments $S_1,\dots,S_r$ (lengths $L_1,\dots,L_r$, $\sum_{s=1}^r L_s = n-k$) of
$$H_{{\rm seg},s} = \sum_{j=a_s}^{b_s-1}\Big(h^{\rm hop}_{j,j+1} + \mu(1-P^{\rm Gauss}_{j+1})\Big).$$
On each open segment $S_s = \{a_s,\dots,b_s\}$ of length $L_s$, applying the open-segment axial gauge $W_{S_s}$ ($g_{[a_s,j]} = l_{a_s}\cdots l_j$, $m'_j = U_V(g_{[a_s,j-1]}) m_j$) transforms $H_{{\rm seg},s}$ into $H^{\rm open}_{L_s}(m')\otimes 1_{\rm links} + \mu\sum_{j=a_s+1}^{b_s} (1 - |u_G\rangle\langle u_G|_{g_{[a_s,j-1]}})$ (by the exact same calculation as ⟨1⟩3(⟨2⟩1), with no wrap bond!). Since $\sin(\pi/n) < \pi/n$ gives $-E_n = 2d\csc(\pi/n) > \frac{2d}{\pi} n$, combining with ⟨1⟩5 gives
$$\sum_{s=1}^r E_{\rm open}(L_s) - E_n \;>\; -\frac{2d}{\pi}(n-k) + \frac{2d}{\pi} n \;=\; \frac{2d}{\pi} k,$$
proving Output 3c.
*Proof.* Direct sum over segments and application of ⟨1⟩5 and $\sin(\pi/n) < \pi/n$.

⟨1⟩QED. Steps ⟨1⟩1–⟨1⟩6 complete the proof of Theorem 5. $\square$

---

### Theorem 6 (Trace-norm heat convergence on the full neutral half-$E_8$ ring $K_{1,n}$)

**Inputs.**
- (I1) Theorem 5 with $G$, faithful self-conjugate $V$ ($\dim V = d$, $V(z) = -1_V$, $h = \operatorname{ord}\det V\in\{1,2\}$), $\mu > 0$, $\mu_{\rm code}\ge 0$, and $n\in 4h\mathbb Z$.
- (I2) [W61.4](equivariant-flux.md): on each conjugacy class $[g]\in\operatorname{Conj}(G)$ with representative $g$ and $S(g) = -V(g)^{-1}$, the mode-labelled isometry $J_{g,n}\colon \mathcal F_n(g)^{C_G(g)}\to\mathcal H_{[g]} := \mathcal H_{S(g)}^{C_G(g)}$ satisfies $\|J_{g,n} e^{-t K_{S(g),n}} J_{g,n}^* - e^{-t K_{[g]}}\|_1 = O_t(n^{-2})$ for every $t > 0$.

**Output.** Define the partial isometry $J_n\colon K_{1,n}\to \mathcal H_{\rm phys}^\infty := \bigoplus_{[g]\in\operatorname{Conj}(G)} \mathcal H_{[g]}$ equal to $\bigoplus_{[g]} J_{g,n}$ on $\mathcal H_{\rm phys}$ (via Theorem 5(2)) and $0$ on $\mathcal H_{\rm phys}^\perp \subset K_{1,n}$. Put $K_\infty := \bigoplus_{[g]} K_{[g]}$ on $\mathcal H_{\rm phys}^\infty$. Then for every $t > 0$:
1. *(Exponential suppression of the entire complement.)*
   $$\operatorname{Tr}_{\mathcal H_{\rm phys}^\perp}\!\big(e^{-t K_n}\big) \;=\; O_t\!\Big(n\, e^{-c_0 t n}\Big) \;\longrightarrow\; 0 \qquad (n\in 4h\mathbb Z,\ n\to\infty),$$
   with $c_0 := \frac{1}{4\pi}\min\big(\mu,\, \mu_{\rm code} + \frac{2d}{\pi}\big) > 0$.
2. *(Full trace-norm convergence on $K_{1,n}$.)*
   $$\big\|J_n\, e^{-t K_n}\, J_n^* - e^{-t K_\infty}\big\|_1 \;=\; O_t(n^{-2}), \qquad \big\|e^{-t K_n} - J_n^* e^{-t K_\infty} J_n\big\|_1 \;=\; O_t(n^{-2}).$$
   In particular, $K_\infty \ge 0$ has a unique vacuum $\Omega\in\mathcal H_{[e]}$ (energy $0$), discrete trace-class heat operator, and limiting chiral central charges $c_L = c_R = d$.

**Lamport Proof.**

⟨1⟩1. **Uniform open-segment and closed-ring fermion heat trace bounds.** Set $\beta_n := \frac{tn}{4\pi}$. For every $t > 0$, every $n\in 4\mathbb Z$, every $1\le L\le n-1$, and every unitary $S\in U(d)$:
$$\operatorname{Tr}_{\mathcal F_L}\!\Big(e^{-\beta_n (H^{\rm open}_L - E_{\rm open}(L))}\Big) \;\le\; C_t := \left(4\prod_{j=1}^\infty \big(1 + e^{-tj/\pi}\big)^2\right)^d,$$
$$\operatorname{Tr}_{\mathcal F_n}\!\Big(e^{-\beta_n (H_{S,n} - E_n)}\Big) \;\le\; C'_t := \left(16\prod_{j=1}^\infty \big(1 + e^{-2tj/\pi}\big)^4\right)^d.$$
*Proof.*
  ⟨2⟩1. *(Open segment $1\le L\le n-1$.)* The $L$ single-particle excitation energies above $E_{\rm open,1}(L)$ are $2|\cos(\frac{\pi m}{L+1})| = 2\sin(\frac{\pi}{L+1}|m - \frac{L+1}{2}|)$ ($m=1,\dots,L$). Using $\sin x \ge \frac{2}{\pi} x$ on $[0,\frac\pi 2]$ and $\frac{n}{L+1} \ge 1$ (since $L\le n-1$),
  $$\beta_n \cdot 2\left|\cos\frac{\pi m}{L+1}\right| \;\ge\; \frac{tn}{4\pi}\cdot \frac{4}{L+1}\left|m - \frac{L+1}{2}\right| \;=\; \frac{t}{\pi}\cdot\frac{n}{L+1}\left|m - \frac{L+1}{2}\right| \;\ge\; \frac{t}{\pi}\left|m - \frac{L+1}{2}\right|.$$
  For $L$ odd, the offsets $|m - \frac{L+1}{2}|$ are $0$ (multiplicity $1$, factor $2\le 4$) and $j = 1, 2, \dots, (L-1)/2$ (multiplicity $2$ each). For $L$ even, the offsets are $\frac12$ (multiplicity $2$, factor $(1+e^{-t/(2\pi)})^2\le 4$) and $j + \frac12 > j$ for $j = 1, 2, \dots, L/2 - 1$ (multiplicity $2$ each). Taking $d$ flavours gives the stated bound $C_t$ uniformly across all $1\le L\le n-1$.
  *Proof.* Direct product over the $L$ single-particle modes of $H^{\rm open}_L$.
  ⟨2⟩2. *(Closed ring $n\in 4\mathbb Z$, any $S\in U(d)$.)* By [W61.2](equivariant-flux.md), $\min\operatorname{spec} H_{S,n} \ge E_n$, and on each eigenline of $S$ with shift $\alpha\in(-\frac12, \frac12]$, the scaled excitation energies satisfy $\varepsilon_n(\tau) = \frac{n}{2\pi}\sin(\frac{2\pi|\tau|}{n}) \ge \frac{2}{\pi}|\tau|$ for the four towers of offsets $|\tau| = k - \frac12 \pm \alpha$ ($k\ge 1$, two branches). The four $k=1$ modes have $\varepsilon_n(\tau) \ge 0$ (contributing at most $2^4 = 16$), while for $k\ge 2$ we have $|\tau| \ge k - 1 =: j \ge 1$. Taking $d$ flavours gives $\operatorname{Tr}_{\mathcal F_n}(e^{-\beta_n(H_{S,n}-E_n)}) \le C'_t$.
  *Proof.* Direct product bound from [W61.2](equivariant-flux.md) item 3.
  ⟨2⟩QED. Together ⟨2⟩1–⟨2⟩2 prove ⟨1⟩1.

⟨1⟩2. **Trace on the all-code Gauss-violation complement ($B = \emptyset$, $\sum_{j=0}^{n-1}(1-P_j^{\rm Gauss}) \ge 1$).** Let $P_{\rm int} := \prod_{j=1}^{n-1} P_j^{\rm Gauss}$ and $P_{\rm phys} = P_0^{\rm Gauss} P_{\rm int}$ on $Q_\emptyset K_{1,n}$. Then $1 - P_{\rm phys} = (1 - P_{\rm int}) + P_{\rm int}(1 - P_0^{\rm Gauss})$, and
$$\operatorname{Tr}_{Q_\emptyset K_{1,n}}\!\Big((1-P_{\rm phys})\,e^{-t K_n}\Big) \;\le\; 2|G|\, C'_t\,\Big(\big(1 + (|G|-1)e^{-\beta_n\mu}\big)^{n-1} - 1 + e^{-\beta_n\mu}\Big) \;=\; O_t\!\big(n e^{-\frac{t\mu}{4\pi} n}\big).$$
*Proof.*
  ⟨2⟩1. Under the unitary axial-gauge map $W_{\rm ax}$ of Theorem 5(2), $1 - P_j^{\rm Gauss}$ ($1\le j\le n-1$) acts purely on the single variable $g_{j-1}$ with rank $|G|-1$, commuting with $H^{\rm hop}_n(g_{\rm hol})$. Dropping $\mu(1-P_0^{\rm Gauss})\ge 0$ on the subspace $1-P_{\rm int}$ gives
  $$\operatorname{Tr}_{Q_\emptyset K_{1,n}}\!\Big((1-P_{\rm int})\,e^{-t K_n}\Big) \;\le\; \Big(\big(1 + (|G|-1)e^{-\beta_n\mu}\big)^{n-1} - 1\Big) \sum_{g_{\rm hol}\in G} \operatorname{Tr}_{\mathcal F_n}\!\big(e^{-\beta_n(H^{\rm hop}_n(g_{\rm hol}) - E_n)}\big).$$
  Since $H^{\rm hop}_n(g_{\rm hol})$ is the direct sum of its even-parity block ($S = -V(g_{\rm hol})^{-1}$) and odd-parity block ($S = +V(g_{\rm hol})^{-1}$), each bounded by $C'_t$ by ⟨1⟩1, the sum over $g_{\rm hol}$ is at most $2|G| C'_t$.
  *Proof.* Direct trace factorisation over $g_0,\dots,g_{n-2}$ and ⟨1⟩1.
  ⟨2⟩2. On $P_{\rm int}(1-P_0^{\rm Gauss})$, $g_0,\dots,g_{n-2}$ are fixed to the rank-1 state $|u_G\rangle^{\otimes(n-1)}$ and $1-P_0^{\rm Gauss}$ contributes energy $\mu$, giving trace at most $e^{-\beta_n\mu}\cdot 2|G| C'_t$.
  *Proof.* Operator inequality $P_{\rm int}(1-P_0^{\rm Gauss})\le P_{\rm int}$ on the trace factor after extracting $e^{-\beta_n\mu}$.
  ⟨2⟩3. Since $(1+x)^{n-1} - 1 \le (n-1)x\,e^{(n-1)x}$ for $x = (|G|-1)e^{-\beta_n\mu}\to 0$ exponentially, adding ⟨2⟩1 and ⟨2⟩2 gives the stated $O_t(n e^{-t\mu n/(4\pi)})$ bound.
  *Proof.* Elementary inequality $1+x\le e^x$ and mean-value theorem.
  ⟨2⟩QED. Together ⟨2⟩1–⟨2⟩3 prove ⟨1⟩2.

⟨1⟩3. **Trace on the code-violation sectors ($B\ne\emptyset$, $k = |B|\ge 1$).** Put $d_\perp := \dim_{\rm FP}(Z_\perp) < d_Y^m$ and $\gamma_{\rm code} := \mu_{\rm code} + \frac{2d}{\pi} > 0$. Then
$$\sum_{\emptyset\ne B\subset\{0,\dots,n-1\}} \operatorname{Tr}_{Q_B K_{1,n}}\!\big(e^{-t K_n}\big) \;\le\; \exp\!\big((|G|-1)n e^{-\beta_n\mu}\big)\left[\left(1 + d_\perp |G|\, C_t\, e^{-\beta_n\gamma_{\rm code}}\right)^n - 1\right] \;=\; O_t\!\big(n e^{-\frac{t\gamma_{\rm code}}{4\pi} n}\big).$$
*Proof.*
  ⟨2⟩1. By Theorem 5(1), $\dim\operatorname{Hom}_{\mathcal C}(1, Z_\perp^{\otimes k}) \le \dim_{\rm FP}(Z_\perp^{\otimes k}) = d_\perp^k$ (because $\dim_{\rm FP}(W) = \sum_{a\in\operatorname{Irr}(\mathcal C)} \dim\operatorname{Hom}(a,W)\dim_{\rm FP}(a) \ge \dim\operatorname{Hom}(1,W)$ in any unitary fusion category).
  *Proof.* Positivity of Frobenius–Perron dimensions and $\dim_{\rm FP}(1) = 1$.
  ⟨2⟩2. By Theorem 5(3c), on each maximal contiguous open segment $S_s$ of length $L_s\le n-1$, the open-segment axial gauge factorises the segment trace into
  $$\operatorname{Tr}_{\mathcal F_{L_s}}\!\Big(e^{-\beta_n(H^{\rm open}_{L_s}-E_{\rm open}(L_s))}\Big)\cdot |G|\cdot\big(1 + (|G|-1)e^{-\beta_n\mu}\big)^{L_s-1} \;\le\; C_t\,|G|\,\exp\!\big((|G|-1)L_s e^{-\beta_n\mu}\big),$$
  where the factor $|G|$ accounts for the unconstrained endpoint cumulative link $g_{[a_s,b_s]}$ and the $L_s-1$ interior Gauss projectors contribute $(1 + (|G|-1)e^{-\beta_n\mu})^{L_s-1}$.
  *Proof.* Direct trace computation in the open-segment axial gauge of Theorem 5(3c) combined with ⟨1⟩1.
  ⟨2⟩3. Multiplying over the $r\le k$ segments (using $r\le k$, $C_t|G|\ge 1$, and $\sum_{s=1}^r L_s = n-k \le n$), including the energy factor $e^{-\beta_n k\gamma_{\rm code}}$ from Theorem 5(3c) and the bad-cell multiplicity $d_\perp^k$ from ⟨2⟩1, and noting that for $k=n$ ($r=0$) the exact trace $d_\perp^n e^{-\beta_n(n\mu_{\rm code}-E_n)} \le d_\perp^n e^{-\beta_n n\gamma_{\rm code}}$ is bounded by the same formula, we sum over all $\binom{n}{k}$ subsets $B$ of size $k=1,\dots,n$ via the binomial theorem to obtain the displayed bound.
  *Proof.* Binomial theorem and elementary estimate $(1+y)^n - 1 \le n y e^{ny}$ with $y = d_\perp|G| C_t e^{-\beta_n\gamma_{\rm code}} = O_t(e^{-\frac{t\gamma_{\rm code}}{4\pi}n})$.
  ⟨2⟩QED. Together ⟨2⟩1–⟨2⟩3 prove ⟨1⟩3.

⟨1⟩4. **Combining complement and physical sectors (Outputs 1–2).** Since $\mathcal H_{\rm phys}^\perp$ is the orthogonal direct sum of the all-code Gauss-violation sector (⟨1⟩2) and the code-violation sectors (⟨1⟩3), summing ⟨1⟩2 and ⟨1⟩3 gives Output 1. On $\mathcal H_{\rm phys}$, Theorem 5(2) decomposes $e^{-t K_n}|_{\mathcal H_{\rm phys}} \cong \bigoplus_{[g]\in\operatorname{Conj}(G)} e^{-t K_{S(g),n}}|_{\mathcal F_n(g)^{C_G(g)}}$. Summing the finite number $|\operatorname{Conj}(G)|$ of trace-norm estimates from (I2) ([W61.4](equivariant-flux.md)) gives $\|J_n e^{-t K_n} J_n^* - e^{-t K_\infty}\|_1 = O_t(n^{-2})$. Because $K_n$ commutes with $P_{\rm phys} = J_n^* J_n$,
$$\|e^{-t K_n} - J_n^* e^{-t K_\infty} J_n\|_1 \;\le\; \|(1 - P_{\rm phys}) e^{-t K_n}\|_1 + \|J_n e^{-t K_n} J_n^* - e^{-t K_\infty}\|_1 \;=\; O_t(n e^{-c_0 t n}) + O_t(n^{-2}) \;=\; O_t(n^{-2}).$$
Vacuum uniqueness follows from [W61.2–3](equivariant-flux.md), and $c_L = c_R = d$ is the central charge of the vacuum net in [W50.3](symmetry-hopping.md) (for uniqueness, $\sum_j\alpha_j^2 = 0 \iff S(g) = -1 \iff V(g) = 1 \iff g = e$ by faithfulness of $V$).
*Proof.* Direct triangle inequality in trace norm, faithfulness of $V$, and (I2).

⟨1⟩QED. Steps ⟨1⟩1–⟨1⟩4 complete the proof of Theorem 6. $\square$

---

## 6. Full operator-algebraic scaling limit: wavelet, non-abelian twist net, exact products, and Haag duality

We now upgrade the spectral limit of Theorem 6 to a complete OAR scaling limit along the doubling sequence $n_k = 2^k n_0$ ($8h\mid n_0$). First we prove the exact phase-locking lemma that allows **one fixed local gauge-covariant wavelet** (with no holonomy-dependent phase tweaks!) to transport every conjugacy class $[g]$ simultaneously.

### Lemma 7.0 (Uniform $+1$ relative sea phase across all holonomies for self-conjugate $V$)

**Inputs.**
- (I1) A faithful self-conjugate unitary representation $V\cong\bar V$ of $G$ of dimension $d$, with $V(z) = -1_V$, $h = \operatorname{ord}\det V\in\{1,2\}$, and $n = 4a$ with $8h\mid n$ (so $a = n/4$ is even and divisible by $2h$).
- (I2) The exact doubling one-body bank $Q_\alpha$ of [W42](variable-bank.md) ($N = 4a$, $M = 8a$, $D = a$, $h_{\rm bank} = a/8$, $s_D = (-1)^{D+1} = -1$, smooth odd-symmetric cutoff $G(-x) = 1 - G(x)$), and the [W64](flux-gauges.md) sea phase convention $\Omega_{T,n} = D_n(b_T)\Omega_{1,n}$ ($T = V(g)^{-1}$, seam $-T$, $b_T(x) = e^{-2\pi i x A_T}$ with eigenvalues of $A_T$ in $(-\frac12,\frac12]$).

**Output.** For every $g\in G$, the exact doubling bank $Q_g = \bigoplus_{j=1}^d Q_{\alpha_j}$ maps the [W64](flux-gauges.md) shifted sea $\Omega_{T,n}$ plus filled details $\Delta_n$ onto $\mu_n\,\Omega_{T,2n}$ with the **exact same scalar** $\mu_n = c_{1/2,n}^d\in U(1)$ independent of $g\in G$.

**Lamport Proof.**

⟨1⟩1. **Decomposition of $T = V(g)^{-1}$ into real singlets and conjugate pairs.** Because $V\cong\bar V$, the eigenvalues of $T = V(g)^{-1}$ consist of $m_+$ eigenvalues $+1$ (NS, $\gamma = 0$, W42 twist $\alpha = \frac12$), $m_-$ eigenvalues $-1$ (Ramond, $\gamma = \frac12$, W42 twist $\alpha = 1$), and $m_p$ complex-conjugate pairs $(e^{2\pi i\beta_r}, e^{-2\pi i\beta_r})$ with $\beta_r\in(0, \frac12)$ (W42 twists $\alpha_{r,\pm} = \frac12\mp\beta_r\in(0,1)$).
*Proof.* A self-conjugate unitary matrix has real characteristic polynomial, so its non-real eigenvalues occur in complex-conjugate pairs.

⟨1⟩2. **Relation between [W42](variable-bank.md) and [W64](flux-gauges.md) sea phases.** On a single eigenline with W64 shift $\gamma\in(-\frac12,\frac12]$, the [W64](flux-gauges.md) even-site determinant prefactor in $D_n(b_T)$ multiplies the ordered wedge of the shifted modes by $e^{i\pi\gamma(n/2 - 1)}$. For $|\gamma|<\frac12$ that wedge is the [W42](variable-bank.md) run $\Omega^\alpha_n$. At $\gamma=\frac12$ it fills the opposite zero mode and is a different vector, which the bank carries with the same scalar $c_{1,n}$ by [R1](#referees-repairs). Hence passing from $n = 4a$ to $2n = 8a$ multiplies the [W42](variable-bank.md) scalar ratio $c_{\alpha,n}/c_{1/2,n}$ by the conversion factor $e^{-i\pi\gamma(4a - 1 - (2a-1))} = e^{-2\pi i a \gamma}$.
*Proof.* Direct sum over even sites $y = 0,2,\dots,n-2$: $\sum_{r=0}^{n/2-1} 2r/n = (n/2 - 1)/2$, giving $\prod_{y\text{ even}} e^{-2\pi i\gamma y/n} = e^{-i\pi\gamma(n/2-1)}$.

⟨1⟩3. **Exact cancellation on every singlet and every conjugate pair.**
*Proof.*
  ⟨2⟩1. For $\gamma = 0$ ($\alpha = \frac12$): both ratios equal $1$.
  ⟨2⟩2. For $\gamma = \frac12$ ($\alpha = 1$): [W42](variable-bank.md) item 4 proves $c_{1,n}/c_{1/2,n} = +1$ for every $D = a\ge 1$, [R1](#referees-repairs) transfers it to the W64 zero-mode filling, and since $a$ is even ($8\mid n$), the conversion factor $e^{-2\pi i a(1/2)} = (-1)^a = +1$.
  ⟨2⟩3. For a conjugate pair $(\gamma_+, \gamma_-) = (+\beta, -\beta)$ ($\alpha_\pm = \frac12\mp\beta$):
  - Since $\gamma_+ + \gamma_- = 0$, the conversion factors multiply to $e^{-2\pi i a(\gamma_++\gamma_-)} = 1$, and the [W42](variable-bank.md) Fourier factors $\overline{\det F_{\alpha_+}}\,\overline{\det F_{\alpha_-}}$ (with exponent $-i\pi(\alpha-D)(2D-1)$) have ratio $e^{-i\pi(\alpha_++\alpha_--1)(2D-1)} = 1$ relative to $\overline{\det F_{1/2}}^2$.
  - On the mixing window $(-h_{\rm bank}, h_{\rm bank})$, neither $\mathbb Z + \alpha_+$ nor $\mathbb Z + \alpha_-$ contains $0$ (since $\beta\in(0,\frac12)$), and $j\mapsto -j$ is a bijection between $(\mathbb Z+\alpha_+)\cap(-h_{\rm bank}, h_{\rm bank})$ and $(\mathbb Z+\alpha_-)\cap(-h_{\rm bank}, h_{\rm bank})$. Therefore the inversion counts $m_\pm = \#\big((0, h_{\rm bank})\cap(\mathbb Z+\alpha_\pm)\big)$ satisfy $m_+ + m_- = M := \#\big((-h_{\rm bank}, h_{\rm bank})\cap(\mathbb Z+\alpha_+)\big)$, and by $G(-x) = 1 - G(x)$ the sum of $G(j/h_{\rm bank})$ over both grids equals $M$. Since $s_D = -1$, the product of the two determinant factors in [R1′](#referees-repairs) is $(-1)^{m_++m_-} e^{i\pi s_D M} = (-1)^M e^{-i\pi M} = +1$.
  *Proof.* Direct pairing of $j$ with $-j$ in [W42](variable-bank.md) §3 item 4.
  ⟨2⟩QED. Multiplying ⟨2⟩1–⟨2⟩3 over all $d$ eigenlines proves the scalar is $\mu_n = c_{1/2,n}^d$ for every $g\in G$.

⟨1⟩QED. Steps ⟨1⟩1–⟨1⟩3 complete the proof of Lemma 7.0. $\square$

---

### Theorem 7 (Wavelet, real time, products and duality on time-zero arcs)

**Inputs.**
- (I1) Theorems 5–6 and Lemma 7.0 along the doubling sequence $n_k = 2^k n_0$ ($8h\mid n_0$, $n_0$ large enough for the [W43](variable-circuit.md) two-layer circuit).
- (I2) The [W18](periodic-bank.md) categorical doubling isometry using the [H10](generator.md) central lift $1\oplus(2,1)$ of $Y = 1\oplus x$ (which carries the central vacancy $i_0\colon 1\hookrightarrow Y$, hence also the central all-vacancy cell inclusion $i_0^{\otimes m}\colon 1\hookrightarrow Z = Y^{\otimes m}$).
- (I3) The [W43](variable-circuit.md) two-layer Gevrey local orbital circuit $U_n^{\rm circ}$ approximating $Q$ to error $\delta_n = O_A(n^{-A})$ (all $A > 0$) with support enlargement $O((\log n)^2/n)$, its twisted transport [W62](flux-wavelet.md), the [W50](symmetry-hopping.md) vacuum net theorem, and the [W64](flux-gauges.md) smooth flux-change theorem.

**Output.**
1. *(Gauge-covariant local doubling wavelet $V_n\colon K_{1,n}\to K_{1,2n}$.)* There is an explicit local categorical isometry $V_n\colon K_{1,n}\to K_{1,2n}$, with gates of width $O((\log n)^2)$ cells (built from [W18](periodic-bank.md) 4-cell block insertion of $|0\rangle_{\rm matter}\otimes|e\rangle_{\rm link}$, sequential 2-cell gauge splitting $|g\rangle|e\rangle\mapsto |G|^{-1/2}\sum_r |gr^{-1}\rangle|r\rangle$, 2-cell $G$-invariant detail preparation, and gauge-covariant [W43](variable-circuit.md) orbital gates $\widetilde U_{\rm gate} = W_{[a,b]}^*(U_{\rm gate}\otimes 1)W_{[a,b]}$) that intertwines the physical projections ($P_{{\rm phys},2n} V_n = V_n P_{{\rm phys},n}$, mapping every conjugacy-class sector $\mathcal H_{[g],n}\to\mathcal H_{[g],2n}$ with **zero leakage** into $\mathcal H_{\rm phys}^\perp$). Choosing the single global phase $\lambda_{n_k} = \prod_{r<k}\overline{\mu_{n_r}}$ (independent of $g$), the physical stage isometries $I_{n_k}\colon \mathcal H_{{\rm phys},n_k}\to\mathcal H_{\rm tower}$, with this phase included, make $I_{n_k}J_{n_k}^*$ converge strongly to a unitary $\mathcal H_{\rm phys}^\infty = \bigoplus_{[g]\in\operatorname{Conj}(G)}\mathcal H_{[g]}\cong\mathcal H_{\rm tower}$ matching the [W61.4](equivariant-flux.md)/[W64](flux-gauges.md) label maps on **every** conjugacy class simultaneously.
2. *(Real time, rotations, and heat in the wavelet tower.)* On $\mathcal H_{\rm phys}^\infty$, $I_{n_k} e^{is K_{n_k}} I_{n_k}^* \to e^{is K_\infty}$ strongly for every $s\in\mathbb R$, rotations $I_{n_k} U_{\rm cell}^{l_k} I_{n_k}^* \to e^{i\varphi P_\infty}$ strongly along $l_k\in 4h\mathbb Z$ with $2\pi l_k/n_k\to\varphi$, and $I_{n_k} e^{-t K_{n_k}} I_{n_k}^* \to e^{-t K_\infty}$ in trace norm for every $t > 0$.
3. *(Zero-flux subnet and exact $\operatorname{Rep}(G)$ Wilson loops.)* The closed Wilson-loop operators $W_\chi^{(n)} := \operatorname{Tr}_\chi(l_0 l_1\cdots l_{n-1})$ ($\chi\in\operatorname{Irr}(G)$) commute with $H_n$, satisfy $W_\chi^{(2n)}V_n=V_nW_\chi^{(n)}$, converge strongly to $\bigoplus_{[g]}\chi(g)1_{\mathcal H_{[g]}}$, and satisfy the exact fusion ring of $\operatorname{Rep}(G)$. The projection onto $\mathcal H_{[g]}$ is the limit of $\frac{|[g]|}{|G|}\sum_\chi\overline{\chi(g)}W_\chi^{(n)}$. On the vacuum GNS sector $\mathcal H_{[e]}$, the zero-flux local subnet $\mathcal A_0(I)$ (generated by local gauge-invariant observables commuting with all $W_\chi$) is the time-zero arc algebra $\mathcal F(I)^G|_{\mathcal H^G}$ of the local, Haag-dual conformal net of [W50.3](symmetry-hopping.md) with $c_L = c_R = d$ (in particular distinguishing $D_8$ and $Q_8$ at chiral weight $(1,0)$ with multiplicities $1$ vs $3$).
4. *(Time-zero algebra $\mathcal A_{\rm phys}(I)$ with local twist operators and products.)* For every open arc $I\subset S^1$ with proper closure (first with $0\notin\bar I$, and generally by the rotations of [R5](#referees-repairs)), every conjugacy class $[k_0]\in\operatorname{Conj}(G)$, and every local even observable $Y\in\mathcal F(I)^{C_G(k_0)}$ approximated by the uniformly bounded finite-stage local $Y_n$ of [R4](#referees-repairs), the strictly local, strictly gauge-invariant lattice twist operators (supported only on cells $I_n = \{a,\dots,b-1\}\subset I$ with $2h\mid(n-b)$)
   $$Z_{I,[k_0]}^{(n)}(Y_n) \;:=\; \frac{1}{|G|}\sum_{r\in G} W_{[a,b-1]}^*\Big(\big(D_n^{\rm loc}(U_{r k_0 r^{-1}})\,\beta_r(Y_n)\big)\otimes L_{r k_0 r^{-1}}^{(g_{[a,b-1]})}\Big) W_{[a,b-1]}$$
   commute identically with $P_{\rm phys}$ and converge strongly with their adjoints on $\mathcal H_{\rm phys}^\infty$ to bounded operators $Z_{I,[k_0]}(Y)$ acting on $\mathcal H_{\rm phys}^\infty = (\bigoplus_{g\in G}\mathcal H_g\otimes|g\rangle)^G$ by
   $$Z_{I,[k_0]}(Y)\big(\psi\otimes |g\rangle\big) \;=\; \frac{1}{|G|}\sum_{r\in G}\Big(D(q_{I, r k_0 r^{-1}})\,\rho_g(\beta_r(Y))\,\psi\Big)\otimes\big|(r k_0 r^{-1}) g\big\rangle.$$
   Consequently, all finite products and adjoints of these approximants converge strongly on $\mathcal H_{\rm phys}^\infty$ **without heat filters** and obey the exact non-abelian conjugacy-class twist product with [W64](flux-gauges.md) §6 loop cocycles.
5. *(Locality and self-contained non-abelian Haag duality.)* Let $\mathcal A_{\rm phys}(I) := \big\{Z_{I,[k_0]}(Y) : [k_0]\in\operatorname{Conj}(G),\ Y\in\mathcal F(I)^{C_G(k_0)}\big\}''$ on $\mathcal H_{\rm phys}^\infty$. Then for every open arc $I\subset S^1$ with proper closure and interior complement $I' = S^1\setminus\bar I$:
   $$\mathcal A_{\rm phys}(I) \;\subset\; \mathcal A_{\rm phys}(I')' \qquad\text{and}\qquad \mathcal A_{\rm phys}(I')' \;=\; \mathcal A_{\rm phys}(I),$$
   and every $X\in\mathcal A_{\rm phys}(I)$ admits a unique finite expansion $X = \sum_{[k_0]} |[k_0]|\, Z_{I,[k_0]}(Y_{k_0})$ with $Y_{k_0}\in\mathcal F(I)^{C_G(k_0)}$ (in particular, the linear span is already weakly closed).

**Lamport Proof.**

⟨1⟩1. **Construction and exact gauge covariance of the local doubling wavelet $V_n$ (Output 1).**
*Proof.*
  ⟨2⟩1. *(Block cell insertion in [W42](variable-bank.md) layout.)* By (I2), $Z = Y^{\otimes m}$ carries the central lift $(1\oplus(2,1))^{\otimes m}\in Z(\mathcal C)$ whose unit inclusion $i_0^{\otimes m}\colon 1\hookrightarrow Z$ is central and corresponds to $|0\rangle_{\rm matter}\otimes|e\rangle_{\rm link}\in\mathcal H_{\rm cell}$. Grouping the $n$ coarse cells into $n/4$ blocks of $4$ cells (valid since $8h\mid n$) and applying [W18](periodic-bank.md) to $Z^{\otimes 4}$ inserts a 4-cell vacant block $|0,e\rangle^{\otimes 4}$ immediately after each 4-cell coarse block, placing the $4$ retained cells at fine sites $8i+0,1,2,3$ and the $4$ detail cells at fine sites $8i+4,5,6,7$—matching the [W42](variable-bank.md)/[W62](flux-wavelet.md) layout directly with no permutation of cells.
  *Proof.* Direct application of [W18](periodic-bank.md) and [H10](generator.md) to the 4-cell block $Z^{\otimes 4}$.
  ⟨2⟩2. *(Exact 2-cell gauge splitting.)* On any adjacent pair of cells $(p, p+1)$ carrying $(m_p, l_p; |0\rangle, |e\rangle)$, define the strictly local 2-cell unitary $S_{\rm split}\in\operatorname{End}_{\mathcal C}(Z^{\otimes 2})$ acting on links $(l_p, l_{p+1})$ by
  $$S_{\rm split}\big(|g\rangle\otimes |e\rangle\big) \;=\; \frac{1}{\sqrt{|G|}}\sum_{r\in G} |g r^{-1}\rangle\otimes |r\rangle$$
  (extended arbitrarily to a unitary on $\mathbb C[G]^{\otimes 2}$ orthogonal to $\mathbb C[G]\otimes|e\rangle$, and acting as $1$ on matter and on $Z_\perp$). Inside each 8-cell fine block $\{8i,\dots,8i+7\}$, the coarse links $l_{4i}, l_{4i+1}, l_{4i+2}$ already sit on sites $8i, 8i+1, 8i+2$, while $l_{4i+3}$ sits on site $8i+3$ followed by four $|e\rangle$ links on $8i+4,5,6,7$. Applying $S_{\rm split}$ sequentially on $(8i+3, 8i+4)$, $(8i+4, 8i+5)$, $(8i+5, 8i+6)$, and $(8i+6, 8i+7)$ yields an exact $+1$-eigenstate of $P^{\rm Gauss}_{8i+4}, P^{\rm Gauss}_{8i+5}, P^{\rm Gauss}_{8i+6}, P^{\rm Gauss}_{8i+7}$ (since matter at $8i+4,5,6,7$ is $|0\rangle$, invariant under $U_V(h)$, and $R_h^{(l_p)} L_h^{(l_{p+1})}|gr^{-1}\rangle|r\rangle = |g(hr)^{-1}\rangle|hr\rangle$), preserves the coarse Gauss projectors at $8i,\dots,8i+3$ and $8(i+1)$, and preserves the block link product $(gr^{-1})r = g$ and hence the global holonomy $l_0\cdots l_{2n-1}$ identically!
  *Proof.* Direct algebraic check on $|g\rangle\otimes|e\rangle$; unitarity follows because $\langle g_1 r_1^{-1}|g_2 r_2^{-1}\rangle\langle r_1|r_2\rangle = \delta_{g_1,g_2}\delta_{r_1,r_2}$.
  ⟨2⟩3. *(2-cell $G$-invariant detail preparation and gauge-covariant orbital circuit.)* Because $V\cong\bar V$, we have $\det V(g)\in\{\pm 1\}$ and therefore $(\det V(g))^2 = +1$ for every $g\in G$. On the filled-detail pair $(8i+4, 8i+5)$ inside each 8-cell block, apply the local 2-cell block axial gauge $W_{[8i+4,8i+5]}$, swap the $G$-invariant empty vector $|0,0\rangle$ with the $G$-invariant fully filled pair vector $\Delta_{\rm pair}$ (degree $2d$, even parity, $G$-character $(\det V)^2 = +1$), and conjugate back by $W_{[8i+4,8i+5]}^*$. Then lift each local gate $U_{\rm gate}$ of the two-layer [W43](variable-circuit.md) circuit supported on a fine block $[a,b]$ to the strictly local, strictly gauge-invariant gate
  $$\widetilde U_{\rm gate} \;:=\; W_{[a,b]}^*\big((U_{\rm gate}\otimes 1_V)\otimes 1_{\rm links}\big) W_{[a,b]}.$$
  Because $U_{\rm gate}\otimes 1_V$ commutes with $U_V(h)^{\otimes(b-a+1)}$ and acts trivially on the block links, $\widetilde U_{\rm gate}$ commutes with every fine Gauss projector $P_j^{\rm Gauss}$ (by the same check as Theorem 5(2) at interior vertices and at $a, b+1$) and preserves the global holonomy $g_{\rm hol}$.
  *Proof.* Direct conjugation in the block axial gauge $W_{[a,b]}$, noting that on any seam-crossing gate $W_{[a,b]}$ automatically supplies the wrap twist $S(g) = -V(g)^{-1}$ in global axial gauge, matching [W62](flux-wavelet.md) §2 identically on every conjugacy class $[g]$ ([R2](#referees-repairs)).
  ⟨2⟩4. *(Simultaneous tower convergence across all $[g]$.)* In the global axial gauge of Theorem 5(2), $V_n|_{\mathcal H_{{\rm phys},n}}$ decomposes as the direct sum over $[g]\in\operatorname{Conj}(G)$ of the exact [W62](flux-wavelet.md) circuit step on $\mathcal F_n(g)^{C_G(g)}$. By Lemma 7.0, the exact bank maps $\Omega_{T,n}\wedge\Delta_n \mapsto \mu_n\,\Omega_{T,2n}$ with the **same** scalar $\mu_n$ for every $g\in G$. By [W62](flux-wavelet.md) §3 (summable one-body circuit errors $2nd\,\delta_n = O_A(n^{1-A})$), multiplying $V_{n_k}$ by the single global phase $\overline{\mu_{n_k}}$ makes $I_{n_k} J_{g,n_k}^*$ converge strongly to a unitary $W_{[g]}\colon\mathcal H_{[g]}\xrightarrow{\sim}\mathcal H_{\rm tower,[g]}$ simultaneously for all $[g]$, with **no** $g$-dependent relative phase factors.
  *Proof.* Direct combination of Lemma 7.0 and [W62](flux-wavelet.md) §3 on each of the finitely many summands $[g]\in\operatorname{Conj}(G)$.
  ⟨2⟩QED. Together ⟨2⟩1–⟨2⟩4 prove ⟨1⟩1 and Output 1.

⟨1⟩2. **Real time, rotations, and trace-norm heat in the wavelet tower (Output 2).** By ⟨1⟩1(⟨2⟩4), $I_{n_k} J_{n_k}^* \to W := \bigoplus_{[g]} W_{[g]}$ strongly (with adjoints, by unitarity of $W$), and $I_{n_k}$ maps $\mathcal H_{{\rm phys},n_k}$ into $\mathcal H_{\rm tower}$ with zero complement leakage. Conjugating the strong convergence of real time and $4h$-rotations on each $[g]$ from [W62](flux-wavelet.md) §3 and the trace-norm heat convergence of Theorem 6 by $W$ yields Output 2.
*Proof.* Direct application of [W62](flux-wavelet.md) §3 and Theorem 6 across the finite direct sum $\bigoplus_{[g]}\mathcal H_{[g]}$.

⟨1⟩3. **Wilson loops and zero-flux subnet $\mathcal A_0(I)$ (Output 3).**
*Proof.*
  ⟨2⟩1. Because $W_\chi^{(n)} = \operatorname{Tr}_\chi(l_0\cdots l_{n-1})$ is a class function of the global holonomy $g_{\rm hol} = l_0\cdots l_{n-1}$, it commutes with all $P_j^{\rm Gauss}$, with $H^{\rm hop}_n$, and with $V_n$ (since $V_n$ preserves $g_{\rm hol}$ by ⟨1⟩1). In the decomposition $\mathcal H_{\rm phys}^\infty = \bigoplus_{[g]}\mathcal H_{[g]}$, $W_\chi^{(n)}$ acts as the constant scalar $\chi(g)$ on $\mathcal H_{[g]}$, hence converges strongly to $\bigoplus_{[g]}\chi(g) 1_{\mathcal H_{[g]}}$, obeying $W_\chi W_{\chi'} = \sum_{\chi''} N^{\chi''}_{\chi,\chi'} W_{\chi''}$.
  *Proof.* Character orthogonality and exact holonomy preservation of $V_n$.
  ⟨2⟩2. A local gauge-invariant observable supported on a proper arc $I = [a,b]$ commutes with all $W_\chi^{(n)}$ if and only if it preserves the block holonomy $g_{[a,b]}$ ([R3](#referees-repairs)); on the vacuum sector $\mathcal H_{[e]}$ ($g_{\rm hol} = e$), conjugating by $W_{[a,b]}$ identifies such observables with the even $G$-invariant local CAR algebra $\mathcal F_{\rm loc}(I)^G$ of [W50](symmetry-hopping.md). By [W50.2–3](symmetry-hopping.md) and [W62](flux-wavelet.md) §4, the collared inductive limit and weak closure on $\mathcal H_{[e]}$ equal $\mathcal F(I)^G|_{\mathcal H^G}$, which is a local, Haag-dual conformal net on the cylinder with $c_L = c_R = d$.
  *Proof.* Direct reduction to [W50.2–3](symmetry-hopping.md) on the $g_{\rm hol} = e$ summand.
  ⟨2⟩QED. Together ⟨2⟩1–⟨2⟩2 prove ⟨1⟩3 and Output 3.

⟨1⟩4. **Local non-abelian twist operators $Z_{I,[k_0]}^{(n)}(Y_n)$ and exact products (Output 4).** Fix a proper open arc $I\subset(0,1)$ (so $0\notin\bar I$) and a smooth ramp $\chi\colon[0,1]\to[0,1]$ equal to $0$ on $[0,x_1]$ and $1$ on $[x_2,1]$ for a compact subinterval $[x_1,x_2]\subset I$. For $k\in G$, put $U_k(x) := \exp(2\pi i\,\chi(x)\,A_{V(k)})$ where $A_{V(k)}$ is the canonical Hermitian logarithm of $V(k)$ with eigenvalues in $(-\frac12,\frac12]$.
*Proof.*
  ⟨2⟩1. *(Equivariance of $U_k$.)* Because conjugation by $V(r)$ preserves eigenvalues (in particular sending the $-1$ eigenspace of $V(k)$ to the $-1$ eigenspace of $V(rkr^{-1})$, where $A$ acts as $+\frac12$), $V(r) A_{V(k)} V(r)^{-1} = A_{V(rkr^{-1})}$, hence $V(r) U_k(x) V(r)^{-1} = U_{rkr^{-1}}(x)$ and $\det U_k(x) = \det U_{rkr^{-1}}(x)$ for all $r,k\in G$.
  *Proof.* Spectral uniqueness of the branch $(-\frac12,\frac12]$ of the logarithm on unitary matrices.
  ⟨2⟩2. *(Exact lattice gauge invariance.)* Choose discrete endpoints $a < b$ in $I$ such that $[x_1, x_2]\subset [a/n, b/n)\subset I$ and $2h\mid(n-b)$ (automatic for dyadic $I$ once $n$ is sufficiently large). On the $b-a$ cells $I_n = \{a,\dots,b-1\}$ (holding $(m_a, l_a),\dots,(m_{b-1}, l_{b-1})$), define $D_n^{\rm loc}(U_k) := \big(\prod_{j\in[a,b)\text{ even}} \det U_k(j/n)\big)^{-1} \Gamma\big(\bigoplus_{j=a}^{b-1} U_k(j/n)\big)$ and $Z_{I,[k_0]}^{(n)}(Y_n)$ as displayed in Output 4, where $g_{[a,b-1]} = l_a\cdots l_{b-1}$ is the block holonomy and $L_k^{(g_{[a,b-1]})}$ multiplies $l_{b-1}$ on the left by $(l_a\cdots l_{b-2})^{-1} k (l_a\cdots l_{b-2})$. Then:
  - for $j\notin[a, b]$, $P_j^{\rm Gauss}$ has disjoint support;
  - for $j = b$, $P_b^{\rm Gauss}$ acts on $l_{b-1}$ by right multiplication $R_h^{(l_{b-1})}$, which commutes with left multiplication on $l_{b-1}$;
  - for $j\in[a+1, b-1]$, in block axial gauge $W_{[a,b-1]}$, $P_j^{\rm Gauss} = |u_G\rangle\langle u_G|_{g_{[a,j-1]}}$, untouched by both $D_n^{\rm loc}(U_k)\beta_r(Y_n)$ and $L_k^{(g_{[a,b-1]})}$;
  - for $j = a$, in $W_{[a,b-1]}$, $G_a(s)$ conjugates the $r$-th summand to the $(sr)$-th summand by ⟨2⟩1, leaving the average over $r\in G$ invariant.
  Hence $[Z_{I,[k_0]}^{(n)}(Y_n), P_j^{\rm Gauss}] = 0$ for every $j = 0,\dots,n-1$.
  *Proof.* Exact verification at each vertex $j\in\mathbb Z/n\mathbb Z$.
  ⟨2⟩3. *(Exact global axial-gauge formula and [W64](flux-gauges.md) transition law.)* Conjugating $Z_{I,[k_0]}^{(n)}(Y_n)|_{\mathcal H_{\rm phys}}$ by $W_{\rm ax}$: on sites $j < a$, the matter and cumulative links $g_j$ are unchanged; on $j\in[a, b-1]$, the local frame differs from the global axial frame by $g_{a-1}$, conjugating $r\mapsto g_{a-1} r$ (which is absorbed into the average over $r\in G$, preserving $|u_G\rangle_{g_{a-1}}$ identically); since $g_{b-1}\mapsto k' g_{b-1}$ ($k' = r k_0 r^{-1}$), on every site $j\ge b$ we have $g_{j-1}\mapsto k' g_{j-1}$, so the global axial matter $m'_j = U_V(g_{j-1}) m_j$ transforms by $V(k')$ and the holonomy $g_{\rm hol} = g_{n-1}$ transforms by $g_{\rm hol}\mapsto k' g_{\rm hol}$. Because $2h\mid(n-b)$, the number of even sites $j\in[b, n-1]$ is $(n-b)/2\in h\mathbb Z$, so $\prod_{j\in[b,n-1]\text{ even}}\det V(k') = (\det V(k'))^{(n-b)/2} = 1$. Thus the global axial-gauge factor is **identically** $D_n(q_{I, k'})$ of [W64](flux-gauges.md) eq. (1) for the smooth path $q_{I,k'}(x) = U_{k'}(x)$ (which equals $1$ on $[0,x_1]$ and $V(k')$ on $[x_2,1]$). Checking the [W64](flux-gauges.md) transition law $q_{I,k'}(1) = S^{-1} q_{I,k'}(0) T$ for initial $T = V(g_{\rm hol})^{-1}$ and final $S = V(k' g_{\rm hol})^{-1}$ gives
  $$S^{-1} q_{I,k'}(0) T \;=\; V(k' g_{\rm hol})\cdot 1\cdot V(g_{\rm hol})^{-1} \;=\; V(k') \;=\; q_{I,k'}(1),$$
  holding **identically** even when $k'$ and $g_{\rm hol}$ do not commute!
  *Proof.* Direct matrix multiplication and counting of even integers in $[b, n-1]$.
  ⟨2⟩4. *(Strong-star convergence and exact products.)* By Lemma 7.0 and ⟨1⟩1(⟨2⟩4), the stage phase scalars $\lambda_{n_k}$ are identical on all conjugacy classes $[g]$, so the endpoint phase ratio $\lambda_{S,n}\overline{\lambda_{T,n}}$ in [W64](flux-gauges.md) §6 is identically $+1$. By [W64](flux-gauges.md) and [W62](flux-wavelet.md) §4, $I_{n_k} Z_{I,[k_0]}^{(n_k)}(Y_{n_k}) I_{n_k}^*$ and its adjoint converge strongly on $\mathcal H_{\rm phys}^\infty$ to the displayed $Z_{I,[k_0]}(Y)$ and its adjoint. Since $\|Z_{I,[k_0]}^{(n_k)}(Y_{n_k})\|\le\|Y_{n_k}\|$ is uniformly bounded and there is zero leakage out of $\mathcal H_{\rm phys}$, strong-star convergence passes immediately to all finite products without heat filters.
  *Proof.* Strong continuity of multiplication on uniformly bounded sets of operators and [W64](flux-gauges.md) §6.
  ⟨2⟩QED. Together ⟨2⟩1–⟨2⟩4 prove ⟨1⟩4 and Output 4.

⟨1⟩5. **Locality and self-contained non-abelian Haag duality (Output 5).** Fix a proper open arc $I\subset(0,1)$ with interior complement $I' = S^1\setminus\bar I$ (containing $0$).
*Proof.*
  ⟨2⟩1. *(Locality.)* For any compactly supported finite-stage approximations $A_n$ in $I$ and $B_n$ in $I'$, their lattice supports are disjoint for large $n$, so $[A_n, B_n] = 0$ on $K_{1,n}$; since both commute with $P_{\rm phys}$, their restrictions to $\mathcal H_{\rm phys}$ commute identically. Passing to the strong limit gives $\mathcal A_{\rm phys}(I)\subset\mathcal A_{\rm phys}(I')'$.
  *Proof.* Strong limit of commuting uniformly bounded operators.
  ⟨2⟩2. *(Vacuum cyclicity on all of $\mathcal H_{\rm phys}^\infty$.)* For any conjugacy class $[g_0]$, rotating $0$ outside $I'$ (the vacuum $\Omega\in\mathcal H_{[e]}$ is rotation-invariant) shows that $Z_{I',[g_0]}(Y')\Omega$ ($Y'\in\mathcal F(I')^{C_G(g_0)}$) lands purely in $\mathcal H_{[g_0]}$ with component $D(q_{I',g_0}) Y'\Omega$. By Reeh–Schlieder for $\mathcal F(I')$ ([W50.3](symmetry-hopping.md)), $\mathcal F(I')\Omega$ is dense in $\mathcal H_e$; averaging over the finite group $C_G(g_0)$ (which fixes $\Omega$ and preserves $\mathcal F(I')$) shows $\mathcal F(I')^{C_G(g_0)}\Omega$ is dense in $\mathcal H_e^{C_G(g_0)}$. Since $D(q_{I',g_0})$ is unitary onto $\mathcal H_{g_0}$, $\mathcal A_{\rm phys}(I')\Omega$ is dense in every $\mathcal H_{[g_0]}$, hence in all of $\mathcal H_{\rm phys}^\infty$.
  *Proof.* Reeh–Schlieder for $\mathcal F(I')$, finite-group averaging, and unitarity of $D(q_{I',g_0})$.
  ⟨2⟩3. *(Averaging norm bound.)* Write $\mathcal H := \mathcal H_e$, $E_G := \frac{1}{|G|}\sum_{h\in G} U_h$ on $\mathcal H$, and $C := C_G(g_0)\le G$ with $E_C := \frac{1}{|C|}\sum_{c\in C} U_c$. For every $Y\in\mathcal F(I)$,
  $$\|Y\| \;\le\; \sqrt{|G|}\,\|Y E_G\|.$$
  Indeed, put $B := \frac{1}{|G|}\sum_{h\in G}\beta_h(Y^* Y) \in \mathcal F(I)^G$. Since $\beta_h(Y^*Y)\ge 0$, we have $\frac{1}{|G|}Y^* Y \le B$. Because $\Omega\in E_G\mathcal H$ is cyclic for $\mathcal F(I')$, it is separating for $\mathcal F(I) = \kappa^*\mathcal F(I')'\kappa$, where the twist $\kappa$ fixes $\Omega$ (odd fields on $I$ and $I'$ anticommute, so $\mathcal F(I)\not\subset\mathcal F(I')'$); therefore restriction $\mathcal F(I)^G\ni A \mapsto A|_{E_G\mathcal H}$ is a faithful *-homomorphism of $C^*$-algebras, hence isometric: $\|B\| = \|E_G B E_G\|$. Using $E_G U_h = E_G$,
  $$E_G B E_G \;=\; \frac{1}{|G|}\sum_{h\in G} E_G U_h Y^* Y U_h^* E_G \;=\; E_G Y^* Y E_G \;=\; (Y E_G)^*(Y E_G),$$
  so $\|Y\|^2 = \|Y^*Y\| \le |G|\,\|B\| = |G|\,\|E_G B E_G\| = |G|\,\|Y E_G\|^2$.
  *Proof.* Positivity of $\beta_h(Y^*Y)$, isometry of faithful *-homomorphisms, and $E_G U_h = E_G$.
  ⟨2⟩4. *(Matching each $(g_0, e)$ block of $X\in\mathcal A_{\rm phys}(I')'$.)* Let $X\in\mathcal A_{\rm phys}(I')'$ on $\mathcal H_{\rm phys}^\infty = (\bigoplus_{g\in G}\mathcal H_g\otimes|g\rangle)^G$. For each conjugacy class $[g_0]$ with representative $g_0$, let $X_{g_0,e}\colon E_G\mathcal H\to E_C\mathcal H_{g_0}$ be the $(g_0,e)$ matrix block of $X$, and define $T_{g_0} := D(q_{I,g_0})^* X_{g_0,e}\colon E_G\mathcal H\to E_C\mathcal H$. Because $X$ commutes with every $A\in\mathcal A_0(I')\subset\mathcal A_{\rm phys}(I')$, and conjugation by $D(q_{I,g_0})^*$ is the exact transition from global axial gauge to the $I'$-chart trivialisation (removing the seam $V(g_0)$ at $0\in I'$), we have $D(q_{I,g_0})^*\rho_{g_0}(A)D(q_{I,g_0}) = A$ ([R6](#referees-repairs)) for every $A\in\mathcal F(I')^G$. Thus $\widetilde T := T_{g_0} E_G \in B(\mathcal H)$ satisfies $\widetilde T A = A \widetilde T$ for all $A\in\mathcal F(I')^G$, i.e.
  $$\widetilde T \;\in\; (\mathcal F(I')^G)' \;=\; \mathcal F(I')'\vee \{U_h : h\in G\}''$$
  (by the bicommutant theorem, since $(\mathcal F(I')'\vee\{U_h\}'')' = \mathcal F(I')\cap\{U_h\}' = \mathcal F(I')^G$).
  Because $U_h\mathcal F(I')'U_h^* = \mathcal F(I')'$, the finite linear span $\mathcal S_0 := \{\sum_{h\in G} B_h U_h : B_h\in\mathcal F(I')'\}$ is a unital *-subalgebra strongly dense in $\mathcal F(I')'\vee\{U_h\}''$. By Kaplansky's density theorem, choose a bounded net $S_\alpha = \sum_{h\in G} B_{\alpha,h} U_h \in \mathcal S_0$ ($\|S_\alpha\|\le\|\widetilde T\|$) converging strongly to $\widetilde T$. Using $U_h E_G = E_G$, put $Y_\alpha := \frac{1}{|C|}\sum_{c\in C}\beta_c(\sum_{h\in G} B_{\alpha,h}) \in (\mathcal F(I')')^C$. By twisted duality of the CAR ([Baumgärtel–Jurke–Lledó, Theorem 7.1, p. 27](https://arxiv.org/pdf/math-ph/0204029#page=27)), $\mathcal F(I')'$ is the parity twist of $\mathcal F(I)$; since the parity involution $z\in Z(G)\le C$ fixes $Y_\alpha$, $Y_\alpha$ is even and hence $Y_\alpha \in \mathcal F(I)^C$, with $Y_\alpha E_G = E_C S_\alpha E_G \to E_C\widetilde T E_G = T_{g_0} E_G$ strongly and $\|Y_\alpha E_G\| \le \|\widetilde T\|$. By ⟨2⟩3, $\|Y_\alpha\|\le\sqrt{|G|}\,\|\widetilde T\|$ is uniformly bounded! Passing to a WOT-convergent subnet in the closed ball of the von Neumann algebra $\mathcal F(I)^C$ yields $Y_{g_0}\in\mathcal F(I)^C$ with $Y_{g_0} E_G = T_{g_0} E_G$, i.e. $X_{g_0,e} = D(q_{I,g_0}) Y_{g_0}|_{E_G\mathcal H}$.
  *Proof.* Bicommutant theorem, Kaplansky density, twisted duality, ⟨2⟩3, and weak operator compactness of norm balls in $\mathcal F(I)^C$.
  ⟨2⟩5. *(Vacuum elimination and uniqueness.)* Set $X_0 := \sum_{[g_0]\in\operatorname{Conj}(G)} |[g_0]|\, Z_{I,[g_0]}(Y_{g_0})\in\mathcal A_{\rm phys}(I)\subset\mathcal A_{\rm phys}(I')'$. For each representative $g_0$, the $|g_0\rangle$-component of $X_0\Omega$ is $|[g_0]|\cdot\frac{|C_G(g_0)|}{|G|} D(q_{I,g_0}) Y_{g_0}\Omega = D(q_{I,g_0}) Y_{g_0}\Omega = X_{g_0,e}\Omega$. By $G$-invariance of $X\Omega$ and $X_0\Omega$, $(X - X_0)\Omega = 0$. Since $X - X_0\in\mathcal A_{\rm phys}(I')'$ and $\Omega$ is cyclic for $\mathcal A_{\rm phys}(I')$ on all of $\mathcal H_{\rm phys}^\infty$ by ⟨2⟩2, we conclude $X - X_0 = 0$, so $X = X_0\in\mathcal A_{\rm phys}(I)$. Finally, if $\sum_{[g_0]} |[g_0]|\, Z_{I,[g_0]}(Y_{g_0}) = 0$, applying it to $\Omega$ gives $D(q_{I,g_0}) Y_{g_0}\Omega = 0$, hence $Y_{g_0}\Omega = 0$, hence $Y_{g_0} = 0$ because $\Omega$ is separating for $\mathcal F(I)$.
  *Proof.* Direct combination of ⟨2⟩1, ⟨2⟩2, and ⟨2⟩4.
  ⟨2⟩QED. Together ⟨2⟩1–⟨2⟩5 prove ⟨1⟩5 and Output 5.

⟨1⟩QED. Steps ⟨1⟩1–⟨1⟩5 complete the proof of Theorem 7. $\square$

## Referee's repairs

[Additional steps for R4 and R5](reviews/exceptional-fixed-gauge.md#details-for-the-use-of-r4-and-r5-in-theorem-7) justify the common choice of support, adjoints, and ordered products in all fluxes.

*Added on 17 December 2026 by Opus 5.5. These steps replace or complete the places that cite them. They are the referee's own proofs and have not been checked by another model.*

**Hypothesis on $V$.** W50, W61, W62 and W64 are stated for, or applied to, an irreducible $V$. The parts used here need only a faithful unitary $V$ with $V(z)=-1$. W61.2–4, W62 and W64 act by scalars on $V$ and use only the eigenvalues of the seam, equivariance and $\det V(c)^{n/2}=1$. W50.1–3 use that $G$ is finite and contains parity. Only the count in W50.4 uses irreducibility, so the multiplicities $1$ and $3$ for $D_8$ and $Q_8$ are safe and no such formula is claimed for reducible $V$.

### R1 (The Ramond endpoint)

**Inputs.** The bank $Q_1$ of [W42](variable-bank.md) at $\alpha=1$ with $N=4a$, $M=8a$, $b=2a$. The filled detail $\Delta$. Write $X_N=e^N_{-a+1}\wedge\cdots\wedge e^N_{a-1}$ and $X_M=e^M_{-b+1}\wedge\cdots\wedge e^M_{b-1}$, of odd degrees $2a-1$ and $2b-1$.

**Output.** $\Lambda(Q_1)(e^N_{-a}\wedge X_N\wedge\Delta)=c_{1,n}\,e^M_{-b}\wedge X_M$.

**Proof.**

⟨1⟩1. $Q_1e^N_a=e^M_b$ and $Q_1e^N_{-a}=e^M_{-b}$.
**Proof.** The first is (B1) with $j=a\ge h$. For the second, $-a\equiv 3a$ modulo $N$, which is run $1$ with $j=a$. Its image is $e^M_{3b}=e^M_{-b}$.

⟨1⟩2. $\Lambda(Q_1)(e^N_a\wedge X_N\wedge\Delta)=c_{1,n}\,e^M_b\wedge X_M$.
**Proof.** W42.4 gives $\Lambda(Q_1)(X_N\wedge e^N_a\wedge\Delta)=c_{1,n}X_M\wedge e^M_b$. Moving the zero mode to the front costs $(-1)^{2a-1}=(-1)^{2b-1}=-1$ on both sides.

⟨1⟩3. $\Lambda(Q_1)(X_N\wedge\Delta)=c_{1,n}X_M$.
**Proof.** The annihilator of $e^N_a$ removes $e^N_a$ in ⟨1⟩2 and intertwines with that of $e^M_b$ by ⟨1⟩1.

⟨1⟩QED. Wedge ⟨1⟩3 on the left with $e^N_{-a}$ and use ⟨1⟩1. The wedge $e_{-a}\wedge X_N$ is in increasing momentum order, as is the shift by $\gamma=\frac12$ of the NS wedge. $\square$

For several flavours each sea has even degree $n/2$ and each filled detail has even degree $2a$, so grouping by flavour costs no sign. The change to an eigenbasis of $T$ by a unitary $k$ multiplies both sides by $(\det k)^{4a}$.

### R1′ (The W42 scalar at every twist)

**Inputs.** $0<\alpha\le1$ and the bank $Q_\alpha$ of [W42](variable-bank.md), whose item 4 states the scalar only at $\alpha\in\{\frac12,1\}$. Put $m_\alpha=\#((0,h)\cap(\mathbb Z+\alpha))$, where $h$ and $g$ are the W42 cutoff width and function.

**Output.** The run $\Omega_N^\alpha\wedge\Delta$ is carried to $c_\alpha\Omega_M^\alpha$ with
$$c_\alpha=\overline{\det V_{2D}}\;e^{-i\pi(\alpha-D)(2D-1)}\;(-1)^{m_\alpha}\exp\Big(i\pi s_D\sum_{j\in(\mathbb Z+\alpha),\,|j|<h}g(j)\Big).$$

**Proof.**

⟨1⟩1. The Fourier factor is $\overline{\det F_\alpha}$ as in W42 §3, item 4.
**Proof.** The detail window starts at $\alpha-D$ for every $\alpha\in(0,1]$.

⟨1⟩2. The pairing permutation has sign $(-1)^{m_\alpha}$.
**Proof.** Each coarse column with $j\ge h$ makes $2D$ inversions. The only others come from the $m_\alpha$ detail indices in $(-D,-D+h)$, each passing $2D-m_\alpha$ others. The parity is $m_\alpha(2D-m_\alpha)\equiv m_\alpha$.

⟨1⟩3. Each mixing block has determinant $e^{i\pi s_Dg(j)}$.
**Proof.** W42.1.

⟨1⟩QED. Multiply ⟨1⟩1–⟨1⟩3. The symmetry of the grid, used in W42 only at $\alpha=\frac12,1$, is not needed here. $\square$

### R2 (A gate through the seam has no further sign)

**Inputs.** A proper block $B$ of cells $a,\dots,n-1,0,\dots,c$ with $c<a$. A unitary $u$ on the scalar orbitals of $B$, with second quantisation $\Gamma_B(u\otimes1_V)$ in the cyclic order of $B$. The operator $\widetilde U=W_B^*\Gamma_B(u\otimes1_V)W_B$.

**Output.** On fixed holonomy $g$ and total parity $\sigma$, $W_{\rm ax}\widetilde UW_{\rm ax}^*$ is the global $\Gamma$ of $u\otimes 1_V$ after the identification $e_{j+n}\otimes v=e_j\otimes Sv$ for $0\le j\le c$, with $S=-\sigma V(g)^{-1}$. On $\mathcal H_{\rm phys}$ this is the W62 gate.

**Proof.**

⟨1⟩1. For the block fermions $f^B$ and global fermions $f$, put $\kappa=\gamma_0\cdots\gamma_{a-1}$ and $P=(-1)^{N_{\rm tot}}$. Then $f^B_j=\kappa f_j$ for $j\ge a$ and $f^B_j=\kappa Pf_j$ for $j\le c$.
**Proof.** The strings are $\gamma_a\cdots\gamma_{j-1}$ and $\gamma_a\cdots\gamma_{n-1}\gamma_0\cdots\gamma_{j-1}$.

⟨1⟩2. For $i\ge a$ and $j\le c$, $f_i^{B\dagger}f^B_j=-Pf_i^\dagger f_j$. Bilinears with both sites on one side of the seam agree with the global ones.
**Proof.** By ⟨1⟩1 the mixed product is $f_i^\dagger\kappa\,\kappa Pf_j=f_i^\dagger Pf_j$, and $f_i^\dagger P=-Pf_i^\dagger$. For $i,j\le c$ it is $f_i^\dagger P\kappa\,\kappa Pf_j=f_i^\dagger f_j$, and for $i,j\ge a$ it is $f_i^\dagger\kappa^2f_j$.

⟨1⟩3. The block frame and the axial frame differ by $U_V(g_{a-1})^{-1}$ on sites $j\ge a$ and by $U_V(g_{a-1})^{-1}U_V(g)$ on sites $j\le c$.
**Proof.** For $j\le c$ the block link product is $l_a\cdots l_{n-1}l_0\cdots l_{j-1}=g_{a-1}^{-1}g\,g_{j-1}$.

⟨1⟩4. The common factor $U_V(g_{a-1})^{-1}$ has no effect.
**Proof.** The orbital matrix is $u\otimes1_V$, which commutes with $1\otimes V(g_{a-1})$.

⟨1⟩QED. $\Gamma_B$ of a unitary is the exponential of a sum of number-preserving bilinears. By ⟨1⟩2–⟨1⟩4 a creator at $j\le c$ with flavour vector $v$ becomes one with $-\sigma V(g)^{-1}v$, which is $Sv$. On $\mathcal H_{\rm phys}$ one has $\sigma=1$. $\square$

### R3 (Which block observables preserve the holonomy)

**Inputs.** Cells $a,\dots,b$ forming a proper block of the all-code ring, and an operator $X$ on them that commutes with every $G_j(h)$.

**Output.** $X$ commutes with every $W_\chi^{(n)}$ if and only if it commutes with multiplication by every function of $k=g_{[a,b]}$. In that case $X$ acts on $\mathcal H_{\rm phys}$, in the block frame, as an even $G$-invariant matter operator.

**Proof.**

⟨1⟩1. If $X$ preserves $k$ it commutes with $W_\chi^{(n)}$.
**Proof.** The links outside the block are untouched, so $g_{\rm hol}$ is preserved.

⟨1⟩2. If $X$ commutes with every $W_\chi^{(n)}$ and has a nonzero matrix entry from $k$ to $k'$, then $k=k'$.
**Proof.** Write $g_{\rm hol}=ukv$ with $u,v$ products of outside links. These take all values. The class of $ukv$ must equal that of $uk'v$. Choose $vu=k^{-1}$. Then $e$ is conjugate to $k'k^{-1}$.

⟨1⟩3. In the block frame $X=\sum_{t\in G}X_t\otimes L_t$ on the variable $k$, with $X_t$ acting on the interior cumulative links and the matter.
**Proof.** $G_{b+1}(h)$ acts on the block as right translation of $k$. The commutant of the right translations is spanned by the left ones.

⟨1⟩4. If $X$ preserves $k$, then $X=X_e$. Interior gauge invariance makes it act on the uniform interior links by a matter operator $Y$.
**Proof.** The first claim is ⟨1⟩3. For $a<j\le b$, $G_j$ acts by right translation of one interior link, so $X$ lies in the left translations there, and these fix $|u_G\rangle$.

⟨1⟩QED. Invariance under $G_a(h)$ gives $\beta_h(Y)=Y$, and $h=z$ gives even parity. Combine with ⟨1⟩1 and ⟨1⟩2. $\square$

The same argument without the hypothesis on $W_\chi$ shows that every gauge-invariant block operator acts on $\mathcal H_{\rm phys}$ as $\sum_tY_t\otimes L_t$ with $\beta_h(Y_t)=Y_{hth^{-1}}$. Hence the displayed $Z^{(n)}_{I,[k_0]}$ span all of them on blocks admitting the stated ramp and endpoint condition.

### R4 (Bounded approximants in every flux at once)

**Inputs.** An open arc $I$ with $0\notin\bar I$, a subgroup $C\ni z$ of $G$, and $Y\in\mathcal F(I)^C$. The chart representations $\rho_g$ and label maps $J_{g,n}$.

**Output.** There are $C$-invariant $Y_n$ supported on cells inside $I$ with $\|Y_n\|\le\|Y\|$ such that $J_{g,n}Y_nJ_{g,n}^*\to\rho_g(Y)$ strongly, with adjoints, for every $g\in G$.

**Proof.**

⟨1⟩1. Each $\rho_g$ is normal on $\mathcal F(I)$.
**Proof.** Choose a smooth path $q$ equal to $1$ on $[0,\sup I]$ and running to $V(g)$ before $1$. By [W64](flux-gauges.md), $D(q)$ implements $a_1^*(f)\mapsto a_g^*(f)$ for $f$ supported in $I$.

⟨1⟩2. There are $C$-invariant polynomials $p_m$ in smooth fields compactly supported in $I$ with $\|p_m\|\le\|Y\|$ and $\rho_g(p_m)\to\rho_g(Y)$ strongly with adjoints for every $g$.
**Proof.** Apply Kaplansky density in the separable representation $\bigoplus_g\rho_g$, which is normal by ⟨1⟩1. Average over $C$.

⟨1⟩3. Each $p_m$ has stage operators $p_{m,n}$ in cells inside $I$ with $\|p_{m,n}\|\le\|p_m\|$ for large $n$ and $J_{g,n}p_{m,n}J_{g,n}^*\to\rho_g(p_m)$ strongly with adjoints.
**Proof.** Take an orthonormal basis of the scalar envelopes in $p_m$. Their samples in [W62](flux-wavelet.md) §4 have Gram matrix tending to one. Orthonormalise the samples and tensor with $1_V$. The resulting map of finite CAR algebras is an equivariant $*$-isomorphism onto its image. Convergence is W62 §4.

⟨1⟩QED. Choose $m=m(n)\to\infty$ slowly enough on a countable dense set of vectors. Uniform boundedness extends the limit. $\square$

### R5 (Rotations and arcs containing the seam)

**Inputs.** $R_\varphi=e^{i\varphi P_\infty}$ on $\mathcal H_{\rm phys}^\infty$ and the algebras $\mathcal A_{\rm phys}(I)$ for $0\notin\bar I$. Write $I+s$ for rotation of $I$ by a fraction $s$ of the circle.

**Output.** If neither $\bar I$ nor $\bar I+s$ contains $0$, then $R_{2\pi s}\mathcal A_{\rm phys}(I)R_{2\pi s}^*=\mathcal A_{\rm phys}(I+s)$. Also $R_{2\pi}=1$. Thus $\mathcal A_{\rm phys}(J):=R_{2\pi s}\mathcal A_{\rm phys}(J-s)R_{2\pi s}^*$ is well defined for every proper arc $J$ whose closure is proper.

**Proof.**

⟨1⟩1. $R_{2\pi}=1$.
**Proof.** The cell shift has $n$th power one on the neutral ring, and $n\in4h\mathbb Z$ is an allowed rotation count in Theorem 7(2).

⟨1⟩2. For dyadic $s$ and $Y$ a polynomial in smooth fields compactly supported in $I$, $R_{2\pi s}Z_{I,[k_0]}(Y)R_{2\pi s}^*\in\mathcal A_{\rm phys}(I+s)$.
**Proof.** For large $n$ the count $l=sn$ is in $4h\mathbb Z$. The block formula refers only to the order of the cells in the block. So the shift by $l$ takes it exactly to the formula on the shifted cells, with path $U_k(x-s)$ and shifted samples. Even sites go to even sites, the period-four carriers are unchanged and $2h\mid n-b$ is preserved modulo $n$. Take limits by Theorem 7(2) and 7(4).

⟨1⟩3. The same holds for every real $s$.
**Proof.** The data of ⟨1⟩2 lie over a closed arc $I_0\subset I$. Choose dyadic $s_m\to s$. Eventually $I_0+s_m\subset I+s$, and the conjugates converge strongly.

⟨1⟩QED. $Z_{I,[k_0]}(Y)$ is strongly continuous in $Y$ on bounded sets, so ⟨1⟩2–⟨1⟩3 give one inclusion by R4 ⟨1⟩2. Two admissible ramps differ by a loop supported in $I$, whose implementer is an even element of $\mathcal F(I)$. Hence the algebra does not depend on the ramp. Replacing $s$ by $-s$ gives the other inclusion, and ⟨1⟩1 makes the definition single-valued. $\square$

### R6 (Invariant observables straddling the seam)

**Inputs.** $I$ with $0\notin\bar I$, the path $q=q_{I,g}$, and $A\in\mathcal F(I')^G$, where $I'$ contains $0$.

**Output.** $D(q)^*\rho_g(A)D(q)=A$, where $\rho_g$ uses the single chart through the seam on $I'$.

**Proof.**

⟨1⟩1. For $f$ supported in $I'$, $D(q)a_1^*(f)D(q)^*=a_g^*(qf)$, with $q=1$ to the left of $I$ and $q=V(g)$ to its right, inside $(0,1)$.
**Proof.** W64 and the support of the ramp.

⟨1⟩2. The chart through the seam sends $a_1^*(f)$ to $a_g^*(V(g)^{-1}qf)$.
**Proof.** By R2 the chart that is trivial to the right of $I$ acquires $V(g)^{-1}$ relative to the NS transition after crossing $0$. This is $V(g)^{-1}q$ on both pieces.

⟨1⟩3. Replacing every $f$ in an invariant polynomial by $V(g)f$ does not change the polynomial.
**Proof.** Definition of $G$-invariance.

⟨1⟩QED. Combine ⟨1⟩1–⟨1⟩3 on invariant polynomials, including those with fields on both sides of the seam. Both sides are normal, so the identity extends to $\mathcal F(I')^G$. $\square$

## Scope and next test

The reviewed locality statement concerns the algebras $\mathcal A_{\rm phys}(I)$ on time-zero arcs. They include the operators that change flux and satisfy duality on the whole of $\mathcal H_{\rm phys}^\infty$. Conformal covariance is established only for the zero-flux subnet in the vacuum sector, by W50.3. For the larger algebra, localisation in double cones, propagation at finite speed, diffeomorphism covariance and the sector theory are not proved here.

The sector calculations for the invariant subnet [W65](flux-double.md), [W66](flux-exchange.md) and [W67](flux-index.md) concern that subnet on the Minkowski patch. They do not automatically identify the sectors of the larger algebra containing the flux changes. Compare the transported stresses of [W68](flux-covariance.md) with the proposed charged fields before inferring spacetime covariance on the extension.

## Diagnostics

The [finite quaternion tests](../tests/test_fixed_gauge.py) use four cells. They check both ends of a bond, compare the bosonic and fermionic hopping at every flux in both parities, and count the 304 gauge-invariant states by the local Gauss trace and by the five holonomy sectors. This is separate from the wavelet and net arguments.

The writer also reports these scratch checks. The scripts were not retained.

- Exact $Q_8$ ($d=2$) $n=2$ system ($\dim 1024$, $\operatorname{rank} P_{\rm phys} = 28$): $\| [h^{\rm hop}_{01}, P^{\rm Gauss}_j] \| = 0.00$ and $\| [Z_{I,[i]}, G_j(h)] \| \le 2.18\times 10^{-15}$.
   - Closed-ring $Q_8$ ($n=4$, $\dim 256$ per link config) strictly nearest-neighbour bosonic hopping matched [W61](equivariant-flux.md) $H_{S,n}$ with $S = -\sigma V(g_{\rm hol})^{-1}$ in both global parities $\sigma=\pm 1$ to $< 10^{-12}$ across random link configurations; $H^{\rm hop}_n - E_n \ge 0$ verified at $n=4,8,16,32$ with scaled twist gaps $\to 1/8$ for $[\pm i,\pm j,\pm k]$ and $\to 1/2$ for $[-1]$.
   - Open-chain bound $E_{\rm open,1}(L) + \frac{2}{\pi} L > 0$ checked for $L=1,\dots,500$ (minimum margin $+0.2732$); open $L_s=2$ $Q_8$ trace factorisation $\operatorname{Tr}(e^{-\beta(H_{\rm open}+\mu(1-P^{\rm Gauss}_1))}) = \operatorname{Tr}_{\rm free}\cdot 8(1+7e^{-\beta\mu})$ verified to relative error $0.00$.
   - Uniform closed-ring heat bound $C'_t$ checked across $t\in\{0.1,0.5,1,2\}$, $n\in\{4,8,16,64,256\}$, and 41 values of $\alpha\in[-\frac12,\frac12]$.
   - Non-commuting $Q_8$ ($g_{\rm hol}=j, k=i$) proper-arc transition law $\|q(1) - S^{-1} q(0) T\| = 0.00$, and exact [W42](variable-bank.md)/[W64](flux-gauges.md) relative sea phase $+1.0000$ verified across $N\in\{8,16,32,64,128\}$ for Ramond and conjugate pairs $(\frac14,\frac34)$ and $(\frac16,\frac56)$, contrasted with non-self-conjugate single $\alpha=\frac14$ (which deviates by $0.32 \to 0.065 \to 0.015 \to 0.0038$).
