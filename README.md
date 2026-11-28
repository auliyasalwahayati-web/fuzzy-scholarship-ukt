
# Fuzzy Scholarship UKT Selection System

## Project Description

A decision support system for selecting
scholarship recipients using Fuzzy Logic
with the Mamdani inference method.

The system evaluates 50 applicants based on:

1. Academic performance (IPK)
2. Parents' monthly income

The system generates a ranking and selects
the 10 most eligible scholarship applicants.

## Fuzzy Method

- Fuzzification
- Mamdani Inference
- AND Operator: MIN
- Implication: MIN
- Aggregation: MAX
- Defuzzification: Centroid

## Linguistic Variables

### IPK
- Rendah
- Sedang
- Tinggi

### Penghasilan Orang Tua
- Rendah
- Sedang
- Tinggi

### Output Kelayakan
- Sangat Rendah
- Rendah
- Sedang
- Tinggi
- Sangat Tinggi

## Technologies

- Python
- Pandas
- NumPy
- OpenPyXL
- Matplotlib

## Project Structure

```text
fuzzy-scholarship-ukt/
├── data/
├── src/
├── output/
├── docs/
├── README.md
├── requirements.txt
└── .gitignore
```

## Installation

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run Program

```bash
python src/main.py
```

## Output

The program generates:

- Top 10 scholarship applicants
- Complete applicant ranking
- Membership function graphs

## Authors

- Member 1
- Member 2
- Member 3
- Member 4

S1 Data Science
Semester Ganjil 2026/2027
