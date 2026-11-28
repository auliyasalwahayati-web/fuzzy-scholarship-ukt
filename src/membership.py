
"""
membership.py
Fungsi keanggotaan dan fuzzification
untuk seleksi beasiswa UKT.
"""


def trimf(x, a, b, c):
    """Fungsi keanggotaan segitiga."""
    if not (a < b < c):
        raise ValueError("Parameter segitiga harus memenuhi a < b < c")

    if x <= a or x >= c:
        return 0.0
    elif x == b:
        return 1.0
    elif x < b:
        return (x - a) / (b - a)
    else:
        return (c - x) / (c - b)


def trapmf(x, a, b, c, d):
    """Fungsi keanggotaan trapesium."""
    if not (a <= b <= c <= d):
        raise ValueError("Parameter trapesium tidak valid")

    if x < a or x > d:
        return 0.0

    if b <= x <= c:
        return 1.0

    if a <= x < b:
        return 1.0 if a == b else (x - a) / (b - a)

    if c < x <= d:
        return 1.0 if c == d else (d - x) / (d - c)

    return 0.0


# Himpunan linguistik input IPK
IPK_SETS = {
    "rendah": ("trap", 0, 0, 2.75, 3.10),
    "sedang": ("tri", 2.80, 3.30, 3.80),
    "tinggi": ("trap", 3.50, 3.80, 4, 4)
}


# Himpunan linguistik input penghasilan
INCOME_SETS = {
    "rendah": ("trap", 0, 0, 3, 6),
    "sedang": ("tri", 3, 8, 13),
    "tinggi": ("trap", 10, 14, 20, 20)
}


# Himpunan linguistik output kelayakan
OUTPUT_SETS = {
    "sangat_rendah": ("trap", 0, 0, 15, 30),
    "rendah": ("tri", 15, 30, 45),
    "sedang": ("tri", 35, 50, 65),
    "tinggi": ("tri", 55, 70, 85),
    "sangat_tinggi": ("trap", 75, 90, 100, 100)
}


def membership_value(x, specification):
    """Menghitung derajat keanggotaan satu himpunan."""
    shape = specification[0]
    params = specification[1:]

    if shape == "tri":
        return trimf(x, *params)

    return trapmf(x, *params)


def fuzzifikasi_ipk(ipk):
    """Mengubah IPK menjadi derajat keanggotaan fuzzy."""
    return {
        label: membership_value(ipk, spec)
        for label, spec in IPK_SETS.items()
    }


def fuzzifikasi_penghasilan(penghasilan):
    """Mengubah penghasilan menjadi derajat keanggotaan fuzzy."""
    return {
        label: membership_value(penghasilan, spec)
        for label, spec in INCOME_SETS.items()
    }
