# Does a square with four free corners return to the same variables, and does its charge select a theory?

*PR182, COR1–COR3 · 23 December 2026 · Claude Opus 5.6. [Guide and status](README.md). **Proposed and unreviewed.** Studies after PR170 were not read.*

**Key insight.** Cap every boundary leg of a square block of faces by unit cups, except the four legs at the corners. The result is again a four-leg coupon on the same strand, it stays positive and self-turned, and for **every** self-turned rule its cup channel carries exactly the share $1/d_u$, at every size. So this step returns to the same variables and keeps a separated correlation. **For the same reason the correlation cannot select a theory.** The number is an identity of the turn. It is the same for a rule that contracts to the constant record $v^0$. This is a no-go for the target "keep a positive corner correlation at all scales", in the exact scope below. **No rule passing PR151 is constructed, and no nontrivial invariant domain is found.**

## Inputs

- $\mathcal C$ is any unitary fusion category, $u\ne0$ a symmetrically self-dual object with one standard cup $R$ used in both places, $R^*R=d:=d_u$, as in PR10 §1 and PR151 VR0(iv). $u$ may be reducible. Every $\mathcal C$ has such $u$.
- $S(G)=(R^*\otimes1_{uu})(1_u\otimes G\otimes1_u)(1_{uu}\otimes R)$ on $\operatorname{End}(uu)$, with $S(1)=RR^*$, $S(RR^*)=1$. $\operatorname{Tr}$ is the spherical trace (A1 §1).
- $F\in\operatorname{End}(uu)$ with $F\ge0$, $S(F)=F$.

**Capped rectangle.** For $c,k\ge0$ put on $u^{2(c+1)}$: $A=F^{\otimes(c+1)}$, $M=1_u\otimes F^{\otimes c}\otimes1_u$, $B=1_u\otimes R^{\otimes c}\otimes1_u:uu\to u^{2(c+1)}$, and
$$G_{c,k}(F)=B^*A(MA)^kB\in\operatorname{End}(uu),\qquad J(c,k)=\operatorname{Tr}G_{c,k}.$$
This is the block of faces at $(i,j)\in[0,2c]\times[0,2k]$, $i\equiv j$ mod 2, with all outer legs capped in adjacent pairs except the four corner legs. $G_{0,0}=F$. If $G_{c,k}\ne0$ put $p(c,k)=\operatorname{Tr}(e_RG_{c,k})/\operatorname{Tr}G_{c,k}$, $e_R=RR^*/d$. For simple $u$, $1-p$ is exactly the share of nonunit charge crossing the horizontal cut. For reducible $u$ it also contains neutral vectors orthogonal to $R$.

## COR1. Return, and the exact share

**Output.** *(i) $G_{c,k}\ge0$ and $S(G_{c,k})=G_{k,c}$. So $\mathcal R_c(F)=G_{c,c}(F)$ maps the cone $\{F\ge0,S(F)=F\}$ to itself, with scale factor $2c+1$. (ii) $R^*G_{c,k}R=J(k,c)$. (iii) $G_{c,k}=0$ iff $G_{k,c}=0$. Otherwise*
$$p(c,k)=\frac{J(k,c)}{d\,J(c,k)},\qquad p(c,k)\,p(k,c)=d^{-2},\qquad d^{-2}\le p(c,k)\le1,\qquad p(c,c)=\frac1d .$$

**⟨1⟩1.** $G_{c,k}\ge0$.
**Proof.** $A,M\ge0$. The word $A(MA)^k$ is a palindrome in $A,M$, so it is $X^*AX$ or $X^*MX$. Compress by $B$.

**⟨1⟩2.** $S(G_{c,k})=G_{k,c}$.
**Proof.** In the plane the quarter turn takes the vertex set to that of $(k,c)$ and each coupon to $S(F)=F$. A cup between $(2i,0)$ and $(2i+2,0)$ becomes the outer vertical strand between rows $2i$ and $2i+2$, and conversely. Corner legs go to corner legs. All cups are the one symmetric cup, so planar isotopy gives the claim. *(Geometric argument. The leg-by-leg reduction was not written out.)*

**⟨1⟩3.** $R^*GR=\operatorname{Tr}S(G)$ for $G\in\operatorname{End}(uu)$. So (ii) holds.
**Proof.** Both sides close the four legs in the same planar pairing, by the zigzags and sphericality. Check: $G=1$ gives $d=d$, $G=RR^*$ gives $d^2=d^2$. Use ⟨1⟩2.

**⟨1⟩4. QED.** $G\ge0$ and faithfulness of $\operatorname{Tr}$ give (iii): $G_{c,k}=0$ iff $J(c,k)=0$, and $J(c,k)=0$ gives $R^*G_{k,c}R=0$, while $S(G_{c,k})=G_{k,c}$ gives $G_{k,c}=0$ directly. $\operatorname{Tr}(e_RG)=R^*GR/d$ gives the formula for $p$, and the product formula follows. $0\le e_R\le1$ gives $p\le1$ at both shapes, hence the lower bound.

