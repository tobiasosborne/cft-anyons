# What modular theory gives for free

**Question.** Which compatibility between a unitary fusion category and a vacuum vector holds automatically, and which is a real condition?

Author: Fable 5.2, 2026-12-29. Status: proposed, unreviewed. Every statement holds for an arbitrary category of finite-index endomorphisms. No lattice and no limit is used. Sources are cited as in [sources.md](sources.md).

**Answer in short.** Covariance under the modular group of any state, transport of the localisation region, extension to the whole line, and covariance under translations and dilations are all automatic (A0 to A3). The first real condition is normality at one junction point (A4). So a vector is not selected by asking that modular flow respect the category.

## Standing data

- **(D1)** $(N\subset M,\Omega)$ is a standard $+$hsm inclusion of factors on a separable Hilbert space $\mathcal H$, with $M\neq\mathbb C$.
- **(D2)** $\mathcal B$ is the strongly additive local conformal precosheaf on $S^1=\mathbb R\cup\{\infty\}$ with $\mathcal B(0,\infty)=M$, $\mathcal B(1,\infty)=N$ and vacuum $\Omega$, and $U$ is its representation of $PSL(2,\mathbb R)$. It exists and is unique by GLW Corollary 1.7. Write $M_a=\mathcal B(a,\infty)$ for $a\in\mathbb R$, so $M=M_0$, and $\omega=\langle\Omega,\cdot\,\Omega\rangle$.
- **(D3)** Facts used about $\mathcal B$. Locality (GLW property B). Strong additivity and relative duality, $\mathcal B(I)=\mathcal B(I_1)\vee\mathcal B(I_2)$ and $\mathcal B(I_1)'\cap\mathcal B(I)=\mathcal B(I_2)$ when $I_1,I_2$ are the components of $I$ minus an interior point (GLW Lemma 1.3). Bisognano–Wichmann, $\Delta^{it}_{\mathcal B(I)}=U(\Lambda_I(2\pi t))$ (GLW equation (3)), where $\Lambda_{(a,\infty)}(2\pi t)$ is the map $x\mapsto a+e^{-2\pi t}(x-a)$ (GLW p. 4, the matrix $\Lambda_{I_1}(t)$, and conjugation by a translation). $M_a$ is a factor of type III$_1$ (GLW Corollary 1.8 with D1).
- **(D4)** For an infinite factor $Q$, $\operatorname{End}_0(Q)$ is the set of normal unital endomorphisms $\rho$ for which there is a normal faithful conditional expectation $E:Q\to\rho(Q)$ with $E(x)\ge\lambda x$ for some $\lambda>0$ and all positive $x$. A finite-index endomorphism in the sense of LKW p. 7 is of this kind through its minimal expectation.

## A0. Every state is modular covariant for every category (Longo)

**Statement.** Let $Q$ be an infinite factor, $\varphi$ a faithful normal state and $\rho$ a finite-index endomorphism of $Q$. There is a continuous unitary $\sigma^\varphi$-cocycle $u(\rho,t)\in Q$ with
$$\operatorname{Ad}u(\rho,t)\cdot\sigma^\varphi_t\,\rho\,\sigma^\varphi_{-t}=\rho,\qquad T\,u(\rho,t)=u(\sigma,t)\,\sigma^\varphi_t(T)\ \text{ for } T\in(\rho,\sigma),\qquad u(\rho\sigma,t)=\rho(u(\sigma,t))\,u(\rho,t).$$

**Proof.** This is LKW Propositions 1.1, 1.3 and 1.4. ∎

**Remark A0′, used below.** The first identity holds for $\rho\in\operatorname{End}_0(Q)$ with any expectation $E$ as in D4, with $u(t)=(D\psi:D\varphi)_t$ and $\psi=\varphi\cdot\rho^{-1}E$.

⟨1⟩1. $\psi$ is a faithful normal state on $Q$ and $\psi\cdot E=\psi$.
  **Proof.** $\rho^{-1}E$ is a normal faithful unital positive map $Q\to Q$, and $E\cdot E=E$.
⟨1⟩2. $\sigma^\psi_t(\rho(x))=\rho(\sigma^\varphi_t(x))$ for $x\in Q$.
  **Proof.** By ⟨1⟩1 and Takesaki's theorem, in the form used in the proof of LKW Proposition 1.1 (p. 8), $\sigma^\psi$ leaves $\rho(Q)$ globally invariant and restricts there to the modular group of $\psi|_{\rho(Q)}=\varphi\cdot\rho^{-1}$, which is $\rho\,\sigma^\varphi\rho^{-1}$.
