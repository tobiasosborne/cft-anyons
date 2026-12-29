# Working plan for Theorem F (free vacuum), kept for resumption

Statement aimed at. For every unitary fusion category $\mathcal D$, real object $X$ and irreducible Q-system $Q$ in $\mathcal D$, the space $H=\bigoplus_nH_1^{\otimes n}\otimes\mathrm{Hom}(Q,X^n)$, with $H_1$ the lowest weight 1 representation, carries algebras $B(I)$ with vacuum $\Omega$, Möbius covariance, positive energy and Bisognano–Wichmann, and a finite-index subfamily $A(I)$ with Q-system $Q$. With $\mathcal D=Z(\mathcal C)$, $Q$ Lagrangian, this is a $\mathcal C$-symmetric half-sided modular inclusion. But $A(1,\infty)'\cap B(0,\infty)=\mathbb C$, so no local operators.

Steps of the proof, all checked on paper.
1. Left field $\varphi_L(f)=\ell(f)+\ell^\dagger(S_If)\colon X\otimes\mathcal F\to\mathcal F$, right field $\varphi_R(g)=r(g)+r^\dagger(S_I^*g)\colon\mathcal F\otimes X\to\mathcal F$. They commute, the only nontrivial case being the vacuum component, $\langle Sf,g\rangle=\langle S^*g,f\rangle$.
2. Wick products $W(f_1..f_n)=\sum_k\ell(f_1)..\ell(f_k)\ell^\dagger(Sf_{k+1})..\ell^\dagger(Sf_n)$, $W\Omega=f_1\otimes..\otimes f_n$, adjoint by reversal.
3. $S(F\otimes T)=Sf_n\otimes..\otimes Sf_1\otimes T^\sharp$ is $J\Delta^{1/2}$ with $\Delta=\Gamma(\Delta_I)$. Left algebra gives $\supseteq$, right algebra gives $\subseteq$. So modular group is geometric and $B'=JBJ$.
4. $\mathcal M(c,d)$, morphisms $c\otimes\mathcal F\to d\otimes\mathcal F$ commuting with right fields. $B=\mathcal M(Q,1)$, $A=\mathcal M(1,1)$.
5. Trivial relative commutant. $f$ analytic for $\Delta_I$, $f_s=\Delta^{-is}f$ is close to $D(S_{(1,\infty)})$. $a_s=W(f_s,f_s)R$, $c_s=W^R(f_s,f_s)R$, $a_s\Omega=c_s\Omega$. For $x$ commuting with $A(1,\infty)$: $f_s\otimes f_s\otimes x\Omega\approx x\Omega\otimes f_s\otimes f_s$, and $f_s\rightharpoonup0$ forces $x\Omega\in\mathbb C\Omega$.
6. Type III since no fixed vectors of $\Delta^{it}$. Then unitaries $W_c\in\mathcal M(c,1)$, $\rho_c(a)=W_c(1\otimes a)W_c^*$ a full monoidal functor $\mathcal D\to\mathrm{End}(A)$, $B=AW_Q$.
