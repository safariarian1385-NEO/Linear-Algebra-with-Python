import numpy as np
import pandas as pd
from scipy import stats

def compare(n, p):
    m = n * p
    s = np.sqrt(n * p * (1 - p))

    print("=" * 70)
    print(f"X ~ B({n}, {p})")
    print(f"Mean = {m:.4f}")
    print(f"Standard deviation = {s:.4f}")

    if n * p < 5 or n * (1 - p) < 5:
        print("Normal approximation may not be suitable")
    else:
        print("Normal approximation is good")

    k1 = np.arange(0, n + 1)

    binomial = []
    normal = []
    differences = []

    for k in k1:
        bin_prob = stats.binom.pmf(k, n, p)

        lower = k - 0.5
        upper = k + 0.5

        z_lower = (lower - m) / s
        z_upper = (upper - m) / s

        normal_prob = stats.norm.cdf(z_upper) - stats.norm.cdf(z_lower)

        diff = abs(bin_prob - normal_prob)

        binomial.append(bin_prob)
        normal.append(normal_prob)
        differences.append(diff)

    table = pd.DataFrame({
        "k": k1,
        "Binomial Probability": binomial,
        "Normal Approximation": normal,
        "Absolute Difference": differences
    })

    print(table.to_string(index=False))

    print("\nAverage Difference:", np.mean(differences))
    print("Maximum Difference:", np.max(differences))
    print()


compare(25, 0.03)
compare(10, 0.3)
compare(5, 0.3)