# Why every exact model stays a fixed distance away

The phase in $`ZX=\omega XZ`$ disappears when these operations act by conjugation. At the matrix level it survives. Its angle shrinks like the inverse dimension, but the determinant accumulates one full turn. We use that turn to bound the [distance to degradable channels](model.md).

## From channel distance to two commuting matrices

Suppose a degradable $`M`$ on the same input and output spaces satisfies $`\|M-N_d\|_\diamond\le 1/400`$. Write $`a=\sqrt{0.9}`$, $`b=\sqrt{0.05}`$ and $`e=1/20`$.

By [Kretschmann, Schlingemann and Werner, Theorem 1](https://arxiv.org/pdf/0710.2495), the two channels have isometries in a common environment whose operator norm difference is at most the square root of the full diamond distance, hence at most $`e`$. The theorem applies to the adjoint maps by completely bounded norm duality. It allows a larger environment. Choose coordinates taking the three orthonormal environment vectors of the minimal dilation of $`N_d`$ to the first three basis vectors. Complete to an orthonormal basis. Projection onto each coordinate contracts the operator norm, so the resulting Kraus list of $`M`$ obeys

```math
\begin{aligned}
 \|K_0-aI\|_\infty&\le e,\\
 \|K_1-bZ\|_\infty,\ \|K_2-bX\|_\infty&\le e .
\end{aligned}
```

No bound on the length of this list is needed. In particular $`K_0^\dagger K_0\ge(a-e)^2 I\gt I/2`$. By the [exact criterion](criterion.md), the matrices

```math
 A=(a/b)K_1 K_0^{-1},\qquad B=(a/b)K_2 K_0^{-1}
```

commute. Subtracting $`ZK_0`$ from $`(a/b)K_1`$ before right multiplication by the inverse yields the first of two identical bounds,

```math
 \max\{\|A-Z\|_\infty,\|B-X\|_\infty\}
 \le \rho=\frac{(\sqrt{18}+1)e}{a-e}\lt 0.292.
```

The matrices may be nonnormal. Taking polar unitaries here could lose commutation. For example $`I+E_{12}`$ and $`(1+i)I+E_{12}`$ in one-based two-dimensional notation commute, but their polar factors do not. The next argument works directly with the matrices.

## Winding without a normality assumption

For $`0\le t\le 1`$ define $`Z_t=(1-t)Z+tA`$ and $`X_t=(1-t)X+tB`$. For each $`t`$ consider the pencil

```math
 L_t(s)=(1-s)Z_tX_t+sX_tZ_t,\qquad 0\le s\le1 .
```

Its determinant has equal endpoints by multiplicativity. At $`t=0`$ the entire path is a scalar chord times a unitary,

```math
 L_0(s)=\big(1-s+s e^{-i\theta}\big)ZX .
```

The chord has minimum modulus $`\cos(\pi/d)`$ and argument change $`-\theta`$. The determinant raises that scalar to the power $`d`$, so its winding about zero is $`-1`$.

Each product changes by at most $`2\rho+\rho^2`$ in operator norm, by expanding into the two linear perturbations and their product. The same bound holds for the convex combination. Uniformly in both parameters,

```math
 \|L_t(s)-L_0(s)\|_\infty
 \lt 0.670 \lt \cos(\pi/8)\le\cos(\pi/d).
```

Thus every pencil remains invertible by the smallest singular value bound. A continuous family of nonzero closed complex curves has constant winding, since its integer change of argument in turns varies continuously. At $`t=1`$ commutation makes the curve constant. This contradicts the initial winding. This is the classical [clock and shift obstruction](../references/RELATED_WORK.md) applied to ratios extracted from the entire comparator class.

## Finite bounds

No such $`M`$ exists. Taking the infimum proves $`\Delta(N_d)\ge 1/400`$. For an upper bound use $`0.95\,\mathrm{id}+0.05\,\mathrm{Ad}_Z`$. The dominant-operator test gives exact degradability. Its difference from the original channel is $`0.05(\mathrm{id}-\mathrm{Ad}_X)`$, of full diamond norm $`0.10`$ since the two alternatives give orthogonal outputs on the first basis state.

The lower bound is deliberately conservative. Sharp optimization over the entire degradable set remains open here.

[Return to the separation theorem](model.md) · [Interpretation](README.md)