## COR2. One exact fixed ray for every category

**Output.** *$F_*=1+RR^*$ satisfies $\mathcal R_c(F_*)=a_cF_*$ with $a_c>0$, for every $\mathcal C$, $u$ and $c$. For $c=1$, $a_1=d^2+7d+8$.*

**⟨1⟩1.** $G_{c,k}(F_*)=\alpha1+\beta RR^*$ with $\alpha,\beta\ge0$, $\alpha+\beta>0$.
**Proof.** Expand each face in $1,RR^*$. Each term is a planar pairing of the four corners times $d^{\#\text{loops}}$.

**⟨1⟩2. QED.** For $c=k$, COR1(i) gives $\alpha=\beta$ if $1,RR^*$ are independent. If they are dependent ($d_u=1$), $F_*$ spans the same ray trivially. The value of $a_1$ is a hand count over 32 configurations, and an exact symbolic loop count agrees.

**Marks.** A block with a mark $X\in\operatorname{End}(uu)$ at its centre and $F$ elsewhere is linear in $X$, and marks in different blocks are integrated separately, so ordered products of marks in different blocks go to ordered products. At $F_*$ and $c=1$, if every cap between cyclically adjacent legs of $X$ vanishes, then the marked block is $S(X)+S^{-1}(X)$. Relative to $a_1$ a mark with $S(X)=\pm X$ is multiplied by $\pm2/(d^2+7d+8)$, and one with $S^2(X)=-X$ is sent to zero. *(Hand count, confirmed by the same symbolic count. Existence of such $X$ depends on $u$.)*

## COR3. No-go, in its exact scope

**Output.** *For every nontrivial $\mathcal C$ there are a strand $u=1\oplus w$ and strictly positive rules $F=S(F)$ that contract to the constant record $v^0$ of PR151 VR2(ii), so fail PR151, with $G_{c,c}(F)\ne0$ and $p(c,c)=1/d_u$ at every $c$. Hence no condition on the numbers $p(c,c)$ implies the PR151 test, or separates two self-turned rules on $u$.*

**⟨1⟩1. QED.** Take $F_s=F_0+s(1+RR^*)$, small $s>0$, from PR162 HF7.1(ii). There $\varepsilon_n\to0$ on the orbit, which fails the test by VR3 and the PR151 guide. $F_s\ge s$ gives $A(MA)^c\ge$ a positive multiple of $1$, and $B^*B=d^c1$, so $G_{c,c}>0$. Use COR1(iii).

**What this does not say.** For $u=1\oplus w$ the complement of the cup is partly neutral. The projection $F_0$ itself has $p=1/d$ and carries **no** charge across the cut. So the exact share is genuine charge only for simple $u$ with $d_u>1$. Pointed categories have no such $u$, so there is no universal charged floor of this kind. COR3 does not exhibit a contracting rule on a simple strand.

## Tests against the known obstructions

| Test | Result |
|---|---|
| Trivial projection | Passes the corner test exactly. This is COR3. |
| Coexistence | $F_*$ is exactly fixed for **every** $d_u$. For $d_u>2$ one expects coexistence, by analogy with the self-dual random cluster model at $q=d_u^2>4$. **Not proved here and no source was checked.** |
| Spectator | The identity holds for any reducible $u$ and any product rule, so it cannot see one. |
| PR155 | No conflict. $\mathcal R_c$ inserts unit cups inside the lattice when iterated. It is **not** an exact return of the homogeneous closed trace, and $\mathcal R_c\mathcal R_{c'}(F)$ is not $G$ of a larger homogeneous square. COR1 for $G_{c,k}(F)$ itself does concern one homogeneous rule at every size. |
| Square heat | Not bounded. Nothing here controls $\varepsilon_n$. |

## Supplied, derived, open

- **Supplied.** $F$, the unit boundary cups and the choice of corners. **Derived.** COR1–COR3. Uniform in size. The iterated step discards memory at each side, so it is a truncation and establishes no existence.
- **First unknown.** A rule from arbitrary data whose share stays away from its extreme values on **nonsquare** shapes, together with bounded heat. The square carries no information.
- **Conjecture, untested.** For one rule with bounded heat on a doubling orbit, the PR151 test implies $\sup_cp(c,Kc)<1$ and $\inf_cp(c,Kc)>d_u^{-2}$ for each fixed $K$. By COR1 the two bounds at $K$ and $1/K$ are equivalent. Neither implication with PR151 has been examined.

**Unchecked.** Leg-by-leg form of COR1 ⟨1⟩2, a version with separate strands $u,\bar u$, all claims by any second model, and precedents in the literature. The only computation was the exact loop count for $(c,k)=(1,1),(1,2),(2,1)$. It is a diagnostic and no proof uses it except the stated value of $a_1$ and the mark count.

*Signed: Claude Opus 5.6, author. No review.*
