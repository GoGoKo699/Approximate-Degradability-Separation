# An algebraic test for exact reconstruction

Consider any square channel $`M`$ with Kraus operators $`K_0,\ldots,K_m`$ in a representation with invertible $`K_0`$. The list can be redundant. Set

```math
 A_i=K_iK_0^{-1},\quad A_0=I,\quad
 \Phi(Y)=\sum_k A_kYA_k^\dagger .
```

Then $`M=\Phi\circ\mathrm{Ad}_{K_0}`$, where the last map denotes conjugation even though the operator need not be unitary. This factorization is an algebraic change of variables. No physical inverse operation is assumed.

## Criterion

Exact degradability is equivalent to the existence of $`Q\ge 0`$ satisfying

```math
 \sum_k A_k^\dagger Q A_k=I,\qquad
 Q[A_i,A_k]=0\quad\text{for all } i,k .
```

Here $`[A,B]=AB-BA`$. If $`K_0^\dagger K_0\gt I/2`$ in the strict positive-definite order, the criterion reduces to pairwise commutation of the ratios.

### Necessity

Write the isometry of a putative degrading channel as $`\sum_i |i\rangle\otimes B_i`$, using the environment basis of the Kraus list. The degrading channel’s adjoint takes the matrix unit $`E_{ij}=|i\rangle\langle j|`$ to $`B_i^\dagger B_j`$. Exact simulation on these units, after canceling the invertible outer factors, says

```math
 \sum_k A_k^\dagger B_i^\dagger B_j A_k=A_i^\dagger A_j .
```

Define a column $`F_i`$ with blocks $`B_i A_k`$ indexed by $`k`$. The identity says $`F_i^\dagger F_j=A_i^\dagger A_j`$. In particular $`F_0`$ is an isometry. Expanding the square gives

```math
 (F_i-F_0 A_i)^\dagger(F_i-F_0 A_i)=0.
```

Thus $`B_i A_k=B_0 A_k A_i`$ separately for each block. Taking $`k=0`$ first gives $`B_i=B_0 A_i`$. Substitution back into every block gives $`B_0[A_i,A_k]=0`$. With $`Q=B_0^\dagger B_0`$, the isometry condition on $`F_0`$ gives the first equation and the commutator identity gives the second.

### Sufficiency and explicit simulator

Given a solution, set $`B_i=\sqrt Q A_i`$. Their squared products sum to the identity, so the column defines an isometry. The kernels of $`Q`$ and $`\sqrt Q`$ coincide. Hence $`B_i A_k=\sqrt Q A_k A_i`$. This gives $`F_i=F_0 A_i`$ with isometric $`F_0`$, recovering all the matrix-unit equations. Tracing out the residual space implements the degrading map.

### A dominant Kraus operator

Write $`\Psi(Y)=\sum_{k\ne0}A_k^\dagger Y A_k`$. Trace preservation gives

```math
 \Psi(I)=(K_0 K_0^\dagger)^{-1}-I .
```

Under strict dominance, $`r=\|\Psi(I)\|_\infty\lt 1`$. Positivity bounds the operator norm of $`\Psi`$ on Hermitian matrices by $`r`$ by applying it to $`-I\le Y\le I`$. The first equation for $`Q`$ therefore has the unique Hermitian solution

```math
 Q=\sum_{n=0}^{\infty}\Psi^{2n}\big(I-\Psi(I)\big)
 \ \ge\ (1-r)I .
```

Indeed this is the absolutely convergent inverse series for $`\mathrm{id}+\Psi`$ grouped in pairs. Invertibility of $`Q`$ now forces all the ratios to commute, and if they commute this same $`Q`$ suffices. No simultaneous diagonalization was used.

## Why both qualifications matter

**A singular weight can hide a commutator.** In dimension three take $`A_1=E_{01}+E_{10}`$, $`A_2=E_{02}+E_{20}`$ and $`K_0=\mathrm{diag}(1/\sqrt3,1/\sqrt2,1/\sqrt2)`$, with $`K_i=A_i K_0`$. The isometry takes the first basis state to the normalized sum of $`|jj\rangle`$ and each other basis state to $`(|0i\rangle+|i0\rangle)/\sqrt2`$. Swapping the outputs fixes the isometry, so the identity degrades this channel. Yet the commutator is $`E_{12}-E_{21}`$. The solution $`Q=E_{00}`$ annihilates it.

**Commutation by itself can also be insufficient.** In qubit amplitude damping with probability $`0\lt\gamma\lt 1`$, use $`K_0=\mathrm{diag}(1,\sqrt{1-\gamma})`$ and $`K_1=\sqrt\gamma E_{01}`$. There is only one nontrivial ratio. The first equation fixes $`Q=\mathrm{diag}(1,(1-2\gamma)/(1-\gamma))`$. Positivity fails above one half. Below one half this gives a nonunital degradable channel, an example outside the class of Schur channels in any basis.

**The order of normalization matters.** Precomposing a channel by a unitary multiplies every Kraus operator on the right. This can change the commutators of the raw operators while leaving all ratios unchanged. For instance, right multiplication by the bit flip turns two qubit basis projectors into opposite matrix units. Exact reconstruction survives this change of input coordinates.

[Next · Excluding all nearby exact channels](distance.md)
