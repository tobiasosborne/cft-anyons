# Correlators with values in the category

**Question.** What is a vacuum functional on a field algebra built from a braided category alone, and what is the set of all of them?

Status: proposed, unreviewed. Fable prover, pair 5, 29 December 2026. This note fixes the definitions used in every other note of this folder and proves one structure result, F1. It proves no existence.

## 0. Conventions

- $\mathcal M$ is a unitary braided fusion category, taken strict. $\dagger$ is its involution on morphisms, $c_{A,B}\colon A\otimes B\to B\otimes A$ its unitary braiding, $\mathbf 1$ its simple unit. For UR1 it is modular, for UR0 it is $Z(\mathcal C)$. Nothing below uses modularity unless stated.
- A **real object** is a pair $(X,r)$ with $r\in\operatorname{Hom}(\mathbf 1,X\otimes X)$ and $(r^\dagger\otimes 1_X)(1_X\otimes r)=1_X=(1_X\otimes r^\dagger)(r\otimes 1_X)$. For every object $Z$ with conjugate $\bar Z$ and solutions $R\colon\mathbf 1\to\bar Z\otimes Z$, $\bar R\colon\mathbf 1\to Z\otimes\bar Z$ of the conjugate equations, $X=Z\oplus\bar Z$ is real with $r=R+\bar R$ on the two mixed summands of $X\otimes X$. So real generating objects exist in every $\mathcal M$.
- $X^n=X^{\otimes n}$. $r_n\in\operatorname{Hom}(\mathbf 1,X^n\otimes X^n)$ is the nested copy, $r_1=r$, $r_{n+1}=(1_{X^n}\otimes r\otimes 1_{X^n})\,r_n$. It pairs strand $k$ of the first block with strand $n+1-k$ of the second.
- $c_j=1_{X^{j-1}}\otimes c_{X,X}\otimes 1_{X^{n-j-1}}\in\operatorname{End}(X^n)$, and $s_j$ exchanges the coordinates $x_j,x_{j+1}$ of $\mathbb R^n$.
- $\mathcal S(\mathbb R^n)$ is Schwartz space. $f^*(x_1,\dots,x_n)=\overline{f(x_n,\dots,x_1)}$, $(\tau_af)(x)=f(x_1-a,\dots,x_n-a)$, $(\delta_sf)(x)=s^{-n}f(x/s)$.
- Inner products are linear in the second argument.

## 1. Definitions

**Correlator system.** A sequence $W=(W_n)_{n\ge0}$ of continuous linear maps $W_n\colon\mathcal S(\mathbb R^n)\to\operatorname{Hom}(X^n,\mathbf 1)$ with $W_0=1$. Write $\mathcal W(\mathcal M,X)$ for the vector space of all sequences with $W_0\in\mathbb C$, with the topology of pointwise convergence on each $f$.

Read $W_n(x_1,\dots,x_n)$ as $\langle\Omega,\phi(x_1)\cdots\phi(x_n)\Omega\rangle$ for a field $\phi$ with values in $X$. The value is a morphism $X^n\to\mathbf 1$. Paired with $t\in\operatorname{Hom}(\mathbf 1,X^n)$ it is the number $W_n(f)\,t$, the correlator in the fusion channel $t$. For $\mathcal M=\mathrm{Vec}$ and $X=\mathbb C$ this is an ordinary Wightman functional on the Borchers–Uhlmann algebra of one hermitian field on a light ray.

**Gram maps.** For $f\in\mathcal S(\mathbb R^m)$, $g\in\mathcal S(\mathbb R^n)$,

$$G_{m,n}(f,g)=\bigl(1_{X^m}\otimes W_{m+n}(f^*\otimes g)\bigr)\bigl(r_m\otimes 1_{X^n}\bigr)\in\operatorname{Hom}(X^n,X^m).$$

Read it as $\langle\phi^{m}(f)\Omega,\phi^{n}(g)\Omega\rangle$. $W_{m+n}$ is recovered from $G_{m,n}$ by the zigzag identity for $r_m$.

**The four conditions.**

- **(P) Positivity.** For every object $\beta$, every finite family $t_k\in\operatorname{Hom}(\beta,X^{n_k})$, $f_k\in\mathcal S(\mathbb R^{n_k})$, $$\sum_{k,l}t_k^\dagger\,G_{n_k,n_l}(f_k,f_l)\,t_l\ \ge0\quad\text{in the C*-algebra }\operatorname{End}(\beta).$$
- **(B) Braided locality.** For $n\ge2$, $1\le j<n$ and $f$ supported in $\{x_j<x_{j+1}\}$, $$W_n(f)=W_n(f\circ s_j)\,c_j.$$ In kernels, $W_n(\dots,x_j,x_{j+1},\dots)=W_n(\dots,x_{j+1},x_j,\dots)\,c_j$ for $x_j<x_{j+1}$, and with $c_j^{-1}$ for $x_j>x_{j+1}$. At a crossing the strand with the smaller position passes over.
- **(S) Spectrum.** $W_n(\tau_af)=W_n(f)$ for all $a$, and $\int G_{m,n}(f,\tau_ag)\,\chi(a)\,da=0$ for all $m,n,f,g$ and all $\chi\in\mathcal S(\mathbb R)$ whose Fourier transform $\hat\chi(k)=\int\chi(a)e^{-iak}da$ has support in $(0,\infty)$.
- **(C) Scale.** There is a self-adjoint $D\in\operatorname{End}(X)$ with $(D\otimes1)r=(1\otimes D)r$ and $W_n(\delta_sf)=W_n(f)\,(s^{-D})^{\otimes n}$ for all $s>0$.

