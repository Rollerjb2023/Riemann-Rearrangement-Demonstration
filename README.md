Consider the alternating harmonic series:

$$\ln(2) = 1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \frac{1}{5} - \frac{1}{6} + \cdots$$

Let's rewrite this series as follows:

$$\left(1-\frac{1}{2}\right) - \frac{1}{4} + \left(\frac{1}{3}-\frac{1}{6}\right) - \frac{1}{8} + \left(\frac{1}{5}-\frac{1}{10}\right) - \frac{1}{12} + \cdots$$
$$=\frac{1}{2} - \frac{1}{4} + \frac{1}{6} - \frac{1}{8} + \frac{1}{10} - \frac{1}{12}\cdots$$

Notice, however, 

$$\frac{1}{2} - \frac{1}{4} + \frac{1}{6} - \frac{1}{8} + \frac{1}{10} - \frac{1}{12}\cdots = \frac{1}{2}\left(1 - \frac{1}{2} + \frac{1}{3} - \frac{1}{4} + \frac{1}{5} - \frac{1}{6} +  \cdots\right)$$
$$=\frac{1}{2}\ln(2).$$

What happened? We are using terms from the same series, but adding them in this different order gave us a different result! It turns out that for conditionally convergent series, like the alternating harmonic series, rearranging the terms does not always preserve the sum. In fact, the terms of any conditionally convergent series can be rearranged so that they sum to any number we wish! This fact is formalized as the Riemann Rearrangement Theorem:

__Theorem__: If $(a_n)\_{n=1}^\infty$ is a sequence of real numbers and $\sum_{n=1}^\infty a_n$ is conditionally convergent, then for any real number $M$, there exists a permutation $\omega(n)$ so that $\sum_{n=1}^{\infty} a_{\omega(n)} = M$.

It also happens to be the case that $\omega$ can be chosen so that the series diverges to $\pm\infty$ or to remain bounded without converging to any limit.

This project demonstrates visually why this is true. Because the series is conditionally convergent, a series over the subsequence of positive terms and a series over the subsequence of negative terms both diverge. The strategy is to add terms from the positive subsequence until the partial sum surpasses the target number $M$ from below, then add negative terms from the negative subsequence until the partial sum surpasses the target from above. Keep doing this to infinity alternating between positive and negative when the target is passed by the partial sum. Because both subsequences converge to $0$, and because independently their series diverge, this process can be repeated indefinitely and the partial sums will converge to $M$.

Run the program to watch a live-updating plot of the partial sums as it converges to a chosen number.
