# Can we change the category without doing a new calculation of the dynamics?

*18 December 2026. PR14 (F-A to F-C), by GPT-6.3 Astra. [Review](../reviews/reconstruction/families-review.md) · [Proof guide](README.md).*

Two changes have transparent effects. Stacking independent systems tests the physical time unit. Changing the allowed heights by a Morita context tests the distinction between the centre and the fusion category. The first is a control with a known answer, not the proposed universal interaction.

## 1. A family on both sides of loop value two

**Inputs.** Let $\mathcal C=\mathrm{Fib}^{\boxtimes r}$ for a fixed positive integer $r$. Use the unitary Fibonacci category with the real self-dual simple $\tau$, $d_\tau=\varphi=(1+\sqrt5)/2$, and the normalised spherical convention of [F1 §1](../fibonacci-tree.md), multiplying the isometric cup by $\sqrt\varphi$. Thus the resulting cup has both zigzags by the displayed vacuum recoupling coefficient $1/\varphi$. Use $u=\tau^{\boxtimes r}$ and $Y=u^2$. Put $U_i=RR^*$ in coordinate $i$ and identity on all other coordinates of $u^2$, with $R$ this Fibonacci cup. Use [the pressure note](pressure.md) with
$$
     A=\sum_i v_i(U_i-\varphi^{-1}1),\qquad B=\sum_i v_i U_i,
                         \qquad 0<v_i<\infty .
$$
Use the existing analytic hypotheses of [R63](../uniform-conformal.md), its [scope correction](../reviews/uniform-conformal.md) and [rate transfer](../reviews/diagram-rate.md) on the single Fibonacci ring. Use all sufficiently large even numbers of whole cells. Put $\lambda_0=(\pi/5)/(\pi^2\sin(\pi/5))$.

**Output F-A.** The finite sign (R), two purity bounds of T-C and shrinking test (S) of [W3](windows.md) hold. A single physical rescaling $\lambda>0$ passes [Q1 (W+)](wave.md) exactly when all $v_i$ are equal and $\lambda v_i=\lambda_0$. With this rescaling the two charges are $7r/10$ each. The physical theories on joint subsequences satisfy [D1–D5](inclusion.md) and [S-A through S-D](seams.md). The single strand dimension is $\varphi^r$, which exceeds two for every $r\ge2$.

**⟨1⟩1.** The category, centre and energy decompose coordinate by coordinate.

> **⟨2⟩1.** Central simples are the tuples of the individual central simples, and the spherical dimensions multiply.
>
> **Proof.** Componentwise half-braidings give fully faithful tensor embeddings on product objects. Indeed a morphism between two exterior products is in the tensor product of the downstairs Hom spaces. Testing natural commutation with a crossing in one coordinate imposes exactly that factor's central arrow equations tensored by identities, as is seen by expanding in a basis on the other factors. Intersect over the coordinates. Thus tuples of central simples give distinct simples. Their squared dimensions sum to the squared global dimension of the product category by [ENO Proposition 8.12, p. 32](https://arxiv.org/pdf/math/0203060#page=32) in each factor and on the product. This leaves no further simples.
>
> **⟨2⟩QED.** The site $Y=\boxtimes_i(1+\tau)$ contains every simple. Each puncture space, full arc word algebra and shift decomposes as the indicated tensor product by A1. The energy is the commuting sum of the factor energies at rates $v_i$, plus an additive scalar removed by the common ground subtraction. The turn is a tensor of turns. Each summand of $S(A)$ has $1-P_i$ on its own factor and $\varphi P_j$ on the others, with $P_i=U_i/\varphi$. This verifies (R).

**⟨1⟩2.** Both ratios in T-C (4) can be made arbitrarily close to one uniformly in the large-size limit.

