# Communication rates

For independent uses of the [clock and shift channel](model.md), let $`Q`$ denote unassisted quantum capacity in qubits per use and $`P`$ unassisted private classical capacity in bits per use. All logarithms are base two. Write $`H`$ for entropy and $`h_2`$ for binary entropy. Set

```math
\begin{aligned}
L&=\log_2 d-H(p),\\
\varepsilon&=0.025\,(2\pi/d)^2,\\
g&=\varepsilon\log_2 3+
 (1+\varepsilon/2)h_2\!\left(\frac{\varepsilon}{2+\varepsilon}\right).
\end{aligned}
```

The two capacities obey

```math
L\le Q\le L+g,\qquad Q\le P\le L+3g .
```

Thus both rates approach the coherent information of the maximally mixed input to within $`O(d^{-2}\log d)`$ even as the [distance to exact degradability](distance.md) stays bounded below.

## Comparing the environment with its simulation

For an arbitrary input across $`n`$ uses, let $`B`$ and $`E`$ denote the entire receiver and environment outputs. Put $`F=D^{\otimes n}(B)`$ using the [recovery with phase correction alone](recovery.md#canceling-the-linear-error). Its full diamond error per use is at most $`\varepsilon`$. Its output has flag probabilities $`p`$ for every input, and orthogonality of the three branches gives $`D(I/d)=\sigma=\mathrm{diag}(p)`$.

By data processing of relative entropy under $`D^{\otimes n}`$,

```math
\begin{aligned}
nH(p)-H(F)
 &=D_{\rm rel}(F\|\sigma^{\otimes n})\\
 &\le D_{\rm rel}(B\|(I/d)^{\otimes n})=n\log_2 d-H(B).
\end{aligned}
```

The first equality uses only the diagonal of each flag marginal. Thus $`H(B)-H(F)\le nL`$ even for entangled inputs.

Replace each copy of $`N_d^c`$ by $`D\circ N_d`$ one at a time. Neighboring outputs agree on the remaining flags. The diamond bound gives $`\tfrac12\|\rho_{j+1}-\rho_j\|_1\le\varepsilon/2`$ for the states after successive replacements. Their entropy difference is therefore a difference of conditional entropies of one three-level flag given the others. [Winter’s Lemma 2](https://arxiv.org/pdf/1507.07775) bounds the absolute change by $`g`$. Summing gives $`|H(E)-H(F)|\le ng`$. The same bound holds conditioned on a classical ensemble label by averaging over labels.

## From entropy to capacities

The coherent information $`I_c(\rho)=H(B)-H(E)`$ of any block input is at most $`n(L+g)`$. The product maximally mixed input gives exactly $`nL`$, since its receiver and environment outputs are products of $`I/d`$ and $`\sigma`$, respectively.

For an ensemble with label $`T`$, probabilities $`r_t`$ and average input $`\bar\rho=\sum_t r_t\rho_t`$, its private information satisfies

```math
\begin{aligned}
I(T:B)-I(T:E)
 &= I_c(\bar\rho)-\sum_t r_t I_c(\rho_t)\\
 &\ge I(T:F)-I(T:E)\ge -2ng .
\end{aligned}
```

The inequalities use data processing and the two entropy comparisons. For a pure-state decomposition each component has zero coherent information because its joint receiver and environment output is pure. Hence every block input has coherent information at least $`-2ng`$ and can realize its coherent information as private information. Returning to arbitrary ensembles, the first line now gives the upper bound $`n(L+3g)`$.

Maximizing each information quantity, dividing by $`n`$ and taking $`n\to\infty`$ at fixed $`d`$ proves the rate bounds by the [regularized coding formulas in Sutter et al., Section 2, Eqs. (1)–(5)](https://arxiv.org/pdf/1412.0980).

[Return to the separation theorem](model.md)
