# Can one local interaction read the central puncture?

*16 December 2026. L7, by GPT-6.3 Astra, checked by Muse Wonder Full. [Independent review](reviews/annular-selector.md).*

**Question.** On $K_z=\operatorname{Hom}(Fz,\text{ring})$, a measurement supported away from the seam may see only the underlying object $Fz$. The two half-$E_8$ fixed points even have identical underlying objects. Can one choose the **same local terms** for every $z$ and isolate the correct label with multiplicity one?

**Result.** Yes, with a marked block. A particle traverses the ring between two cup insertions. Equality of the resulting vectors tests precisely whether a map intertwines two half-braidings. The construction below is a nearest-neighbour positive Hamiltonian with a uniform polynomial gap bound. Its one-dimensional ground line can be made arbitrarily close to an idle configuration. A travelling label can then control a different local interaction.

## 1. The two insertions

Let $\mathcal C$ be a unitary fusion category in the conventions of [A1](annulus-lattice.md). Let $c=1\oplus u$ with $u$ a tensor generator. It suffices that every simple be a summand of a power of $\bar c$. For half-$E_8$ take $c=Y=1\oplus x$ as in [H10](generator.md). Use one representative $q=(b,e^q)$ of every simple of the unitary centre. Write $z=(a,e^z)$ for the *actual* puncture, initially simple. The finite prescription below uses the list of $q$ and their crossing matrices. The value of $z$ enters only via the [A1](annulus-lattice.md) action of the same local terms.

Set $V_{zq}=\operatorname{Hom}(a,b)$ and $W_{zq}=\operatorname{Hom}(a,b\bar c c)$ with the unnormalised trace on the source. Consider the isometries
$$
 \begin{split}
 i(f)&=d_c^{-1/2}(1_b\otimes R_c)f,\\
 j(g)&=d_c^{-1/2}L_c^z\big((e^q_c\otimes1_{\bar c})(1_b\otimes\bar R_c)g\big).
 \end{split}                                                         \tag{1}
$$
In $i$ the pair is emitted to the right of $b$. In $j$ the pair is emitted across the seam with $c$ immediately **before** the marked block. Expressing both in the cut just before the marked block applies the left bend $L_c^z$ to that $c$. The normalisation follows from the standard cups, unitarity of $e^q_c$ and A1.

Expanding the bend gives
$$
 j(g)=d_c^{-1/2}\Big( (e^q_{\bar c})^{-1}(1_{\bar c}\otimes g)e^z_{\bar c}
                  \otimes1_c\Big)(1_a\otimes R_c).
 \tag{2}
$$
Indeed, the first bend of $(e^q_c\otimes1)(1_b\otimes\bar R_c)$ is $(e^q_{\bar c})^{-1}$. Precompose that bend by $e^q_{\bar c}$, combine the crossings to $e^q_{\bar c c}$ and use naturality at $R_c^*$ followed by the zigzag. Precomposing by $g$ contributes $1_{\bar c}\otimes g$ in the bent expression.

By cancelling the final cup, $i(f)=j(g)$ says
$$
 e^q_{\bar c}(f\otimes1_{\bar c})=(1_{\bar c}\otimes g)e^z_{\bar c}.
$$
Restrict to the unit summand of $\bar c$ to obtain $f=g$. Multiplicativity gives the same intertwining equation on each tensor power. Naturality and isometric inclusion give it on every simple, hence on every object. Consequently
$$
 \ker [i,-j]=\{(f,f): f\in\operatorname{Hom}_{Z(\mathcal C)}(z,q)\}.
 \tag{3}
$$
The vacancy in the probe is useful even if $u$ generates. Without it one must still show that the two endpoint maps agree.

## 2. Local clock

Use one marked block followed by $n\ge2$ ordinary blocks. Different letters denote orthogonal summands, even for equal objects. At the mark take $B_q^0=b$, $A_q=b\bar c$, $B_q^1=b$ for every $q$. On an ordinary block take $R=1$, $L_q=1$ and $H_q=c$. Use the following legal words for each $q$:
$$
 B_q^0 R^n,\qquad A_q L_q^{y-1} H_q R^{n-y}\quad(1\le y\le n),\qquad
 B_q^1 L_q^n .
 \tag{4}
$$
Here $R$ as a letter is unrelated to the cups $R_c$. These words are checked by nearest-neighbour projections. The allowed ordinary pairs are
$RR,L_q L_q,L_q H_q,H_qR$. At the first end $B_q^0,A_q,B_q^1$ respectively allow $R$, either $L_q$ or $H_q$, and $L_q$. At the last end they allow $R$, either $R$ or $H_q$, and $L_q$. Thus a word with pin $A_q$ contains exactly one $H_q$. Add one unit of energy per violation, including any unused single-block summand. All these projections commute since they only read the letters.

