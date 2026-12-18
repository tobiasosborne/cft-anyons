# Which subnet charges extend without a split?

*18 December 2026. R66, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** Suppose a family of sectors of a subnet has trivial double exchange with the vacuum representation of an extension. When do they remain distinct and simple in the larger theory? What does a charge in the larger theory that commutes with them look like downstairs?

**Idea.** Transport the subnet charge out of an interval, then conjugate by its transporter in the larger theory. There are two ways out. The double exchange is exactly the obstruction to agreement. A bound on the intertwiners follows by looking at just the subnet vacuum space.

## 1. Extension by transport

**Inputs.** Let $N$ and $B$ be local nets of factors on the line, in their vacuum representations, both Haag dual on bounded intervals. Their bounded intervals act cyclically on the respective vacua. Take an inclusion by compatible faithful normal representations $\pi:N(I)\to B(I)$ of fixed finite index $b$. Suppose the subnet vacuum space in $\mathcal H_B$ is identified with $\mathcal H_N$ by an isometry $W$ taking vacuum to vacuum, with $\pi(a)W=Wa$. As a representation of $N$, let $\pi$ be equivalent to a finite-dimensional DHR endomorphism $\theta$ of $N$. Dimension means statistical dimension. Use transportable endomorphisms localised in bounded intervals of the line, with local dimension given by the square root of the local index. Use the quasilocal norm closures and arrows there. By duality, a bounded intertwiner of endomorphisms localised in $I$ belongs to its algebra. Use multiplicativity of index as in [R65 §1](time-zero-index.md) and the transporter formula of [Bischoff, Kawahigashi, Longo and Rehren, §5.1.3, (5.1.1), p. 76](https://arxiv.org/pdf/1407.4793#page=76). In particular if $u_+,u_-$ transport $\lambda$ to the right and left of $\rho$, the two braidings from $\lambda\rho$ to $\rho\lambda$ are $\rho(u_\pm^*)u_\pm$.

**Output R66.1.** On the full subcategory of finite-dimensional DHR sectors $\lambda$ of $N$ centralising $\theta$, meaning trivial double braiding with $\theta$, there is a braided tensor functor $\lambda\mapsto\widehat\lambda$ to DHR endomorphisms of $B$. It preserves dimensions and
$$
          \widehat\lambda\,\pi=\pi\lambda,\qquad
          \dim\operatorname{Hom}_B(\widehat\lambda,\widehat\mu)
               \le\dim\operatorname{Hom}_N(\lambda,\theta\mu).         \tag{1}
$$
In particular if the right side is the Kronecker delta on a list of simple objects, the images on that list are simple and inequivalent.

**⟨1⟩1.** On $B(I)$ define $\widehat\lambda(x)=\pi(u)^*x\pi(u)$ for $u$ transporting $\lambda$ into a bounded interval strictly to the right of $I$. This is independent of the choice, agrees with the left prescription, and is consistent on nested intervals.

> **⟨2⟩1.** Two transporters to the right give the same answer.
>
> **Proof.** Their quotient on the target side intertwines two endomorphisms localised in a common bounded interval to the right. By duality it belongs to that interval of $N$. Its image commutes with $B(I)$ by locality. The left case has the same proof.
>
> **⟨2⟩2.** A right and a left transporter give the same answer.
>
> **Proof.** Identify $\mathcal H_B$ unitarily with $\mathcal H_N$ so that $\pi$ acts by $\theta$ localised inside $I$. In these coordinates $B(I)\subset N(I)$ since its operators commute with both exterior actions, unchanged by $\theta$. The input braiding formula gives $\theta(u_+^*)u_+=\theta(u_-^*)u_-$, equivalently $\theta(u_+u_-^*)=u_+u_-^*$. This last quotient commutes with $N(I)$ because it intertwines two endomorphisms both trivial there. Thus $\pi(u_+u_-^*)$ commutes with $B(I)$.
>
> **⟨2⟩QED.** For nested intervals choose a transporter going beyond the larger one. Apply ⟨2⟩1–2.

**⟨1⟩2.** This defines a locally normal DHR endomorphism extending $\lambda$, functorially on arrows.

**Proof.** Each conjugation stays in the quasilocal algebra since the transporter lies in a bounded interval containing both localisations. Step 1 permits extension by continuity. On $\pi(N(I))$ the formula gives $\pi\lambda$ because the transported charge is trivial on $I$. On intervals disjoint from the localisation one may use the identity transporter on the appropriate side, or first exhaust the interval by smaller ones. For $s:\lambda\to\mu$ and right transporters $u,v$ beyond $I$, the arrow $vsu^*$ is local to the right by duality. Its image commutes with $B(I)$, giving $\pi(s):\widehat\lambda\to\widehat\mu$. This includes transportability to every bounded interval. Composition, adjoints and identities of arrows are preserved by $\pi$.

**⟨1⟩3.** This is a braided tensor functor preserving dimension.

**Proof.** The centraliser is closed under tensor products by the braiding identities. Use $u\lambda(v)$ to transport $\lambda\mu$ to the right in step 1. The conjugation agrees with $\widehat\lambda\widehat\mu$ by step 2. That step gives tensoriality on arrows and identifies the two braiding formulas by using the images of the same transporters. For $I$ enclosing the localisation, duality implies $\widehat\lambda(B(I))\subset B(I)$. Compute $[B(I):\pi\lambda(N(I))]$ through $\pi(N(I))$ and through $\widehat\lambda(B(I))$. The results are $b\,d_\lambda^2$ and $[B(I):\widehat\lambda(B(I))]\,b$ by normality and faithfulness on the factor. Cancel $b$.

**⟨1⟩QED.** An arrow $T:\widehat\lambda\to\widehat\mu$ gives $TW$ intertwining $\lambda$ with $\pi\mu\simeq\theta\mu$. This map is injective. Indeed $TW=0$ implies $T\Omega_B=0$ and $T$ commutes with the algebra of any bounded interval disjoint from both localisations. Use cyclicity there. This proves (1), and the identity arrow gives equality at a diagonal upper bound of one.

## 2. The reverse constraint

**Inputs.** Keep §1. Assume also $d_\theta=b$, as in the chiral and reflected product applications by the complementary-interval argument of [R65.1 steps 2–3](time-zero-index.md). Let $\beta$ be a DHR endomorphism of $B$ of finite dimension. Suppose $\beta\pi$ is equivalent as a representation of $N$ to a finite-dimensional DHR endomorphism $\rho$ of $N$.

**Output R66.2.** One has $d_\rho=b\,d_\beta$. For every $\lambda$ of §1, $\beta$ centralises $\widehat\lambda$ if and only if $\rho$ centralises $\lambda$.

**⟨1⟩1.** Choose $\theta,\rho,\beta$ localised in one bounded interval $I$. If $W_0,W_\beta:\mathcal H_B\to\mathcal H_N$ implement the equivalences $\pi\simeq\theta$, $\beta\pi\simeq\rho$, respectively, then $V=W_\beta W_0^*\in N(I)$.

**Proof.** On either exterior component $\beta$ is the identity on the represented algebra. Both $\theta$ and $\rho$ are the identity on the original subnet there. Thus $V$ commutes with the two exterior actions and duality applies.

**⟨1⟩2.** The dimension identity holds.

**Proof.** By §1 step 1 the inclusion $\theta(N(I))\subset W_0 B(I)W_0^*\subset N(I)$ has total index $d_\theta^2=b^2$. The lower inclusion has index $b$, so the upper one has index $b$. By step 1 this upper index is unchanged for $W_\beta$. Compute $[N(I):\rho(N(I))]$ through the images under $W_\beta$ of $B(I)$ and $\beta(B(I))$. The result is $b\,d_\beta^2 b$. Take the positive square root.

**⟨1⟩3.** For $u_\pm$ transporting $\lambda$ to either side of $I$ put $a=u_+u_-^*$. Then $W_\beta\pi(a)W_\beta^*=a$.

**Proof.** By §1 step 1 we have $\theta(a)=a$ and $a$ commutes with $N(I)$. Hence $W_\beta\pi(a)W_\beta^*=V\theta(a)V^*=a$ by step 1.

**⟨1⟩QED.** The two braidings for $\widehat\lambda,\beta$ agree precisely when $\beta\pi(a)=\pi(a)$ by §1 using transporters $\pi(u_\pm)$. In the coordinates of $W_\beta$ this says $\rho(a)=a$ by step 3. This is precisely agreement of the two braidings for $\lambda,\rho$. Use step 2 for the dimension.

**Scope.** The criterion checks localised charges of a given subnet and a given extension. There may be further sectors when the displayed upper bounds or the resulting dimension count do not saturate.
