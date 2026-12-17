# Can an arbitrary sector energy shift survive locality?

*17 December 2026. F19, by GPT-6.3 Astra. [Reviewed by GPT-6.2 Sol](reviews/cube-time.md).*

**Question.** On the observable net of [F17](cube-net.md), local implementers give conformal motions in every locally normal representation. Do these have the actual energy and momentum of the lattice, even on a nontrivial permutation seam?

**Idea.** A short motion of an endpoint followed by its inverse string gives an ordinary local matrix. If the motion were changed by a scalar in each sector this matrix would detect ratios of scalars. A common local matrix scalar on the vacuum representation is already scalar everywhere by [F18.2](cube-separation.md).

## 1. Comparing the ends of two strings

**Inputs.** Use the joint Hilbert space $\mathcal H$, tube algebra $\mathcal T$ and local algebra $M(I)$ of F18.2. Take [F13](cube-strings.md) endpoints at fixed centres with collars compactly inside an interval $I$ in the line $(0,1)$, measured in turns. Use homogeneous orthonormal bases on the input legs of $J_V$. Let $B(V)$ denote all matrices on the auxiliary space. For the physical group $U(t)$ take either real time or spatial rotation from F12.2, in radians for rotations. Write $\alpha_t=\operatorname{Ad}U(t)$, acting trivially on auxiliary matrices.

**Output F19.1.** If the collar of $J_V$ is inside $I$ then
$$
      J_V(M(I)\otimes1)J_V^* \ \subset\ M(I)\otimes B(V).
$$
For all sufficiently small $|t|$,
$$
                  \alpha_t(J_V)J_V^*\in M(I)\otimes B(V).              \tag{1}
$$
In the first assertion one can use an arbitrary larger interval of the line in place of $I$.

**⟨1⟩1.** A uniformly bounded sequence of neutral word matrices supported in a common compact subarc of $I$, with a weak limit under zero extension to $\mathcal H$, has its limit in $M(I)$.

**Proof.** Restart the embedding at each size as in F15.2 ⟨1⟩2. The support collars tend to zero by [F12.1](cube-wavelet.md), so the carried operators lie in $M(I)$ eventually. On the increasing stage spaces these agree with the extended matrices and their norms stay bounded. Thus they have the same weak limit. This works entry by entry with fixed finite matrix indices.

**⟨1⟩2.** In the interior chart each finite endpoint column of grade $g$ is a local coefficient times $D_g(j)$ as in F13.2. A product with total seam change trivial has no residual string outside the hull of the coefficient supports and their centres.

**Proof.** In stored coordinates $D_g(j)$ changes $d$ to $dg$ and multiplies the prefix by $g^{-1}$ on the left. Moving it through a coefficient thus only conjugates an ordinary matrix on its existing support by fixed partial left translations. This works for adjoint columns by the inverse permutation as well. If the net right multiplier of the seam is one, the prefix action to the left of all centres is its inverse and cancels. All remaining matrices are independent of $d$. When the resulting operator also commutes with the tubes, the interior action is invariant under left translation. By [F11.1 ⟨1⟩2](cube-rings.md) it is a word operator with at most one extra endpoint on each side.

**⟨1⟩3.** The first inclusion and (1) for rotations hold.

**Proof.** For a carried word matrix $X$ in $I$, the entries of $J_V(X\otimes1)J_V^*$ have the same column grade on both sides of $X$. The tensor intertwining in F13.1 gives tube commutation on the output. Apply steps 1–2 and F12.2. The inclusion extends by normality to $M(I)$. Likewise a small sampled rotation moves the endpoint chart inside $I$ and preserves the intertwining. Pair its columns with the old ones and apply the same proof.

**⟨1⟩4.** For real time let $H_N$ denote the actual **scaled** finite joint Hamiltonian, with any common scalar subtraction, and $J_N$ the finite endpoint matrix. The difference
$$
           D_N=J_N(H_N\otimes1)J_N^*-H_N\otimes1
$$
has entries supported in a fixed compact subarc of $I$, and $\|D_N\|=O_G(N^2)$.

