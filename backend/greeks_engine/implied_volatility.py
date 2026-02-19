import numpy as np
from scipy.stats import norm
from scipy.optimize import brentq

def black_scholes_price(S, K, T, r, sigma, option_type):
    d1 = (np.log(S / K) + (r + 0.5 * sigma**2) * T) / (sigma * np.sqrt(T))
    d2 = d1 - sigma * np.sqrt(T)
    if option_type == 1:
        return S * norm.cdf(d1) - K * np.exp(-r * T) * norm.cdf(d2)
    else:
        return K * np.exp(-r * T) * norm.cdf(-d2) - S * norm.cdf(-d1)

def calculate_iv(price, S, K, T, r, option_type):
    if price <= 0: return 0.2
    try:
        f = lambda x: black_scholes_price(S, K, T, r, x, option_type) - price
        return brentq(f, 1e-4, 5.0)
    except:
        return 0.15