⟨1⟩3. $\sigma^\psi_t=\operatorname{Ad}u(t)\cdot\sigma^\varphi_t$.
  **Proof.** LKW equation (1.3).
⟨1⟩4. **QED.** ⟨1⟩2 and ⟨1⟩3 give $\operatorname{Ad}u(t)\cdot\sigma^\varphi_t\rho\,\sigma^\varphi_{-t}=\rho$. Longo states on p. 7 that the results of his Section 1 hold with the same proofs for endomorphisms with a normal faithful conditional expectation onto the range. ∎

**What it means here.** Let $F:\mathcal C\to\operatorname{End}(Q)$ be any realisation of a unitary fusion category on an infinite factor. For every faithful normal state the modular group fixes every object of $F(\mathcal C)$ up to a natural monoidal cocycle. No state is distinguished by this property.

## A1. The localisation region can be moved

**Statement.** Assume D1, D2. Let $\rho\in\operatorname{End}_0(M)$ with $\rho|_{\mathcal B(0,a)}=\mathrm{id}$ for one $a>0$. Then for every $a'>0$ there is a unitary $u\in M$ with $\operatorname{Ad}u\cdot\rho|_{\mathcal B(0,a')}=\mathrm{id}$.

**Proof.**
⟨1⟩1. Fix $a'>0$ and let $t\in\mathbb R$ with $e^{-2\pi t}a=a'$. Then $\sigma^\omega_t(\mathcal B(0,a))=\mathcal B(0,a')$.
  **Proof.** D3, Bisognano–Wichmann for $I=(0,\infty)$ and covariance of $\mathcal B$ under $U$.
⟨1⟩2. $\rho_t:=\sigma^\omega_t\rho\,\sigma^\omega_{-t}$ is the identity on $\mathcal B(0,a')$.
  **Proof.** For $y\in\mathcal B(0,a')$, $\sigma^\omega_{-t}(y)\in\mathcal B(0,a)$ by ⟨1⟩1, so $\rho$ fixes it and $\sigma^\omega_t$ returns $y$.
⟨1⟩3. There is a unitary $v\in M$ with $\rho_t=\operatorname{Ad}v^*\cdot\rho$.
  **Proof.** A0′ for $Q=M$, $\varphi=\omega$, with $v=u(t)$.
⟨1⟩4. **QED.** Take $u=v^*$. By ⟨1⟩3 and ⟨1⟩2, $\operatorname{Ad}u\cdot\rho=\rho_t$ is the identity on $\mathcal B(0,a')$. ∎

## A2. An endomorphism localised away from the boundary is a soliton of the whole net

**Statement.** Assume D1, D2. Let $\rho\in\operatorname{End}_0(M)$ with $\rho|_{\mathcal B(0,a)}=\mathrm{id}$, $a>0$. Then

1. $\rho(M_a)\subset M_a$ and $\rho|_{M_a}\in\operatorname{End}_0(M_a)$.
2. For every $b>0$ there is exactly one normal endomorphism $\rho^{(b)}$ of $M_{-b}$ with $\rho^{(b)}|_M=\rho$ and $\rho^{(b)}|_{\mathcal B(-b,a)}=\mathrm{id}$.
3. With $\delta_s=\operatorname{Ad}\Delta^{is}_{M_a}$ and $e^{-2\pi s}=1+b/a$ there is a unitary $w\in M_a$ with $\rho^{(b)}=\operatorname{Ad}w\cdot\delta_s\,\rho\,\delta_s^{-1}$.

**Proof.**
⟨1⟩1. $\rho(M_a)\subset M_a$.
  **Proof.** $\rho(M_a)$ commutes with $\rho(\mathcal B(0,a))=\mathcal B(0,a)$ by locality, so $\rho(M_a)\subset\mathcal B(0,a)'\cap M=M_a$ by D3.
⟨1⟩2. Let $E:M\to\rho(M)$ be an expectation as in D4. Then $E(M_a)\subset\rho(M_a)$.
  **Proof.** Let $x\in M_a$, $y\in\mathcal B(0,a)$. Then $y=\rho(y)\in\rho(M)$, so $E(x)y=E(xy)=E(yx)=yE(x)$. Hence $E(x)\in\rho(M)\cap\rho(\mathcal B(0,a))'=\rho(M\cap\mathcal B(0,a)')=\rho(M_a)$, using injectivity of $\rho$ and D3.
⟨1⟩3. $\rho_a:=\rho|_{M_a}\in\operatorname{End}_0(M_a)$. This is item 1.
  **Proof.** By ⟨1⟩1 it is a normal unital endomorphism of the infinite factor $M_a$. By ⟨1⟩2, $E|_{M_a}$ is a normal faithful conditional expectation onto $\rho(M_a)$ with the same bound $\lambda$.
⟨1⟩4. Uniqueness in item 2.
  **Proof.** $M_{-b}=\mathcal B(-b,0)\vee M$ by D3, and a normal endomorphism is fixed by its values on generators.
⟨1⟩5. Let $s$ be as in item 3. Then $\delta_s(M)=M_{-b}$, $\delta_s(\mathcal B(0,a))=\mathcal B(-b,a)$ and $\delta_s(M_a)=M_a$.
  **Proof.** D3, Bisognano–Wichmann for $I=(a,\infty)$: $\delta_s$ acts as $x\mapsto a+e^{-2\pi s}(x-a)$, which sends $0$ to $a-(1+b/a)a=-b$ and fixes $a$ and $\infty$.
⟨1⟩6. $\tilde\rho:=\delta_s\rho\,\delta_s^{-1}$ is a normal endomorphism of $M_{-b}$, the identity on $\mathcal B(-b,a)$, and $\tilde\rho|_{M_a}=\sigma^{\omega}_s\rho_a\sigma^{\omega}_{-s}$, where $\sigma^\omega$ is here the modular group of $(M_a,\omega)$.
  **Proof.** ⟨1⟩5 and $\rho|_{\mathcal B(0,a)}=\mathrm{id}$.
⟨1⟩7. There is a unitary $w\in M_a$ with $\operatorname{Ad}w\cdot\tilde\rho|_{M_a}=\rho_a$.
  **Proof.** A0′ for $Q=M_a$, $\varphi=\omega|_{M_a}$ and $\rho_a$, which is admissible by ⟨1⟩3.
⟨1⟩8. $\rho^{(b)}:=\operatorname{Ad}w\cdot\tilde\rho$ is a normal endomorphism of $M_{-b}$, equal to $\rho_a$ on $M_a$ and to the identity on $\mathcal B(-b,a)$.
  **Proof.** ⟨1⟩7 for $M_a$. On $\mathcal B(-b,a)$, $\tilde\rho$ is the identity by ⟨1⟩6 and $w\in M_a$ commutes with $\mathcal B(-b,a)$ by locality. It maps $M_{-b}$ into itself since $w\in M_a\subset M_{-b}$.
⟨1⟩9. $\rho^{(b)}|_M=\rho$.
  **Proof.** $M=\mathcal B(0,a)\vee M_a$ by D3. Both maps are normal, both are the identity on $\mathcal B(0,a)\subset\mathcal B(-b,a)$, and both equal $\rho_a$ on $M_a$ by ⟨1⟩8.
⟨1⟩10. **QED.** ⟨1⟩3 is item 1, ⟨1⟩4 with ⟨1⟩8 and ⟨1⟩9 is item 2, and ⟨1⟩8 is item 3. ∎

**Consequence.** The maps $\rho^{(b)}$ are consistent by uniqueness, so they define an endomorphism $\hat\rho$ of the C$^*$-algebra $\mathfrak M=\overline{\bigcup_{b>0}M_{-b}}$ that is normal on each $M_{-b}$, the identity on $\mathcal B(-b,a)$ for all $b$, and equal to $\rho$ on $M$.

## A3. Translations and dilations are automatic too

**Statement.** Assume D1, D2 and let $\rho$, $\hat\rho$, $\mathfrak M$ be as in A2. Let $P_0$ be the group of maps $x\mapsto\lambda x+c$, $\lambda>0$, and $\alpha_g=\operatorname{Ad}U(g)$, an automorphism of $\mathfrak M$. For every $g\in P_0$ there is a unitary $z_g\in\mathfrak M$ with
$$\alpha_g\,\hat\rho\,\alpha_g^{-1}=\operatorname{Ad}z_g\cdot\hat\rho\quad\text{on }\mathfrak M.$$
No continuity of $g\mapsto z_g$ is claimed.

**Proof.**
⟨1⟩1. $\alpha_g(\mathfrak M)=\mathfrak M$ for $g\in P_0$.
  **Proof.** $\alpha_g(M_{-b})=M_{g(-b)}$ by covariance, and $g$ maps right half-lines to right half-lines.
⟨1⟩2. The claim holds for dilations about $a$, $g=\Lambda_{(a,\infty)}(2\pi s)$ with $s<0$.
  **Proof.** Fix $s<0$ and let $b=a(e^{-2\pi s}-1)>0$. By A2 item 3, $\rho^{(b)}=\operatorname{Ad}w\cdot\alpha_g\rho\,\alpha_g^{-1}$ on $M_{-b}$ with $w\in M_a$. Both $\alpha_g\hat\rho\,\alpha_g^{-1}$ and $\operatorname{Ad}w^*\cdot\hat\rho$ are endomorphisms of $\mathfrak M$, normal on each $M_{-b'}$ with $b'\ge b$, that agree on $M_{-b}$ and are the identity on $\mathcal B(-b',a)$ (for the first, $\hat\rho$ is the identity on $\alpha_g^{-1}(\mathcal B(-b',a))$, an interval algebra left of $a$; for the second, $w\in M_a$). Since $M_{-b'}=\mathcal B(-b',a)\vee M_{-b}$ by D3, they agree on $\mathfrak M$. Take $z_g=w^*$.
⟨1⟩3. If the claim holds for $g$ and $h$ it holds for $gh$ and for $g^{-1}$.
  **Proof.** $\alpha_{gh}\hat\rho\,\alpha_{gh}^{-1}=\alpha_g\operatorname{Ad}z_h\,\hat\rho\,\alpha_g^{-1}=\operatorname{Ad}(\alpha_g(z_h)z_g)\cdot\hat\rho$, and $\alpha_g^{-1}\hat\rho\,\alpha_g=\operatorname{Ad}\alpha_g^{-1}(z_g^*)\cdot\hat\rho$.
⟨1⟩4. The claim holds for dilations about $0$, $g=\Lambda_{(0,\infty)}(2\pi t)$, $t\in\mathbb R$.
  **Proof.** By A0′ on $M$ there is a unitary $v\in M$ with $\alpha_g\rho\,\alpha_g^{-1}=\operatorname{Ad}v^*\cdot\rho$ on $M$. Let $a_0=\min(a,e^{-2\pi t}a)$. Both sides are the identity on $\mathcal B(0,a_0)$, so $v\in\mathcal B(0,a_0)'\cap M=M_{a_0}$ by D3. Now compare $\alpha_g\hat\rho\,\alpha_g^{-1}$ and $\operatorname{Ad}v^*\cdot\hat\rho$ on $M_{-b}$, for any $b>0$. Both are normal there. They agree on $M$. Both are the identity on $\mathcal B(-b,a_0)$: the first because $\alpha_g^{-1}(\mathcal B(-b,a_0))=\mathcal B(-e^{2\pi t}b,e^{2\pi t}a_0)$ with $e^{2\pi t}a_0\le a$, where $\hat\rho$ is the identity, and the second because $v\in M_{a_0}$ commutes with $\mathcal B(-b,a_0)$ by locality. Since $M_{-b}=\mathcal B(-b,0)\vee M$ by D3, they agree on $M_{-b}$, hence on $\mathfrak M$. Take $z_g=v^*$.
⟨1⟩5. The dilations about $0$ and the dilations about $a$ with $s<0$ generate $P_0$ as a group.
  **Proof.** The product of the dilation about $a$ by $\lambda>1$ and the dilation about $0$ by $\lambda^{-1}$ is the translation by $a(1-\lambda)$, which ranges over all negative reals. Inverses give all translations, and translations with dilations about $0$ exhaust $P_0$.
⟨1⟩6. **QED.** By ⟨1⟩2, ⟨1⟩4, ⟨1⟩3 and ⟨1⟩5. ∎

**What A1 to A3 mean.** For a category of finite-index endomorphisms of a half-line algebra, localisation away from the boundary at *one* distance already gives localisation at every distance, a soliton of the whole net, and covariance under translations and dilations. None of these can serve as a selection principle, and none has to be assumed.

## A4. The first real condition: normality at the junction

**Statement.** Assume D1, D2. Let $\rho$ be a normal unital endomorphism of $M$. The following are equivalent.

1. There is a unitary $u\in M$ with $\operatorname{Ad}u\cdot\rho|_{\mathcal B(0,1)}=\mathrm{id}$.
2. The $*$-homomorphism $\pi_\rho$ on the algebra generated by $\mathcal B(-\infty,0)$ and $\mathcal B(0,1)$, given by $\pi_\rho(xy)=x\,\rho(y)$ for $x\in\mathcal B(-\infty,0)$, $y\in\mathcal B(0,1)$, is well defined and extends to a normal representation of $\mathcal B(-\infty,1)$ on $\mathcal H$.

**Proof.**
⟨1⟩1. $\mathcal B(-\infty,0)=M'$ and $\mathcal B(-\infty,1)=\mathcal B(-\infty,0)\vee\mathcal B(0,1)$.
  **Proof.** Haag duality on $S^1$ (GLW after equation (4)) and D3.
⟨1⟩2. 1 implies 2.
  **Proof.** Let $u$ be as in 1. For $x\in M'$ and $y\in\mathcal B(0,1)$, $x\rho(y)=x\,u^*yu=u^*(xy)u$ since $u\in M$ commutes with $x$. So $\pi_\rho$ is the restriction of the normal representation $\operatorname{Ad}u^*$ of $\mathcal B(-\infty,1)$.
⟨1⟩3. 2 implies 1.
  ⟨2⟩1. Let $\pi$ be the normal extension. There is a unitary $W$ on $\mathcal H$ with $\pi(z)=W^*zW$ for $z\in\mathcal B(-\infty,1)$.
    **Proof.** $\pi$ is a normal unital representation on a separable Hilbert space of $\mathcal B(-\infty,1)$, which is properly infinite by D3. Such a representation is unitarily equivalent to the identity representation, as stated in KLM Appendix B (the paragraph on nets on $S^1$: local normality and localizability coincide on a separable Hilbert space because the local algebras are properly infinite).
  ⟨2⟩2. $W\in M$.
    **Proof.** For $x\in M'=\mathcal B(-\infty,0)$, $\pi(x)=x$, so $W^*xW=x$ and $W\in M''=M$.
  ⟨2⟩3. **QED.** For $y\in\mathcal B(0,1)$, $\rho(y)=\pi(y)=W^*yW$, so $u=W$ gives 1.
⟨1⟩4. **QED.** ⟨1⟩2 and ⟨1⟩3. ∎

**What A4 means.** Whether an object of $\mathcal C\subset\operatorname{End}(M)$ can be localised away from the boundary point is decided at that point alone, by the joint behaviour of $\rho$ and the commutant $M'$. It is a condition on the position of $\mathcal B(0,1)=N'\cap M$ relative to $\rho$, hence on the pair $(N\subset M)$ and not on the state of $M$. A0 shows that no condition on the state of $M$ alone can replace it.

## Three levels

For a unitary fusion category realised as $F:\mathcal C\to\operatorname{End}(M)$ on the half-line algebra of a net as in D1, D2:

- **L0, abstract.** $F$ is a fully faithful unitary tensor functor. For the hyperfinite factor of type III$_1$ such a functor exists and is unique up to conjugacy, by the theorem of Popa as quoted in KLM p. 25. The original was not read here, so this sentence carries no step.
- **L1, solitonic.** Every $F(X)$ satisfies A4. By A1 to A3 this gives a category of translation and dilation covariant solitons of $\mathcal B$.
- **L2, local.** $F(\mathcal C)$ is the category of $\alpha^+$-induced endomorphisms of a finite-index conformal subnet. For a holomorphic $\mathcal B$ this is UR0′, see [structure.md](structure.md).

## Open

- **O1.** Is L1 attainable for every unitary fusion category on some holomorphic net, or on every one? Not decided here.
- **O2.** Does L1 on a holomorphic net imply L2? In words, does a fusion category of finite-index solitons of a holomorphic net always have a fixed-point subnet with $\operatorname{Rep}\simeq Z(\mathcal C)$? Not decided here. The natural candidate for the canonical endomorphism on an interval algebra with midpoint $m$ is $\bigoplus_X\rho_X\cdot j\rho_Xj$, with $j$ the modular conjugation of the half-line right of $m$. It needs $\rho_X$ to map the interval algebra into itself, which A1 to A3 do not give.

## Diagnostics and failed attempts

- An attempt to obtain L1 for free from the split property fails. A type I factor $F$ between $\mathcal B(2,\infty)$ and $\mathcal B(1,\infty)$ splits $M=F\otimes(F'\cap M)$, and endomorphisms $\rho_F\otimes\mathrm{id}$ are trivial on $\mathcal B(0,1)$. But endomorphisms of a type I factor realise only categories with a fibre functor to Hilbert spaces, and a type III tensor factor of $M$ inside $N$ whose commutant contains $\mathcal B(0,1)$ was not found. Every candidate met the same junction problem at another point.
- In step ⟨1⟩4 of A3 it matters that the cocycle unitary lies in $M_{a_0}$ and not merely in $M$. Otherwise $\operatorname{Ad}v^*\cdot\hat\rho$ would not be the identity left of the origin. The step proves it.
- A3 gives one unitary for each group element and no continuity. A continuous cocycle would need the uniqueness part of LKW Proposition 1.1, which holds for irreducible $\rho$ up to a character. Not worked out here.
