"""Tests for Palmer Penguins ETL pipeline"""

import pandas as pd

from penguins_etl.pipeline import extract, transform, load, run_pipeline

SAMPLE = "data/penguins_sample.csv"
EXPECTED = "expected/summary_sample.csv"


def test_extract():
    """extraction test, checks if sample csv gives 22 rows and the 8 named columns"""
    df = extract(SAMPLE)
    assert len(df) == 22
    assert list(df.columns) == [
        "species", "island", "bill_length_mm", "bill_depth_mm",
        "flipper_length_mm", "body_mass_g", "sex", "year",
    ]


def test_transform():
    """transformation test, convert body mass from g to kg, averages body mass by species/island"""
    df = pd.DataFrame({
        "species": ["Adelie", "Adelie", "Gentoo"],
        "island": ["Torgersen", "Torgersen", "Biscoe"],
        "body_mass_g": [3700, 3800, 5000],
    })
    summary, rows_rejected = transform(df)
    adelie = summary[summary["species"] == "Adelie"]["body_mass_kg"].iloc[0]
    gentoo = summary[summary["species"] == "Gentoo"]["body_mass_kg"].iloc[0]
    assert adelie == 3.75
    assert gentoo == 5.0
    assert rows_rejected == 0


def test_missing_data():
    """incomplete/missing data test, removes missing data and duplicates"""
    df = pd.DataFrame({
        "species": ["Adelie", "Adelie", "Adelie"],
        "island": ["Dream", "Dream", "Dream"],
        "body_mass_g": [3500, None, 3500],   # row 2 missing, row 3 is a duplicate of row 1
    })
    summary, rows_rejected = transform(df)
    assert rows_rejected == 2
    assert len(summary) == 1


def test_load(tmp_path):
    """loading test, a one row table saves with the same three columns"""
    df = pd.DataFrame({"species": ["Adelie"], "island": ["Dream"], "body_mass_kg": [3.5]})
    out = tmp_path / "summary.csv"
    load(df, out)
    saved = pd.read_csv(out)
    assert list(saved.columns) == ["species", "island", "body_mass_kg"]
    assert saved["body_mass_kg"].iloc[0] == 3.5


def test_full_pipeline(tmp_path):
    """entire pipeline, the sample run gives the expected summary."""
    out = tmp_path / "summary.csv"
    run_pipeline(SAMPLE, out)
    result = pd.read_csv(out)
    expected = pd.read_csv(EXPECTED)
    assert result.equals(expected)
