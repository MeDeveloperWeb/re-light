# Lecture 23 — Expectation and Variance

*Reconstructed from the OCW lecture transcript (Erik Demaine, 6.1200J Spring 2024, 9 May 2024). OCW did not publish official notes for this lecture.*

---

## 1. Warm-up: expected number of events that occur

Given events $E_1, \dots, E_n \subseteq S$, define $N$ = number of $E_i$ that occur.

Let $I_i$ be the indicator random variable for $E_i$. Then $N = \sum_{i=1}^n I_i$, and by **linearity of expectation** (no independence required):

$$E[N] \;=\; \sum_{i=1}^n E[I_i] \;=\; \sum_{i=1}^n \Pr[E_i].$$

**Special case:** $n$ independent coin flips with $\Pr[\text{heads}] = p$ gives $E[\#\text{heads}] = pn$.

---

## 2. Union bound (upper bound on "at least one occurs")

For **any** events (no independence needed):

$$\Pr\!\left[\bigcup_{i=1}^n E_i\right] \;\le\; \sum_{i=1}^n \Pr[E_i] \;=\; E[N].$$

Equivalently, $\Pr[N \ge 1] \le E[N]$.

This is the "sum rule" without the disjointness requirement — it's always valid but can be weak (even exceeding 1, which says nothing).

---

## 3. Murphy's law (lower bound, needs mutual independence)

If $E_1, \dots, E_n$ are **mutually independent**:

$$\Pr\!\left[\bigcup_{i=1}^n E_i\right] \;\ge\; 1 - e^{-\sum_i \Pr[E_i]} \;=\; 1 - e^{-E[N]}.$$

### Proof

$$\Pr[N = 0] = \Pr\!\left[\overline{E_1} \cap \cdots \cap \overline{E_n}\right] = \prod_{i=1}^n (1 - \Pr[E_i]).$$

(Complements of independent events are independent, so we apply the product rule.)

Using the inequality $1 - x \le e^{-x}$ for $x \ge 0$:

$$\prod_{i=1}^n (1 - \Pr[E_i]) \;\le\; \prod_{i=1}^n e^{-\Pr[E_i]} \;=\; e^{-\sum_i \Pr[E_i]}.$$

Take $1 - (\cdot)$ to flip from "no event occurs" to "at least one occurs". $\square$

### Intuition

When $E[N]$ is large, $e^{-E[N]}$ is tiny, so "something fails" happens with probability $\approx 1$ — the formal Murphy's law.

### Examples

- **$n$ indep. flips, $\Pr[H]=p$:** Union gives $\Pr[\ge 1\,H] \le pn$; Murphy gives $\ge 1 - e^{-pn}$; truth is $1-(1-p)^n$.
- **$p = 1/n$:** Union gives $\le 1$ (useless). Murphy gives $\ge 1 - 1/e \approx 0.63$. Truth $= 1 - (1-1/n)^n$.
- **Phone-return problem** (random permutation vs. turntable rotation): in both, $\Pr[I_i=1] = 1/n$, so $E[N]=1$. With a random permutation the events are roughly independent and Murphy applies; with rotation, all indicators are **equal** (max dependence), so $\Pr[\text{any correct}]=1/n$, violating Murphy's independence assumption.
- **OK Go Rube-Goldberg machine** (130 components, 10% failure each): $\Pr[\text{success}] = 0.9^{130} \approx 10^{-6}$. With 1% failure: $\approx 73\%$ failure. With 0.1% failure: $\approx 12\%$. Moral: reliability must scale with system size.

---

## 4. Product rule for expectation

If $X, Y$ are **independent** random variables:

$$E[XY] \;=\; E[X]\,E[Y].$$

### Proof sketch

$$E[XY] = \sum_{\omega} \Pr[\omega]\,X(\omega)Y(\omega) = \sum_{x,y} \Pr[X=x \wedge Y=y]\cdot x\,y.$$

By independence, $\Pr[X=x \wedge Y=y] = \Pr[X=x]\cdot\Pr[Y=y]$, so the double sum factors:

$$E[XY] = \left(\sum_x \Pr[X=x]\,x\right)\left(\sum_y \Pr[Y=y]\,y\right) = E[X]\,E[Y]. \;\square$$

### Example: product of two dice

- **Independent:** $E[D_1 \cdot D_2] = (3.5)^2 = 12.25$.
- **Same die** ($D_1 \cdot D_1 = D_1^2$, fully dependent): $E[D_1^2] = \tfrac{1}{6}(1 + 4 + 9 + 16 + 25 + 36) = \tfrac{91}{6} \approx 15.17$.

Independence matters — the same marginal expectation gives different answers for $E[X^2]$.

---

## 5. Don't divide random variables

$E[1/X] \ne 1/E[X]$ in general.

**Toy counterexample:** $X = +1$ or $-1$ each w.p. $1/2$. Then $E[X] = 0$, so $1/E[X]$ is undefined, while $E[1/X] = 0$.

**Real counterexample:** comparing processor runtimes across 3 workloads. With careful numbers you can get $E[P_1/P_2] > 1$ **and** $E[P_2/P_1] > 1$ simultaneously — paradox. The right thing is the **ratio of expectations**, $E[P_1]/E[P_2]$, which for those numbers is $1$.

**Rule of thumb:** compute expectations first, then take ratios.

---

## 6. Variance

### Definition

$$\mathrm{Var}(X) \;=\; E\!\left[(X - E[X])^2\right].$$

The **standard deviation** is $\sigma_X = \sqrt{\mathrm{Var}(X)}$.

Reduces the full distribution to **two** numbers: $E[X]$ (center) and $\sigma_X$ (spread).

### Why subtract $E[X]$ first?

By linearity, $E[X - E[X]] = E[X] - E[X] = 0$. So we first re-center the random variable at $0$, then measure spread.

### Why square?

If we didn't square, $E[X - E[X]] = 0$ — useless. Squaring makes positive and negative deviations both contribute. Other natural choices:

| Expression | Name |
|---|---|
| $E[(X-E[X])^p]$ | $p$-th central moment |
| $E[\lvert X-E[X]\rvert^p]$ | $p$-th absolute (central) moment |
| $p=2$ | variance |
| $p=3$ | skew (with normalization) |
| $p=4$ | kurtosis |

Reasons to prefer $p=2$:

1. **Smoothness.** $x^2$ is infinitely differentiable; $\lvert x\rvert$ is not.
2. **Normal distributions.** For a normal (Gaussian) distribution, $(E[X], \mathrm{Var}(X))$ completely determine the distribution. The central limit theorem makes normals ubiquitous.
3. **Euclidean geometry.** Standard deviation is the $L^2$-distance between $X$ viewed as a vector in $\mathbb{R}^{|S|}$ and the constant vector $E[X]$.

### Risky-investment example

Let $X_i = +i$ w.p. $1/2$, $-i$ w.p. $1/2$. Then $E[X_i] = 0$, and since $X_i^2 = i^2$ always:

$$\mathrm{Var}(X_i) = E[X_i^2] = i^2, \qquad \sigma_{X_i} = i.$$

Expectation alone can't distinguish "bet \$1" from "bet \$1 billion" — they have the same mean but vastly different $\sigma$.

---

## 7. Properties of variance

### (a) Alternative formula

$$\boxed{\mathrm{Var}(X) \;=\; E[X^2] - (E[X])^2.}$$

*(Proof in recitation.)* Often the easiest formula to compute with.

### (b) Translation invariance

For any constant $c$:

$$\mathrm{Var}(X + c) = \mathrm{Var}(X).$$

**Proof.** $E[X+c] = E[X] + c$, so

$$\mathrm{Var}(X+c) = E\!\left[\big((X+c) - (E[X]+c)\big)^2\right] = E\!\left[(X - E[X])^2\right] = \mathrm{Var}(X). \;\square$$

### (c) Scaling

$$\mathrm{Var}(cX) = c^2\,\mathrm{Var}(X), \qquad \sigma_{cX} = \lvert c\rvert\,\sigma_X.$$

Variance scales quadratically; standard deviation scales linearly.

### (d) Additivity for independent variables

If $X, Y$ are **independent**:

$$\mathrm{Var}(X + Y) = \mathrm{Var}(X) + \mathrm{Var}(Y).$$

Unlike linearity of expectation, this **requires** independence.

---

## 8. Application: variance of a Bernoulli / binomial

**Single biased coin flip**, indicator $H$ with $\Pr[H=1]=p$:

$$E[H] = p, \qquad E[H^2] = E[H] = p \;\;(\text{since }0^2=0,\,1^2=1),$$

$$\mathrm{Var}(H) = p - p^2 = p(1-p).$$

$\sigma_H = \sqrt{p(1-p)}$ is the geometric mean of $p$ and $1-p$.

**$n$ independent flips**, $H = \sum_{i=1}^n H_i$ (binomial):

$$\mathrm{Var}(H) = \sum_{i=1}^n \mathrm{Var}(H_i) = n\,p(1-p).$$

---

## 9. Application: portfolio diversification

Invest \$n split evenly across $k$ independent stocks $S_1, \dots, S_k$, each with $S_i = \pm 1$ w.p. $1/2$ (so $\mathrm{Var}(S_i) = 1$). Your total return is

$$R = \sum_{i=1}^k \tfrac{n}{k} \, S_i.$$

Using independence + scaling:

$$\mathrm{Var}(R) = \sum_{i=1}^k \left(\tfrac{n}{k}\right)^2 \mathrm{Var}(S_i) = k \cdot \frac{n^2}{k^2} = \frac{n^2}{k}.$$

*(Demaine wrote $n^3/k^2$ using a different parameterization; the $\tfrac{1}{k}$ dependence — "risk shrinks with $k$" — is the point.)*

**Takeaway:** diversifying across more independent bets lowers variance (risk), even though the expectation is unchanged. Formal justification for "diversify your portfolio" — provided the stocks really are mutually independent.

---

## Summary

| Concept | Formula | Independence? |
|---|---|---|
| $E[N]$ where $N = \sum I_{E_i}$ | $\sum_i \Pr[E_i]$ | not needed |
| Union bound | $\Pr[\cup E_i] \le \sum_i \Pr[E_i]$ | not needed |
| Murphy's law | $\Pr[\cup E_i] \ge 1 - e^{-\sum_i \Pr[E_i]}$ | **mutual indep.** |
| Product rule | $E[XY] = E[X]E[Y]$ | **indep.** |
| Variance def. | $E[(X - E[X])^2]$ | — |
| Alt. formula | $E[X^2] - (E[X])^2$ | — |
| Translation | $\mathrm{Var}(X+c) = \mathrm{Var}(X)$ | — |
| Scaling | $\mathrm{Var}(cX) = c^2\,\mathrm{Var}(X)$ | — |
| Sum | $\mathrm{Var}(X+Y) = \mathrm{Var}(X) + \mathrm{Var}(Y)$ | **indep.** |
| Bernoulli$(p)$ | $\mathrm{Var} = p(1-p)$ | — |
| Binomial$(n,p)$ | $\mathrm{Var} = np(1-p)$ | indep. flips |

Next lecture: tails of distributions — Chebyshev and Chernoff bounds.
