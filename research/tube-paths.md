# Seam paths split into punctures

*15 December 2026. L3. Opus 5.5, reviewed with the dimension count by GPT-6.3 Astra. [Reviews](reviews/tube-paths.md).*

**Question.** A ring with a seam line $d$ has the path space $H_d(X)=\bigoplus_a\operatorname{Hom}(d\,a,a\,X)$. Is it, as a representation of everything that acts on a ring, the sum of the punctured spaces $K_z(X)=\operatorname{Hom}(Fz,X)$ of [A1](annulus-lattice.md), each with multiplicity $\dim\operatorname{Hom}(Fz,d)$? We seek the unitary identification, including the seam.

**Answer in brief.** Yes. The dimension theorem for the centre makes the isometry onto for every word. The isometry inserts the puncture $z$, joins it to the seam by $\psi\colon d\to Fz$ and sums the cut label $a$ with weight $\sqrt{d_a}/D$. It commutes with every morphism of the word. It carries the A1 bend $L_Y$ to an explicit seam move $T_Y$, which is the `move` matrix of the [Fibonacci diagnostic](../scripts/golden_strings.py). Tubes act only on the multiplicity space $\operatorname{Hom}(d,Fz)$. This treats translates of any bond, full turns and cup insertion. The application to the closed Fibonacci line uses [L1](golden-lines.md).

## 1. Setting and orientation

