# Two ways to approximate degradability

Imagine noise that occasionally moves a particle one step around a ring or adds a position-dependent phase. The receiver gets the particle. The environment keeps a coherent record of the three alternatives, including doing nothing. Can the receiver simulate that record? If the simulation is accurate, could the actual device be a small perturbation of one permitting perfect simulation?

## Operational definitions

All spaces are finite. Write $`\mathrm{Ad}_U(\rho)=U\rho U^\dagger`$. An isometry from the input to receiver and environment defines the receiver channel $`N`$ and its complement by tracing out the other system. We denote the complement by a superscript c. The two quantities of interest are

```math
\begin{aligned}
\eta(N)&=\min_D\|N^c-D\circ N\|_\diamond,\\
\Delta(N)&=\inf_{M\ {\rm degradable}}\|N-M\|_\diamond.
\end{aligned}
```

The first optimization chooses one trace-preserving completely positive map from the receiver to the environment. It can consume the receiver's state. It receives no error label, input copy or reference. The second ranges over all channels with the same input and receiver spaces that admit exact reconstruction of **their own** complementary output. Their environment sizes are unrestricted.

The full diamond norm of a difference of channels is the largest trace norm of the output difference on a joint input and untouched reference. An input-sized reference suffices. This convention gives distance two for perfectly distinguishable channels. In particular, testing one entangled input gives a lower bound. An upper bound must cover every such test.

Changing a minimal environment by an isometry preserves the error. In one direction append that isometry to the simulator. In the other, project back to its range and replace the rejected part by a fixed state. This is a trace-preserving channel and a left inverse on the embedded outputs. The same argument covers zero padding and all choices of Kraus representation.

## A fixed noise strength

Let $`d\ge 8`$, $`\theta=2\pi/d`$ and $`\omega=\exp(i\theta)`$. Indices on the ring are cyclic. Use the ordered list $`W=(I,Z,X)`$ with

```math
 Z|j\rangle=\omega^j|j\rangle,\qquad
 X|j\rangle=|j+1\bmod d\rangle.
```

Put $`q=9/10`$, $`h=1/20`$, $`p=(q,h,h)`$, $`v_i=\sqrt{p_i}`$ and $`P=vv^\dagger`$ with column vector $`v`$. The isometry and its two outputs are

```math
\begin{aligned}
V|\psi\rangle&=\sum_i v_i W_i|\psi\rangle\otimes|i\rangle,\\
N_d&=\sum_i p_i\,\mathrm{Ad}_{W_i},\\
[N_d^c(\rho)]_{ij}&=v_i v_j\,\mathrm{Tr}(W_j^\dagger W_i\rho).
\end{aligned}
```

The three matrices are orthogonal for the Hilbert–Schmidt inner product, so the Kraus rank is three. Measuring the branch label would discard the off-diagonal information. Reproducing only its probabilities would be trivial.

## Separation theorem

For this sequence, with the probabilities held fixed,

```math
\begin{aligned}
\eta(N_d)&=\tfrac{9}{1000}(2\pi/d)^2+O(d^{-4}),\\
\tfrac{1}{400}&\le\Delta(N_d)\le\tfrac{1}{10}
\qquad(d\ge 8).
\end{aligned}
```

The [recovery proof](recovery.md) reduces the entire optimization to a three-dimensional density matrix. The [distance proof](distance.md) applies a [criterion for exact simulation](criterion.md) to every nearby channel, including channels with more than three Kraus operators. The two estimates disprove a dimension-independent converse with any modulus tending to zero in the question posed by [Sutter et al.](https://arxiv.org/pdf/1412.0980) after Proposition A.5.

Holding $`d`$ fixed would change the question. Given a sequence with vanishing error in fixed dimensions, choose isometries into a common environment of dimension at most the product of the input and output dimensions. Compactness gives a converging subsequence of isometries and simulators. Its limit is exactly degradable by continuity. A sequence a fixed positive distance from the degradable set could have no such subsequence. The same compactness argument applies uniformly over fixed-size channels, with a modulus that may depend on their sizes.

[Next · How to reconstruct a coherent record](recovery.md)
