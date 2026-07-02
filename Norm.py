import numpy as np
from scipy import stats
def binomial_to_normal_approx(n, p, k):
    mu = n* p
    sigma = np.sqrt(n* p *(1 - p))
    if n *p < 5 or n * (1 - p) < 5 :
        print("This is not standard for normal distribution")
    k_c = k + 0.5
    z = (k_c - mu) / sigma
    probability = stats.norm.cdf(z)
    return probability
n =int(input(" Enter the size of data "))
p= float(input("Enter the probability of binom"))
k =float(input("Enter the aim of distribution"))
print(f" {binomial_to_normal_approx(n, p,k):.7f}")
