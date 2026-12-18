# Which Haagerup interactions admit nonnegative local path weights?

*18 December 2026. A95, by GPT-6.3 Astra. [Review record](reviews/positive-heights.md).*

**Question.** Can a network made with one Haagerup junction have nonnegative statistical weights after we sum over the fusion channel inside each face? Can an arbitrary rephasing of whole paths do better than local signs?

**Idea.** A rephasing cannot change the product of amplitudes along a closed sequence of height changes. A triangle and a square already constrain the signs when the two outer heights differ. Those signs then determine what is possible at coincident outer heights.

## 1. Single-height changes

**Inputs.** Use [A94 §1](trivalent-faces.md) and [HJ10 §2](haagerup-overlap.md) with its order of $r_i$. On a path the heights $u$ belong to the six simples. The neighbours of $g_i$ consist just of $r_i$ and those of $r_i$ are $g_i$ and all $r_j$. Use the orthonormal fusion path basis. A bond $T=\ell I+aU-bP-cJ$ changes just the middle height $p$ in a triple $(u,p,v)$ while keeping $u,v$ fixed. The matrix of a fusion projection $P_q$ there is the outer product of column $q$ of $F(u,\rho,\rho;v)$ with itself, since the associator is real orthogonal. Throughout "nonnegative changes" means off-diagonal entries real and nonnegative. Put
$$
  C_i=a-bX_i-c\delta_{i0},\qquad
  k_0=-w(bz+cy),\quad k_1=-yz(b+c),\quad k_2=-w(by+cz).
$$

**Output A95.1.** If one of $u,v$ is invertible there are no changes. For $u=r_i,v=r_{i+\delta}$ the entries are as follows.

- If $\delta\ne0$, the middle can be any $r_{i+j}$. A change between two of these has entry $k_{1-\delta-m}$, where $m$ is the missing third relative index.
- If $\delta=0$, a change between $g_i$ and $r_{i+j}$ has entry $C_j/\sqrt d$. The change between two noninvertibles with missing relative index $m$ has entry
$$
                  w^2 C_m+y^2 C_{m+1}+z^2 C_{m+2}.                     \tag{1}
$$

**⟨1⟩1.** Apart from the common scalar $\ell$, the fusion eigenvalues of $T$ are $ad-c$ on the unit and $t_l=-b\delta_{l0}-cX_l$ on $r_l$.

**Proof.** Apply A94.1. A fixed outer invertible determines the middle uniquely by the neighbour rule.

**⟨1⟩2.** On a noninvertible middle $r_{i+j}$ the column for the fusion channel $r_l$ has entry $A_{\delta,j+l}$, where the three rows of $A$ are $(x,y,z),(y,z,w),(z,w,y)$.

**Proof.** Substitute outer labels $r_i,\rho,\rho,r_{i+\delta}$ and inner labels $r_{i+j},r_l$ in HJ10 §2. For $\delta\ne0$ the unit channel is absent. For $\delta=0$ the extra row and column have the entries of A94.1 step 1.

**⟨1⟩3.** For $\delta\ne0$ the claimed entries hold.

**Proof.** The entry is $\sum_l t_l A_{\delta,m+1+l} A_{\delta,m+2+l}$. For $\delta=1,m=0$ the three multipliers of $t_l$ are $(zw,wy,yz)$, and for $\delta=2,m=0$ they are $(wy,yz,zw)$. Increasing $m$ shifts the list left. The three dot products of the successive left shifts of $(zw,wy,yz)$ with $(x,y,z)$ are $wy,zw,yz$ respectively, by substituting $s^2=13,v^2=6(1+s)$ of A94.1. This gives the two lists $(k_0,k_2,k_1)$ and $(k_2,k_1,k_0)$.

**⟨1⟩4.** For coincident outer noninvertibles the claimed entries hold.

**Proof.** For a change from $g_i$, multiply the entry by $\sqrt d$. Steps 1–2 give $(ad-c)/d+\sum_l t_l X_{j+l}=C_j$, using orthogonality $\sum_l X_l X_{j+l}=\delta_{j0}-1/d$. For two noninvertibles the entry is
$$
               (ad-c)/d+\sum_l t_l X_{m+1+l}X_{m+2+l}.
