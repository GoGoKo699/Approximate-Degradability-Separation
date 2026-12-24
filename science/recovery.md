# Optimal recovery from the receiver

We use the [model and full norm convention](model.md). A direct optimization over degrading maps would involve an input of dimension $`d`$. The channel has only three branches. We show that the optimum is determined by a three-level state even if the receiver can implement arbitrary channels.

## The nine multipliers

Set $`R_{ij}=W_i^\dagger W_j`$. Each is an eigenoperator of the adjoint channel. Write $`N_d^*(R_{ij})=\lambda_{ij}R_{ij}`$. From $`ZX=e^{i\theta}XZ`$ the diagonal entries of $`\lambda`$ are one, the lower triangle is fixed by Hermiticity, and

```math
\begin{aligned}
\lambda_{01}&=1-h+h e^{i\theta},\\
\lambda_{02}&=1-h+h e^{-i\theta},\\
\lambda_{12}&=q+2h e^{-i\theta}.
\end{aligned}
```

For example, conjugation of $`Z^\dagger X`$ by either error in the adjoint multiplies it by $`e^{-i\theta}`$. For each fixed branch $`k`$, write $`W_k^\dagger W_i W_k=z_{ki}W_i`$. Then $`\lambda_{ij}=\sum_k p_k\overline{z_{ki}}z_{kj}`$. Thus $`\lambda`$ is positive semidefinite and entrywise multiplication by it is a channel on the three-level space. Write $`\odot`$ for this multiplication.

## Exact reduction

**Theorem.** For the full diamond error,

```math
 \eta(N_d)=\min_{C\ge0,\ \mathrm{Tr}C=1}
 \|P-\lambda\odot C\|_1,\qquad C\in\mathbb C^{3\times3}.
```

**Achievability.** For a matrix $`C`$ define a linear map by its adjoint on matrix units,

```math
 D_C^*(E_{ij})=C_{ij}W_i^\dagger W_j.
```

For positive $`C`$ the Choi block matrix of this adjoint is a unitary conjugate of $`C\otimes I`$ by the block diagonal matrix with blocks $`W_i`$. Also $`D_C^*(I)=(\mathrm{Tr}C)I`$. Hence for a density matrix the map is a channel. The complement is $`D_P`$ and composition on the right by $`N_d`$ replaces $`C`$ by $`\lambda\odot C`$. For Hermitian $`H=P-\lambda\odot C`$, split into positive and negative parts. Each gives a channel scaled by its trace, so $`\|D_H\|_\diamond\le\|H\|_1`$.

**Converse for arbitrary simulators.** Given any channel $`D`$, let $`B_{ij}=D^*(E_{ij})`$ and set

```math
 C_{ij}=\tfrac1d\,\mathrm{Tr}(W_i B_{ij} W_j^\dagger).
```

This is a density matrix. Conjugate the positive block matrix $`[B_{ij}]`$ by the block diagonal unitary and take the normalized partial trace. Unitality of $`D^*`$ gives trace one. For $`D\circ N_d`$ the extraction instead gives $`\lambda\odot C`$. Indeed the trace pairs $`B_{ij}`$ with $`R_{ij}^\dagger`$. The Weyl branches give $`N_d(R_{ij}^\dagger)=\lambda_{ij}R_{ij}^\dagger`$, since moving the conjugation from the adjoint to the channel reverses the phase and taking the adjoint reverses it again.

To see why this extraction bounds a diamond norm, input half of the normalized maximally entangled state. The output block in position $`ij`$ is $`B_{ji}^{T}/d`$. Apply the controlled unitary with reference blocks $`\overline{W_i}`$ and discard the reference. The resulting flag state is $`C^T`$. This operation belongs to the discrimination test and gives the simulator no reference access. For the target complement the result is $`P^T`$. Contractivity of trace norm on Hermitian differences and invariance under transpose prove the converse. Taking $`D=D_C`$ also gives equality in the achievability bound for every feasible $`C`$.

## One pure flag suffices at each finite dimension

The minimum exists by compactness. No residual $`H=P-\lambda\odot C`$ vanishes. Equality would require $`C_{ii}=p_i`$ and $`|C_{01}|=\sqrt{qh}/|\lambda_{01}|\gt\sqrt{qh}`$, contradicting positivity. Since $`H`$ is traceless and nonpositive on the orthogonal complement of $`v`$, it has one simple positive eigenvalue. Its trace norm equals twice this eigenvalue.

Take a minimizing $`C`$ and a top unit eigenvector $`x`$ of its residual. The derivative of the simple eigenvalue along any feasible segment is the expectation of the perturbation in $`x`$, by differentiating the eigenvalue equation. Nonnegative one-sided derivatives imply that $`C`$ maximizes $`\mathrm{Tr}(B_x C)`$ over densities, where

```math
 B_x=\overline{\lambda}\odot xx^\dagger .
```

This is a density matrix with a simple largest eigenvalue. In fact $`x^\dagger B_x x`$ is an average of the real parts of the multipliers with weights $`|x_i|^2|x_j|^2`$. Every real part exceeds one half. Trace one then leaves room for just one eigenvalue above one half. Consequently $`C=cc^\dagger`$ for a unit top eigenvector $`c`$ of $`B_x`$. Two distinct minimizing densities would have a mixed minimizing midpoint by convexity. The reduced minimizer is unique.

