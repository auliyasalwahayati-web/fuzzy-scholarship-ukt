
"""
inference.py
Basis aturan dan inferensi Mamdani.
"""

from membership import OUTPUT_SETS, membership_value


# Sembilan aturan IF-THEN
RULES = {
    ("rendah", "rendah"): "sedang",
    ("rendah", "sedang"): "rendah",
    ("rendah", "tinggi"): "sangat_rendah",

    ("sedang", "rendah"): "tinggi",
    ("sedang", "sedang"): "sedang",
    ("sedang", "tinggi"): "rendah",

    ("tinggi", "rendah"): "sangat_tinggi",
    ("tinggi", "sedang"): "tinggi",
    ("tinggi", "tinggi"): "sedang"
}


def inference(ipk_fuzzy, income_fuzzy):
    """
    Inferensi Mamdani:
    1. AND menggunakan MIN.
    2. Implikasi menggunakan MIN.
    3. Agregasi menggunakan MAX.
    """

    firing_strengths = {}

    for (ipk_label, income_label), output_label in RULES.items():

        # Kekuatan aturan menggunakan operator MIN
        strength = min(
            ipk_fuzzy[ipk_label],
            income_fuzzy[income_label]
        )

        # Jika beberapa aturan menuju output sama,
        # gunakan agregasi MAX.
        firing_strengths[output_label] = max(
            firing_strengths.get(output_label, 0.0),
            strength
        )

    return firing_strengths


def aggregate_output(firing_strengths, output_domain):
    """
    Menggabungkan seluruh output aturan
    menggunakan metode MAX.
    """

    aggregated = []

    for z in output_domain:

        membership_values = []

        for label, strength in firing_strengths.items():

            spec = OUTPUT_SETS[label]

            original_membership = membership_value(z, spec)

            # Implikasi Mamdani menggunakan MIN
            clipped = min(strength, original_membership)

            membership_values.append(clipped)

        aggregated.append(max(membership_values, default=0.0))

    return aggregated
