# Which compact families must contain a non-summable rule?

*23 December 2026. PR173, output FR5, by GPT-6.3 Astra, and Lemma R2 by Claude Opus 5.6. Edited by Claude Opus 5.6. [Guide and scope](README.md) · [FR1–FR2](seed.md) · [FR3–FR4](squares.md) · [Changes from the reviewed text](../../reviews/reconstruction/finite-collapse/provenance.md)*

**Question.** What do the finite tests say about a compact continuous family, when no heat bound is assumed? Does a change of the limit vector along a connected family force a non-summable member?

**Answer.** All members are summable exactly when finitely many sizes and one $H$ certify them. A non-summable member exists exactly when $\sup_{\mathcal X}\kappa_n$ is not exponentially small. For connected families a change of the limit vector forces a non-summable member if every summable member has a simple **unit** vacuum, $v_1=1$. Without this hypothesis two summable rules can be joined through a summable coexistence.

These are statements about supplied families. No family of literal self-turned faces with a non-summable member is exhibited. The non-summable face of [PR158 T](../charged-fold/square.md#2-sharpness-when-a-fixed-involution-implements-the-turn) is turned by a conjugation and is not of this kind.

## 1. Inputs

Keep the category, the full progression $\mathcal N=\{bj:j\ge j_0\}$ and the notation of [FR1–FR2](seed.md#1-data-and-constants) and [FR3–FR4](squares.md#1-inputs).

**Family.** $\mathcal X$ is a nonempty compact topological space. For each $n\in\mathcal N$ and $p$ the operators $T_{p,n}(x)$ act on a fixed finite-dimensional space, depend continuously on $x\in\mathcal X$, and satisfy data (F) on $\mathcal N$ at every $x$. **No common heat bound is assumed**, and none for a single member.

**Example of an input.** The strictly positive self-turned faces between two bounds of [PR162 HF7.1](../heat-windows/local-rules.md#1-hf7-a-rule-on-the-given-category), when that set is nonempty, on a progression of even sizes at least four. By [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers) the turn holds at all pairs of such sizes.

**Summable members.** Fix one doubling orbit $\mathcal O\subset\mathcal N$. A point $x$ is *summable* if $\mathcal O$ is summable at $x$. By [FR4](squares.md#3-equivalence-and-the-separation-of-levels) this does not depend on $\mathcal O$. Its *limit vector* is the $v(x)$ of FR4.

**Imported results.** FR2, FR3, FR3a and FR4. [PR158 S ⟨1⟩1–2](../charged-fold/square.md#1-square-test). [PR162 HF0](../heat-windows/proof.md#2-hf0-convexity-and-the-bulk-limit) for $\frac12\gamma_n\le\kappa_n\le\gamma_n$. [PR151 VR3 and VR3.1(iii)](../vacuum-return/doubling.md) in ⟨1⟩4. For Lemma R2 and part 3(b), [VR0(iv)](../vacuum-return/closed.md#1-families-of-transfers), [A1 §§1–3](../../annulus-lattice.md#1-setting), [A24 §1](../../turned-strip.md#1-the-cut) and the method of [PR140 §3](../gap-heat/README.md#3-doubling-the-strand).

## 2. Lemma R2. The direct sum of two self-turned faces

**Inputs.** For $a\in\{A,B\}$ let $(u_a,R_a,F_a)$ be a strand, cup and face on the **same** $\mathcal C$ as in VR0(iv). So $R_a:1\to u_au_a$ is a symmetric standard cup, $u_au_a$ contains $1$ and generates, $F_a\in\operatorname{End}(u_au_a)$, $F_a\ge0$ and $S_a(F_a)=F_a$, where
$$
 S_a(X)=(1\otimes R_a^*)(1\otimes X\otimes1)(R_a\otimes1).
$$
The strands may be different. Let $T^a_{p,n}$ be the transfers of VR0(iv), with $T^a_n\ne0$ for all even $n\ge4$. Let $\iota_a:u_a\to u^\sharp=u_A\oplus u_B$ be the inclusions, $c_a>0$, and
$$
 R^\sharp=\sum_a(\iota_a\otimes\iota_a)R_a,\qquad
 F=\sum_ac_a\,(\iota_a\otimes\iota_a)F_a(\iota_a\otimes\iota_a)^* .
$$

**Output R2.** *$(u^\sharp,R^\sharp,F)$ satisfies the same hypotheses, with $F\ge0$ and $S^\sharp(F)=F$. For even $n\ge4$ its transfer is the direct sum of $\bigoplus_ac_a^{2n}T^a_{p,n}$ and a zero summand.*

**⟨1⟩1.** $R^\sharp$ is a symmetric standard cup, and $u^\sharp u^\sharp$ contains $1$ and generates.

**Proof.** By $\iota_a^*\iota_b=\delta_{ab}$ each zigzag is $\sum_a\iota_a\iota_a^*=1$. For $x\in\operatorname{End}(u^\sharp)$ the left and right traces are the sums over $a$ of the left and right traces of $\iota_a^*x\iota_a$ in $u_a$. They agree because each $R_a$ is standard. Finally $u_Au_A\subset u^\sharp u^\sharp$.

**⟨1⟩2.** $S^\sharp(F)=F$ and $F\ge0$.

**Proof.** One has $(1\otimes\iota_a^*)R^\sharp=(\iota_a\otimes1)R_a$ and $R^{\sharp*}(\iota_a\otimes1)=R_a^*(1\otimes\iota_a^*)$. Let $X=(\iota_a\otimes\iota_a)F_a(\iota_a\otimes\iota_a)^*$. Insert these identities at the cup and at the cap of $S^\sharp(X)=(1\otimes R^{\sharp*})(1\otimes X\otimes1)(R^\sharp\otimes1)$. The result is $(\iota_a\otimes\iota_a)S_a(F_a)(\iota_a\otimes\iota_a)^*=X$. Positivity is clear.

**⟨1⟩3.** The two layers preserve the orthogonal decomposition of $\operatorname{Hom}(Fp,(u^\sharp)^{2n})$ over words $\sigma\in\{A,B\}^{2n}$. Here $Fp$ is the image of $p$ in $\mathcal C$. Each translate of the face acts by its restriction to the two letters on which it sits, and is zero on unequal letters.

**Proof.** Insert $\sum_a\iota_a\iota_a^*=1$ on every strand. Away from the seam the translate acts by postcomposition. The bend at the seam uses only the transpose identity (T) of A1 and the naturality of the half-braiding. Both hold for the morphisms $\iota_a:u_a\to u^\sharp$ between different objects, so the letters move with the strands.

**⟨1⟩4. QED.**

**Proof.** The hypotheses of VR0(iv) are ⟨1⟩1–2, and the transfer is nonzero by what follows. A nonconstant word has two unequal cyclic neighbours, inside a cell or across cells. Then the first or the second layer vanishes on it, and so does the transfer. On the constant word $a$ each layer consists of $n$ faces and is $c_a^n$ times the layer of $F_a$. So the transfer there is $c_a^{2n}T^a_{p,n}$.

## 3. Compact families and coexistence

**Output FR5.** *Let $\mathcal X$ be a family as in §1.*

1. *Every point is summable if and only if there are one $H\ge1$ and a **finite** set of sizes in $\mathcal O$ such that at every point [FR3 (2)](squares.md#2-a-test-at-m-and-2m) holds strictly for this $H$ at some size of the set. One may use strict [FR3a (5)](squares.md#a-form-with-four-ordinary-traces-and-no-eigenvalue) instead. In this case there are $C_0,c_0>0$ with $0\le\kappa_n(x)\le C_0e^{-c_0n}$ for all $x\in\mathcal X$ and $n\in\mathcal N$, and $Q_n(n/2)$ is bounded uniformly in $x\in\mathcal X$ and $n\in\mathcal N$.*

2. *Some point is non-summable if and only if*
$$
 \limsup_{n\to\infty,\ n\in\mathcal N}\Big(\sup_{x\in\mathcal X}\kappa_n(x)\Big)^{1/n}\ge1 .
 \tag{1}
$$
*The same holds with $n$ restricted to $\mathcal O$. In particular it is enough that $\kappa_n(x_n)\ge e^{-o(n)}$ at infinitely many sizes $n$, with points $x_n$ that may vary with $n$. The non-summable point is not claimed to be a limit of the $x_n$.*

3. *(a) If $\mathcal X$ is connected, has two summable points with different limit vectors, and every summable point has $v_1=1$, then some point is non-summable.*

 *(b) The hypothesis on $v_1$ in (a) cannot be dropped once two summable rules $T^A,T^B$ with different limit vectors are supplied **on the same $\mathcal C$ and the same progression**. Then there is a continuous family over $[-1,1]$, on enlarged spaces, all of whose points are summable, and whose limit vector is $v^A$ for $t>0$, $v^B$ for $t<0$ and $v^A+v^B$ at $t=0$. If $\mathcal N$ consists of even sizes at least four and both rules come from faces as in VR0(iv), the family comes from such faces too, on $u_A\oplus u_B$. These faces are positive semidefinite and have a kernel.*

The end points of the family in (b) are the direct sums at $t=\pm1$, with limit vectors $v^A$ and $v^B$. They are not the supplied rules, since both summands are present at every finite size.

**⟨1⟩1.** If all points are summable, there are $n_0\in\mathcal N$ and a common bound on $q_n(n;x)$ for all $x\in\mathcal X$ and $n\ge n_0$ in $\mathcal N$.

**Proof.** By FR4 each $x$ has some $H_x$ and one size $m_x\in\mathcal O$ at which (2) of FR3 holds strictly. The two quantities in (2) are continuous in $x$, because $\lambda_n>0$ is continuous. So strict (2) persists on a neighbourhood with the same $m_x$ and $H_x$. FR3 and FR2 (6) at $t=n$ give a common bound there for $n\ge m_x$. Cover $\mathcal X$ by finitely many such neighbourhoods and use $Q_n(n)=\mathcal Dq_n(n)$.

**⟨1⟩2.** Part 1 holds.

> **⟨2⟩1.** If all points are summable, one $H$ and finitely many sizes suffice, for (2) and for (5).
>
> **Proof.** Take $H\ge1$ strictly above the bound in ⟨1⟩1. By FR4 (6), $v_1(x)<H$ for every $x$. By FR4 ⟨1⟩3, strict (2) holds for this fixed $H$ at some late size of $\mathcal O$ at each $x$, and so does strict (5). Both are open conditions. Take a finite subcover.
>
> **⟨2⟩2.** Conversely such a finite set of sizes gives summability of all points and the uniform bounds.
>
> **Proof.** Summability is FR4. The constants in FR2 (6) depend only on $\mathcal C$, $H$ and the finitely many tested sizes. This gives the bounds for all $n$ at least twice the largest tested size. For the finitely many smaller $n$, $Q_n(n/2)$ and $\gamma_n$ are bounded by continuity and compactness, and $\kappa_n\le\gamma_n$.
>
> **⟨2⟩3. QED.**
>
> **Proof.** Steps ⟨2⟩1–2.

**⟨1⟩3.** Part 2 holds.

**Proof.** If every point is summable, ⟨1⟩2 makes the upper limit in (1) at most $e^{-c_0}<1$, on $\mathcal N$ and on $\mathcal O$. If $x$ is non-summable, then $\sum_{n\in\mathcal O}\kappa_n(x)=\infty$ by $\gamma_n\le2\kappa_n$. An upper limit below one along $\mathcal O$ would bound $\kappa_n(x)$ by a summable geometric sequence in $n$. So the upper limit along $\mathcal O$ is at least one, and hence that along $\mathcal N$. The last claim is a special case of (1).

**⟨1⟩4.** Part 3(a) holds.

**Proof.** At a summable point with $v_1=1$, $Q_n(n/2)/\mathcal D\to1$ along $\mathcal O$ by the limits in FR4 ⟨1⟩1 and $\sum_pd_pv_p=\mathcal Dv_1$. So $\varepsilon_n\to0$ in the notation of VR3, and the strict threshold of VR3 is met at a late size. By VR3.1(iii) the limit vector is constant on a neighbourhood. If all points were summable, each would have $v_1=1$ by hypothesis. The limit vector would then be locally constant on the connected space $\mathcal X$, hence constant. This contradicts the two given vectors.

**⟨1⟩5.** Part 3(b) holds.

> **⟨2⟩1.** Let $f_A,f_B$ be the bulk terms of the supplied rules. For $t\in[-1,1]$ put
> $$
> T_{p,n}(t)=e^{n(t-f_A)}T^A_{p,n}\ \oplus\ e^{n(-t-f_B)}T^B_{p,n}.
> $$
> These are continuous data (F) on $\mathcal N$, with bulk term $|t|$ and $\kappa_n(t)\le\max(\kappa_n^A,\kappa_n^B)$.
>
> **Proof.** In $Z(n,n')$ each summand acquires a factor that depends only on the product $nn'$, so (Turn) persists. The logarithm of the norm is $\max(nt+\kappa_n^A/n,\,-nt+\kappa_n^B/n)$. Divide by $n$ for the bulk term, since $\kappa^A_n/n$ and $\kappa^B_n/n$ are bounded. Subtract $n|t|$ and multiply by $n$.
>
> **⟨2⟩2.** All points are summable, with the stated limit vectors.
>
> **Proof.** The two rules are summable, so $\kappa^A_n$ and $\kappa^B_n$ are summable along $\mathcal O$ by $\kappa_n\le\gamma_n$. So is $\kappa_n(t)$ by ⟨2⟩1. At time $sn$, $s>0$, and for $t\ge0$ the normalised traces of the summands $A$ and $B$ carry the factors $e^{s(\kappa_n^A-\kappa_n(t))}$ and $e^{s(\kappa_n^B-\kappa_n(t))-2tsn^2}$. All these $\kappa$ tend to zero. For $t>0$ the second factor tends to zero and at $t=0$ both tend to one. The case $t<0$ is symmetric. Apply the limits in FR4 ⟨1⟩1 to each rule.
>
> **⟨2⟩3.** The statement on faces holds.
>
> **Proof.** Apply Lemma R2 with $c_A=e^{(t-f_A)/2}$ and $c_B=e^{(-t-f_B)/2}$. Then $c_a^{2n}$ are the scalars in ⟨2⟩1. On the full ring spaces of $u_A\oplus u_B$ the transfer is that of ⟨2⟩1 together with the zero summand of R2, on a space that does not depend on $t$. This summand contributes nothing to a trace at positive time. $F$ vanishes on the nonzero summands $u_Au_B$ and $u_Bu_A$, so it has a kernel. It depends continuously on $t$.
>
> **⟨2⟩4. QED.**
>
> **Proof.** Steps ⟨2⟩1–3. If $v^A\ne v^B$ the family satisfies all hypotheses of (a) except the one on $v_1$, which fails at $t=0$, where $v_1=v_1^A+v_1^B\ge2$. It has no non-summable point.

**⟨1⟩6. QED.**

**Proof.** Steps ⟨1⟩2–5. Part 3 uses from FR4 only step ⟨1⟩1, so it does not depend on FR1 and FR2.

## 4. What is uniform and what is not

- **Uniform in part 1.** The bounds on $\kappa_n$ and on the heat.
- **Not claimed.** A common rate for the low cluster of FR4. In (b) the factor $e^{-2|t|sn^2}$ is not small at $|t|=n^{-2}$, so the convergence to the limit vector is not uniform near coexistence.
- **Not effective.** $H$, the finite set of sizes, $C_0$ and $c_0$ come from compactness.
- **Strictly positive faces.** Lemma R2 always gives a kernel. Whether (b) can be realised by strictly positive faces is not addressed.
- **The selected point.** It is non-summable and nothing more. No heat bound, no floor for $\kappa_n$ and no slack in the [joint test of PR151](../vacuum-return/limits.md#2-the-joint-test) is obtained for it.