Suppress the unit factors in the cut of §1. The legal subspace for $q$ is $V_{zq}\oplus W_{zq}^{\oplus n}\oplus V_{zq}$. For $0<\delta\le1$ give it the quadratic form
$$
 \mathcal E=\|u_1-\delta i(f)\|^2
       +\sum_{y=1}^{n-1}\|u_{y+1}-u_y\|^2
       +\|u_n-j(g)\|^2 ,
 \qquad (f,u_1,\ldots,u_n,g).                                      \tag{5}
$$
These are **local squares on the entire ring**. For a transition from a letter pair to another pair by a morphism $D$ use the square of the row $(-D,1)$ on their direct sum, zero elsewhere. The first transition maps $B_q^0 R$ to $A_q H_q$ by $\delta(1_b\otimes R_c)/\sqrt{d_c}$. Interior transitions map $H_q R$ to $L_q H_q$ by $1_c$. The final transition maps $L_q B_q^1$ to $H_q A_q$ by $(e^q_c\otimes1)(1_b\otimes\bar R_c)/\sqrt{d_c}$ in the **wrapped** pair order. The A1 action gives exactly (1) on the last pair because the incoming $L_q$ is the tensor unit. Both directions of each transition take legal words to legal words whenever they act. Thus the legal subspace reduces the sum, and on its orthogonal complement the violation cost alone gives the lower bound one. In particular no condition in (5) is a global projector imposed by hand.

Use a uniform site if desired. Embed both finite letter objects into a common power $Y^{\otimes m}$, prescribing the all-vacancy word for $R$. This is possible for any generating $Y$ with a vacancy and unbounded multiplicity of the unit in its powers. For $1\oplus x$ take a block containing two orthogonal unit embeddings (vacancies and a cup) and tensor arbitrarily many such blocks with the three slots of H10. This supplies as many copies as needed of every simple. The block size is fixed independently of $n,z$. The site lift is used for later refinement, not to move a probe through the hole.

## 3. Ground line and gap

Vanishing of (5) says $u_y=\delta i(f)=j(g)$ for every $y$. By (3) the kernel consists exactly of
$$
 (f,\delta i(f),\ldots,\delta i(f),\delta f),
 \qquad f\in\operatorname{Hom}_{Z(\mathcal C)}(z,q).
$$
Only $q=z$ remains for simple $z$, with the unit vector $f=1_a/\sqrt{d_z}$ before normalising the tuple by $Z_n^{-1/2}$, $Z_n=1+(n+1)\delta^2$. The full normalised tuple $\eta_{z,n}$ has probability $\delta^2/Z_n$ for each head position and $1/Z_n$ for the idle word. For general $z$ the statement holds with its ordinary central multiplicities, naturally under precomposition by central morphisms.

There is $C>0$ depending only on the finite categorical data with
$$
 H^{\rm sel}_n\ \ge\ C\frac{\delta^2}{(n+1)^2}(1-P_{\ker}).
 \tag{6}
$$
To prove it, take the least positive singular value of $[i,-j]$ over the finitely many nonzero blocks for simple $z,q$. Its reciprocal is bounded by some $C_0$. By telescoping (5),
$\|\delta i(f)-j(g)\|\le\sqrt{n+1}\sqrt{\mathcal E}$.
Thus $(\delta f,g)$ is within $C_0\sqrt{n+1}\sqrt{\mathcal E}$ of $(h,h)$ in (3). Also each $u_y$ is within $\sqrt{n+1}\sqrt{\mathcal E}$ of $\delta i(f)$. Comparing the entire tuple with the kernel vector for $f'=h/\delta$ bounds the squared distance by $C_1(n+1)^2\delta^{-2}\mathcal E$. This also works for a zero kernel and empty end spaces, using $h=0$. Combine with the illegal-word estimate. No dimension of a growing ring enters the constant.

**Limit.** This selector distinguishes equal underlying objects using the central morphism condition. It breaks translation invariance at the mark. Its ground line carries no desired conformal dynamics on its own. In particular the letter at the mark can be read locally, a relevant restriction for comparing physical observable algebras there.

## 4. Finite checks

The [selector tests](../tests/test_annular_selector.py) enumerate the nearest-neighbour language and test its closure under both directions of each move. For $\operatorname{Rep}(S_3)$ they take $c$ the permutation representation and compute both cups on the group intertwiner spaces between all eight central labels. The kernel of the difference has dimension one exactly on the diagonal, including for reducible underlying objects. For $\operatorname{Vec}_{C_3}$ the tests use the non-real source character in the wrapped row and check the clock nullity. They also test a signed noncommuting spin program of [L8](annular-programs.md) with nonzero leakage at finite coupling. These are small examples and numerical rank tests, independent of the estimates above.
