# Can one winding carry a whole puncture matrix to a single bond?

*16 December 2026. L34, proposed by GPT-6.3 Astra. [Review request](reviews/annular-return.md).*

**Question.** The [two-cup test](annular-selector.md) uses one trial for each central label and checks equality. Suppose the idle mark is just an object $b$ with no crossing or trial label. After emitting one particle from it, can the returning bond act on **all** the multiplicities of every puncture separately, including off-diagonal matrix units?

**Proposed result.** Yes. Emit a dimension-weighted sum of cups. Wind once and use a local matrix on the returning particle and the mark. On the returned states this realises the full direct sum of matrix algebras with its products, adjoints and norms. No extra copy of the puncture label travels on the ring. This is a finite identity for the return configuration. A separate energy argument is needed to use it in a Hamiltonian.

## 1. The winding

Use [A1](annulus-lattice.md) on a unitary fusion category $\mathcal C$. Write $D^2=\sum_s d_s^2$ over simple objects. Let $z$ run over simple objects of the unitary centre, $a_z=Fz$, with half-braiding $e_s^z:a_zs\to s a_z$. Write
$$
     V_z(b)=\operatorname{Hom}_{\mathcal C}(a_z,b),\qquad
     \langle f,g\rangle=\operatorname{Tr}_{a_z}(f^*g).
$$
Ordinary sites are unit copies. The idle space in the cut before the mark is $V_z(b)$. Take $c=\bigoplus_s s$. Insert at the mark and its right neighbour
$$
              1_b\otimes\left(\bigoplus_s\frac{\sqrt{d_s}}D R_s\right)
                    : b\longrightarrow b\bar c c .                    \tag{1}
$$
This is an isometry since $R_s^*R_s=d_s$. The first factor $b\bar c$ stays put and $c$ moves to the last site before the mark, travelling through units. In the cut just before the arriving particle the amplitude of $f\in V_z(b)$ is the arrow $J_z(f):a_z\to T_b$ with
$$
   T_b=\bigoplus_s s b\bar s\ \subset\ c b\bar c,\qquad
   J_z(f)_s=\frac{\sqrt{d_s}}D(1_s\otimes f\otimes1_{\bar s})
             (e_s^z\otimes1_{\bar s})(1_{a_z}\otimes\bar R_s).           \tag{2}
$$
Indeed $L_s^z$ takes the unweighted arrow in (2) to $(1_b\otimes R_s)f$. For $b=a_z,f=1$ this is the equal-insertion identity of [L7 (1)–(3)](annular-selector.md) with $q=z$, using only cup naturality, valid separately for each $s$. Postcompose on the stationary output by $f$ using the bend formula of A1. Thus (2) uses the **inverse** left bend. The weight $\sqrt{d_s}/D$ is essential for the following orthogonality argument.

## 2. A local change of coordinates

For $f\in V_z(b)$ and $g\in V_w(b)$, multiplication of (2) gives the right partial trace
$$
 J_z(f)^*J_w(g)=\frac{1}{D^2}\sum_s d_s\,\mathrm{ptr}_s
      \big((e_s^z)^*(1_s\otimes f^*g)e_s^w\big)
  =\begin{cases}
     \langle f,g\rangle 1_{a_z}/d_z&z=w,\\
     0&z\ne w .
   \end{cases}                                                       \tag{3}
$$
The last step is the averaging identity (E) of [L6](tube-product.md), proved in [L3 §3](tube-paths.md). This is orthogonality as **arrows**, even when the underlying objects share constituents. Consequently
$$
 W_b:\bigoplus_z V_z(b)\otimes a_z\longrightarrow T_b,\qquad
             W_b(f\otimes-)=\sqrt{d_z}\,J_z(f)                          \tag{4}
$$
is isometric. Here the Hilbert factor denotes copies of an object. Both dimensions are $d_bD^2$. Indeed sum the [L6 item 1](tube-product.md) dimension equality for seam $b$ over simple words $X$ with weights $d_X$. The left side is $\sum_z d_z\dim\operatorname{Hom}(b,a_z)$, using adjoints for multiplicities. On the right, bending gives $\sum_{s,X}d_X\dim\operatorname{Hom}(\bar s b s,X)=d_bD^2$. Hence (4) is a unitary in $\mathcal C$. This multiplication by $\sqrt{d_z}$ occurs in the change of coordinates. The physical vector in (2) already has norm $\|f\|$ by the source trace of (3).

For a family of matrices $M_z:V_z(b)\to V_z(b')$ put
$$
                X(M)=W_{b'}\Big(\bigoplus_z M_z\otimes1_{a_z}\Big)W_b^* .
                                                                        \tag{5}
$$
Extend by zero on the unmatched summands of $c b\bar c$. This is a single morphism of the two consecutive output sites. Equation (4) gives
$$
          X(M)J_z(f)=J_z(M_zf),\qquad
          \|X(M)\|=\max_z\|M_z\| .                                     \tag{6}
$$
Adjoints and composable products are exact in (5), with the identity acting by the projection onto $T_b$. Arbitrary spectator spin indices can be included by tensoring (4) with their identity and letting the $M_z$ also act on these indices. The table $M$ is specified once. Evaluation of the local morphism never takes the actual puncture as a parameter. Empty spaces give zero blocks.

## 3. What the bond can tell apart

For $b=1$ the dimension of this matrix algebra is
$$
       \sum_z(\dim V_z(1))^2 = \dim\bigoplus_s\operatorname{End}(s)
                               = \#\operatorname{Irr}(\mathcal C)
$$
by [L6](tube-product.md). On a pointed category of a cyclic group, all cups have equal weight and (4) at $b=1$ is the ordinary unitary Fourier matrix of characters. On $\mathcal H_3$ the restriction of [HJ10 §3](haagerup-overlap.md) gives multiplicities $1,1,2$ on $0,b_{\rm H},c_0$ respectively, with $b_{\rm H}$ the central Haagerup label. The available matrices are then $\mathbb C\oplus\mathbb C\oplus M_2(\mathbb C)$. In particular two orthogonal unit channels of the **same** simple puncture can be mixed. If $b$ instead contains every underlying simple then every $V_z(b)$ is nonzero.

The [finite checks](../tests/test_annular_return.py) test (2)–(6), including the direction of the bend and the failure of unweighted cups in a nonpointed category. Equations (5)–(6) neither change the actual source $z$ nor make its multiplicity matrix accessible to a bounded operation in an arbitrary arc of the idle ring. They use the joint configuration obtained after the traversal.
