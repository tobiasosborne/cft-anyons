# Do the carried endpoints give transportable charges?

*17 December 2026. F21, by GPT-6.3 Astra. [Reviewed by Opus 5.5](reviews/cube-charges.md).*

**Question.** Can the actual endpoint matrices supply a full braided family of localised representations without choosing continuum fields for the individual simple objects?

## 1. Localising a row

**Inputs.** Use the observable line of [F18](cube-separation.md), with one point removed. Its quasilocal algebra is the norm closure of the directed union of the interval von Neumann algebras. Use the faithful common representation $M(I)$ from F18.2 to calculate products. For $V\ne0$ in $\mathcal D=Z(\mathrm{Vec}_G)$ use its graded Hilbert space with action $\rho_V$ as in [F13 §1](cube-strings.md). Take an endpoint $J_V$ with its collar inside a bounded interval $I$. In $M(I)$ choose $n=\dim V$ isometries $s_i$ with $s_i^*s_j=\delta_{ij}1$ and $\sum_i s_i s_i^*=1$, possible by [F20.1](spin-index.md). Use an orthonormal basis for the plain output index. Put
$$
 D_V=(s_1,\ldots,s_n)J_V:\mathcal H\otimes V\longrightarrow\mathcal H,
 \qquad \psi_V(v)\xi=D_V(\xi\otimes v),\qquad
 \lambda_V(x)=D_V(x\otimes1)D_V^*.                                     \tag{1}
$$
This is a way of absorbing the output indices into the local algebra after taking the limit. The lattice Hilbert spaces are unchanged.

**Output F21.1.** Each $\lambda_V$ is a transportable locally normal unital endomorphism, localised in $I$. On the vacuum space it is equivalent to
$$
              \bigoplus_z \mathcal P_z\otimes
              \operatorname{Hom}_{\mathcal D}(1,V_z\otimes V)           \tag{2}
$$
with the representations of F18.2 acting on the first factors. In particular a simple $V$ gives the **dual puncture**.

**⟨1⟩1.** $D_V$ is a unitary intertwining the tensor tube action with the original tube action. Its entries commute with neutral operations in the exterior.

**Proof.** This is F13.1–2 and the isometry identities on the plain output. Each $s_i$ is neutral and local. For the tensor unit take both $J$ and the single isometry to be one.

**⟨1⟩2.** Formula (1) maps each larger bounded interval into itself by a normal unital homomorphism, and is the identity in the exterior of $I$.

**Proof.** Apply [F19.1](cube-time.md) and step 1 on every interval containing $I$. These formulas agree under inclusion. Extend by norm continuity and directedness. Step 1 gives the exterior action.

**⟨1⟩3.** For any two choices $D_V,D'_V$, the operator $D'_V D_V^*$ belongs to the common algebra of a bounded interval containing both localisations. More generally the same holds for
$$
                D'(1\otimes f)D^*,                                    \tag{3}
$$
where $D,D'$ are finite successive rows applied to adjacent input legs, possibly with different labels, and $f$ is a central morphism between their respective ordered tensor inputs. In a successive row take the **first** input leg first, then the second and so on.

> **⟨2⟩1.** First take neutral coefficients $s_i$ replaced by bounded polynomials in carried interior word operations, without requiring the isometry relations.
>
> **Proof.** Evaluate (3) at sufficiently late sizes with these coefficients and the finite endpoint matrices of F13, transporting each family from its own starting size. Every row still intertwines the tube actions, so the resulting matrix commutes with the tubes. On homogeneous columns a successive row changes the seam by the product of the grades in input order. Since $f$ preserves the total grade, the two strings in each summand of (3) cancel outside the hull by F19.1 ⟨1⟩2. In particular there is no seam dependence left in the interior chart. This is a common word operation by F11.1 ⟨1⟩2, using spare endpoints in a slightly larger bounded interval. By F12.2, F13.2 and F19.1 ⟨1⟩1 it has the claimed limiting membership.
>
> **⟨2⟩2.** The conclusion holds for the actual coefficients.
>
> **Proof.** The carried interior word operations generate $M(I)$ in weak closure. Use bounded strong-star approximation by their star algebra by Kaplansky density. Apply ⟨2⟩1 to each fixed finite collection of approximants, then use strong continuity of bounded products and weak closure. One may keep the slightly larger interval fixed throughout.
>
> **⟨2⟩QED.** The slightly larger interval is still bounded on the line. In particular a change of endpoint or row gives (3) with $f=1$.

**⟨1⟩4.** Restriction to the vacuum yields (2).

**Proof.** By step 1 the inverse row maps the invariant grade-one space unitarily onto the corresponding subspace of the tensor action. Its decomposition is (2) by F18.2 and the ordinary invariant tensor inner product. On it $\lambda_V(x)$ is carried to $x\otimes1$. For a simple $V$ the invariant line occurs exactly in $\bar V\otimes V$.

**⟨1⟩QED.** The unitary of step 3 intertwines the two endomorphisms by cancellation. One can choose a fresh endpoint and row in any prescribed bounded interval, giving transportability. Steps 2 and 4 give the other assertions.

## 2. Composition and exchange

