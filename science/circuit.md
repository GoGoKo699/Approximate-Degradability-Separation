# A circuit for the three-level simulator

For $`d=2^n`$ with $`n\ge 3`$, the [recovery channel](recovery.md) consumes the supplied $`n`$-qubit receiver output once and returns two qubits encoding the simulated environment. Any external reference is left untouched.

## Choose the amplitudes

In the order identity, clock, shift, let $`f`$ be the physical flag amplitudes.

| Desired guarantee | Choice |
|---|---|
| Error below $`0.025\theta^2`$ | Multiply the three square roots of the noise probabilities by the centering phases. |
| Sharp leading term with remainder of order $`\theta^4`$ | Use $`f_i=a_i\overline{u_i}`$ from the adjusted projector. |
| Exact finite optimum in the ideal model | Use the conjugate of a unit vector spanning the optimal reduced density. |

The first two choices take a constant number of scalar and three-dimensional operations given $`\theta=2\pi/2^n`$, counting exponentials, square roots and normalization in real arithmetic. The finite optimum requires a separate classical optimization, with no exact bit-complexity claim. A feasible vector and a test vector give an error interval as in the [recovery proof](recovery.md).

## Prepare, control and discard

Use the codewords 00, 01, 10. Start the flag and $`n-1`$ carry qubits at zero. Rotate the high flag bit to magnitudes $`(\sqrt{|f_0|^2+|f_1|^2},|f_2|)`$. On its zero branch rotate the low bit to split the first magnitude into $`(|f_0|,|f_1|)`$ in the desired proportions. Skip a split of zero total weight. Two one-qubit phase gates give the phases relative to component zero, with a freely chosen global phase if that component vanishes. There is no 11 component.

**Clock.** For each data bit $`j_k`$ of weight $`2^k`$, apply the controlled phase $`\mathrm{diag}(1,1,1,e^{i2^k\theta})`$ on the low flag bit and that data bit. The accumulated phase on branch 01 is $`e^{ij\theta}`$.

**Forward shift.** Let $`c_0`$ be the high flag bit. For $`k=0,\ldots,n-2`$, compute $`c_{k+1}=c_k j_k`$ into the next clean carry by a Toffoli. Visit $`k=n-1,\ldots,1`$ in descending order. Flip bit $`j_k`$ controlled by $`c_k`$ and immediately undo the Toffoli that wrote $`c_k`$. Its two controls still have their original values. Finally flip $`j_0`$ controlled by $`c_0`$. This adds one modulo $`2^n`$ precisely on branch 10 and clears every carry coherently.

Discard the data and keep the flag. No measurement, success filtering or classical output processing occurs. Linearity gives the isometry $`\sum_i f_i |i\rangle\otimes W_i`$, so tracing out the data implements the simulator on reference-entangled inputs.

## Cost and precision

The $`2n+1`$ live qubits include the supplied input. Beyond constant flag preparation, the circuit uses $`n`$ controlled phases, $`n`$ CNOTs and $`2(n-1)`$ Toffolis. Negative controls can use a pair of bit flips. These logical counts assume pairwise connectivity and specified rotations. The serial depth is linear.

Suppose the prepared flag has vector error at most $`s`$ after aligning global phase and the subsequent gates have operator norm errors summing to $`t`$. Telescoping on normalized joint inputs bounds the isometry error by $`s+t`$. The full diamond error increases by at most $`2(s+t)`$ by expanding the difference of two isometric channels and tracing out the data. For the adjusted flag, a total error budget $`O(d^{-4})`$ preserves the stated remainder. One can allot $`O(d^{-4}/n)`$ per inexact rotation and $`O(d^{-4})`$ to the prepared state. Precision grows with the register size. No fixed-alphabet gate count or hardware advantage follows from the ideal count.

[Recovery proof](recovery.md) · [Scientific overview](README.md)