The sign conventions of (B) and (S) together decide between $\mathcal M$ and $\mathcal M^{\rm rev}$. UR1 over all modular categories and UR0 over all fusion categories do not see the choice, since $Z(\mathcal C)^{\rm rev}\simeq Z(\mathcal C^{\rm mp})$.

**Solution sets.** $\mathsf S(\mathcal M,X)$ is the set of correlator systems with (P), (B), (S). $\mathsf S_{C}$ adds (C). The **trivial system** $\varepsilon$ has $W_0=1$ and $W_n=0$ for $n\ge1$.

**Sectors.** For simple $\beta$ let $\mathcal V_\beta=\bigoplus_n\operatorname{Hom}(\beta,X^n)\otimes\mathcal S(\mathbb R^n)$ with the form $\langle t\otimes f,t'\otimes f'\rangle=t^\dagger G(f,f')t'\in\operatorname{End}(\beta)=\mathbb C$. Under (P) its separated completion is a Hilbert space $\mathcal H_\beta$. The **support** of $W$ is $\{\beta\ \text{simple}:\mathcal H_\beta\ne0\}$. It contains $\mathbf 1$.

**Clustering.** $W$ clusters if $W_{m+n}(f\otimes\tau_ag)\to W_m(f)\otimes W_n(g)$ as $a\to\infty$, for all $m,n,f,g$.

## 2. Result

**F1 (the solution set).** Inputs: $\mathcal M$, $(X,r)$ as in §0. Outputs:

1. $\mathsf S(\mathcal M,X)$ is convex, closed in $\mathcal W(\mathcal M,X)$ and contains $\varepsilon$.
2. For $W\in\mathsf S$ and a probability measure $\nu$ on $[0,\infty)$ with all moments finite, $W^\nu_n=\bigl(\int\lambda^n\,d\nu(\lambda)\bigr)W_n$ is in $\mathsf S$. If $W$ has (C) so has $W^\nu$, with the same $D$.
3. $\lambda\cdot W=(\lambda^nW_n)_n\to\varepsilon$ as $\lambda\to0$. So $\varepsilon$ is in the closure of $\mathsf S\setminus\{\varepsilon\}$ whenever that set is nonempty.
4. For $W\in\mathsf S$: $W\ne\varepsilon$ if and only if $W_2\ne0$, and then $W_4\ne0$.
5. If $W\in\mathsf S$ and $W\ne\varepsilon$, then $\{W'\in\mathsf S:W'_2=W_2\}$ is unbounded: it contains $W'$ with $W'_4=\kappa W_4$ for every $\kappa\ge1$.

**Proof.**

⟨1⟩1. Each of (P), (B), (S) is preserved by convex combinations and by pointwise limits.
**Proof.** $G_{m,n}$ is linear in $W$. (B) and (S) are linear equations in $W$, each evaluated on fixed test functions. (P) asks that fixed linear expressions in $W$ lie in the closed convex cone of positive elements of the finite-dimensional C*-algebra $\operatorname{End}(\beta)$. $W_0=1$ is an affine condition.

⟨1⟩2. $\varepsilon\in\mathsf S$.
**Proof.** For $\varepsilon$, $G_{m,n}=0$ unless $m=n=0$, and $G_{0,0}(f,g)=\bar fg$ for $f,g\in\mathbb C$. So the sum in (P) is $\bigl(\sum_k f_kt_k\bigr)^\dagger\bigl(\sum_l f_lt_l\bigr)\ge0$ over the indices with $n_k=0$. (B) and (S) read $0=0$ for $n\ge1$, and $G_{0,0}(f,\tau_ag)$ is constant in $a$, so its integral against $\chi$ is $\hat\chi(0)\bar fg=0$.

⟨1⟩3. For $\lambda\ge0$ and $W\in\mathsf S$, $\lambda\cdot W\in\mathsf S$.
**Proof.** $G^{\lambda\cdot W}_{m,n}=\lambda^{m+n}G^W_{m,n}$. The sum in (P) for $\lambda\cdot W$ with data $(t_k,f_k)$ is the sum for $W$ with data $(\lambda^{n_k}t_k,f_k)$. (B) and (S) are homogeneous in each $W_n$ separately.

⟨1⟩4. Output 2.
**Proof.** For $\nu$ finitely supported, $W^\nu$ is a convex combination of the systems $\lambda\cdot W$, so it is in $\mathsf S$ by ⟨1⟩3 and ⟨1⟩1. A general $\nu$ with finite moments is a limit of finitely supported probability measures $\nu_i$ with $\int\lambda^nd\nu_i\to\int\lambda^nd\nu$ for every $n$ (restrict $\nu$ to $[0,L]$, normalise, discretise, let $L\to\infty$). Then $W^{\nu_i}\to W^\nu$ pointwise and ⟨1⟩1 applies. (C) is homogeneous in each $W_n$ separately.

⟨1⟩5. Output 3.
**Proof.** $\lambda^nW_n(f)\to0$ for $n\ge1$ and each $f$.

⟨1⟩6. Let $W$ have (P). For all $m,n,f,g$ and $v\in\operatorname{Hom}(\beta,X^n)$: if $v^\dagger G_{n,n}(g,g)v=0$ then $G_{m,n}(f,g)v=0$.
**Proof.** Apply (P) to the two-element family $(t_1,f_1)=(u,f)$, $(t_2,f_2)=(zv,g)$ with $u\in\operatorname{Hom}(\beta,X^m)$ arbitrary and $z\in\mathbb C$. The sum is $u^\dagger G_{m,m}(f,f)u+z\,u^\dagger G_{m,n}(f,g)v+\bar z\,v^\dagger G_{n,m}(g,f)u\ge0$ for all $z$. Taking $z=\pm1$ shows that $a=u^\dagger G_{m,n}(f,g)v+v^\dagger G_{n,m}(g,f)u$ satisfies $-p\le a\le p$ with $p=u^\dagger G_{m,m}(f,f)u$ fixed; the same holds with $z=\pm s$ for all real $s$, so $sa\le p$ for all $s$ and $a=0$. With $z=\pm i s$ the same argument gives $u^\dagger G_{m,n}(f,g)v-v^\dagger G_{n,m}(g,f)u=0$. So $u^\dagger G_{m,n}(f,g)v=0$ for all $u$, and taking $u=G_{m,n}(f,g)v$ gives $G_{m,n}(f,g)v=0$.

⟨1⟩7. Output 4.
**Proof.** If $W_2=0$ then $G_{1,1}=0$, so by ⟨1⟩6 with $n=1$ and $v=1_X$, $G_{m,1}(f,g)=0$ for all $m\ge0$, hence $W_{m+1}=0$ for all $m\ge0$ by the zigzag identity. So $W=\varepsilon$. Conversely $W_2\ne0$ gives $W\ne\varepsilon$. If $W_2\ne0$ pick $g\in\mathcal S(\mathbb R^2)$ with $G_{0,2}(1,g)=W_2(g)\ne0$. By ⟨1⟩6 with $m=0$, $n=2$, $v=1_{X^2}$, $G_{2,2}(g,g)\ne0$, so $W_4\ne0$.

⟨1⟩8. Output 5.
**Proof.** For $\kappa\ge1$ let $\nu=(1-p)\delta_0+p\,\delta_{\lambda}$ with $\lambda=\kappa^{1/2}$ and $p=1/\kappa$. Then $\int\lambda^2d\nu=1$ and $\int\lambda^4d\nu=\kappa$. By ⟨1⟩4, $W^\nu\in\mathsf S$, with $W^\nu_2=W_2$ and $W^\nu_4=\kappa W_4$, and $W_4\ne0$ by ⟨1⟩7.

⟨1⟩9. **QED.** Output 1 is ⟨1⟩1 and ⟨1⟩2. Outputs 2 to 5 are ⟨1⟩4, ⟨1⟩5, ⟨1⟩7, ⟨1⟩8.

## 3. What F1 says about abstract existence

These are remarks, not results.

- **Convexity gives nothing by itself.** The set is convex and closed, and it is never empty, because of $\varepsilon$. A theory is a point with $W_2\ne0$.
- **No normalisation makes it compact.** Fixing the two-point function does not bound the four-point function (output 5). The unbounded directions are mixtures of rescaled copies of one theory. They are removed by clustering, which is neither a closed nor a convex condition: $W^\nu$ fails it unless $\nu$ is a point mass.
- **The trivial point is a limit of theories** (output 3). No continuous functional separates $\varepsilon$ from the nontrivial solutions.

A compactness argument on $\mathsf S$ therefore has to supply a lower bound on $W_2$ and an upper bound on all $W_{2n}$ at once, for the same sequence. That is a statement about a particular approximating family, and no property of $\mathsf S$ supplies it.

## 4. Open in this note

- Whether the support of a clustering $W\in\mathsf S$ is the set of simple objects of a fusion subcategory. Expected, not proved here.
- The exact relation of $\mathsf S$ to conformal nets. See [dictionary.md](dictionary.md).
