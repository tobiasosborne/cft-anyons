# Independent review of P1–P4

**Verdict.** Pass for P1–P4 as stated, at draft SHA-256 `d8a33efd932b519cc360dfe129a79e6858faa4c3b757ce06222afb0fef09ef82`, checked against repository revision `352baea4a177488a5a291ec51b448493097316aa`. Signed by the independent Opus 5.5 reviewer, 18 December 2026. All numbered steps were checked. I found no mathematical error within the stated hypotheses. Points E1–E7 are about precision. E1 is supported by the supplement S1 below. The Inputs remark of P3 on the unit-sector restriction is outside the numbered argument and **is not covered** by this verdict. This was an analytic check only. No numerics were run.

## Checks on the requested attack points

- **Uniformity over tensor presentations (P1 ⟨1⟩1, ⟨1⟩3; P2 QED; P3 ⟨1⟩1).** Step 1 reads off each heat coefficient as $\langle\xi\otimes f,X^\sigma(f\otimes\eta)\rangle$, so only $\|X^\sigma\|$ enters. The presentation enters only through the real-axis error. P3 step 1 bounds that cost by at most $2\dim(K_N)^2\le 2e^{2cN}$: there are at most $(\dim K_N)^2$ matrix units, and each slice is taken by a norm-one vector functional. P2 then yields a fixed $r$ for $a=2c$. In P3 ⟨2⟩2 the order of limits is correct. For each fixed $X$ there is one implementing sequence. The bound $|m(X)_{\xi\eta}-\Phi_s(X)|\le Ks$ has $K=8e^{L}/r$, where $L$ depends only on $C=2,C_0,p,E,r$. No rate that is uniform in $X$ is needed.
- **Real-axis jump (P1 ⟨2⟩1–QED).** Subtracting $h(x)$ gives $|h(t)-h(x)|\le\|h'\|\,|t-z|$. The remaining logarithm has real part in $[-\log3,\log3]$ for $|z|\le r/2$ and imaginary part in $(-\pi,\pi)$, with jump $2\pi i$. Sokhotski–Plemelj therefore gives jump $h_N$, and Morera's theorem applies. At finite $N$ both $F^\pm$ are finite exponential sums, hence entire, so continuity up to the diameter is automatic. In ⟨1⟩3 all disks stay in $|z|\le r/4+\sum_j8h_j<r/2$, where $G_N$ is continuous. The strip fraction is $32h^2/(64\pi h^2)=1/(2\pi)$, and the mean is at most $L_j/2+L_j/\pi<L_j$. In ⟨1⟩4 the Cauchy circles of radius $r/8$ around $[0,is]$ with $s<r/8$ stay in $|z|\le r/4$.
- **Normality (P3 ⟨1⟩3–4).** For $s>0$, $\Phi_s$ has a trace-class density on $H\otimes H$ by (H), so its restriction is normal. On the unit ball the entry functional is a norm limit of these restrictions, and the predual is closed. Extending to arbitrary normal functionals uses the bound $\|m\|\le2$. Multiplicativity and the $*$-property follow from separate normality and ultraweak density of the algebraic tensor product. The slice argument in step 5 is correct: all vector slices lie in the arc algebras, so $X$ commutes with $\mathcal B(I)'\otimes1$ and $1\otimes\mathcal B(J)'$. This is a Buchholz–Wichmann-type split mechanism. The approximately local real interval comes from P2, so no split property is presupposed.
- **Two-interval equality (P4).** Step 1 is the matrix commutant identity, taken blockwise in the four cut heights, and both alternating joins contain all of the height-block projections. In step 2, $\mathcal W(M_N(F^-))\subseteq\mathcal B(F)$ by P3, and $\mathcal W(M)'=\mathcal R(M')$ by L78.3. Step 1 gives $M_N(F^-)'=M_N(G)$, and P3 then places these elements in $\mathcal B(E^+)$. The QED is correct given the **assumed** projective diffeomorphism covariance. Without that assumption only the stated sandwich is proved.

## Precision points

