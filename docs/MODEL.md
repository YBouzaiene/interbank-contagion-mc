# Model

## Network

There are $n$ banks. Bank $i$ has

- external assets $e_i \ge 0$ (random: they take the shock),
- debts $L_{ij} \ge 0$ to bank $j$, with $L_{ii} = 0$,
- external debts $b_i > 0$ to creditors outside the network.

Its total obligations and relative liabilities are

$$\bar p_i = \sum_j L_{ij} + b_i, \qquad \Pi_{ij} = L_{ij} / \bar p_i .$$

All creditors rank equally. Row $i$ of $\Pi$ sums to less than one; the rest,
$b_i / \bar p_i$, goes to the external creditors.

## Shocks

External assets before the shock are $\bar e_i$. After it,

$$e_i = \bar e_i \exp\left(\sigma_i Y_i - \sigma_i^2 / 2\right), \qquad Y_i \sim N(0,1),$$

so $e_i > 0$ and $E[e_i] = \bar e_i$. The dependence between banks is in $Y$.

**Stage 1, one-factor Gaussian copula:**

$$Y_i = \sqrt{\rho_i}\, Z + \sqrt{1 - \rho_i}\, \varepsilon_i,$$

with independent standard normal $Z, \varepsilon_1, \dots, \varepsilon_n$ and $\rho_i \in [0, 1)$.

**Stage 2, several factors and Student-t dependence:**

$$X_i = \beta_i^\top Z + \sqrt{1 - \beta_i^\top \beta_i}\, \varepsilon_i, \qquad
T_i = X_i / \sqrt{W / \nu}, \qquad Y_i = \Phi^{-1}\left(t_\nu(T_i)\right),$$

with $Z \sim N(0, I_k)$, $\beta_i^\top \beta_i < 1$, $W \sim \chi^2_\nu$ independent of the rest
and $t_\nu$ the Student-t distribution function. Each $Y_i$ stays standard
normal, so only the dependence changes, not the distribution of one bank.

## Clearing

A clearing vector $p$ says what each bank actually pays. Eisenberg and Noe
(2001) define it by limited liability and proportional sharing:

$$p = \min\left(\bar p,\; e + \Pi^\top p\right) \quad \text{(componentwise)}.$$

**Existence.** The right-hand side is monotone in $p$ and maps $[0, \bar p]$
into itself, so there is a greatest and a least fixed point (Tarski).

**Uniqueness.** Eisenberg and Noe give a regularity condition. It holds here:
with $b_i > 0$ every row of $\Pi$ sums to less than one, so the map is a
contraction in the $\ell_1$ norm and the clearing vector is unique.

**Fictitious default algorithm.**

1. Start with $p = \bar p$ and an empty default set $D$.
2. Add to $D$ every bank with $e_i + (\Pi^\top p)_i < \bar p_i$.
3. If $D$ did not grow, stop. Otherwise let the banks outside $D$ pay $\bar p$
   and solve the linear system
   $p_D = e_D + \Pi_{DD}^\top p_D + \Pi_{SD}^\top \bar p_S$, where $S$ is the complement of $D$.
4. Go to 2.

$D$ only grows, so at most $n$ linear systems are solved. The order in which
banks enter $D$ shows the spread of defaults.

## Outputs per scenario

A bank **defaults** if it pays less than $\bar p_i$. The default is
**fundamental** if it happens even when all debtors pay in full,
$e_i + (\Pi^\top \bar p)_i < \bar p_i$, and due to **contagion** otherwise.

- Number of defaults, split into fundamental and contagion.
- **System loss**: what external creditors do not get,
  $\mathcal L = \sum_i \ell_i$ with $\ell_i = (b_i / \bar p_i)(\bar p_i - p_i)$.
  It counts no interbank debt twice.
- **Direct loss**: the same sum with the payments banks would make if all
  interbank claims were honoured, $\min(\bar p, e + \Pi^\top \bar p)$.
  **Contagion loss** is $\mathcal L$ minus the direct loss, and is never negative.
- The total shortfall $\sum_i (\bar p_i - p_i)$ is reported as well.

## Risk measures

For a level $\alpha$,

$$\mathrm{VaR}_\alpha = \inf\{x : P(\mathcal L \le x) \ge \alpha\}, \qquad
\mathrm{ES}_\alpha = \frac{1}{1-\alpha} \int_\alpha^1 \mathrm{VaR}_u \, du .$$

