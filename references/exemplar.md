# Exemplar: thin prose vs. a full explanation

Use this as a concrete standard for what "full explanation" means. Notice that the full version does not pad—every paragraph removes a real obstacle a first-time learner would hit.

## Source slide

> **Gradient Descent & Learning Rate**
> - Update: $\theta_{t+1} = \theta_t - \eta \nabla f(\theta_t)$
> - $\eta$ too small $\Rightarrow$ slow convergence
> - $\eta$ too large $\Rightarrow$ divergence
> - For $f(\theta) = \frac{1}{2} a \theta^2$ ($a > 0$), converges iff $0 < \eta < 2/a$

## Thin version (fails review)

> Gradient descent updates parameters via $\theta_{t+1} = \theta_t - \eta \nabla f(\theta_t)$, where $\eta$ is the learning rate. If $\eta$ is too small, convergence is slow; if $\eta$ is too large, the method diverges. For the quadratic $f(\theta) = \frac{1}{2}a\theta^2$, it follows that convergence holds when $0 < \eta < 2/a$.

**Why this fails:** It restates the slide. It never explains why subtracting the gradient moves downhill, skips the derivation with *"it follows that"*, gives no intuition for *why* a step can overshoot and blow up, includes no worked numbers, no figure, and no what-if check.

## Full textbook explanation

**Why the update works.** Suppose we want to minimize a smooth loss $f(\theta)$ without knowing a closed-form solution for $\nabla f(\theta) = 0$. At any current guess $\theta_t$, the derivative (or gradient) $\nabla f(\theta_t)$ points in the direction where $f$ increases fastest. Moving in the opposite direction—subtracting a positive multiple $\eta > 0$ of the gradient—takes a downhill step:
$$\theta_{t+1} = \theta_t - \eta \nabla f(\theta_t).$$
Here $\eta$ (the *learning rate* or *step size*) controls how far we move along that local slope before re-evaluating the gradient. Because the gradient is only a *local* linear approximation, it does not know how quickly the slope bends ahead of us.

**Why too large a step diverges.** To see the exact mechanism, test the update on a one-dimensional quadratic bowl $f(\theta) = \frac{1}{2} a \theta^2$ with curvature $a > 0$, whose unique minimum sits at $\theta^* = 0$. Its derivative is $f'(\theta) = a\theta$, so one update gives:
$$\theta_{t+1} = \theta_t - \eta (a \theta_t) = (1 - \eta a)\,\theta_t.$$
Repeating $t$ steps from an initial guess $\theta_0$ multiplies by $(1 - \eta a)$ at every step, yielding $\theta_t = (1 - \eta a)^t \theta_0$. For $\theta_t \to 0$ from any $\theta_0 \neq 0$, the multiplier must shrink in magnitude: $|1 - \eta a| < 1$, which rearranges to $-1 < 1 - \eta a < 1$, and therefore $0 < \eta < 2/a$.

This single multiplier reveals four distinct regimes:
- **$0 < \eta < 1/a$:** $0 < 1 - \eta a < 1$. Each step stays on the same side of $0$ and shrinks smoothly; very small $\eta$ makes $1 - \eta a \approx 1$, so progress crawls.
- **$\eta = 1/a$:** $1 - \eta a = 0$. One step lands directly on the minimum $\theta_1 = 0$.
- **$1/a < \eta < 2/a$:** $-1 < 1 - \eta a < 0$. Each step jumps *across* the minimum to the opposite wall, oscillating in sign while still shrinking toward $0$.
- **$\eta \ge 2/a$:** $|1 - \eta a| \ge 1$. Each jump lands at least as far up the opposite wall as it started, so the iterates bounce forever ($\eta = 2/a$) or explode ($\eta > 2/a$).

*(Pair with an analytical plot of $\theta_t$ vs. step $t$ for $\eta = 0.2/a$, $1.5/a$, and $2.2/a$, then interpret the monotonic decay, damped oscillation, and growing oscillation in adjacent prose.)*

**Worked example.** Let $f(\theta) = 2\theta^2$ (so $a = 4$, since $\frac{1}{2}a = 2$) starting at $\theta_0 = 3$. The stability boundary is $2/a = 0.5$.
- With $\eta = 0.4$ (inside $(0.25, 0.5)$): multiplier $1 - 0.4(4) = -0.6$, giving $\theta_1 = -1.8$, $\theta_2 = 1.08$, $\theta_3 = -0.648$. *Check:* the sign alternates as predicted for $\eta > 1/a = 0.25$, while $|\theta_t|$ drops by $40\%$ per step.
- With $\eta = 0.6$ (above $0.5$): multiplier $1 - 0.6(4) = -1.4$, giving $\theta_1 = -4.2$, $\theta_2 = 5.88$—the loss climbs from $18$ to $35.28$ to $69.15$, confirming divergence.

**Watch out:** Curvature $a$ is the *second* derivative $f''(\theta) = a$, not the coefficient of $\theta^2$ when the factor $\frac{1}{2}$ is missing. For $f(\theta) = 2\theta^2$, mistaking $a = 2$ instead of $a = 4$ doubles the guessed stability limit from $0.5$ to $1.0$ and picks a diverging step size.

**Self-test (what-if):** Suppose we rescale a feature so the loss becomes $f(\theta) = \frac{1}{2}(10a)\theta^2$ (ten times steeper). How must $\eta$ change to keep the same convergence factor, and what happens if $\eta$ stays fixed?
- *Reasoning:* The multiplier is $1 - \eta(10a)$, so $\eta$ must shrink by a factor of $10$ to keep the same contraction rate. Leaving an originally safe $\eta$ (say $\eta = 0.5/a$) fixed makes $\eta(10a) = 5 > 2$, turning smooth convergence into rapid divergence.