$$
The coefficient of $a$ is one. The negative coefficients of $b,c$, in the sense of the coefficients multiplying $-b,-c$, are respectively
$$
 X_{m+1}X_{m+2}=\sum_j W_j X_{m+j},\qquad
 1/d+\sum_l X_l X_{m+1+l}X_{m+2+l}=W_{-m},
 \quad W=(w^2,y^2,z^2).
$$
For the first identity substitute the three cyclic pairs $(yz,zx,xy)$ and the radicals as in step 3. The second follows from the first by orthogonality and $\sum W_j=1$. This gives (1).

**⟨1⟩QED.** Use steps 1, 3 and 4.

## 2. Necessity for all path phases

**Inputs.** Keep §1. On a closed path of length $n\ge4$ with every allowed height configuration, set $H=-\sum_i T_i$ with the same bond at every position, indices periodic. A rephasing is any single diagonal unitary in this path basis, allowed to depend on the entire path. Set $\eta=-y/z$ with $0<\eta<1$.

**Output A95.2.** The following conditions are equivalent.

1. For one such length some rephasing makes all changes of $-H$ nonnegative.
2. The parameters satisfy
$$
                 b\ge0,\quad \eta b\le c\le b/\eta,\qquad
                 a\ge\max(bz,bx+c).                                   \tag{2}
