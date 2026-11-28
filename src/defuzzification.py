
"""
defuzzification.py
Menghitung nilai crisp menggunakan centroid.
"""

import numpy as np


def defuzzify_centroid(domain, aggregated_membership):
    """
    Rumus centroid:
    z* = integral(z * mu(z)) / integral(mu(z))

    Integrasi numerik menggunakan metode trapesium.
    """

    domain = np.asarray(domain, dtype=float)
    membership = np.asarray(aggregated_membership, dtype=float)

    if len(domain) != len(membership):
        raise ValueError("Domain dan membership harus sama panjang")

    if len(domain) < 2:
        raise ValueError("Domain minimal memiliki dua titik")

    denominator = np.trapezoid(membership, domain)

    if denominator == 0:
        return 0.0

    numerator = np.trapezoid(domain * membership, domain)

    return float(numerator / denominator)