> **⟨2⟩1.** For a single unscaled Fibonacci layer the first ratio tends uniformly to one as $b_+\to\infty$, and the second tends to one in the order $n\to\infty$ then $b_-\downarrow0$, with upper and lower limits in $n$.
>
> **Proof.** For the first use [A48.2 (2)](../charged-heat.md) at the two large heat times. For the second use [A53.2 (6)](../arc-heat.md) at lengths $l=n,2n$ with the same $T=b_-n$. It gives $F_1(l,T)/Z(l,T)=1/\mathcal D_{\mathrm{Fib}}+O(e^{-c l/T})$ before any constant shift of the bulk sum. [A56.1 (1)](../arc-clustering.md) compares $Z(l,T)$ to the same mesh top raised to $l$ at both lengths, with relative errors $O(e^{-c l/T})$ after taking the mesh limit first. Therefore $Z(2n,T)/Z(n,T)^2=1+O(e^{-c/b_-})$. Substitute in the second ratio. The scalar shift of the internal layer cancels in each comparison.
>
> **⟨2⟩QED.** Each ratio for the product is the product of the individual ratios with $b_\pm$ replaced by $v_i b_\pm$. Use the finite list of fixed positive rates.

**⟨1⟩3.** Test (S) holds.

**Proof.** For one layer [M2](overlap.md) gives (V) and W3 gives (S), using steps 1–2. The unit density matrices on the word algebra of the product are the corresponding tensor products at the individual temperatures. The norm distance of two such states is bounded by the sum of the distances by telescoping and trace norm multiplicativity. Apply the one-layer result at each fixed $v_i b$.

**⟨1⟩4.** The wave test and charges have the stated values.

> **⟨2⟩1.** For $m\ne0$ fixed the output on the vacuum is eventually an orthogonal sum over the factor in which the mode acts. The summands stay orthogonal under physical heat.
>
> **Proof.** Translation invariance of each ground line forces the expectation of the mode there to vanish for $n>|m|$. Every other factor remains in its ground line.
>
> **⟨2⟩2.** At $m=2$ the squared heat-damped defect has limit
> $$
>        \sum_i \frac{7}{20} r_i^2 e^{-4a r_i}
>                      (e^{-2t r_i}-e^{-2t})^2,\qquad
>                       r_i=\lambda v_i/\lambda_0 .
> $$
>
> **Proof.** In the $i$th summand the mode and the energy are each multiplied by $r_i$ relative to R63.1. The single-layer limiting squared norm at this harmonic is $(7/10)/2$. Its energy distribution is concentrated at two in the R63 units by R63.1, so continuous bounded heat multipliers give the stated limit. Use ⟨2⟩1.
>
> **⟨2⟩QED.** Each term is nonnegative and vanishes exactly at $r_i=1$. At this choice R63.1 gives (W+) for every mode by the same orthogonal sum, with both first harmonics vanishing. The two vacuum weights at $|m|=2$ sum coordinatewise, hence each charge is $7r/10$ by Q4.

**⟨1⟩QED.** Steps 1–4 and T-B, T-C, W3 and Q1–Q4 give the inputs of D1–D5 and S-A through S-D. The dimension follows by multiplicativity.

**Lesson.** The threshold at two applies to the single cup sum. The two-speed example already passes both purity bounds and the local preparation test. Its failure at the second harmonic is analytic. It is not a failure of locality, sector survival or the algebra of fusion.

## 2. A change of heights

**Inputs.** Let $\mathcal C,\mathcal E$ be unitary fusion categories on the two diagonal corners of a finite unitary rigid 2-category with simple units and standard spherical traces as in [G5 §1, (D)](../alternating.md), including left and right partial traces. Let $\mathcal M\ne0$ be the off-diagonal category with actions $\mathcal E\mathcal M\mathcal C\subseteq\mathcal M$. Use a compatible unitary Morita context. In detail supply a unitary braided equivalence $G:Z(\mathcal C)\to Z(\mathcal E)$ and natural unitary crossings
$$
     \gamma_a^p:F_{\mathcal E}G(p)\,a\longrightarrow a\, F_{\mathcal C}p
                     \quad(a\in\mathcal M)
$$
natural also for central arrows and multiplicative in $p$. Suppress coherent structure isomorphisms and require
$$
 \gamma_{a X}^p=(1_a\otimes e_X^p)(\gamma_a^p\otimes1_X),\qquad
 \gamma_{c a}^p=(1_c\otimes\gamma_a^p)(e_c^{G(p)}\otimes1_a)
               \quad(X\in\mathcal C,\ c\in\mathcal E).               \tag{7}