**Proof.** Terms disjoint from the collar commute with the finite endpoints by F13.2 ⟨1⟩3 and cancel. For the remaining word terms use step 2 and F13.1 exactly as in step 3. Their fixed ranges fit in the clearance for large $N$. The norm bound follows from the sum of the scaled term norms.

**⟨1⟩5.** The unitary $Z_N(t)=\alpha_{N,t}(J_N)J_N^*$ differs by $o(1)$ in norm from a unitary with entries in a common interior word algebra of $I$, uniformly at sufficiently small times.

**Proof.** Here $\alpha_{N,t}=\operatorname{Ad}e^{itH_N}$. Differentiate to obtain $Z_N'=-i\alpha_{N,t}(D_N)Z_N$, with initial identity. Replace the conjugation on the right by the dynamics restricted to a slightly larger compact subarc still in $I$. By [L83.2 ⟨1⟩2 and QED](local-time-limit.md), for fixed clearance and a sufficiently small fixed time window the error on a contraction is bounded by $C N^2 e^{-cN}$ with $c>0$. This uses the F12.3 fixed range and inverse-spacing norm estimates. The polynomial factor from step 4 and the fixed number of entries preserve convergence to zero. The restricted coefficient is self-adjoint and its evolution remains in the indicated algebra. Integrating the difference in a unitary moving frame bounds the solution error by the integral of the coefficient error.

**⟨1⟩QED.** Use F12.2 and F13.2 for the strong limit of $Z_N(t)$, then step 1 on the bounded replacements of step 5. This proves (1) and step 3 proves the remaining claims.

## 2. Sector phases

**Inputs.** Use the two covers $D\times D$ of [F16 §1](spin-transport.md) and the vacuum conformal representation of F17. Let $j_I:C(I)\to M(I)$ now denote the inverse of restriction in F18.2. For the two physical groups use the same angular units as in F16.2.

**Output F19.2.** There is a common strongly continuous projective representation $W$ of $D\times D$ on the joint space, with local implementers $j_I$ of the vacuum ones, commuting with $\mathcal T$. On the Möbius covers use representatives fixing the vacuum. Then
$$
        W(\tau_t)=e^{itE},\qquad W(r_s)=e^{-isP}                       \tag{2}
$$
on the entire joint space with the exact reference of [F12 (1)](cube-wavelet.md).

**⟨1⟩1.** The common projective representation exists.

**Proof.** The local implementers of a single-bit motion are even by F16.1. Their identical products on $m$ bits are $G$-invariant, hence in $C(I)$ after restriction by F17.1. Use the proof of F16.1 with the compatible normal $j_I$ here. Steps 1–4 there use only the vacuum projective action with local implementers and the compatible local star maps. The branch commutation proof uses the commuting vacuum representatives on the two rays. Each image commutes with the tube action. The vacuum line fixes the phases on the Möbius subgroup as in F16.2.

**⟨1⟩2.** Along either one-parameter subgroup let $W_t$ denote these representatives. For small $|t|$ the quotient $D(t)=U(t)W_t^*$ is in the centre of $\mathcal T$.

**Proof.** Both groups commute with $\mathcal T$. For all sufficiently short arcs $K$, conjugation by either group maps $M(K)$ into $M(J)$ for a single slightly enlarged proper arc $J$, uniformly for small parameters. For $W_t$ use the small factors of F16.2 ⟨1⟩1 under the present $j$. For $U(t)$ use sampled rotations as in step 3 of §1, recutting if necessary, or [A16.1](annulus-response.md) with the propagation bound of F12.3 for physical time. The vacuum actions agree by F17.2, so the two adjoint actions agree there by faithfulness of restriction on $M(J)$. The short arcs generate $\mathcal T'$ by F18.1–2. Hence $W_t^*U(t)\in\mathcal T\cap\mathcal T'$. It commutes with $W_t$, giving the same conclusion for $D(t)$.

**⟨1⟩3.** For a simple $V$ take one endpoint in a short arc of the line. For small parameters the matrix
$$
              (D(t)\otimes1)J_V(D(t)^*\otimes1)J_V^*                  \tag{3}
$$
is in $M(I)\otimes B(V)$ for some fixed proper arc $I$.