- **E1 (P2 table (3), ⟨1⟩2).** In the charged row, $u_i$ must stand for the A57.1 extension $V_i=(1_X\otimes u_i)(e^p_X\otimes1_Y)$ with $T_i=t_i\otimes1_Y$ and the common cut placed before $I$. The collar $U$ of the restricted evolution must avoid both $I$ and the cut. The claim that restricted evolution keeps the A57.1 form is the naturality computation in S1. It should be a numbered substep.
- **E2 (P1 ⟨1⟩3).** Define $C_1$ explicitly, for example $C_1=C_0+E+\log(C+1)$, valid for $N$ with $C_r\|h_N\|_{C^1}\le1$ and using $|\operatorname{Im}z|\le r/2<1$.
- **E3 (P1 output (2), QED).** State that $\xi_N,\eta_N,f^N_j$ are the transported ordered basis vectors, or finite combinations within one eigenspace. Weak convergence of $X_N$ then applies to these entries directly. Otherwise norm convergence in the common space is needed.
- **E4 (P3 Inputs).** The unit-sector remark needs its own step. Because $e_1$ commutes with the joint word algebras, the restricted weak and lossless nets agree with $N(I)$ of V4. I did not referee this.
- **E5 (P3 ⟨1⟩2).** "The two individual factors" means tensor legs, not von Neumann factors.
- **E6 (P4 Inputs).** P2 and L83 §2 need commutation on disjoint site sets, **including adjacent** segments that share a boundary height. This follows from the factorisation at fixed boundary heights in T28.1 ⟨1⟩1, last sentence. T28.1 itself states only commutation of separated windows.
- **E7 (P2 output).** As the note says, P2 gives the $C^1$ input only. In the charged case, a uniform bound on $\|X^-\|$ in terms of $\|X^+\|$ is not supplied.

## Consistency observation (not a finding against P1–P4)

Combined with L83.3 (5), P3–P4 force the lossless and weak height algebras to coincide, and they force two-interval duality, on any tower that meets P2's locality bounds and (H). The T26/T28 half-$E_8$ tower behaves differently. In T28.3 ⟨2⟩2 a weak height limit has an off-diagonal block $P_wF_wP_0$, while T28.2 gives lossless limits $\Pi N(I)$. $\Pi N$ is not two-interval dual: a charge transporter $H_0\to H_w$ localised in one component of $E$ commutes with $\Pi N(F)$ but is not block diagonal. There is no contradiction, because L11 uses logarithmic range and couplings that grow polynomially in $n$, and so it violates L83 (2). P4 therefore does not apply to that tower. Record this wherever half-$E_8$ is used as the running example for P4.

## Supplement S1 (for E1)

**Inputs.** The setting and notation are those of A57 §1. Words are $XYW'$, with the cut before $X$. Take $V=(1_X\otimes u)(e^p_X\otimes1_{Y})$ with $u:aY\to Y$. Let $w$ be a unitary word morphism on a segment $Y'\supseteq Y$ that is disjoint from $X$ and does not contain the cut. Pad $u$ by identities to $Y'$. Let $\pi_z$ be the A2 action.

**Output.** $\pi_p(w)B_p(V)\pi_1(w)^*=B_p\big((1_X\otimes u_w)(e^p_X\otimes1_{Y'})\big)$ with $u_w=w\,u\,(1_a\otimes w^*)$. The same holds for $\sharp$-conjugates.

⟨1⟩1. For $f\in K_{1,N}$, $\pi_p(w)B_p(V)\pi_1(w^*)f=\big((1_X\otimes w)V(1_{aX}\otimes w^*)\otimes1\big)(1_a\otimes f)$.
**Proof.** Both actions postcompose on the $Y'$ letters (A2), and $B_p(V)f=(V\otimes1)(1_a\otimes f)$ (A54 §2).

⟨1⟩2. $(e^p_X\otimes1_{Y'})(1_{aX}\otimes w^*)=(1_{Xa}\otimes w^*)(e^p_X\otimes1_{Y'})$.
**Proof.** The two morphisms act on disjoint tensor factors (interchange law).

⟨1⟩3. $(1_X\otimes w)V(1_{aX}\otimes w^*)=(1_X\otimes u_w)(e^p_X\otimes1_{Y'})$.
**Proof.** Substitute ⟨1⟩2 into ⟨1⟩1 and group $w\,u\,(1_a\otimes w^*)$ on $aY'$.

⟨1⟩QED. Steps 1–3 give the output. For conjugates use A54.2 (same local word unitary preserves pairing, step 4).
