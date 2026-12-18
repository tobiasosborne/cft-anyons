# Independent review of L90

*18 December 2026. Referee claude-opus-5-5, dispatched by the coordinator. Base commit a70c9dc55e3ae831aa54bf98e5787b4c93d00c97 with the untracked study [coherent-loops.md](../coherent-loops.md) at sha256 5bcc2854a06f7190ba48fb8386d6353bfa5221b67f5830994c532d35cfed56e2. The writer is GPT-6.3 Astra.*

**Verdict.** L90.1 and L90.2 are accepted as stated. Two citation nits remain and neither changes the scope.

## L90.1

**Step ⟨1⟩1.** The row orthogonality in ⟨2⟩1 is correct. With $v_z=(\chi_z(p))_p$ one has $(N_yv_z)_p=\chi_z(yp)=\chi_z(y)\chi_z(p)$ by the multiplicativity of A78.1 step 3. The $N_y$ are real with $N_y^{\mathsf T}=N_{\bar y}$ and commute. Distinct characters follow from invertibility of $C$, which the step imports from A52.1 and A78.1. In ⟨2⟩2 symmetry is $d_z\chi_z(p)=d_p\chi_p(z)$ by cyclicity. Normality and $C\Lambda=\Lambda C$ with $C_{z1}=d_z/\mathcal D\ne0$ force $\Lambda$ constant, and the unit row has norm $\sum_pd_p^2/\mathcal D^2=1$. I recognise $C$ as the conjugate modular $S$ matrix of $Z(\mathcal C)$, which agrees.

**Step ⟨1⟩2.** I recomputed both lines of (3). For $J_p$ the zigzag gives $(\mathrm{ev}_B\otimes1)(1_{\bar B}\otimes\bar R_B)=1_{\bar B}$, so the bent map is $(1_A\otimes g)e^z_A\otimes1_B$ after $1_a\otimes R_B$. For $V_pI_p$ naturality of $e^{\bar p}$ in $\mathcal C$ moves $k$ out, and the central cup gives $(1_A\otimes e^{\bar p}_a)(R_B\otimes1_a)=((e^p_a)^{-1}\otimes1_B)(1_a\otimes R_B)$. Both agree with (3).

**Step ⟨1⟩3.** The second identity of (P) with $w=a$, $X=B$, $\bar X=A$ gives the displayed trace. The decisive point for reducible $Fz$ is that $e^p$ is natural in every object of $\mathcal C$, so the noncentral $g^*k\in\operatorname{End}_{\mathcal C}(a)$ passes through $(e^p_a)^*$. This is correct. The composite $(e^z_A)^*(e^p_a)^*$ is $c_{z,p}^*c_{p,z}^*$ in the A1 convention $c_{z,w}=e^z_{Fw}$.

**⟨1⟩QED.** $\operatorname{Tr}_{aA}(M(h\otimes1_A))=\operatorname{Tr}_a(\operatorname{ptr}^R_A(M)h)$ for any $h$, and $\operatorname{ptr}^R_A(M)=\lambda1_a$ with $\lambda d_z=\operatorname{Tr}_{zp}(M)=d_z\chi_z(p)$ by sphericality and cyclicity. Hence (2) on all of $K_z(X)$.

**Nit 1.** Steps ⟨1⟩2 and ⟨1⟩QED need $R_{B_p}$ and $\bar R_{B_p}$ to be images of the standard cups of $Z(\mathcal C)$ and to be standard in $\mathcal C$. Otherwise (P) and the partial trace would not apply. This holds because $d_{Fz}=d_z$ and standard solutions are those of minimal norm. A78.1 uses the same central cups, so this is the project convention. The phrase "identifying $\bar B_p=A_p$ by the pivotal structure" should cite it.

**Nit 2.** The ⟨1⟩QED cites steps 1–2, but (2) uses only steps 2–3. Step 1 is needed in L90.2.

## L90.2

**Step ⟨1⟩1.** $(J_q^{(h)})^*Ak=\delta_{h0}\sum_p\bar C_{qp}(d_p/\mathcal D)(\chi_z(p)/d_p)k=\delta_{h0}\delta_{qz}k/d_z$, using $\chi_z(p)/\mathcal D=C_{zp}/d_z$ and unitarity. The register map $J$ is isometric because $sd_q\le1$ and the flag branches are orthogonal. I confirm (5).

**Step ⟨1⟩2.** The plane spanned by $Ak$ and $u$ is invariant, with $\langle u,Ak\rangle=s$. Here $1-2Q$ sends angle $r$ to $-r$ and $2P-1$ reflects about angle $\theta$, giving $r\mapsto r+2\theta$. After $m$ rounds the angle is $(2m+1)\theta=\pi/2$. Both sides are linear in $k$, so the identity extends.

**Step ⟨1⟩3.** I checked the wrapped insertion in ⟨2⟩1 directly. In the cut starting at the last site the map is $L_{Y_NB}\big((1_{Y_N}\otimes\bar R_B\otimes1)L_{Y_N}^{-1}g\big)$. A1 item 3 gives $L_{Y_NB}=L_BL_{Y_N}$, and A1 item 2 applied to the morphism $\bar R_B\otimes1$ moves it past $L_{Y_N}$. The result is $L_B(\bar R_B\otimes g)$ as claimed. The local maps are isometries with orthogonal source and image letters, so their range projections and swap extensions are local. On the final layout $V(2II^*-1)V^*=2P-1$ since $V$ is unitary between the layouts with both flags.

**⟨1⟩QED.** One traversal for $V$ and two per reflection give $2m+1$, with $m$ fixed by $d_{\max}$. No gate uses $z$ except through the A1 bend, so the circuit is common and acts on direct sums.

**Diagnostics.** `tests/test_occupied_selector.py` passes. Its first test checks the overlap $\delta_{qz}/d_z$ and the amplified output on every copy of $Fz$ in the regular object of $\operatorname{Rep}D(S_3)$, which includes reducible $Fz$. It is a check of the statement and not part of the review argument.

**Accepted scope.** Exactly as stated in the study, a finite coherent circuit with a mark, auxiliary letters, $s\le1/d_{\max}$ and no dynamics.
