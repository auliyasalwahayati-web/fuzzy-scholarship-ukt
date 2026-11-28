
"""
ranking.py
Penghitungan skor dan pengurutan kandidat.
"""

import numpy as np

from membership import fuzzifikasi_ipk, fuzzifikasi_penghasilan
from inference import inference, aggregate_output
from defuzzification import defuzzify_centroid


def calculate_score(ipk, penghasilan):
    """Menghitung skor kelayakan satu pendaftar."""

    # Fuzzification
    ipk_fuzzy = fuzzifikasi_ipk(ipk)
    income_fuzzy = fuzzifikasi_penghasilan(penghasilan)

    # Inferensi
    firing_strengths = inference(ipk_fuzzy, income_fuzzy)

    # Domain output 0 sampai 100
    domain = np.linspace(0, 100, 1001)

    # Agregasi output
    aggregated = aggregate_output(
        firing_strengths,
        domain
    )

    # Defuzzification
    score = defuzzify_centroid(domain, aggregated)

    return score


def rank_candidates(data, income_column):
    """
    Mengurutkan berdasarkan:
    1. Skor kelayakan terbesar.
    2. Penghasilan orang tua terkecil.
    3. IPK terbesar.

    Skor dibulatkan 6 desimal hanya untuk
    menentukan kesamaan saat pengurutan.
    """

    result = data.copy()

    result["Skor kelayakan"] = result.apply(
        lambda row: calculate_score(
            float(row["IPK"]),
            float(row[income_column])
        ),
        axis=1
    )

    result["_skor_urut"] = (
        result["Skor kelayakan"].round(6)
    )

    result = result.sort_values(
        by=["_skor_urut", income_column, "IPK"],
        ascending=[False, True, False],
        kind="mergesort"
    )

    result = result.drop(columns=["_skor_urut"])

    result = result.reset_index(drop=True)

    result.insert(
        0,
        "Peringkat",
        range(1, len(result) + 1)
    )

    return result
