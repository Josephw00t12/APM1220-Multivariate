#!/usr/bin/env python3
"""Download and extract the official UCI Bank Marketing full dataset."""

from pathlib import Path
from urllib.request import Request, urlopen
from zipfile import ZipFile
from io import BytesIO

URL = "https://archive.ics.uci.edu/static/public/222/bank%2Bmarketing.zip"
DESTINATION = Path(__file__).resolve().parents[1] / "dataset"
TARGET = DESTINATION / "bank-additional-full.csv"


def main() -> None:
    DESTINATION.mkdir(parents=True, exist_ok=True)

    if TARGET.exists():
        print(f"Dataset already exists: {TARGET}")
        return

    request = Request(
        URL,
        headers={"User-Agent": "Mozilla/5.0 (compatible; SA2-reproducibility/1.0)"},
    )

    print("Downloading the official UCI Bank Marketing archive...")
    with urlopen(request, timeout=60) as response:
        archive_bytes = response.read()

    with ZipFile(BytesIO(archive_bytes)) as archive:
        candidates = [
            name for name in archive.namelist()
            if name.replace("\\", "/").endswith("bank-additional-full.csv")
        ]
        if not candidates:
            raise FileNotFoundError(
                "The expected bank-additional-full.csv file was not found "
                "inside the downloaded UCI archive."
            )

        # The archive contains a nested folder; extract only the required CSV.
        with archive.open(candidates[0]) as source, TARGET.open("wb") as output:
            output.write(source.read())

    print(f"Dataset saved to: {TARGET}")
    print("Source: UCI Machine Learning Repository, Bank Marketing (CC BY 4.0).")


if __name__ == "__main__":
    main()