$$
This formulation states the required finite data explicitly. For the regular context take both corners and the off-diagonal category equal to $\mathcal C$, and $\gamma=e$. No construction of these identifications from bare fusion integers is implicit.

For $d\in\mathcal E$, a word $X\in\mathcal C$, put
$$
 \mathcal L_d(X)=\bigoplus_{a\in\operatorname{Irr}\mathcal M}
                \operatorname{Hom}(d a,a X),\qquad
 M_p^d=\operatorname{Hom}_{\mathcal E}(d,F_{\mathcal E}G(p)).
$$
Use trace norm squared on each path vector and the [L3 §1](../tube-paths.md) multiplicity metric $\operatorname{Tr}_d(\phi^*\phi)/d_p$. Write $F=F_\mathcal C$, $F'=F_\mathcal E G$.

**Output F-B.** The formula
$$
  \Psi(f\otimes\phi)_a=
    \sqrt{d_a/\dim\mathcal C}\;(1_a\otimes f)
                \gamma_a^p(\phi\otimes1_a)
$$
identifies $\bigoplus_p\operatorname{Hom}(Fp,X)\otimes M_p^d$ unitarily with $\mathcal L_d(X)$. It intertwines words, recuts and the common periodic Hamiltonians of L3, with the same simple puncture actions in $\mathcal C$. The height matrices have exactly the formulas of C1 and S-A with $\eta,\phi$ now in the indicated $\mathcal E$ morphism spaces and $F'$ on the multiplicity leg.

**⟨1⟩1.** $\sum_{a\in\operatorname{Irr}\mathcal M}d_a^2=\dim\mathcal C=\dim\mathcal E$.

**Proof.** Fix simple $a$ of $\mathcal M$. For each simple $b$ there the sum $\sum_{X\in\operatorname{Irr}\mathcal C} [a X:b]d_X$ equals $d_a d_b$ by reciprocity, decomposing $\bar a b$. Multiply by $d_b$, sum over $b$ and use $\sum_b [aX:b]d_b=d_a d_X$. Cancel $d_a$. Repeat on the left action.

**⟨1⟩2.** For $x:Fq\to Fp$, the averaged morphism
$$
   T=(\dim\mathcal C)^{-1}
          \sum_a d_a\,\operatorname{ptr}^R_a
              \big(\gamma_a^{p*}(1_a\otimes x)\gamma_a^q\big)
$$
equals $\delta_{pq}\operatorname{Tr}(x)1_{F'p}/d_p$, with the trace term used only when $p=q$.

> **⟨2⟩1.** $T$ intertwines the half-braidings of $G(q)$ and $G(p)$.
>
> **Proof.** Put $Q_a=\gamma_a^{p*}(1_a\otimes x)\gamma_a^q$. For $c\in\mathcal E$, (7) gives
> $$
>     e_c^{G(p)*}(1_c\otimes T)e_c^{G(q)}
>        =(\dim\mathcal C)^{-1}\sum_a d_a\,\operatorname{ptr}^R_a Q_{c a}.
> $$
> Resolve $ca$ by isometries $\delta:b\to ca$. By naturality $Q_{c a}$ is the sum of $(1\otimes\delta)Q_b(1\otimes\delta^*)$. Bend $\delta$ to the maps $\epsilon=\sqrt{d_c/d_b}\,(\delta^*\otimes1_{\bar a})(1_c\otimes\bar R_a):c\to b\bar a$ for simple $c$, where $\bar R_a$ here is the cup $1\to a\bar a$. These are orthonormal by tracing and complete by rigidity. Thus the sum of partial traces is $\sum_b d_b\,\operatorname{ptr}^R_b(Q_b)\otimes1_c$. This is precisely the mirror fusion-trace calculation of [L3 §3, averaging lemma](../tube-paths.md), using the isometries for the left action in place of one-category isometries. The trace and completeness calculation uses $\bar a a$ and $b\bar a$ in their respective corners, which are present by the hypotheses. Extend over direct sums of $c$.
>
> **⟨2⟩QED.** The central simples are inequivalent under $G$, so use Schur's lemma. For $p=q$ the trace of each term before weighting is $d_a\operatorname{Tr}(x)$ by cyclicity. Step 1 and $d_{F'p}=d_p$ give the scalar.

