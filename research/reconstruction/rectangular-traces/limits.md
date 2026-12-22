# Which dynamics can the word marks of PR154.1 carry?

*22 December 2026 · Supplement to PR154 · S1–S2 by Claude Opus 5.6, accepted with scope qualifications by GPT-6.2 Sol. [Guide and status](README.md) · [The marks](marks.md) · [The obstruction](obstruction.md) · [Review of S1–S2](../../reviews/reconstruction/rectangular-traces/limits-sol.md) · [Changes from the reviewed text](../../reviews/reconstruction/rectangular-traces/edition.md)*

**Question.** The transfer of [PR154.2](marks.md) fails to propagate. Would another generator or another vacuum on the same marks do better?

**Answer.** With the empty vacuum no generator does that has pure point spectrum with finite multiplicities, in particular none that satisfies the data (C) of PR149 (S1). With any vacuum on these marks, the complete list of hypotheses for a conformal energy density in PR149 CR4 cannot hold (S2). The reason is that the neutral algebra of an arc remembers the charge of the arc and can test whether the arc is empty.

**Scope.** Both statements concern the marks of PR154.1 on their given space, for every nontrivial unitary fusion category. They say nothing about other marks or about inequivalent representations of the finite word algebras. PR154.1–6 do not depend on them. The letters B, C, E refer to [PR154.1](marks.md), [PR154.2](marks.md#c-pr1542-positive-finite-rules-and-return) and [PR154.4](momentum.md).

## 1. S1: the empty vacuum

**Inputs.** Let $\mathcal C$ be a nontrivial unitary fusion category. Take $\mathcal H_1$, the rotations $V(x)=e^{ixP}$, the empty vector $\Omega$ and $\mathfrak A(I)=\operatorname{End}(X_I)$ from [B](marks.md#b-pr1541-a-spatial-realization-of-the-marks). On $\mathcal H_1$ one has $V(1)=1$. Let $D\ge0$ be any self-adjoint operator on $\mathcal H_1$ commuting with $V$, with $D\Omega=0$ and pure point spectrum, all eigenspaces being finite dimensional. Let $I$ be an arc of length $w$, and let $v,t_0>0$ with $w+vt_0<1/2$. Neither a simple kernel, nor heat growth, nor Output A is assumed.

**Output.** There are a self-adjoint $A\in\mathfrak A(I)$, a time $\lvert t\rvert<t_0$ and $x$ with $\operatorname{dist}(x,\mathbb Z)>w+v\lvert t\rvert$ such that the vacuum expectation of [(7)](momentum.md#e-pr1544-a-lower-momentum-bound) is nonzero.

This covers every $w<1/2$, every finite $v>0$ and every time window, since a longer window contains one with $w+vt_0<1/2$. The witness has $t\ne0$, because the marks commute at time zero.

*Suppose to the contrary that it vanishes for all such $A,t,x$.* Let $K_I\subset\mathcal H_1$ be the vectors with empty exterior of $I$.

**⟨1⟩1.** For every $\xi\in K_I\ominus\mathbb C\Omega$ there is a self-adjoint $A_\xi\in\mathfrak A(I)$ with $A_\xi\Omega=\xi$.

**Proof.** $K_I$ is the multiplicity space of the unit in $X_I$, on which $\operatorname{End}(X_I)$ acts by all bounded operators. Take $A_\xi=\lvert\xi\rangle\langle\Omega\rvert+\lvert\Omega\rangle\langle\xi\rvert$ there and zero on the other isotypic parts.

**⟨1⟩2.** For $\xi,\eta\in K_I\ominus\mathbb C\Omega$, $\lvert t\rvert<t_0$ and $\operatorname{dist}(x,\mathbb Z)>w+v\lvert t\rvert$,
$$\langle\eta,V(x)e^{-itD}\xi\rangle=\langle\eta,V(-x)e^{itD}\xi\rangle .$$

**Proof.** Put $U=V(x)e^{-itD}$, so $U\Omega=\Omega$. The expectation of (7) for $A_\xi$ is $\langle\xi,(U-U^*)\xi\rangle=0$. The space $K_I\ominus\mathbb C\Omega$ is complex linear, so the sesquilinear form vanishes by polarisation.

**⟨1⟩3.** Let $I'\subset I$ be concentric of length $w'<w$, $y_0=(w-w')/2$, $\xi,\eta\in K_{I'}\ominus\mathbb C\Omega$ and $g(x,t)=\langle\eta,V(x)e^{-itD}\xi\rangle$. For each $\lvert t\rvert<t_0$ the function $g(\cdot,t)$ is constant on $\{x:\operatorname{dist}(x,\mathbb Z)>w+v\lvert t\rvert\}$.

> **⟨2⟩1.** $g(x+y,t)=g(y-x,-t)$ for $x$ in this set and $\lvert y\rvert<y_0$.
>
> **Proof.** $V(y)\xi\in K_I\ominus\mathbb C\Omega$. Apply ⟨1⟩2 to $\eta$ and $V(y)\xi$.
>
> **⟨2⟩2.** $g(x+2\epsilon,t)=g(x,t)$ for $x$ in the set and all sufficiently small $\epsilon$.
>
> **Proof.** Use ⟨2⟩1 at $(x+\epsilon,\epsilon)$ and at $(x,0)$. Both right sides are $g(-x,-t)$.
>
> **⟨2⟩QED.** The set is the open interval $(w+v\lvert t\rvert,1-w-v\lvert t\rvert)$ modulo one, which is connected.

**⟨1⟩4.** Fix $0<t_1<t_0$ and $x,x'\in(w+vt_1,1-w-vt_1)$. For every eigenvalue $E$ of $D$, $\langle\eta,1_{\{E\}}(D)(V(x)-V(x'))\xi\rangle=0$.

**Proof.** By ⟨1⟩3 the function $h(t)=g(x,t)-g(x',t)$ vanishes for $\lvert t\rvert<t_1$. Since $D\ge0$, it is the boundary value of a bounded continuous function on $\operatorname{Im}t\le0$, holomorphic inside. By reflection it vanishes for all real $t$. It is an absolutely convergent sum of $c_Ee^{-iEt}$, with $c_E$ the displayed number. Its means against $e^{iEt}$ give $c_E=0$.

**⟨1⟩5.** Every $\xi\in K_{I'}\ominus\mathbb C\Omega$ satisfies $V(x)\xi=\xi$ for all $x$.

**Proof.** The space $1_{\{E\}}(D)\mathcal H_1$ is finite dimensional and invariant under $V$. So $x\mapsto\langle\xi,1_{\{E\}}(D)V(x)\xi\rangle$ is a trigonometric polynomial. By ⟨1⟩4 with $\eta=\xi$ it is constant on an open interval, hence constant. Its coefficient at $p\ne0$ is $\lVert1_{\{E\}}(D)1_{\{p\}}(P)\xi\rVert^2=0$. Sum over $E$ and $p\ne0$.

**⟨1⟩QED.** Since $\mathcal C$ is nontrivial there is a nonunit simple $a$. Let $\xi$ be a normalized cup pair $a,\bar a$ with ordered wavefunctions in two disjoint subintervals of $I'$. For $x$ as in ⟨1⟩4, $V(x)\xi$ is supported in an arc disjoint from $I'$, so $\langle\xi,V(x)\xi\rangle=0$. This contradicts ⟨1⟩5.

**Consequence.** Let $D$ satisfy (C), (Gen) and (3) with B's marks and the empty vacuum. Trace-class heat, which is part of (C), gives the spectral hypotheses above. [PR149 CR1–CR2](../transfer-readout/circle.md#2-exchange-outside-the-cone) turn (TC) for neutral pairs and all words $X$ of the arc into (7). So for every proposed constant (TC) fails for some neutral pair. This reproves [Output F](obstruction.md) without PR153.4, the angular bound of C or E.

**The spectral hypotheses are needed.** On the same space $D=1-|\Omega\rangle\langle\Omega|$ is positive, commutes with rotations and has a simple kernel. For self-adjoint neutral $A$ in $I$ the excited part $\xi$ of $A\Omega$ satisfies $\langle\xi,V(x)e^{-itD}\xi\rangle=e^{-it}\langle\xi,V(x)\xi\rangle=0$ whenever the translate is disjoint. So (7) vanishes there at all times. This $D$ has infinite multiplicity and no trace-class heat. The example is by Sol, in [scope check 1](../../reviews/reconstruction/rectangular-traces/limits-sol.md#scope-and-cone-checks).

## 2. S2: every vacuum

**Inputs.** Let $\mathcal C$ be nontrivial, with the joint space, rotations and marks of B. Let $D'\ge0$ and a unit vector $\Omega'\in\mathcal H_1$ replace $D$ and $\Omega$. Use [PR149 CR4 (i)–(iii)](../transfer-readout/circle.md#5-the-energy-density) with step ⟨1⟩6 there, and [R31.2](../../modular-arcs.md#2-the-action-on-arcs).

**Output.** The inputs (C), (Gen), (3), (TC) for neutral–field pairs, (Dual), (E), (TC$_E$) and (W) of CR4 cannot all hold for $(D',\Omega')$.

*Suppose they hold.* Put $B(I)=\operatorname{End}(X_I)|_{\mathcal H_1}$, which is the algebra of CR4 (iii) by B step ⟨1⟩3.

**⟨1⟩1.** The centre of $B(I)$ is finite dimensional and not scalar.

**Proof.** Write $X_I=\bigoplus_iH_i\otimes i$ and $W=X_{I^c}$. Then $\mathcal H_1=\bigoplus_iH_i\otimes\operatorname{Hom}(1,Wi)$, and $B(I)$ is $\bigoplus_iB(H_i)$ acting on the first factors. Both factors are nonzero for each of the finitely many simples $i$. There are at least two simples.

**⟨1⟩2.** Let $z$ be a central projection of $B(I)$ and let $U(\delta(s))$ implement the Möbius dilations of the plus ray that fix the two endpoints of $I$. Then $U(\delta(s))\,z\Omega'=z\Omega'$ for all $s$.

**Proof.** CR4 ⟨1⟩6 verifies the inputs of R31.2 and gives an honest Möbius representation fixing $\Omega'$. By R31.2 each stabiliser of the lifted box of $I$ preserves $B(I)$, hence its centre. The strongly continuous connected group $U(\delta(s))$ acts trivially on the finite set of central projections. Apply $U(\delta(s))z=zU(\delta(s))$ to $\Omega'$.

**⟨1⟩3.** $z\Omega'$ is invariant under both ray Möbius groups.

**Proof.** Let $\tau$ be either of the two parabolic groups of the plus ray that fix one endpoint of $I$. Then $U(\delta(s))\tau(b)U(\delta(s))^*=\tau(e^{\pm s}b)$. By ⟨1⟩2, $\lVert\tau(b)z\Omega'-z\Omega'\rVert=\lVert\tau(e^{\pm s}b)z\Omega'-z\Omega'\rVert$, which tends to zero as $s\to\mp\infty$. These two groups generate the plus ray group. The minus ray is the same argument with the interval $-I$.

**⟨1⟩QED.** The generator $D'/2\pi$ is the sum of the two rotation generators by CR4 (ii). So $D'z\Omega'=0$ by ⟨1⟩3, and $z\Omega'=\lambda\Omega'$ by the simple kernel in (C). The vacuum separates $B(I)$ by CR4 ⟨1⟩1 and ⟨1⟩6, so $z=\lambda$. This contradicts ⟨1⟩1.

**Scope of S2.** It does not exclude (TC) alone for a changed vacuum. That question is open. It excludes the complete list of CR4, density included. It concerns the marks of B on this space and no other representation of the finite word algebras.
