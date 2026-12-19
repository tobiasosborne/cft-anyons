# Can a positive turn distinguish all punctures in a branching chain?

*19 December 2026. PR103, proposed by GPT-6.3 Astra. [Review](../reviews/reconstruction/branching-turn.md).*

**Result.** Three finite tests on a two-site heat bond give a simple joint top in the unit puncture at every sufficiently large even circumference. They also give a uniform lower bound on vacuum probabilities for every fixed number of sites. The example in §4 is a genuinely branching interaction on $1\oplus\rho$ in $\mathcal H_3$. It has a rank-one turned term mixing the two placements of one particle with the trivalent channel. Its vacancy hop attains both bounds of [PR92.2](turn-transport.md#2-a-vacancy-and-the-sharp-constant).

The proof cuts the ring in half. A matrix on the half-ring represents the unit ground. A rectangular matrix incorporating the half-braiding represents a charged vector. We obtain an exact sum of squares for the deficit of each eigenvector, including the two different boundary actions. This avoids assigning probabilities to trivalent diagrams.

The resulting gap is **strict at each size**. Its order in the circumference remains open for the branching example. A control in §4 passes all three tests while failing the uniform scaled gap.

## 1. Two cuts and a positive eigenmatrix

**Inputs.** Let $Y$ be a symmetrically self-dual generating site containing $1$ in a nontrivial unitary fusion category $\mathcal C$. Use a common standard cup $r:1\to YY$, $r^*r=D=d_Y$, and [A1–A2](../annulus-lattice.md) conventions. For the rightward turn $S$ of [A24 §1](../turned-strip.md#1-the-cut), $S(1)=rr^*$. Put
$$
   T^\circ=T-1_Y\otimes D^{-1}\operatorname{ptr}^{L}_Y T,
        \qquad E(H)=1_{\{\max\operatorname{spec}H\}}(H)
$$
for a bond $T\in\operatorname{End}(Y^2)$, where the partial trace is unnormalised and $E$ uses the maximum over the entire finite word algebra. Test
$$
    T=T^*=T^\vee,\quad S(T)\ge0,\qquad
    S(E(T))>0,\qquad S(E(T^\circ))\text{ invertible}.                \tag{1}
$$
Strict positivity means positive definite in every simple block. No positivity is required of $T$ itself. Work at $2N$ sites, $N\ge3$, with $X=Y^N$, $W=Y^{N-1}$, the joint heat sum $L=\sum_j T_j$ and the Hermitian Hamiltonian $-L$. Write $H$ for the open sum on $X$ and $\Lambda$ for the maximum of $L$ on the unit.

For a central object with underlying $Z$ and crossing $e_Y:ZY\to YZ$, allow direct sums, and write $H_Z=H\otimes1_Z$. Define
$$
 \begin{split}
 J_Z&=1_Y\otimes r\otimes1_{WZ}:XZ\to YYXZ,\\
 U_Z&=1_W\otimes e_Y^*:XZ\to WZY,\\
 j_Z&=(U_Z^*\otimes1_{YY})(1_{WZ}\otimes r\otimes1_Y)U_Z:
                          XZ\to XZYY .
 \end{split}
$$
For $B\in\operatorname{End}(XZ)$ put
$$
 \begin{split}
 \Phi_L(B)&=J_Z^*(S(T)\otimes B)J_Z,\\
 \Phi_R(B)&=j_Z^*(B\otimes S(T))j_Z,\\
 \mathcal L_Z(B)&=H_Z B+B H_Z+\Phi_L(B)+\Phi_R(B).
 \end{split}                                                         \tag{2}
$$
The letters $L,R$ on these maps refer to the ends of the open right half. Use the categorical trace inner product throughout.

**Output PR103.1.** The map $\mathcal L_Z$ is self-adjoint. For $Z$ the sum of the unit and a central object $z$ with underlying $a_z=Fz$, its block on $\operatorname{Hom}(X a_z,X)$ is unitarily equivalent to the actual sum in $z$. In the unit block there is a strictly positive eigenmatrix $A$ for $\Lambda$, normalised by $\operatorname{Tr}(A^2)=1$. On the whole matrix algebra $P=A\otimes1_Z$ satisfies $\mathcal L_Z(P)=\Lambda P$.

**⟨1⟩1.** On $B:X a_z\to X$ the identification with $\operatorname{Hom}(a_z,\bar X X)$ is
$$
             B\longmapsto (1_{\bar X}\otimes B)(R_X\otimes1_{a_z}).
$$
It is unitary and gives (2) on this block.

> **⟨2⟩1.** The two open halves and their central cut give the first three summands in (2).
>
> **Proof.** The trace formula (P) and the zigzags of A1 make the displayed identification isometric and onto. The open left bonds transpose by (T) there and give right multiplication by $H\otimes1_{a_z}$ since $T^\vee=T$. The right bonds give left multiplication. For the central cut use [PR81.2 step 1](graded-controls.md#2-fixing-the-one-strand-phase) with the spectator input $a_z$. More explicitly, on expanding the nested cup for $X=YW$, unbending gives
> $$
> (r^*\otimes1_X)(1_Y\otimes T\otimes1_W)
>                 (1_{YY}\otimes B)(1_Y\otimes r\otimes1_{W a_z}).
> $$
> The first two factors equal $J_1^*(S(T)\otimes1_X)$ by the inverse-turn formula A24.1 step 1, the zigzag and $S^{-1}(T)=S(T)$.
>
> **⟨2⟩2.** The wrapped bond gives the last term of (2).
>
> **Proof.** Now take $X=WY$. Move the first strand of $\bar X X=Y\bar W W Y$ to the end by the left bend of A1. In the new coordinates the vector is
> $$
>       (1_{\bar W}\otimes B U_{a_z}^*\otimes1_Y)
>                         (R_W\otimes1_{a_z}\otimes r).
> $$
> Indeed the evaluation on the initial $Y$ cancels the outer cup of $R_X$, then the A1 crossing moves $a_z$ past that leg. The wrapped bond now acts on the last two strands. Undoing this vectorisation by a right cap and $U_{a_z}$ gives
> $$
>    (1_X\otimes r^*)(1_W\otimes T\otimes1_Y)
>             (B U_{a_z}^*\otimes1_{YY})(1_{W a_z}\otimes r\otimes1_Y)U_{a_z}.
> $$
> The first two factors are $j_1^*(1_X\otimes S(T))$ by the turn formula and one zigzag. This is precisely $j_1^*(B\otimes S(T))j_{a_z}$.
>
> **⟨2⟩QED.** The two restrictions of the maps in (2) to this rectangular block use the indicated unit outputs and $a_z$ inputs. Together they give every bond once.

**⟨1⟩2.** Each cut map on the whole algebra is self-adjoint for the trace inner product, preserves positivity and has powers obtained by replacing $T$ by $T^m$ for $m\ge1$. The same replacement rule holds for polynomials including their constant term.

**Proof.** For $\Phi_L$ use ordinary unit vectorisation on $XZ=Y(WZ)$ as in step 1 / ⟨2⟩1, with the nested dual on the spectator $WZ$. The map is a single bond acting by postcomposition. For $\Phi_R$ conjugate by $U_Z$, then use the unit vectorisation of $WZY$ with the last input leg bent to the right as in ⟨2⟩2. Explicitly for $B'\in\operatorname{End}(WZY)$ the latter vector is $(1_{\overline{WZ}}\otimes B'\otimes1_Y)(R_{WZ}\otimes r)$. These are unitary changes of coordinates by A1 (P). The identity bond gives the identity map and powers of the bond give powers of the cut map. Positivity on matrices follows from (2) and $S(T)\ge0$. Internal left and right multiplications are self-adjoint as well.

**⟨1⟩3.** There is a nonzero positive semidefinite top matrix $A$ for the unit. Its support $p$ commutes with $H$ and equals $1_Y\otimes p_1$.

> **⟨2⟩1.** The top projection preserves the positive cone.
>
> **Proof.** In $\mathcal L_1$ the exponential of the open terms is congruence by $e^{tH}$, and the two cut maps have cone-preserving exponentials for $t\ge0$ by their series. Apply the Lie product limit, subtract $\Lambda$ and take $t\to\infty$. The positive cone spans, so the top projection does not kill it.
>
> **⟨2⟩2.** Each cut term on $A$ is supported on $p$, and $[p,H]=0$.
>
> **Proof.** Compress the eigenmatrix equation by $1-p$. The two positive cut terms have zero compressions, so their mixed blocks vanish too. The mixed equation is then $(1-p)HA=0$, giving commutation by self-adjointness.
>
> **⟨2⟩3.** The positive matrix $1_Y\otimes\operatorname{ptr}^{L}_Y A$ is supported on $p$.
>
> **Proof.** Every positive matrix supported on $p$ is bounded above by a finite multiple of $A$ at this fixed size. Thus ⟨2⟩2 and positivity imply that all powers of $\Phi_L$ applied to $A$ are supported there. By step 2 this holds also for the map of the polynomial $E(T)$. Its value dominates $c J_1^*(1_{YY}\otimes A)J_1=c\,1_Y\otimes\operatorname{ptr}^{L}_Y A$ by (1), with $c>0$.
>
> **⟨2⟩QED.** Conversely $A\le D(1_Y\otimes\operatorname{ptr}^{L}_Y A)$ since $A=J_1^*(rr^*\otimes A)J_1$ and $rr^*\le D1$. Use $p_1$ the support of the partial trace. This proves the claimed support identity.

**⟨1⟩4.** For any spectator $Z$, if $G\in\operatorname{End}(XZ)$ commutes with $H_Z$ and has form $1_Y\otimes G_1$, it equals $1_X\otimes g$.

> **⟨2⟩1.** Suppose $G=1_{Y^j}\otimes G_j$, $1\le j<N$. Put $B=Y^{N-j-1}Z$. Then
> $$
>                        [T^\circ\otimes1_B,1_Y\otimes G_j]=0 .
> $$
>
> **Proof.** Drop the first $j-1$ strands of the commutator with $H_Z$ by normalised partial trace. Only the bond meeting the boundary of $G_j$ and the terms wholly in its support remain. Subtract the normalised trace-and-padding of the next strand. The latter terms drop out and the former gives the displayed commutator.
>
> **⟨2⟩2.** $G_j$ is an identity on its first strand.
>
> **Proof.** In ⟨2⟩1 use the polynomial $C=E(T^\circ)$ instead. Bend the first input. The map
> $$
>       (1_Y\otimes C\otimes1_B)(r\otimes1_{YB})
>                 =(S(C)\otimes1_{YB})(1_Y\otimes r\otimes1_B)
> $$
> intertwines $G_j$ and $1_{YY}\otimes G_j$. The equality is A24.1 with the last zigzag undone. Cancel $S(C)$ on the first two outputs using (1). Closing the middle cup with $1_Y\otimes r^*\otimes1_B$ gives $G_j=1_Y\otimes D^{-1}\operatorname{ptr}^{L}_Y G_j$.
>
> **⟨2⟩QED.** Iterate up to $j=N$.

**⟨1⟩QED.** Apply step 4 to the projection of step 3 with trivial spectator. Simplicity of the unit gives $p=1$. Normalise $A$ as stated. For $A\otimes1_Z$ the left action of (2) plainly leaves the spectator alone. For the right cut use
$$
        j_Z=(1_X\otimes e_{YY}^*)(j_1\otimes1_Z),
$$
by crossing multiplicativity and naturality at $r$. Since $e_{YY}$ is natural also at $S(T)$, the right cut likewise acts by the unit formula tensored with $1_Z$. This proves the eigenmatrix assertion.

## 2. Strictness in the charged spaces

**Inputs.** In §1 let $Z$ be the underlying object of the direct sum of all the simple central labels once. Put $C=P^{1/2}$. Write
$$
 \begin{split}
 \sigma_L(F)&=1_{YY}\otimes F,\qquad \sigma_R(F)=F\otimes1_{YY},\\
 V_L&=(S(T)^{1/2}\otimes1_{XZ})J_Z,\qquad
 V_R=(1_{XZ}\otimes S(T)^{1/2})j_Z,\\
 W_b&=\sigma_b(C)V_b C^{-1}\qquad(b=L,R),\qquad
 \tau(F)=\operatorname{Tr}_{XZ}(P^2F).
 \end{split}
$$
Use $\Phi_b(F)=V_b^*\sigma_b(F)V_b$ from (2). Embed each PR1 puncture vector as the single block $B:X a_z\to X$ of §1, extended by zero.

**Output PR103.2.** For any nonzero eigenmatrix $B$ of $\mathcal L_Z$ with eigenvalue $u$, put $F=C^{-1}BC^{-1}$ and $D_b(F)=\sigma_b(F)W_b-W_bF$. Then
$$
         2(\Lambda-u)\tau(F^*F)=
                 \sum_{b=L,R}\tau(D_b(F)^*D_b(F)).                   \tag{3}
$$
In the physical joint sum, $u=\Lambda$ is possible only on the simple unit line. In particular with one common subtraction the finite-size joint gap is strictly positive.

**⟨1⟩1.** The transformed generator
$$
       \mathcal M(F)=C^{-1}\mathcal L_Z(CFC)C^{-1}-\Lambda F
               =D_0^* F+F D_0+\sum_b W_b^*\sigma_b(F) W_b ,
       \qquad D_0=C H_Z C^{-1}-\Lambda/2
$$
has $\mathcal M(1)=0$, $\tau\mathcal M=0$ and respects adjoints.

**Proof.** Expand (2) to get the formula. Use §1 with $C^2=P$. Cyclicity gives $\operatorname{Tr}(P^2 C^{-1}\mathcal L_Z(CFC) C^{-1})=\operatorname{Tr}(P\mathcal L_Z(CFC))$. Self-adjointness moves the generator onto $P$, giving $\Lambda\tau(F)$. Faithfulness of $\tau$ uses strict positivity of $P$.

**⟨1⟩2.** Equation (3) holds.

**Proof.** Expand $\mathcal M(F^*F)-\mathcal M(F)^*F-F^*\mathcal M(F)$. Using $D_0+D_0^*=-\sum_b W_b^*W_b$ it equals the sum of $D_b(F)^*D_b(F)$. Apply $\tau$ and $\mathcal M(F)=(u-\Lambda)F$, with $u$ real by §1.

**⟨1⟩3.** In case of equality $u=\Lambda$, the matrix $G=C^{-1}F C$ satisfies
$$
              [G,H_Z]=0,\qquad \sigma_b(G)V_b=V_b G\quad(b=L,R).    \tag{4}
$$

**Proof.** Step 2 and faithfulness make both squares vanish. In $\mathcal M(F)$ replace $\sigma_b(F)W_b$ by $W_bF$. By step 1 this leaves $[F,D_0]=0$. Cancel the factors of $C$ in these three identities to obtain (4).

**⟨1⟩4.** Equation (4) implies
$$
             G=1_Y\otimes G_1,\qquad U_ZG U_Z^*=G_2\otimes1_Y .
$$

> **⟨2⟩1.** For either $b$ and every polynomial $p$,
> $$
>     p(\Phi_b)(G^*G)=G^*p(\Phi_b)(1)G,\qquad
>     p(\Phi_b)(G)=p(\Phi_b)(1)G,\quad
>     p(\Phi_b)(G^*)=G^*p(\Phi_b)(1).
> $$
>
> **Proof.** For arbitrary $B$ one has $\Phi_b(BG)=\Phi_b(B)G$ and $\Phi_b(G^*B)=G^*\Phi_b(B)$ by (4). Iterate and use linearity.
>
> **⟨2⟩2.** One has $\sigma_L(G)J_Z=J_Z G$ and $\sigma_R(G)j_Z=j_Z G$.
>
> **Proof.** Choose the real polynomial for $E(T)$. By §1 step 2, its action on the cut maps replaces $S(T)$ by $S(E(T))$. For the left cut expand
> $$
>      (\sigma_L(G)J_Z-J_ZG)^*(S(E(T))\otimes1_{XZ})
>                               (\sigma_L(G)J_Z-J_ZG).
> $$
> The four terms cancel by ⟨2⟩1. The middle matrix is strictly positive by (1). The same expansion at the right cut uses $1_{XZ}\otimes S(E(T))$.
>
> **⟨2⟩QED.** On the left close the middle cup as in §1 step 4. On the right conjugate by $U_Z$ and close the corresponding cup on the last strand. This gives both identities.

**⟨1⟩5.** Every top matrix is $P(1_X\otimes g)$ with $g$ a central endomorphism.

**Proof.** By steps 3–4 and §1 step 4 one has $G=1_X\otimes g$. The second identity in step 4 becomes
$$
             1_W\otimes e_Y^*(1_Y\otimes g)e_Y=G_2\otimes1_Y .
$$
Compress the last $Y$ to a unit summand. Naturality and the unit crossing give $G_2=1_W\otimes g$. Faithful padding then gives $(1_Y\otimes g)e_Y=e_Y(g\otimes1_Y)$. Extend to powers by multiplicativity and to their summands by naturality. These include every simple by generation and self-duality. Thus $g$ is central. As $G$ commutes with $C$, one has $F=G$ and $B=P G$.

**⟨1⟩QED.** Step 2 bounds all eigenvalues by $\Lambda$. The actual physical blocks are the row with output the unit summand in $Z$ by §1. In step 5 the central arrow from a nonunit simple to the unit must vanish, and the unit-to-unit arrow is scalar. The unit vectorisation of $A$ attains the bound. This proves strictness and simplicity without comparing a charged partition function with a conjectured thermodynamic limit.

## 3. Uniform probability estimates on short words

**Inputs.** Keep (1) and write $p\ge1$ for any upper bound on the degree of a polynomial representing $E(T)$ in $T$. Put $B_0=4(p+1)$. For $1\le k\le N$ take any word effect $0\le E\le1$ on $k$ consecutive sites. Use the normalised categorical trace $\overline{\operatorname{Tr}}_k E=D^{-k}\operatorname{Tr}_{Y^k}E$. For any normalised vector $\psi$ on the joint puncture sum write $\delta=\langle\psi,(\Lambda-L)\psi\rangle$ for the **unscaled** mean deficit.

**Output PR103.3.** There is $0<c\le1$ depending only on the fixed data and $p$ such that
$$
          \langle\psi,E\psi\rangle+\delta
               \ge \big(c\,\overline{\operatorname{Tr}}_k E\big)^{B_0^k}. \tag{5}
$$
In particular at each fixed number of sites, every nonzero fixed effect has a strictly positive lower limit on states of vanishing unscaled mean deficit. On the band $2N(\Lambda-L)\le K$ with $K$ fixed, all nonzero projections have probability at least $N^{-o(1)}$ uniformly for
$$
          k\le (1-\varepsilon)\frac{\log\log N}{\log B_0},
                         \qquad 0<\varepsilon<1 .
$$
This gives no preparation estimate on a fixed positive angular fraction. The bound plays the role of a local faithfulness estimate, as in [W17](../faithful.md) for ordinary cup vacua.

**⟨1⟩1.** A unit vector in any one puncture can be replaced by a unit vector represented by a positive matrix $A\in\operatorname{End}(X)$ with mean deficit at most $2\delta$, keeping all expectations on the right half.

> **⟨2⟩1.** Use §1 with just the direct sum of the unit and the chosen label, taking two distinct copies even if that label is the unit. On the doubled algebra $\Lambda-\mathcal L_Z\ge0$, and for any self-adjoint matrix $B$ one has
> $$
>        \langle |B|,\mathcal L_Z |B|\rangle
>                               \ge \langle B,\mathcal L_Z B\rangle .
> $$
>
> **Proof.** The proof of §2 steps 1–2 and (3) uses only a central direct sum and gives the upper bound also with multiplicities. Write $B=B_+-B_-$ in orthogonal positive parts. Their mixed open-term inner products vanish by cyclicity. Their cut inner products are nonnegative by (2). Replacing the minus by plus therefore cannot lower the form.
>
> **⟨2⟩QED.** For the matrix $b:X a_z\to X$ of the state, take $B$ with zero diagonal and off-diagonal entries $b,b^*$. Its squared norm is two and its total deficit is $2\delta$ by the adjoint rule and §1. The two diagonal entries of $|B|$ are $(b b^*)^{1/2}$ and $(b^* b)^{1/2}$. The deficits add since these two blocks reduce (2), and each is nonnegative by ⟨2⟩1. Thus the first entry $A$ is a positive matrix of trace Hilbert norm one with deficit at most $2\delta$. All right-half expectations are unchanged since $A^2=b b^*$ by the vectorisation of §1. A shift before this construction can place the tested word at the first $k$ sites of the right half, preserving the deficit by A1–A2.

**⟨1⟩2.** On $\operatorname{End}(X)$ put $\mathcal K=\mathcal L_1-\Lambda$, $\Phi=\Phi_L$, $\mathcal R=\mathcal K-\Phi$. Let $A$ be as in step 1 and $A'=e^{\mathcal K}A$. When $\delta\le1$,
$$
       A'\ge0,\qquad \|A'-A\|_2\le\sqrt{2\delta},\qquad
       \|\mathcal R\Phi^j A'\|_2\le C_p \quad(0\le j\le p),          \tag{6}
$$
where $\|\cdot\|_2$ is the categorical trace Hilbert norm. Constants in this section are independent of $N,k,E$.

**Proof.** Positivity is §1 step 3. The spectral theorem and $(1-e^{-x})^2\le x$ for $x\ge0$ give the second assertion and $\|\mathcal K A'\|_2\le1$. In the unit ring coordinates $\Phi^j$ is a single bond power of norm at most $\|T\|^j$. Only the two neighbouring bonds can contribute to $[\mathcal K,\Phi^j]$, so its norm is at most $4\|T\|^{j+1}$. Use $\mathcal R\Phi^j A'=\Phi^j\mathcal K A'+[\mathcal K,\Phi^j]A'-\Phi^{j+1}A'$.

**⟨1⟩3.** With $x=\operatorname{Tr}(E A^2)$ and $x+\delta\le1$, one has
$$
       \|E^{1/2}\Phi^j(A)E^{1/2}\|_2
                   \le C_p'(x+\delta)^{1/(2(p+1))}
                                     \qquad (0\le j\le p).           \tag{7}
$$

> **⟨2⟩1.** For $0<t\le1$ the degree-$j$ term in the Dyson expansion of $e^{t\mathcal K} A'$ about $\mathcal R$ with insertions of $\Phi$ is positive, bounded above by $e^{t\mathcal K} A'$ in matrix order and within $C_p'' t^{j+1}$ of $(t^j/j!)\Phi^j(A')$ in trace Hilbert norm.
>
> **Proof.** The propagator of $\mathcal R$ preserves positivity by the same Lie product argument as for $\mathcal K$, with one cut deleted. Each integrand $e^{t_j\mathcal R}\Phi\cdots\Phi e^{t_0\mathcal R}A'$ with $\sum_{a=0}^j t_a=t$ is positive. All terms sum to the full result in finite dimension. Also $\|e^{u\mathcal R}\|_{2\to2}\le e^{u\|T\|}$ since $\mathcal K\le0$. Telescope the integrand, replacing propagators by identities from the right. Each change uses
> $$
>             \|(e^{u\mathcal R}-1)\Phi^a A'\|_2
>                          \le u e^{u\|T\|} C_p
> $$
> by (6). Integrate over the simplex of volume $t^j/j!$.
>
> **⟨2⟩2.** The compressed full result has trace Hilbert norm at most $\sqrt x+2\sqrt\delta$.
>
> **Proof.** Its distance from $A$ before compression is at most $\sqrt{2(1+t)\delta}$ by step 2's spectral estimate. Moreover $\|E^{1/2} A E^{1/2}\|_2\le\|E^{1/2} A\|_2=\sqrt x$.
>
> **⟨2⟩QED.** The trace Hilbert norm is monotone on positive matrices by trace positivity. Use the two substeps, divide by $t^j/j!$ and return to $A$ by (6). The bound is $C(t^{-j}\sqrt{x+\delta}+t+\sqrt\delta)$. Set $t=(x+\delta)^{1/(2(p+1))}$, or let $t$ decrease to zero if $x+\delta=0$.

**⟨1⟩4.** For $E'=D^{-1}\operatorname{ptr}^{L}_Y E$ on the last $k-1$ sites of the word, put $x'=\operatorname{Tr}((1_Y\otimes E') A^2)$ with identity padding. Then for $x+\delta\le1$,
$$
                    x'\le C_0(x+\delta)^{1/B_0}.                    \tag{8}
$$

> **⟨2⟩1.** Put $B=1_Y\otimes\operatorname{ptr}^{L}_Y A$. Then $A\le D B$ and $\|B\|_2\le D$.
>
> **Proof.** Use §1 step 3 and the fact that normalised partial trace followed by padding is the orthogonal projection in trace Hilbert norm onto $1_Y\otimes\operatorname{End}(Y^{N-1})$. This follows by testing against that subalgebra and applying A1 (P).
>
> **⟨2⟩2.** For any positive $B$ and effect $Q$,
> $$
>       \|Q^{1/2}B Q^{1/2}\|_2^2
>          \le \operatorname{Tr}(Q B^2)
>          \le \|Q^{1/2}B Q^{1/2}\|_2\,\|B\|_2 .
> $$
>
> **Proof.** Drop the final contraction for the first bound. For the second, pair $B^{1/2}Q B^{1/2}$ with $B$ in trace Hilbert norm. Its norm equals that of $Q^{1/2} B Q^{1/2}$ by cyclicity.
>
> **⟨2⟩3.** $\operatorname{Tr}((1_Y\otimes E') B^2)\le C(x+\delta)^{2/B_0}$.
>
> **Proof.** The left side is $\operatorname{Tr}(E B^2)$ by ⟨2⟩1. The $E(T)$ polynomial in $\Phi$ applied to $A$ dominates a fixed positive multiple of $B$ by §1 step 3. Compress by $E^{1/2}$, apply (7) to that finite polynomial and use the second bound of ⟨2⟩2.
>
> **⟨2⟩QED.** Apply the second bound of ⟨2⟩2 to $A$ and $1_Y\otimes E'$. Bound the compressed norm by that for $D B$ by positivity. Use the first bound of ⟨2⟩2 on $B$ and then ⟨2⟩3.

**⟨1⟩5.** Equation (5) holds in every single puncture.

**Proof.** Begin with $z=\min(1,x+\delta)$ for the original state and its expectation $x$. Step 1 and (8) give a new state at the same circumference with deficit $\delta'\le2\delta$ and effect $E'$ such that $\min(1,x'+\delta')\le C_1 z^{1/B_0}$ with $C_1\ge1$, also trivially when $z=1$. The normalised trace of the effect is unchanged. Recut and repeat on the new state, without requiring it to be an eigenvector. At length zero the scalar effect is $\overline{\operatorname{Tr}}_k E$. The $k$ steps bound this by $C_1^{1+1/B_0+\cdots+1/B_0^{k-1}} z^{1/B_0^k}$. Take $c=C_1^{-B_0/(B_0-1)}$.

**⟨1⟩QED.** Both expectations in (5) are block diagonal, so sum the separate inequalities with the weights of the components of $\psi$. A nonzero word projection has unnormalised trace at least one since each simple dimension is at least one. On the indicated growing sizes of the word, $B_0^k(k\log D+|\log c|)=o(\log N)$ and $\delta\le K/(2N)$. This proves the asserted lower bound.

## 4. A rank-one branching turn and an excluded control

**Inputs.** In $\mathcal H_3$ take $Y=1\oplus\rho$ with $d=d_\rho=(3+\sqrt{13})/2$, so $D=1+d$. Use the real transparent gauge of [HJ10 §2](../haagerup-overlap.md#2-a-small-crossing-table) and [A94.1](../trivalent-faces.md#1-four-diagrams). Put $r_j=\alpha^j\rho$ here for the three occupied simple labels, $r_0=\rho$. The site cup is $r=i+R$, with $i:1\to11$ the vacancy pair and $R:1\to\rho\rho$ the symmetric real standard cup, $R^*R=d$. Let $l,r',f$ be the real basis isometries of $\rho$ into the summands $1\rho,\rho1,\rho\rho$ of $Y^2$, respectively. Set
$$
      s=d^{-1/4},\qquad w=s(l+r')+f/2,\qquad
                  T=S^{-1}(ww^*+ii^*/4).                            \tag{9}
$$
This specifies a single fixed range-two density $-T$ on the literal site. The common microscopic energy subtraction is $-\Lambda$, with scaled energy $2N(\Lambda-L)$ as in PR1.

**Output PR103.4.** This bond satisfies (1), hence §§1–3, with $p=6$ allowed in (5). The true hop and each of the two one-to-two occupied amplitudes have respective magnitudes $1/\sqrt d$ and $1/(2d^{1/4})$, with half spectral diameter one. Test [PR1 (II)](principle.md#2-a-criterion-for-any-unitary-input) holds on large multiples of four sites. Suppressing all trivalent entries on a link changes its output by a norm bounded below on every unit vector of bounded scaled energy, uniformly in the link and in large size. A nonbranching control satisfies (1) but fails the uniform scaled gap.

**⟨1⟩1.** Put $v=\sqrt{6(1+\sqrt{13})}$ and
$$
          x=(2-\sqrt{13})/3,\quad y=(5-\sqrt{13}-v)/12,\quad
          z=(5-\sqrt{13}+v)/12 .
$$
In the respective bases $i,R/\sqrt d$ and $l,r',f$, the unit and $\rho$ blocks of $T-1/4$ are
$$
    \begin{pmatrix}0&1\\1&0\end{pmatrix},\qquad
    \begin{pmatrix}
       -1/4&s^2&s/2\\
        s^2&-1/4&s/2\\
        s/2&s/2&(x-1)/4
    \end{pmatrix}.
$$
The remaining entries are $(y-1)/4,(z-1)/4$ on $r_1,r_2$.

**Proof.** By the labelled turn rule of [PR61.1 step 2](interaction-seed.md#1-choosing-the-two-orientations), $ll^*+r'r'^*$ turns back to $iR^*+Ri^*$ by the two zigzags. The mixed off-diagonals $lr'^*+r'l^*$ turn back to the sum of the two identity hops between $1\rho$ and $\rho1$. Each term with exactly one $f$ rotates a single trivalent vertex. Its bend $(R^*\otimes1)(1\otimes f)$ equals $f^*$ because composing with $f$ gives $\sqrt d\,F(\rho,\rho,\rho;\rho,1,\rho)=1$ by A94.1 step 1. The other bend follows from the transposed entry and the adjoints. Hence the four such terms permute with unit coefficients. On $\rho\rho$ use A94.1 (1) for $S^{-1}(ff^*)$, with coefficients $1,x,y,z$ and no support elsewhere. The vacancy pair projection turns to itself. Subtract the indicated scalar.

**⟨1⟩2.** Both top projections in (1) are onto unit-channel vectors of the form $a i+b R/\sqrt d$ with $a,b>0$.

> **⟨2⟩1.** $T=T^*=T^\vee$ and its top and bottom are $1/4\pm1$.
>
> **Proof.** Hermiticity follows from step 1. The positive turn in (9) is Hermitian, so $S^2(T)=T^\vee=T$ by the turn-adjoint identity of [PR20.1 step 4](cut-bonds.md#1-a-fixed-interaction). For $T-1/4$ the antisymmetric eigenvalue on the $\rho$ block is $-1/4-s^2$. The symmetric two-dimensional block has absolute row sums $|s^2-1/4|+s/\sqrt2$ and $|x-1|/4+s/\sqrt2$. Both are below $0.92$, using $.55<s^2<.56$, $s<.75$ and $-.54<x<-.53$. All other nonunit entries have modulus below $0.92$ by the formulas. The unit plane gives the claimed extremes, and its top has the stated positive coordinates.
>
> **⟨2⟩2.** $T^\circ=T-1_Y\otimes P_1/(4D)$ with $P_1$ the projection onto the vacancy in $Y$.
>
> **Proof.** $w^*r=0$ by the output label. Thus $S^{-1}(ww^*)$ has zero left partial trace by [A24.1](../turned-strip.md#1-the-cut) at the vacuum row. The vacancy pair projection has left partial trace $P_1$. This gives the identity. Subtraction only decreases the other block tops, and the unit top drops by at most $1/(4D)<0.063$. This preserves strict leading in the unit plane, whose off-diagonal entries are still one. Its top vector has both entries positive.
>
> **⟨2⟩QED.** For either normalised top vector its projection turns to the diagonal with entries $a^2,ab/\sqrt d,ab/\sqrt d,b^2/d$ on $11,1\rho,\rho1,\rho\rho$ by the zigzags. This proves both strict tests.

**⟨1⟩3.** All three general conclusions apply, as does the literal-site compressed energy bound on the stated schedule.

**Proof.** The site generates by HJ10, since $\rho^2$ contains all three $r_i$ and their products contain the invertibles. Use steps 1–2 and (9). The algebra has block sizes $2,3,1,1$, so there are at most seven distinct eigenvalues, allowing a polynomial of degree six. For (II), put $q=P_1-1_Y/D$ and $A=S^{-1}(ww^*)+q\otimes q/4$. The turn of $q\otimes q$ is the vector square of $(1_Y\otimes q)r$, orthogonal to $r$ by the trace. Thus $A$ has positive centred turn. Use $B=2T-A$ on the other parity, with Hermitian turn. The difference $T-A$ is the same one-site term on each endpoint plus a scalar, since $ii^*=P_1\otimes P_1$. Both groupings give the original sum. Apply [PR87.1 steps 3–4](vacancy-chain.md#1-the-vacancy-interaction), whose parity averaging argument uses exactly these hypotheses and [PR10 T-B](pressure.md#2-a-local-lower-bound-and-a-bulk-estimate). The actual mode is obtained with the bounded second-difference correction there.

**⟨1⟩4.** The two hopping bounds of PR92.2 are equalities. Deleting the trivalent entries on one link has the stated norm cost.

**Proof.** Step 1 gives the amplitudes and the unit-plane off-diagonal one. Step 2 gives the spectral diameter. Hence PR92.2 (2) is saturated. The deleted part is $B_{\rm tr}=(s/2)(f(l+r')^*+(l+r')f^*)$. Its square dominates $(s^2/2)ff^*$. Apply (5) at two sites to this nonzero projection. Its normalised trace is $d/D^2$, and the unscaled deficit on a bounded scaled band tends to zero. This also applies to the purely one-to-two part on using the projection onto $(l+r')/\sqrt2$ instead.

**⟨1⟩5.** The same tests (1) hold for the unbranched heat bond
$$
       T_{\rm u}=d^{-1/2}(Ri^*+iR^*+lr'^*+r'l^*) .
$$
Its scaled joint gap fails along the multiples of four.

**Proof.** Its turn is $d^{-1/2}(l+r')(l+r')^*$ and it is Hermitian and transpose invariant. Both partial traces vanish. The unit block has entries as for $T-1/4$ in step 1, and the other blocks have norm at most $1/\sqrt d<1$. Apply the top-projection calculation of step 2. This is the Haagerup case of [PR101](unbranched-mobile.md) with positive pair rate one, positive hop $1/\sqrt d$ and zero potential. The occupied object has a full-support power by HJ10 and $d>3$. Thus PR101 gives the failure despite (1).

**⟨1⟩QED.** Steps 1–4 establish the assertions for (9). Step 5 shows exactly why strictness from the cut calculation alone cannot supply an inverse-circumference gap.

**Open.** Equation (3) gives strictness by excluding an exact zero of two boundary squares. A uniform scaled gap would need a quantitative lower bound of order $1/N$ on their sum relative to $\tau(F^*F)$ for excited eigenmatrices. The existence of $C^{-1}$ at fixed size gives no such control. The local estimate (5) tests every word matrix, including the actual trivalent direction, but is too weak at proportional lengths. It proves neither nonzero equilibrium current nor the response of the total energy to deleting every trivalent term. The heat, joint preparation and common wave estimates are open for (9).
