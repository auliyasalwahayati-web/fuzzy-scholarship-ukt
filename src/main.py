
"""
main.py
Program utama seleksi beasiswa UKT
menggunakan Fuzzy Mamdani.
"""

from pathlib import Path
import pandas as pd
import matplotlib.pyplot as plt

from membership import (
    IPK_SETS,
    INCOME_SETS,
    OUTPUT_SETS,
    membership_value
)

from ranking import rank_candidates


# Lokasi project
ROOT = Path(__file__).resolve().parent.parent

DATA_FILE = ROOT / "data" / "beasiswa_ukt.xlsx"
OUTPUT_DIR = ROOT / "output"
GRAPH_DIR = ROOT / "docs" / "grafik"

INCOME_COL = None


def read_data():
    """Membaca dan memvalidasi dataset Excel."""

    if not DATA_FILE.exists():
        raise FileNotFoundError(
            f"Dataset tidak ditemukan: {DATA_FILE}"
        )

    data = pd.read_excel(DATA_FILE)

    # Membersihkan spasi nama kolom
    data.columns = data.columns.astype(str).str.strip()

    required = ["ID", "IPK"]

    for column in required:
        if column not in data.columns:
            raise ValueError(
                f"Kolom wajib '{column}' tidak ditemukan."
            )

    # Mencari kolom penghasilan
    income_candidates = [
        column for column in data.columns
        if "penghasilan" in column.lower()
        or "pendapatan" in column.lower()
    ]

    if INCOME_COL is not None:
        income_column = INCOME_COL
    elif len(income_candidates) == 1:
        income_column = income_candidates[0]
    else:
        raise ValueError(
            "Kolom penghasilan belum dapat ditentukan. "
            f"Kolom yang tersedia: {list(data.columns)}"
        )

    # Memastikan input numerik
    data["IPK"] = pd.to_numeric(
        data["IPK"], errors="coerce"
    )

    data[income_column] = pd.to_numeric(
        data[income_column], errors="coerce"
    )

    if data[required + [income_column]].isna().any().any():
        raise ValueError(
            "Terdapat data kosong atau non-numerik "
            "pada kolom ID, IPK, atau penghasilan."
        )

    if data["ID"].duplicated().any():
        raise ValueError("Terdapat ID pendaftar duplikat.")

    if not data["IPK"].between(0, 4).all():
        raise ValueError("IPK harus berada pada rentang 0–4.")

    if not data[income_column].between(0, 20).all():
        raise ValueError(
            "Penghasilan harus berada pada rentang "
            "0–20 juta rupiah/bulan."
        )

    if len(data) != 50:
        print(
            f"PERINGATAN: dataset berisi {len(data)} baris, "
            "bukan 50 baris."
        )

    return data, income_column


def save_output(ranking, income_column):
    """Menyimpan hasil ranking ke Excel."""

    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    top10 = ranking.head(10).copy()

    columns = [
        "Peringkat",
        "ID",
        "IPK",
        income_column,
        "Skor kelayakan"
    ]

    top10 = top10[columns]

    output_file = OUTPUT_DIR / "peringkat.xlsx"

    with pd.ExcelWriter(
        output_file,
        engine="openpyxl"
    ) as writer:

        top10.to_excel(
            writer,
            sheet_name="Top 10",
            index=False
        )

        ranking[columns].to_excel(
            writer,
            sheet_name="Semua Ranking",
            index=False
        )

    print(f"\nOutput berhasil disimpan: {output_file}")


def save_membership_graphs():
    """Menyimpan grafik fungsi keanggotaan."""

    GRAPH_DIR.mkdir(parents=True, exist_ok=True)

    graph_settings = [
        ("IPK", IPK_SETS, 0, 4, "IPK"),
        (
            "Penghasilan",
            INCOME_SETS,
            0,
            20,
            "Penghasilan (juta rupiah/bulan)"
        ),
        (
            "Output Kelayakan",
            OUTPUT_SETS,
            0,
            100,
            "Skor kelayakan"
        )
    ]

    for title, sets, xmin, xmax, xlabel in graph_settings:

        x_values = [
            xmin + i * (xmax - xmin) / 500
            for i in range(501)
        ]

        plt.figure(figsize=(8, 5))

        for label, spec in sets.items():

            y_values = [
                membership_value(x, spec)
                for x in x_values
            ]

            plt.plot(
                x_values,
                y_values,
                label=label
            )

        plt.title(f"Fungsi Keanggotaan {title}")
        plt.xlabel(xlabel)
        plt.ylabel("Derajat Keanggotaan")
        plt.ylim(0, 1.05)
        plt.grid(True, alpha=0.3)
        plt.legend()
        plt.tight_layout()

        filename = (
            title.lower().replace(" ", "_") + ".png"
        )

        plt.savefig(
            GRAPH_DIR / filename,
            dpi=200
        )

        plt.close()


def main():
    """Menjalankan seluruh proses seleksi."""

    print("=" * 55)
    print("SISTEM SELEKSI BEASISWA UKT")
    print("FUZZY MAMDANI")
    print("=" * 55)

    # 1. Membaca dataset
    data, income_column = read_data()

    print(f"\nJumlah pendaftar: {len(data)}")
    print("Dataset berhasil dibaca.")

    # 2. Menghitung dan mengurutkan kandidat
    ranking = rank_candidates(
        data,
        income_column
    )

    # 3. Menampilkan 10 terbaik
    top10 = ranking.head(10)

    print("\nHASIL 10 PENDAFTAR TERBAIK")
    print("-" * 55)

    print(
        top10[
            [
                "Peringkat",
                "ID",
                "IPK",
                income_column,
                "Skor kelayakan"
            ]
        ].to_string(index=False)
    )

    # 4. Menyimpan hasil Excel
    save_output(ranking, income_column)

    # 5. Menyimpan grafik
    save_membership_graphs()

    print("\nGrafik fungsi keanggotaan berhasil dibuat.")
    print("\nProgram selesai.")


if __name__ == "__main__":
    main()