**Uniqueness of the channel.** In fact every optimal simulator must equal $`D_C`$ for this minimizing density. For any optimal simulator the extracted density minimizes the reduced problem. It is pure, so the positive conjugated block matrix used in the converse has support in $`\mathrm{span}(c)\otimes\mathbb C^d`$. Indeed, its compression onto the orthogonal flag subspace has trace zero and positivity forces the cross blocks there to vanish too. It therefore equals $`C\otimes T`$ for some positive $`T`$. Unitality implies

```math
 \sum_i C_{ii} W_i^\dagger (T-I) W_i=0 .
```

The feasible choice $`E_{00}`$ in the reduction gives error $`2\sqrt{1-q}`$, the trace norm difference of two pure states. Testing the optimal residual on the first flag bounds $`|C_{00}-q|`$ by half this error. Hence $`C_{00}\ge q-\sqrt{1-q}\gt 1/2`$. Taking the operator norm after moving the zeroth term to one side gives $`C_{00}\|T-I\|\le(1-C_{00})\|T-I\|`$. This forces $`T=I`$. Undoing the block conjugation recovers precisely $`D_C^*`$. This uniqueness is for the specified complement as a map. Its circuit and dilation can vary.

**Implementation.** Prepare the flag in the state with amplitudes $`\overline{c_i}`$, apply $`W_i`$ on the receiver controlled by that flag, and discard the receiver. The retained flag realizes $`D_C`$. The complex conjugation follows from the adjoint convention. One three-level register and a conditional choice of identity, clock or shift suffice. The claim assumes known gates and amplitudes. The only data supplied are the receiver output and the known channel description. The optimization is a classical three-dimensional problem. Precision and compilation on a specified hardware alphabet are separate costs.

For finite checks any unit $`x`$ gives the lower bound

```math
 2\big(x^\dagger Px-\lambda_{\max}(B_x)\big)\le\eta(N_d).
```

This follows by testing the two-outcome measurement with effect $`xx^\dagger`$ on the reduced residual. Pair it with any feasible upper bound. At an optimum the eigenvector construction above makes the bounds equal.

## Canceling the linear error

The unmodified complementary map as simulator leaves a first-order phase error in entry 01. Set $`a=(1,e^{-ih\theta},e^{ih\theta})`$, and define

```math
 \mu_{ij}=\overline{a_i}a_j\lambda_{ij},\qquad
 M=\mu\odot P.
```

This rephasing simply changes variables in the reduced problem. Choosing $`P`$ in these coordinates prepares physical amplitudes $`a_i v_i`$. For pairs 01, 02 and 12 respectively, the new multiplier is the characteristic function of a centered Bernoulli variable at argument $`+\theta,-\theta,-\theta`$ with success probability $`m=h,h,2h`$. The scalar inequality $`|e^{it}-1-it|\le t^2/2`$ gives $`|1-\mu_{ij}|\le m(1-m)\theta^2/2`$. Summing absolute entries bounds the trace norm,

```math
 \|P-M\|_1\le
 \big[2\sqrt{qh}\,h(1-h)+2h^2(1-2h)\big]\theta^2
 \lt 0.025\,\theta^2 .
```

Thus phase correction already gives an explicit quadratic guarantee at every stated dimension.

## The sharp coefficient

Let $`R=I-P`$ on the flag space and $`\ell=1-v^\dagger Mv`$. The real parts of the multipliers are even functions of the angle. Taylor expansion, pairing conjugate entries, gives

```math
\begin{aligned}
\ell&=\sum_{i\lt j}p_i p_j m_{ij}(1-m_{ij})\,\theta^2
       +O(\theta^4)\\
&=\big[2qh^2(1-h)+2h^3(1-2h)\big]\theta^2
       +O(\theta^4)\\
&=2qh^2\theta^2+O(\theta^4).
\end{aligned}
```

In rephased coordinates the test $`x=v`$ gives $`\eta\ge2(1-\lambda_{\max}(M))`$, since the test matrix is the complex conjugate of $`M`$. Now $`M=P+O(\theta^2)`$. Its top eigenvalue differs from $`v^\dagger Mv`$ by $`O(\theta^4)`$. To see this, split along $`v`$ and its orthogonal complement. The second diagonal block has norm $`O(\theta^2)`$ and the eigenvalue tends to one. Eliminating the second component in the eigenvalue equation adds at most twice $`\|RMv\|^2`$ for small enough angles. This proves the lower bound to fourth order.

For the upper bound adjust the flag in the rephased coordinates,

```math
 u=\frac{v-RMv}{\|v-RMv\|},\qquad
 \text{physical amplitudes } a_i\overline{u_i}.
```

The correction is orthogonal to $`v`$ and of order $`\theta^2`$. Its normalization changes the vector only at order four. The multiplier $`\mu`$ differs entrywise from the all-ones matrix by $`O(\theta^2)`$. Applied to the order-two change in the projector, this departure contributes only at order four. All matrix estimates here are in fixed size three. Hence

```math
\begin{aligned}
 \mu\odot uu^\dagger
 &=M-RMP-PMR+O(\theta^4)\\
 &=PMP+RMR+O(\theta^4).
\end{aligned}
```

The two surviving blocks are positive, with traces $`1-\ell`$ and $`\ell`$. The trace norm of their difference from $`P`$ is exactly $`2\ell`$. The matching bounds give

```math
 \eta(N_d)=4qh^2\theta^2+O(\theta^4)
 =0.009(2\pi/d)^2+O(d^{-4}).
```

The explicit adjusted flag attains this expansion. Exact finite optimization and asymptotic attainment are different guarantees. The [finite checks](../verification/README.md) compare them.

[Next · What exact recovery would force](criterion.md)