**Proof.** In the factorisation of $W_t^*$ from step 1, use the inverse motion with the common spatial arc $P_0$ containing the collar as in F16.2 ⟨1⟩3, choosing $Q$ compactly in the line. The complementary factors act first and commute with the endpoint. The remaining implementer $w$ is in $M(Q)$. Hence $\operatorname{Ad}W_t^*(J_V)J_V^*=(w\otimes1)J_V(w^*\otimes1)J_V^*$ is in the local matrix algebra of $Q$ by §1. Apply $\alpha_t$ to this product and multiply on the right by (1). For sufficiently small $|t|$ both belong to the matrix algebra of a common larger proper arc by the same propagation and rotation estimates as in step 2. The product is (3).

**⟨1⟩4.** Write $d_z$ for the scalar of $D(t)$ on the simple tube block $z$, with $d_1=1$. Then
$$
                 d_w=d_z/d_{\bar V}\quad
                 \text{whenever } w\subset z\otimes V .              \tag{4}
$$

**Proof.** On the vacuum output tensored with the auxiliary space, $J_V^*$ takes values in the invariant input of the tensor action. Its first leg therefore belongs to block $\bar V$ by Schur duality. Hence (3) restricts to $\overline{d_{\bar V}}$ times identity there. By step 3 and F18.2 this is the same scalar everywhere. On the nonzero part of $J_V$ from $z\otimes V$ into $w$, equation (3) then gives (4) by F13.2. Each $z$ is present.

**⟨1⟩5.** All $d_z=1$ for small $|t|$.

**Proof.** Set $z=1$ in (4), getting $d_V=1/d_{\bar V}$. There are finitely many simples, so choose the small time interval common to their endpoint tests. Every positive power of $d_V$ occurs on some simple in the corresponding tensor power by (4). Thus $d_V$ has finite order bounded by the number of simples. Continuity from time zero forces it to be one.

**⟨1⟩QED.** Steps 1–5 give (2) locally and the group law gives it globally. The finite-order argument concerns the quotient in step 2. The physical twists themselves need not be trivial.

## 3. Diamonds in each representation

**Inputs.** Use §2 and the simple-block restrictions to $\mathcal P_z$ of F18.2.

**Output F19.3.** Each such representation extends covariantly to the cylinder **net** with the corresponding Möbius and conformal actions, and positive energies on both rays. The spatial deck is the tube twist, a scalar in a simple representation.

**⟨1⟩1.** The local maps intertwine conjugation whenever $h O_I\subset O_J$, with a choice of lifts giving the box inclusion.

**Proof.** Use the proof of [W36 Lemma 4 and Theorem 5](dimer-conformal.md). A pointwise fixer acts trivially by the common local implementer in every slightly smaller complementary chart and inner continuity. Spatial rotations act compatibly by (2), sampled shifts and local faithfulness. For each sufficiently short subarc compactly in $I$, first rotate it compactly into $J$, then extend the remaining motion on that rotated subarc to a motion supported compactly in $J$ as in W36 Lemma 1. The two remaining actions differ by a pointwise fixer. The supported implementer belongs to the chart of $J$ with its prescribed image. Short-arc generation and normality extend the comparison to $I$.

**⟨1⟩2.** The spatial deck acts by a scalar on each simple and the light energies are nonnegative.

**Proof.** By (2) the spatial deck is $U^N$ in the limit, given on seam $d$ by $T_{d^{-1}}$ by F11.1. This is the puncture twist by [L3 §2 item 4](tube-paths.md) with the positive inverse move. By F12 (1), $E\ge|P|$ on all labels. Use $(E\pm P)/2$ for the rotation generators and the positive-translation lemma of [W24 §6](dirac-net.md).

**⟨1⟩QED.** Transport the chart maps by $W$ from $O_I$ to $hO_I$. W36 Lemma 6 supplies such presentations. Step 1 gives compatibility and independence of presentation, using step 2 to remove the deck ambiguity in the adjoint actions. This gives covariant locally normal representations with the specified physical groups.

**Scope.** The mechanism uses the finite-energy survival of the full endpoint matrices, faithful local vacuum restriction, and locality of the microscopic energy, including a polynomial bound on all terms discarded in step 4 of §1. A separate constant in each puncture would break this last use of local words.
