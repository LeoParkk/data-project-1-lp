"""the ETL pipeline for Palmer Penguin dataset"""

import logging
import sys
import time
import pandas as pd

def extract(path):
    """This reads the palmer penguins csv, and then returns it as a df"""
    return pd.read_csv(path)


def transform(df):
    """Cleans the data and returns 2 values, summary, rows_rejected (rows removed)"""
    initial_rows = len(df)

    # Cleans data, removes missing body_mass_g rows, removes duplicates
    cleaned = df.dropna(subset=["body_mass_g"])
    cleaned = cleaned.drop_duplicates()
    rows_rejected = initial_rows - len(cleaned)

    cleaned = cleaned.assign(body_mass_kg=cleaned["body_mass_g"] / 1000)

    # groups by species, island, body_masS_kg mean, then puts groups back into column
    summary = (
        cleaned.groupby(["species","island"])["body_mass_kg"]
        .mean()
        .round(2)
        .reset_index()
    )

    return summary, rows_rejected


def load(df, out_path):
    """Saves summary to a CSV file."""
    df.to_csv(out_path, index=False)


def run_pipeline(in_path, out_path):
    """Extracts, transforms,loads, then prints run metrics, and then returns the summary"""
    start = time.time()

    raw = extract(in_path)
    summary, rows_rejected = transform(raw)
    load(summary, out_path)

    elapsed = time.time() - start
    logging.info(f"Rows read: {len(raw)}")
    logging.info(f"Rows rejected: {rows_rejected}")
    logging.info(f"Rows written: {len(summary)}")
    logging.info(f"Elapsed time: {elapsed:.2f} s")
    logging.info(f"Output saved to {out_path}")
    return summary


def main():
    logging.basicConfig(level=logging.INFO)
    if len(sys.argv) != 3:
        print("Usage: python -m penguins_etl.pipeline INPUT_CSV OUTPUT_CSV")
        sys.exit(1)
    run_pipeline(sys.argv[1], sys.argv[2])


if __name__ == "__main__":
    main()
