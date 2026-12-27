"""Placeholder: lists the data that will be downloaded. It downloads nothing yet."""

from pathlib import Path

BASE = "https://www.eba.europa.eu/assets/TE2025/Full_database/883401"
FILES = {
    "tr_oth.csv": "bank items outside credit, market and sovereign risk, incl. balance sheet",
    "tr_cre.csv": "credit risk exposures",
    "SDD.xlsx": "data dictionary (item codes)",
    "TR_Metadata.xlsx": "bank names and metadata",
}
TARGET = Path(__file__).resolve().parent.parent / "data" / "raw"


def main() -> None:
    print(f"EBA 2025 EU-wide transparency exercise, to be saved in {TARGET}:")
    for name, content in FILES.items():
        print(f"  {BASE}/{name}\n      {content}")
    print("Nothing was downloaded: downloading is part of milestone M6.")


if __name__ == "__main__":
    main()