**⟨1⟩3.** $\Psi$ is unitary.

**Proof.** Step 2 applied to $f^*f'$ gives the isometry by closing the $a$ leg as in L3 item 1. For surjectivity take the dimension inequality at each simple $d,X$, multiply by $d_d d_X$ and sum. In the codomain the sum is $\sum_{a,d}d_d\,d_{\bar a d a}=(\dim\mathcal C)^2$ by step 1. In the domain the sum is $\sum_p d_{F'p}d_{Fp}=(\dim\mathcal C)^2$ by ENO Proposition 8.12. All weights are positive. Apply additivity.

**⟨1⟩4.** Word and cut actions intertwine.

**Proof.** Postcomposition is immediate. For $X Y'$ and cut move of $X$, use the formula of L3 item 3 summing over $a,b$ simple in $\mathcal M$ with $\delta:b\to a X$. The right-action fusion trace is the L3 §3 first lemma. Its bijection between simple resolutions uses bending of $\delta$ to $a\to b\bar X$ and the same trace factors $d_a/d_b$, valid in these corners. The first identity of (7) moves the crossing through $X$. Naturality at $\delta$ and the fusion trace then leave the original A1 bend on $f$ and identity on $\phi$ as in L3 item 3. Thus all translates including the seam agree.

**⟨1⟩QED.** In (1) of C1 replace $e_a^p$ by $\gamma_a^p$, and take $\eta:1_\mathcal E\to F'p$. Multiplicativity in $p$ gives the same contraction on the incoming $\phi$, now with $F'v^*$ in (2) and (4) of C1. Step 3 for the word $X\bar X$ proves surjectivity of the bent expansion of C1 step 3. Its norm estimate uses a complementary word containing all simples of $\mathcal C$ and the same unit-puncture input, hence is unchanged. For internal placements use (7) with the prefix. This also gives S-A (1).

## 3. Transferring the physical conclusion

**Inputs.** Use D1–D5 on $\mathcal C$ and the finite data of F-B. Close the same local words on the $\mathcal M$ heights. The unit seam and its other seams now belong to $\mathcal E$.

**Output F-C.** The same estimates and the same charged comparison give the physical closed height extension for this choice of heights, its actual time, and the fusion category $\mathcal E$ by D4–D5. Its single-interval index over the represented neutral net is $\dim\mathcal C$. The neutral net and its labelled centre are unchanged.

**⟨1⟩1.** The local and spectral hypotheses of C2–C3 and P4 hold.

**Proof.** F-B gives the finite sum of old puncture energies with fixed new multiplicities and the same operator-norm comparisons for the new height fields. The unit multiplicity of the unit is still one. The proof of C2 uses exactly this expansion and the old endpoint representatives. Disjoint segments act independently conditional on endpoint heights in $\mathcal M$. The four-cut commutant of P4 uses the same fixed-endpoint path tensor decomposition with the new set of heights. The site fusion on these heights is one fixed finite matrix. Thus the heat growth and dimension bounds carry over, as do the local stress implementers and actual time.

**⟨1⟩2.** The represented inclusion has the stated index and the field multiplication gives the algebra of $F'$.

**Proof.** Use D1 step 4 and D3 steps 1–2 for the new multiplicities. Their total dimension is $\dim\mathcal E$ by dominance and induction in $\mathcal E$, using $G$ to enumerate its central labels. The charged-field calculation D4 uses only (2) and (4) of C1 and the unit-column isometries, all now supplied by F-B. It gives the tensor product on $\operatorname{Hom}_{\mathcal E}(F'X,1_\mathcal E)$.

**⟨1⟩QED.** Apply D5 in the $\mathcal E$ corner, using the given braided $G$ and F-B step 1. The neutral construction never changed. This transports a solution across a supplied finite Morita context. It does not construct an independent word Hamiltonian on a prescribed site of $\mathcal E$ or identify a conformal boundary condition on an open strip.
