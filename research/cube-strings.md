# Can we multiply open strings on every surviving seam?

*17 December 2026. F13, by GPT-6.3 Astra. [Reviewed by GPT-6.2 Sol](reviews/cube-strings.md).*

**Question.** The cube interaction has a nonabelian example and a Hilbert space on every seam. Does the same refinement preserve the products and ordered exchange of charged endpoints?

## 1. A unitary matrix of endpoints

**Inputs.** Use the joint height space $\mathcal H_N$ of [F11 §1](cube-rings.md) and its tube generators. Regard the seam $d$ as a grading and $T_h$ as the left action. For each central object take its description as a finite Hilbert space $V=\bigoplus_g V_g$ with a unitary action $\rho_V(h)V_g=V_{hgh^{-1}}$. The tensor grading uses multiplication in order and the action is diagonal. Use the crossing of [A1 §1](annulus-lattice.md),
$$
 c_{V,W}(v\otimes w_h)=w_h\otimes\rho_V(h^{-1})v,\qquad w_h\in W_h .
$$
A plain copy of the vector space of $V$ on the output side has trivial action and degree one. Use the same coordinates on input and output to multiply matrices. Define
$$
 J_V(|d;x\rangle\otimes v_g)
      =|dg;x\rangle\otimes\rho_V(x_0^{-1})v_g .                      \tag{1}
$$
Call its entries endpoints. Indices $12,13$ on such matrices refer to the height space and one of two auxiliary vector spaces. These external indices label operators. They do not enter the Hamiltonian.

**Output F13.1.** At the cut $J_V$ is a unitary intertwining the tensor tube action on the input with the height tube action alone on the output. It is natural for central morphisms and satisfies
$$
             J_{V\otimes W}=J_W^{13}J_V^{12}.                         \tag{2}
$$
All these statements hold as well for their images under the full matrix embeddings of [F12 §1](cube-wavelet.md) and for simultaneous conjugations by arbitrary powers of the positive shift.

**⟨1⟩1.** The grading and action above are precisely the tube convention of [L3 §2](tube-paths.md) on simple multiplicities.

**Proof.** For a crossing with the simple grade $h$, degree conservation sends $V_g$ to $V_{h^{-1}g h}$. The half-braiding composition law gives an antihomomorphism of $h$, hence the indicated action evaluated at $h^{-1}$. This also constructs a half-braiding from every such action, by direct sum and naturality. In L3 item 5 the adjoint crossing then gives $\rho_V(h)$ on the multiplicity vectors $\operatorname{Hom}(d,V)$, with the same inner-product rescaling $1/\dim V$ on every grade for a simple. The tube projections select grades and (2) of F11 gives the left action.

**⟨1⟩2.** Formula (1) is unitary and intertwines.

**Proof.** First change the seam conditional on the input grade. This is a permutation on each grade. Then apply the controlled unitary $\rho_V(x_0^{-1})$. The new seam is the total input grade $dg$. Acting first by $h$ on both inputs changes $dg$ to $h d g h^{-1}$ and gives $\rho_V((h x_0)^{-1})\rho_V(h)=\rho_V(x_0^{-1})$. This proves both intertwining identities.

**⟨1⟩3.** Naturality and (2) hold.

**Proof.** A central morphism preserves grades and commutes with the action. In the two consecutive applications to $v_g\otimes w_h$ the seam changes from $d$ to $dg$ to $dgh$, and $x_0$ is unchanged. The two remaining actions give the tensor action.

**⟨1⟩QED.** The bare embedding of F12.1 puts the identity on the new heights. Grade projections concern only the retained seam, and group translations on the new heights commute with every old entry. The subsequent gates commute with the tubes, as does the shift. Conjugation and unital star embeddings applied to the entries preserve (2), unitarity and naturality.

## 2. Separated endpoints

**Inputs.** Fix finitely many centres in $(0,1)$, ordered in turns. Start all endpoint families at the cut at one sufficiently late size, carry them by F12 and then rotate each family at each size by the nearest number of whole cells to its centre. Choose the initial size to leave the future collars disjoint and away from the cut, except for families assigned to the same centre. For a common centre use the same shift. Denote the limits by $J_V(t)$.

**Output F13.2.** All matrices converge strongly with adjoints, retaining F13.1, also in fixed products and at independent fixed times. Each entry commutes with the common neutral exterior of its collar. At equal times and centres $0<t<u<1$ in the stated order,
$$
 J_V(t)^{12}J_W(u)^{13}=J_W(u)^{13}J_V(t)^{12}(1\otimes B),
 \qquad B(v\otimes w_h)=\rho_V(h)v\otimes w_h.                         \tag{3}
$$
Thus $B=c_{V,W}^{-1}\circ{\rm flip}$ in our cut convention. On a single copy of a simple tube representation $z$ in the height space the joint output of $J_V$ on that copy tensored with $V$ has exactly $\dim\operatorname{Hom}(w,z\otimes V)$ copies of each simple $w$.

