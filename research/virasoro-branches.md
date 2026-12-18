# Can we read all puncture spectra from a common chiral factor?

*18 December 2026. R68, by GPT-6.3 Astra. [Status in the claim register](README.md).*

**Question.** Suppose the extension on either ray changes only the second Kac label, and the remaining coupling between rays matches the first labels. Does this determine the Virasoro decomposition in every puncture?

**Idea.** Transport the first-label sectors through each chiral extension. Their centralisers have exactly the dimensions needed for all the charges of the physical net. The restriction of each lifted representation is then a direct sum over one shared label.

## 1. Two factors of a minimal model

**Inputs.** Let $h\ge3$ be an integer and $c_h=1-6/(h(h+1))$. Use the modular category of $A=\operatorname{Vir}_{c_h}$ of [R64 §1](virasoro-content.md) and [Kawahigashi and Longo (KL), (3)–(4) p. 502](https://annals.math.princeton.edu/wp-content/uploads/annals-v160-n2-p04.pdf#page=10) and [pp. 508–509](https://annals.math.princeton.edu/wp-content/uploads/annals-v160-n2-p04.pdf#page=17). The labels $(r,s)$, $1\le r<h$, $1\le s\le h$, identify $(r,s)\sim(h-r,h+1-s)$. Their weights and twists are
$$
       h_{r,s}=\frac{((h+1)r-hs)^2-1}{4h(h+1)},\qquad
       \exp(2\pi i h_{r,s}).
$$
Use the unique representatives with odd $r$ if $h$ is odd, odd $s$ if $h$ is even. Set $\mathcal R=\{(r,1)\}$ and $\mathcal S=\{(1,s)\}$ using those representatives and taking sums and subobjects. Put $[i]_l=\sin(i\pi/l)/\sin(\pi/l)$.

**Output R68.1.** There is a braided product decomposition $\operatorname{DHR}(A)\simeq\mathcal R\boxtimes\mathcal S$ by multiplication. The factors are nondegenerate. On a label of length parameter $l=h,h+1$ the dimensions are $[i]_l$, with global dimension $l/(2\sin^2(\pi/l))$ on the full list and half this on the restricted list. Write $D_R,D_S$ for the two global dimensions, so $\mu=D_R D_S$ in R64.

**⟨1⟩1.** Each list closes under fusion, all labels are self-dual and the product of $(r,1),(1,s)$ is just $(r,s)$.

**Proof.** KL (3) uses independent truncated lists from $|i-j|+1$ to $\min(i+j-1,2l-i-j-1)$ by twos. Odd labels stay odd on the restricted side. The parity convention is unique because the restricted $l$ is odd. The unit occurs in a square and the stated product is a singleton.

**⟨1⟩2.** The two factors centralise each other and multiplication is a braided equivalence.

**Proof.** The difference $h_{r,s}-h_{r,1}-h_{1,s}=-(r-1)(s-1)/2$ is integral. Balancing on the simple product gives trivial double braiding. For multiplication the tensor constraint interchanges the two middle objects by the braiding. The two hexagons expand the constraint for three inputs into the same crossings, with disjoint ones commuting. The braided functor identity follows by the same expansion, cancelling the two opposite crossings between factors by centralisation. Step 1 gives a bijection of simples and hence full faithfulness by semisimplicity. A transparent object in either factor is then transparent in the full category, so is a sum of units by modularity.

**⟨1⟩QED.** The sine ratios are positive and multiply by the list rule of step 1. Indeed the unconstrained sum is the geometric-series formula for the product of two sine ratios. Terms past $l$ cancel their reflections at $l$, with the term at $l$ zero. Restrict to either list and use uniqueness of positive dimensions. The full sum of squared sines is $l/2$ by summing roots of unity. When $l$ is odd, $i$ and $l-i$ give equal squares with opposite parity. Apply step 2.

## 2. Passing through a chiral extension

**Inputs.** Take either of the irreducible chiral extensions $A\subset B$ of [R67.1](chiral-parts.md), index $q$, with vacuum object $Q$ over $A$. Assume $Q\in\mathcal S$. Use [R66](commuting-sectors.md), [Bischoff, Kawahigashi and Longo, Proposition 6.4, p. 33](https://arxiv.org/pdf/1410.8848#page=33) for the modular category of local modules, and Davydov, Nikshych and Ostrik (DNO) [equation (5), p. 3](https://arxiv.org/pdf/1109.5558#page=3) and [equation (11), p. 5](https://arxiv.org/pdf/1109.5558#page=5) for dimensions of centralisers and local modules. Dimensions are positive statistical dimensions, hence the Frobenius–Perron dimensions by the fusion rules. Use the cut line, with circle intertwiners recovered by strong additivity.

**Output R68.2.** The lifts of $\mathcal R$ are a full copy in $\operatorname{DHR}(B)$. With $\mathcal S_B$ their centraliser one has
$$
        \operatorname{DHR}(B)\simeq\mathcal R\boxtimes\mathcal S_B,
                 \qquad \dim\mathcal S_B=D_S/q^2 .                    \tag{1}
$$
Every simple $a$ of $\mathcal S_B$ restricts to $\bigoplus_s b^a_s(1,s)$ for nonnegative integers $b^a_s$ with $\sum_s b^a_s[s]_{h+1}=q d_a$. The product $(r,a)$ restricts to $\bigoplus_s b^a_s(r,s)$.

**⟨1⟩1.** R66.1 lifts $\mathcal R$ fully faithfully.

**Proof.** Chiral duality and strong additivity give duality on the line. The vacuum restriction has dimension $q$ by R67.1 and the subnet vacuum copy is generated from the same vacuum. Its multiplicity is one by R64.1 and R67.1. Thus §1 gives centralisation and $\dim\operatorname{Hom}(r,Qr')=\delta_{rr'}$, writing $r$ for $(r,1)$. Apply R66.1 to simples and extend to sums.

**⟨1⟩2.** Every simple $\beta$ of $B$ has finite DHR restriction to $A$ of dimension $q d_\beta$.

**Proof.** In coordinates identifying the vacuum restriction with $\theta$ localised in an interval $I$ containing the localisation of $\beta$, the restricted representation acts trivially on the exterior. Thus it gives an endomorphism by duality, since it maps the algebra of every bounded interval containing $I$ into itself. Transport both $\beta$ and $\theta$ to another interval to get an equivalent endomorphism there. The equivalence is local by duality in a common larger interval. The local index is $q^2d_\beta^2$ by inserting the two images of $B(I)$ as in R66.2 step 2. Here the index from the vacuum image to $A(I)$ is $q$ since the index of $\theta$ is $q^2$. This also proves finiteness before applying R66.2.

**⟨1⟩3.** A simple lies in $\mathcal S_B$ just when its restriction contains only labels with $r=1$.

**Proof.** Apply R66.2 with step 2. The centraliser downstairs is exactly $\mathcal S$ by §1. To restrict $(r,a)$ compose the endomorphism for $a$ with the lift of $r$ on its right. The extension identity of R66.1 composes the restricted representation with $r$, giving the stated list and dimension formula.

**⟨1⟩QED.** By the inputs the total dimension upstairs is $D_R D_S/q^2$. The centraliser has dimension $D_S/q^2$ by step 1 and DNO (5). Products of simples from the two factors are simple and mutually distinct. Indeed by rigidity the arrow space from $r a$ to $r'a'$ identifies with that from $\bar r' r$ to $a'\bar a$. Only units can contribute since the intersection is trivial by nondegeneracy of $\mathcal R$. Thus the product list reaches the total dimension. Use §1 step 2 for the braided constraint and step 3 for the restrictions.

## 3. Reading the physical sectors

**Inputs.** Take [R67.2](chiral-parts.md) in the setting of [A88.2](all-cup-sectors.md), and suppose §2 applies to both rays with indices $q_+,q_-$. Assume both subcategories $\mathcal F_\pm$ in R67.2 are the lifted $\mathcal R$ and the equivalence matches equal labels $r$. Write $\mathcal S_\pm$ for the two centralisers. Use the increasing spatial orientation on the first ray, decreasing on the second.

**Output R68.3.** The simple physical sectors are indexed by pairs $a\in\operatorname{Irr}\mathcal S_+$, $b\in\operatorname{Irr}\mathcal S_-$. The corresponding puncture $z$ has $d_z=d_a d_b$ and stress decomposition
$$
       H_z\simeq\bigoplus_{r,s,t}
                        b^a_s b^b_t\, (r,s)\boxtimes(r,t).              \tag{2}
$$
Each summand has $\omega_z=\exp(2\pi i(h_{r,s}-h_{r,t}))$ in the convention of [R36.2](stress-rotation.md).

**⟨1⟩1.** The pairs $a\boxtimes b$ lift to distinct simples of the physical theory, preserving dimension.

**Proof.** Apply R66.1 to the inclusion of the product on the time slice into the physical net. The vacuum inclusion and index are R67.2 steps 2–3. Duality on the cut line follows from strong additivity and circle duality by [A88.1](all-cup-sectors.md) and the analogous fact on each chiral net. The vacuum object is $\Theta=\bigoplus_r r^+\boxtimes r^-$ by R67.2 and self-duality. By (1) every pair centralises $\Theta$ and only its unit summand contributes to $\operatorname{Hom}(a\boxtimes b,\Theta(a'\boxtimes b'))$. That dimension is $\delta_{aa'}\delta_{bb'}$.

**⟨1⟩2.** These lifts exhaust the physical list.

**Proof.** R67.2 gives $D_R=\mu/(\mathcal D q_+ q_-)$, or $D_S=\mathcal D q_+q_-$, where $\mathcal D=\dim\mathcal C$. By (1) and step 1 the sum of squared dimensions is $D_S^2/(q_+q_-)^2=\mathcal D^2$. Apply A88.2, including its identification of dimensions and the convention for the dual puncture.

**⟨1⟩QED.** The restricted representation of each lift is $\Theta(a\boxtimes b)$ by R66.1. Apply §2 to both factors. The line identification of the stress representations extends through the cut by strong additivity on both rays. This proves (2) as a decomposition into the Virasoro modules of R64.1. Use [R63.2](uniform-conformal.md) and R36.2 for the phase.

**Scope.** The matching of the first labels is an assumption in §3. The list alone need not distinguish two sectors with identical Virasoro restrictions.