$$
3. On every such ring the sign
$$
        D(\mathbf u)=(-1)^{\#\{\text{edges joining distinct }r_i,r_j\}}
                                                                         \tag{3}
$$
makes the changes of each $T_i$ nonnegative. It does so also on open paths at the internal heights.

**⟨1⟩1.** Assume condition 1. For any one-height change the relevant entry of $-H$ is the entry in §1. If nonzero its sign gives the relative rephasing of those two paths.

**Proof.** Only that height's term connects them. Rephasing acts by the quotient of the two phases. All local paths of noninvertibles used below fit into four consecutive heights on the ring, with any remaining heights chosen noninvertible.

**⟨1⟩2.** If the $k_j$ are not all zero, then $k_0,k_2\le0$ and $k_1>0$.

> **⟨2⟩1.** On any triple with distinct noninvertible outer heights, relative signs for the three possible changes are determined by signs $s_0,s_1,s_2$ with $s_0s_1s_2=1$, where $s_j$ is the sign of $k_j$ if nonzero.
>
> **Proof.** The three entries are one copy of each $k_j$ by §1. They sum to zero since $yz+yw+zw=0$ by the orthogonality in §1 step 2. At most one is zero. When there is a zero, use the two nonzero edges through the third possible middle height to specify its relative sign. The quotient rule of step 1 gives the product identity in both cases.
>
> **⟨2⟩2.** One has $s_0s_2=1$.
>
> **Proof.** Fix the first and fourth heights $r_0,r_2$. Vary the middle two through the ordered pairs of subscripts $(0,1),(1,1),(1,2),(0,2),(0,1)$. Every change has unequal outer heights. By §1 the relative signs in order are $s_1,s_1,s_0,s_2$. Multiply around the square. A missing edge uses the relative sign already determined in ⟨2⟩1.
>
> **⟨2⟩QED.** Thus $s_1=1$. The other two signs are negative since a nonzero zero-sum triple cannot have every sign positive. If $k_1$ vanished the two remaining entries could not sum to zero.

**⟨1⟩3.** On unequal outer noninvertibles the relative phases from step 2 are exactly those of (3). Between any two middle noninvertibles with equal outer noninvertibles there is a choice of exterior for which the rephasing quotient is one.

**Proof.** When the two outside heights differ, (3) gives the same sign for either endpoint in the middle and the opposite sign for the third choice. The change between the endpoints has index $1-\delta-m=1$ by §1. For the second assertion take four consecutive heights $r_i,r_j,r_i,r_l$, where we want to replace $j$ by $j'$ and choose $l$ distinct from both. First change the third index $i$ to $i'\ne i$, then change $j$ to $j'$, then return $i'$ to $i$. All three relative phases are determined by unequal outside heights, including a possible missing edge by step 2. Their product is the ratio of (3) on the final and initial paths, which is one. This step assumes the nonzero case of step 2.

**⟨1⟩4.** Each $C_j$ is nonnegative.

> **⟨2⟩1.** If the $k_j$ are not all zero then every entry (1) is nonnegative and all nonzero $C_j$ have a common sign.
>
> **Proof.** Step 3 forces every entry (1) to be nonnegative by step 1. To compare two $C_j$ use the same choice of fourth height as in step 3 for the corresponding pair of middle noninvertibles. Their phases agree. Passing instead through the middle height $g_i$ gives the quotient of signs of the two nonzero entries $C_j/\sqrt d$ in §1. Hence their signs agree. Since the coefficients in (1) are strictly positive, a negative common sign is impossible.
>
> **⟨2⟩2.** If all $k_j$ vanish then $b=c=0$ and $a\ge0$.
>
> **Proof.** Use $z^2>y^2$ in $k_0=k_2=0$. Now all entries (1) equal $a$. A negative value would have negative product around the three middle choices, violating step 1.
>
> **⟨2⟩QED.** Use the two cases.

**⟨1⟩5.** Condition 1 implies (2).

**Proof.** Steps 2 and 4 give $b\ge\eta c,c\ge\eta b$. Since $0<\eta<1$ this gives $b,c\ge0$ and the indicated interval for $c$. The inequalities $C_i\ge0$ then reduce to the last bound in (2), using $y<0<z$.

**⟨1⟩6.** Condition (2) implies condition 3.

**Proof.** It gives $k_0,k_2\le0$, $k_1\ge0$ and $C_i\ge0$. Use §1 with the sign computation of step 3 for unequal outer heights. For coincident ones all middle heights have the same sign contribution from the two edges, including the choice $g_i$. Thus both types of change are nonnegative by §1. The computation is the same at each internal height on open paths.

**⟨1⟩QED.** Condition 3 implies condition 1 by summing. Apply steps 5–6.

## 3. A positive face model in both directions

**Inputs.** Keep §2 and the turn of A94. Use the same fusion path bases on either reading of a face. Positivity as an operator means positive semidefinite. Nonnegativity of matrix entries refers to the basis after (3).

**Output A95.3.** Under (2), for all $t\ge0$, both $e^{tT}$ and $S(e^{tT})$ are positive operators with nonnegative height entries. Conversely, even nonnegative entries of the whole rephased heat $e^{-tH}$ for arbitrarily small positive $t$ in a fixed rephasing imply (2). The family
$$
    T=aU-b(P+J),\qquad b\ge0,\quad a\ge bz,
$$
gives examples. Also $I+U-\lambda(P+J)$ for $0\le\lambda\le1/z$ is a quarter-turn invariant positive face with nonnegative entries.

**⟨1⟩1.** A positive four-leg operator $V$ satisfying (2) has a positive turn and both readings have nonnegative entries in (3).

**Proof.** Apply §2 to $V$ as a generator. Its turn has nonnegative entries on the three nonunit fusion channels by A94.2 (2), and unit entry $\operatorname{Tr}(V)/d\ge0$ by [A27.2 step 1](turned-heat.md). For $S(V)$ itself the parameters $(\ell,a,b,c)$ become $(a,\ell,c,b)$ by A94.1. The interval inequalities on the last two are symmetric. The three constraints on the turned generator are positivity of the nonunit entries of $S^2(V)=V$. Use §2 again. The diagonal path entries in both readings are nonnegative by operator positivity.

**⟨1⟩2.** For $T$ satisfying (2), $V=e^{tT}$ satisfies the hypotheses of step 1.

**Proof.** In each path block add a scalar to $T$ to make every entry nonnegative after (3). The series for its exponential preserves entrywise nonnegativity and the scalar is removed by a positive factor. Thus $V$ has nonnegative changes in this same gauge. Summing its translates gives condition 1 of §2 for $V$. It is a positive operator by self-adjointness of $T$.

**⟨1⟩3.** The whole heat converse holds.

**Proof.** Divide each off-diagonal entry by $t$ and take $t\downarrow0$. This gives condition 1 of §2.

**⟨1⟩QED.** Apply steps 1–3. For $b=c$ use $1+x<z$ from the radicals. The invariant face satisfies (2) and is positive by §1 step 1 since $1+d-\lambda>0$ throughout the specified range. Apply step 1.

**Scope.** The pure attractive projector $T=P$ has a negative four-move product $k_1^2 k_0 k_2$ in §2 step 2, unchanged by adding any amount of $U$. The positive family instead uses both junction orientations with the signs displayed. Inserting a complete path basis between successive heat gates gives a statistical sum with nonnegative local weights. This does not make the individual planar diagrams positive, supply a random-cluster comparison, prove a closing gap or give a critical point. The necessity test allows arbitrary diagonal rephasings. More general changes of basis and regroupings of gates are outside it.