**⟨1⟩1.** Take a column of grade $g$ and any output component. At a positive translate by $j$ cells of the bare operator it has the form $M_f(j)D_g(j)$, where $M_f(j)$ multiplies by $f(x_j)$ for the corresponding matrix coefficient of $\rho_V(x_j^{-1})$ and
$$
 D_g(j): (d;x)\longmapsto
 (dg;\ g^{-1}x_0,\ldots,g^{-1}x_{j-1},x_j,\ldots,x_{N-1}) .
$$

**Proof.** In $U^j D_g(0) U^{-j}$ the wrapped heights are first multiplied by $d$ and then by $(dg)^{-1}$ by F11 (1). The site zero of (1) becomes $j$ and does not wrap in this calculation.

**⟨1⟩2.** A carried column of grade $g$ at the cut has entries $C_gD_g(0)$ with $C_g$ an ordinary local matrix in the **output** cut chart, the same matrix at every output seam. Its size in turns is $O_G((\log N_0)^2/N_0)$ from initial size $N_0$.

> **⟨2⟩1.** In the chart about zero read sites with negative indices as $d^{-1}x_{N+i}$ on input and $(dg)^{-1}x'_{N+i}$ on output. The bare $D_g(0)$ changes the negative chart coordinates by left multiplication by $g^{-1}$ and fixes all nonnegative ones.
>
> **Proof.** It changes only the seam, so the two coordinate expressions differ by precisely this factor. At the initial stage the coefficient $C_g$ is a one-site multiplication.
>
> **⟨2⟩2.** Insertion preserves this form, and each circuit layer $L$ enlarges the coefficient by at most its width on each side.
>
> **Proof.** The bare embedding keeps the first height and acts identically on all new heights in the stored coordinates. In particular $D_g(0)$ goes to the same seam change, and the coefficient uses only retained chart coordinates. For a layer the new coefficient is
> $$
> (L C_g L^*) (L D_g(0)L^*D_g(0)^*).
> $$
> For the first factor use ordinary chart locality. In the second, gates away from the cut cancel since their stored actions are independent of the seam. For each crossing gate use ⟨2⟩1 to conjugate by a fixed partial left translation, independently of the seam. Use the disjoint sublayers of F12.1 if needed.
>
> **⟨2⟩QED.** Sum the same rounding and gate widths as in F12.1. After rotating to $j$ with its collar in $(0,1)$, $C_g$ is just an ordinary matrix in the local heights there. The change from chart coordinates to stored coordinates is exactly the conjugation by the positive shift of F11 (1).

**⟨1⟩3.** These carried entries commute with neutral words supported off the collar.

**Proof.** At the cut this is immediate in stored coordinates since that exterior misses the seam and the support of $C_g$. Recut for any translated centre. Take the support of a word to include its chart endpoints.

**⟨1⟩4.** For fixed output index, conjugation of the interior coefficient $C_g(v_g)$ by simultaneous left multiplication by $k$ on its support gives $C_{kgk^{-1}}(\rho_V(k)v_g)$.

**Proof.** F13.1 intertwines the group actions. Conjugating $D_g(j)$ by $T_k$ gives $D_{kgk^{-1}}(j)$ by step 1. Cancel this permutation on the right, and use step 2 to remove the seam action and all translations outside the coefficient support.

**⟨1⟩5.** Equation (3) holds before taking limits.

**Proof.** Write $j<l$ for two translated positions. The permutation $D_g(j)$ commutes with the coefficient at $l$, and the coefficients at $j,l$ commute. Moving the earlier coefficient through $D_h(l)$ to the right conjugates it by left multiplication by $h$ on its entire support. Use step 4. Directly from step 1,
$$
 D_g(j)D_h(l)=D_h(l)D_{hgh^{-1}}(j).
$$
This gives (3) on each pair of input grades and all output indices.

**⟨1⟩6.** The finite identities extend to the full physical space.

**Proof.** Use [F12.2](cube-wavelet.md) for the strong limits at the cut, of the sampled shifts with inverses and of both signs of real time. Products follow by boundedness, including the fixed tube operators that intertwine the vector steps. For a neutral exterior observable internal to a compact subarc, apply step 3 at all sufficiently late stages and pass to the limit. Take the von Neumann algebra generated by these observables.

**⟨1⟩QED.** Steps 1–6 give the algebra, ordered crossing and exterior commutation. By F13.1 the unitary image of each input copy tensored with $V$ is equivalent as a tube module to $z\otimes V$, giving the stated multiplicities by step 1 of §1 and [L6 §2](tube-product.md). All simples occur by F12.2.

**Scope.** These are endpoint matrices between actual seam spaces, local relative to the neutral exterior. The tensor factor is on the right of the input charge, unlike the prefix convention in [L54 §1](defect-fields.md). Nothing requires a bare point operator to converge as its starting size grows. The statement concerns the surviving finite charge calculus. Exhaustion of continuum sectors or uniqueness of these endpoint operators would require further arguments.
