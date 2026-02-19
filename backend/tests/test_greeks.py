import numpy as np
from backend.greeks_engine.black_scholes import calculate_greeks_vectorized

def test_greeks():
    S = 22000.0
    K = np.array([21800.0, 22000.0, 22200.0])
    T = np.array([7/365.0, 7/365.0, 7/365.0])
    r = 0.07
    sigma = np.array([0.15, 0.15, 0.15])
    option_types = np.array([1, 1, -1])

    greeks = calculate_greeks_vectorized(S, K, T, r, sigma, option_types)
    assert len(greeks["delta"]) == 3
    assert greeks["delta"][0] > 0.5
    assert greeks["delta"][2] < 0
    print("Greeks test passed!")

if __name__ == "__main__":
    test_greeks()