**Inputs.** Use F21.1. Take bounded vacuum intertwiners of the line endomorphisms. Their tensor product is $R\lambda_V(S)$ for arrows $R,S$ when the first source is $\lambda_V$, as in [W66 §1](flux-exchange.md). Take the exchange convention for which the statistics arrow is identity at separated localisations with the **first endomorphism on the right**. Use the crossing of F13.1, $c_{V,W}(v_g\otimes w_h)=w_h\otimes\rho_V(h^{-1})v_g$.

**Output F21.2.** The functor $V\mapsto\lambda_V$, with formal zero adjoined, is complex-linear, unitary, fully faithful and braided. Its essential image has simple dimensions $\dim V$ and exchange twists equal to the full spatial turns on its represented punctures.

**⟨1⟩1.** For $f:V\to W$ put $\lambda(f)=D_W(1\otimes f)D_V^*$ and restrict to the vacuum. This gives all the arrows, preserving their products and adjoints.

**Proof.** F21.1 step 3 gives common local membership. The identities follow by cancelling unitaries. Faithfulness follows from F18.2 local faithfulness since the joint expression is injective in $f$. By (2) and F18.2 the dimension of the vacuum intertwiner space is the sum over simples of the products of their multiplicities in $V,W$, the dimension of the source Hom space. A bounded intertwiner lies in a bounded interval containing both localisations by line duality since the actions on the exterior are identical.

**⟨1⟩2.** Use the following unitary from $\lambda_{V\otimes W}$ to $\lambda_V\lambda_W$:
$$
 U_{V,W}=P_{V,W}D_{V\otimes W}^*,\qquad
 P_{V,W}=D_V(D_W\otimes1_V)(1\otimes c_{V,W}).                       \tag{4}
$$
It is local in a bounded interval and natural in both variables.

**Proof.** F21.1 step 3 applies since the crossing is a central morphism and the order after crossing is $W,V$. Applying the two rows to $x$ on the first leg gives precisely $\lambda_V\lambda_W(x)$. For naturality insert $D_{V'}(1\otimes f)D_V^*$ and $\lambda_V(D_{W'}(1\otimes k)D_W^*)$ on the left of (4). Cancelling adjacent rows leaves $(k\otimes f)c_{V,W}=c_{V',W'}(f\otimes k)$ on the input legs.

**⟨1⟩3.** The tensorators are coherent, including under changes of row.

**Proof.** For three inputs, composing the tensorators on either side first cancels the intermediate row with its adjoint. The two remaining rows take the legs in reverse order. Their input maps from $V,W,Z$ to $Z,W,V$ are
$$
 (1_Z\otimes c_{V,W})c_{V\otimes W,Z},
 \qquad (c_{W,Z}\otimes1_V)c_{V,W\otimes Z}.
$$
They agree by the two hexagons and the braid relation. Unit arrows are identities. For changes of rows the same cancellation as in step 2 with identity input maps gives coherence with the transporters $D'_V D_V^*$. Use the adjoints of (4) if tensorators are directed from products to the assigned image.

**⟨1⟩4.** The exchange on the source is exactly $c_{V,W}$.

**Proof.** By step 3 we may compare rows taken at separated centres with a common sufficiently late start. Put $V$ to the right of $W$. Their neutral row coefficients commute with one another and with the other endpoint by F13.2. Inverting the order in F13 (3) gives
$$
 \psi_V(v_g)\psi_W(w_h)=
      \psi_W(\rho_W(g^{-1})w_h)\psi_V(v_g).
$$
On input $v_g\otimes w_h$, $P_{V,W}$ thus gives
$$
 \psi_V(\rho_V(h^{-1})v_g)\psi_W(w_h)=
 \psi_W(\rho_W(h^{-1}g^{-1}h)w_h)\psi_V(\rho_V(h^{-1})v_g).
$$
The right side is $P_{W,V}(1\otimes c_{V,W})$ on that input. Consequently the identity statistics arrow at these localisations, expressed using (4), is exactly $\lambda(c_{V,W})$. In particular the two localised endomorphisms commute. Naturality with the transporters gives the general identity.

**⟨1⟩5.** The simple dimensions and twists are as claimed.

**Proof.** The standard graded Hilbert dual has inverse grades and conjugate action. Its two usual sums of basis vectors with their duals are invariant and solve the conjugate equations with squared norms $\dim V$. The fully faithful unitary tensor functor transports them. For a simple the dual is simple, so these balanced solutions are standard, as in W66 §2. In a homogeneous orthonormal basis, taking the unnormalised right partial trace of $c_{V,V}$ on $v_g$ gives $\rho_V(g^{-1})v_g$. Indeed only the basis vectors of grade $g$ can pair with $\rho_V(h^{-1})v_g$ at trace grade $h$. This scalar twist on a simple $V$ is also the twist of the dual simple, since on inverse grade the conjugate action of $g$ has the same scalar. By [F19.3](cube-time.md) this is the physical positive full turn on (2).

**⟨1⟩QED.** Steps 1–3 give the full unitary tensor assignment and steps 4–5 identify its statistics. The choice of order is essential. The representation on a named puncture and the object naming a covariant row are dual to one another.

**Scope.** The isometries $s_i$ are in the limiting local algebra. Only the finite matrices $J_V$ and the common word operations are required on the lattice. This argument gives a full subcategory and does not by itself preclude further sectors.