$\mathcal C$ is a unitary fusion category with the standard solutions $R_X,\bar R_X$ and conventions (S), (T), (P) of [A1 §1](annulus-lattice.md#1-setting). $\mathrm{Irr}$ is a set of representative simples, $D^2=\sum_ad_a^2$. A central object is $z=(Fz,e)$ with unitary half-braiding $e_B\colon Fz\,B\to B\,Fz$, natural in $B$, $e_{BB'}=(1_B\otimes e_{B'})(e_B\otimes1_{B'})$. Fix one representative for each simple of $Z(\mathcal C)$. Below "ONB$(b,V)$" is a family of isometries $\gamma\colon b\to V$ with $\gamma^*\gamma'=\delta_{\gamma\gamma'}$ and $\sum_{b,\gamma}\gamma\gamma^*=1_V$.

For a word $X$ and a seam object $d\in\mathcal C$ put
$$
H_d(X)=\bigoplus_{a\in\mathrm{Irr}}\operatorname{Hom}(d\,a,\,a\,X),\qquad \langle f,f'\rangle=\sum_a\mathrm{Tr}_{da}(f_a^*f'_a),
$$
$$
K_z(X)=\operatorname{Hom}(Fz,X),\quad\langle k,k'\rangle=\mathrm{Tr}_{Fz}(k^*k'),\qquad M_z^d=\operatorname{Hom}(d,Fz),\quad\langle\psi,\psi'\rangle=\mathrm{Tr}_d(\psi^*\psi')/d_z .
$$
*Orientation.* The cut label $a=x_0$ sits at the left of the word. The path runs $x_0,x_1,\dots,x_L$ with $x_{i+1}\subset x_i\otimes Y$ and closes by $x_L\subset d\otimes x_0$, the convention of [golden-lines §1](golden-lines.md#1-three-different-spaces). The seam line $d$ enters from the left of the source. Bending $a$ gives a unitary $H_d(X)\cong\operatorname{Hom}(\bigoplus_a\bar a\,d\,a,X)$, by the computation of A1 Step 1. A path vector built from isometric vertices has squared norm $d_{x_L}$. The orthonormal path basis used in the scripts divides by $\sqrt{d_{x_L}}$.

## 2. Results

**L3.** Let $X,V$ be words, $Y$ an object and $z,z'$ simple central objects.

1. *Embedding.* For $\psi\in M^d_z$ and $k\in K_z(X)$ put
$$
\Psi(k\otimes\psi)_a=\frac{\sqrt{d_a}}D\,(1_a\otimes k)\,e_a\,(\psi\otimes1_a)\colon d\,a\to Fz\,a\to a\,Fz\to a\,X .
$$
Then $\Psi\colon\bigoplus_zK_z(X)\otimes M^d_z\to H_d(X)$ is unitary.
2. *Locality.* $\Psi\big((t\circ k)\otimes\psi\big)=(1_a\otimes t)\circ\Psi(k\otimes\psi)$ for every $t\colon X\to X'$. In particular bond terms off the seam, and any morphism of words such as cup insertion $J$, act as $t\otimes1$ on each block.
3. *Seam move.* Define $T_Y\colon H_d(Y V)\to H_d(V Y)$ by
$$
(T_Yf)_b=\sum_{a}\sum_{\gamma\in{\rm ONB}(b,aY)}\sqrt{d_a/d_b}\;(\gamma^*\otimes1_{VY})(f_a\otimes1_Y)(1_d\otimes\gamma).
$$
Then $T_Y\Psi=\Psi(L_Y\otimes1)$, with $L_Y$ the A1 bend. Thus $T_Y$ is unitary and $T_{Y'}T_Y=T_{YY'}$.
4. *Twist, rotation and Hamiltonian.* For $X=Y^{\otimes N}$ the $N$-fold move $T^N=T_Y\cdots T_Y$ equals $\Psi(\bigoplus_z\omega_z^{-1}1)\Psi^*$. For a self-adjoint bond $B$ on $k$ sites with $2k<N$, let $B_1$ be postcomposition at the left and put $H_{d,N}=\sum_{j=0}^{N-1}T^{-j}B_1T^{j}$. Then $\Psi^*H_{d,N}\Psi=\bigoplus_zH_{z,N}\otimes1_{M_z^d}$ with $H_{z,N}$ of [A2](annulus-lattice.md#2-results).
5. *Tubes.* For $c\in\mathrm{Irr}$ and $t\in\operatorname{Hom}(d'c,\,c\,d)$ define $\tau_t\colon H_d(X)\to H_{d'}(X)$ by
$$
(\tau_tf)_b=\sum_a\sum_{\gamma\in{\rm ONB}(b,ca)}\sqrt{d_a/d_b}\;(\gamma^*\otimes1_X)(1_c\otimes f_a)(t\otimes1_a)(1_{d'}\otimes\gamma).
$$
Then $\tau_t\Psi=\Psi(1\otimes\rho_z(t))$ with $\rho_z(t)\psi=\mathrm{ptr}^R_c\big(e_c^{*}(1_c\otimes\psi)t\big)\in M^{d'}_z$. Tubes act on multiplicities only. They commute with item 2, and with $T$ and $H_{d,N}$ on the image of $\Psi$.

**Counting input.** Use the dimension formula $\operatorname{FPdim} Z(\mathcal C)=\operatorname{FPdim}(\mathcal C)^2$ of [Etingof, Nikshych and Ostrik, Proposition 8.12, p. 32](https://arxiv.org/pdf/math/0203060#page=32). The dimension $d_z$ here is $d_{Fz}$, which gives a positive multiplicative dimension on the centre and hence the Frobenius–Perron dimension. No formula for the induction multiplicities is required.

## 3. Proofs

**Lemma (fusion trace).** For $m\colon YW\to YW'$ and $b\in\mathrm{Irr}$,
$$
\sum_a\sum_{\gamma\in{\rm ONB}(b,aY)}\frac{d_a}{d_b}(\gamma^*\otimes1_{W'})(1_a\otimes m)(\gamma\otimes1_W)=1_b\otimes\mathrm{ptr}^L_Y(m),\quad\mathrm{ptr}^L_Y(m)=(R_Y^*\otimes1)(1_{\bar Y}\otimes m)(R_Y\otimes1).
$$
The mirror statement, $\sum_{a,\gamma\in{\rm ONB}(b,Ya)}\frac{d_a}{d_b}(1\otimes\gamma^*)(m\otimes1_a)(1\otimes\gamma)=\mathrm{ptr}^R_Y(m)\otimes1_b$ for $m\colon WY\to W'Y$, has the same proof with $\bar R$.

*Proof.* For $\alpha\in{\rm ONB}(a,b\bar Y)$ put $\gamma_\alpha=\sqrt{d_b/d_a}(\alpha^*\otimes1_Y)(1_b\otimes R_Y)\in\operatorname{Hom}(b,aY)$. By (P) with $w=b$, $\mathrm{Tr}_b\big((1\otimes R_Y^*)(\alpha\alpha'^*\otimes1)(1\otimes R_Y)\big)=\mathrm{Tr}_{b\bar Y}(\alpha\alpha'^*)=d_a\delta_{\alpha\alpha'}$, so $\gamma_\alpha^*\gamma_{\alpha'}=\delta_{\alpha\alpha'}$. Bending is a bijection $\operatorname{Hom}(a,b\bar Y)\to\operatorname{Hom}(b,aY)$, so the $\gamma_\alpha$ form an ONB. Substituting, interchange gives $(\alpha\otimes1)(1_a\otimes m)=(1_{b\bar Y}\otimes m)(\alpha\otimes1)$, and $\sum_{a,\alpha}\alpha\alpha^*=1_{b\bar Y}$ leaves $1_b\otimes\mathrm{ptr}^L_Y(m)$. The sum does not depend on the choice of ONB. $\square$

**Lemma (averaging).** For $x\colon Fz'\to Fz$ let $Q_B(x)=e_B^{*}(1_B\otimes x)e'_B\colon Fz'\,B\to Fz\,B$ and $E(x)=D^{-2}\sum_bd_b\,\mathrm{ptr}^R_b Q_b(x)$. Then $E(x)\in\operatorname{Hom}_{Z(\mathcal C)}(z',z)$, so $E(x)=\delta_{zz'}\,\mathrm{Tr}(x)\,d_z^{-1}1$.

*Proof.* Fix $c$. Multiplicativity gives $e_c^*(1_c\otimes\mathrm{ptr}^R_aQ_a)e'_c=\mathrm{ptr}^R_a\,Q_{ca}$, with the trace over the last factor. Naturality of $e$ gives $Q_{ca}=\sum_{b,\delta\in{\rm ONB}(b,ca)}(1\otimes\delta)Q_b(1\otimes\delta^*)$. For each such $\delta$ put $\varepsilon=\sqrt{d_c/d_b}(\delta^*\otimes1_{\bar a})(1_c\otimes\bar R_a)$. The trace identity (P) gives $\mathrm{Tr}_c(\varepsilon^*\varepsilon')=(d_c/d_b)\mathrm{Tr}_b(\delta'^*\delta)$. Bending is bijective, so these are an orthonormal basis. Substitution of this formula on both sides of $Q_b$ contributes $d_b/d_c$. Thus bending turns $\sum_ad_a\,\mathrm{ptr}^R_a$ of this into $\sum_bd_b\sum_{a,\varepsilon\in{\rm ONB}(c,b\bar a)}\frac{d_a}{d_c}(1\otimes\varepsilon^*)(Q_b\otimes1)(1\otimes\varepsilon)$. As $a$ runs over $\mathrm{Irr}$ so does $\bar a$, and the mirror lemma gives $\sum_bd_b\,\mathrm{ptr}^R_b(Q_b)\otimes1_c$. Hence $e_c^*(1_c\otimes E(x))e'_c=E(x)\otimes1_c$, which is centrality. For simple representatives $\operatorname{Hom}_Z(z',z)=\delta_{zz'}\mathbb C$. Cyclicity and unitarity of $e$ give $\mathrm{Tr}\,Q_b(x)=d_b\mathrm{Tr}\,x$, so $\mathrm{Tr}\,E(x)=\mathrm{Tr}\,x$. $\square$

**Item 1.** By (P), $\mathrm{Tr}_{da}(y)=\mathrm{Tr}_d(\mathrm{ptr}^R_ay)$. Hence
$$
\langle\Psi(k\otimes\psi),\Psi(k'\otimes\psi')\rangle=\mathrm{Tr}_d\big(\psi^*E(k^*k')\psi'\big)=\delta_{zz'}\langle k,k'\rangle\langle\psi,\psi'\rangle .
$$
The expressions involving a trace of a map between different objects are read casewise, with the answer zero when $z\ne z'$.

To see surjectivity, first take $d,X$ simple. Multiply the dimension inequality by $d_d d_X$ and sum over both simples. The domain contributes
$$\sum_z\left(\sum_d d_d\dim\operatorname{Hom}(d,Fz)\right)\left(\sum_X d_X\dim\operatorname{Hom}(Fz,X)\right)=\sum_z d_z^2=D^4.$$
The codomain contributes
$$\sum_{d,a}d_d\sum_X d_X\dim\operatorname{Hom}(\bar a d a,X)=\sum_{d,a}d_d^2d_a^2=D^4.$$
Every weight is positive, so each inequality is equality. Additivity gives the equality for all $d,X$. This proves the usual counting formula (I) together with the unitarity.

**Item 2.** Postcomposition commutes with every factor in the formula for $\Psi$.

**Item 3.** Insert $\Psi$ into $T_Y$. Multiplicativity gives $(1_a\otimes k\otimes1_Y)(e_a\otimes1_Y)=(1_a\otimes m)e_{aY}$ with $m=(k\otimes1_Y)e_Y^*$. Naturality gives $e_{aY}(1\otimes\gamma)=(\gamma\otimes1)e_b$. Since $\sqrt{d_a/d_b}\sqrt{d_a}=\sqrt{d_b}\,d_a/d_b$, the fusion-trace lemma yields
$$
(T_Y\Psi(k\otimes\psi))_b=\frac{\sqrt{d_b}}D(1_b\otimes\mathrm{ptr}^L_Y m)\,e_b\,(\psi\otimes1_b).
$$
Finally $\mathrm{ptr}^L_Ym=L_Yk$. Indeed $e_{\bar YY}(1\otimes R_Y)=R_Y\otimes1$ by naturality on $R_Y\colon1\to\bar YY$, so $(e_{\bar Y}\otimes1_Y)(1\otimes R_Y)=(1_{\bar Y}\otimes e_Y^*)(R_Y\otimes1)$, and the two formulas agree. Unitarity and composition follow from A1 items 1 and 3 through the unitary $\Psi$.

**Item 4.** By item 3 and A1, $T^N=\Psi(L_{Y^{\otimes N}}\otimes1)\Psi^*=\Psi(\theta_z^{-1}\otimes1)\Psi^*$. By items 2 and 3, $T^{-j}B_1T^j$ corresponds to $L^{-j}B_1L^j=U^jB_1U^{-j}$, the A2 translate.

**Item 5.** Write $(1_c\otimes e_a)=e_{ca}(e_c^*\otimes1_a)$ and $n=e_c^*(1_c\otimes\psi)t\colon d'c\to Fz\,c$. Then $(\gamma^*\otimes1)(1_{ca}\otimes k)e_{ca}=(1_b\otimes k)e_b(1\otimes\gamma^*)$. The mirror fusion-trace lemma, summed over $a$ with $\sqrt{d_a/d_b}\sqrt{d_a}=\sqrt{d_b}d_a/d_b$, gives $(\tau_t\Psi(k\otimes\psi))_b=\frac{\sqrt{d_b}}D(1_b\otimes k)e_b(\mathrm{ptr}^R_cn\otimes1_b)$. Commutation with item 2 is immediate, and with $T$ and $H$ follows since both are of the form $\Psi(\cdot\otimes1)\Psi^*$. $\square$

## 4. Fibonacci and the scripts

Take $\mathcal C=\mathrm{Fib}$, $Y=\tau$, real gauge of [F1](fibonacci-tree.md). In the orthonormal path basis the entry of $T_\tau$ from $(a,b,\dots,c)$ to $(b,\dots,c,z)$ is $F^{d a\tau}_z[c,b]\sqrt{d_ad_z/(d_bd_c)}$. The factor collects the $\sqrt{d_a/d_b}$ of item 3 and the path norms $\sqrt{d_{x_L}}$. For $d=\tau$ this is exactly `move(L)` of [golden_strings](../scripts/golden_strings.py), checked to rounding for $L=4,\dots,8$ in the [test](../tests/test_tube_paths.py). So the script's seam move is the A1 bend on each puncture block. Its full turn has eigenvalue $1$ with multiplicity $p+q$ and $e^{\pm4\pi i/5}$ with multiplicity $q$ each, where $p=\dim\operatorname{Hom}(1,\tau^L)$ and $q=\dim\operatorname{Hom}(\tau,\tau^L)$. This is item 4 for the labels $(\tau,\tau)$, $(\tau,1)$ and $(1,\tau)$. The two chiral labels have conjugate twists, so the Fibonacci check does not fix which is which. In a labelling with $\theta_{(\tau,1)}=e^{4\pi i/5}$, item 4 puts $e^{-4\pi i/5}$ on that block, since $T$ is the A1 bend $L$ and not the positive rotation $U=L^{-1}$.

For $d=d'=1$, $c=\tau$ and $t=1_\tau$, item 5 is exactly the cut formula for the closed line $D_L$ in [L1, §2](golden-lines.md#2-a-closed-line-and-a-wavelet). Indeed on source cut label $a$ and target $b$ the coefficient $\sqrt{d_a/d_b}$ in the trace metric cancels the normalisation ratio $\sqrt{d_b/d_a}$ in the path matrix. The only two multiplicity spaces are those for $1$ and $(\tau,\tau)$ and both are lines. On the first the right partial trace of the identity gives $\varphi$. The two ranks in L1 therefore give the other eigenvalue $-\varphi^{-1}$ on $(\tau,\tau)$ whenever both occur.

## 5. Scope

- The tube algebra product, $\tau_{t'}\tau_t=\tau_{t'\ast t}$, and the statement that $\rho_z$ exhausts its irreducibles are not proved. Item 5 is the action of single tubes.
- No local definition of a seam bond is compared with $T^{-j}B_1T^j$. For bonds straddling the seam the Hamiltonian is defined by conjugation.
- Endpoint junctions, module boundaries and any scaling limit are untouched.