**Contribution of bank $i$:** its share of the expected loss, $E[\ell_i]$, and
of the tail, $E[\ell_i \mid \mathcal L \ge \mathrm{VaR}_\alpha]$. These add up to
$E[\mathcal L]$ and, for a continuous loss at the quantile, to $\mathrm{ES}_\alpha$.

## Estimators and standard errors

With $N$ scenarios:

- **Means** (loss, defaults, $E[\ell_i]$): the sample mean, standard error $s / \sqrt N$.
- **VaR**: the empirical quantile. Its error depends on the unknown density at
  the quantile, so it is estimated from independent batches.
- **ES**: $\widehat q + \frac{1}{N(1-\alpha)} \sum_k (\mathcal L_k - \widehat q)^+$
  with $\widehat q$ the estimated VaR. Asymptotic standard error:
  $\mathrm{sd}\left((\mathcal L - q)^+\right) / \left((1-\alpha)\sqrt N\right)$.

## Variance reduction

- **Antithetic variates.** Pair $(Z, \varepsilon)$ with $(-Z, -\varepsilon)$. The loss
  does not increase when any shock variable increases (assets grow with it and
  clearing is monotone in assets), so the two are negatively correlated.
- **Importance sampling.** Draw $Z \sim N(\mu, 1)$ with $\mu < 0$ and weight each
  scenario by $\exp(-\mu Z + \mu^2 / 2)$. This puts more scenarios in bad states of
  the common factor, following the idea of Glasserman and Li (2005).
- **Randomised quasi-Monte Carlo.** Scrambled Sobol points in dimension
  $n + k$; the standard error comes from independent scramblings.

Methods are compared by the **variance reduction factor** at equal numbers of
clearing computations, and by time.

## Validation

- **Vasicek limit (no contagion).** Set $L = 0$ and take many identical banks.
  A bank then defaults exactly when $Y_i < c$ for a threshold $c$, so with
  $p_d = \Phi(c)$ the fraction of defaults tends to the distribution of
  Vasicek (2002):
  $$P(\text{fraction} \le x) =
  \Phi\left(\frac{\sqrt{1-\rho}\, \Phi^{-1}(x) - \Phi^{-1}(p_d)}{\sqrt\rho}\right).$$
- **Small networks** (two or three banks, chains, rings) solved by hand.

## Data and network reconstruction

Balance sheet totals come from the EBA EU-wide transparency exercise of 2025,
the last one, used as a fixed snapshot, or are generated synthetically.
It gives each bank's interbank assets $A_i$ and liabilities $B_i$, but not the
matrix. The **maximum entropy** matrix spreads them as evenly as possible with a
zero diagonal and is computed by iterative proportional fitting (RAS). Claims on
and debts to banks outside the sample go to one extra "rest of the world" node,
which also makes the two totals match. In the clearing step that node cannot
default: debts to it are part of $b_i$ and claims on it part of the external
assets.

Maximum entropy gives a dense network. Real interbank networks are sparse, and
this choice can change how much contagion is measured (see Upper, 2011), so
results are compared with synthetic sparse networks.

## References

- Eisenberg, L. and Noe, T. H. (2001). Systemic risk in financial systems.
  *Management Science* 47(2), 236-249. <https://doi.org/10.1287/mnsc.47.2.236.9835>
- Glasserman, P. and Li, J. (2005). Importance sampling for portfolio credit risk.
  *Management Science* 51(11), 1643-1656. <https://doi.org/10.1287/mnsc.1050.0415>
- Glasserman, P. and Young, H. P. (2015). How likely is contagion in financial
  networks? *Journal of Banking & Finance* 50, 383-399.
  <https://doi.org/10.1016/j.jbankfin.2014.02.006>
- Upper, C. (2011). Simulation methods to assess the danger of contagion in
  interbank markets. *Journal of Financial Stability* 7(3), 111-125.
  <https://doi.org/10.1016/j.jfs.2010.12.001>
- Vasicek, O. (2002). The distribution of loan portfolio value. *Risk* 15(12), 160-162.
- Rogers, L. C. G. and Veraart, L. A. M. (2013). Failure and rescue in an
  interbank network. *Management Science* 59(4), 882-898.
  <https://doi.org/10.1287/mnsc.1120.1569>
