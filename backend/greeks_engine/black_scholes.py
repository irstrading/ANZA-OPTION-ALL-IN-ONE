import numpy as np
from numba import njit
from scipy.stats import norm

@njit
def compute_d1(S, K, T, r, sigma):
    return (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))

@njit
def compute_d2(d1, sigma, T):
    return d1 - sigma * np.sqrt(T)

def calculate_greeks_vectorized(S, K, T, r, sigma, option_types):
    d1 = compute_d1(S, K, T, r, sigma)
    d2 = compute_d2(d1, sigma, T)
    pdf_d1 = norm.pdf(d1)
    cdf_d1 = norm.cdf(d1)
    delta = np.where(option_types == 1, cdf_d1, cdf_d1 - 1)
    gamma = pdf_d1 / (S * sigma * np.sqrt(T))
    vega = S * pdf_d1 * np.sqrt(T)
    term1 = -(S * pdf_d1 * sigma) / (2 * np.sqrt(T))
    theta = np.where(option_types == 1, term1 - r * K * np.exp(-r * T) * norm.cdf(d2), term1 + r * K * np.exp(-r * T) * norm.cdf(-d2))
    return {"delta": delta, "gamma": gamma, "vega": vega, "theta": theta}
