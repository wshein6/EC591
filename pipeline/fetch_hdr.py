"""Download the UNDP HDR composite indices time series to data/raw/hdr_composite.csv."""
import sys

import requests

from lib.config import RAW

URLS = [
    "https://hdr.undp.org/sites/default/files/2026_HDR/HDR26_Composite_indices_complete_time_series.csv",
    "https://hdr.undp.org/sites/default/files/2025_HDR/HDR25_Composite_indices_complete_time_series.csv",
]


def main():
    RAW.mkdir(parents=True, exist_ok=True)
    for u in URLS:
        try:
            r = requests.get(u, timeout=120)
            r.raise_for_status()
            if b"hdi_" not in r.content[:5000]:
                raise ValueError("unexpected content")
            (RAW / "hdr_composite.csv").write_bytes(r.content)
            print("saved", u)
            return 0
        except Exception as e:
            print("failed", u, e)
    return 1


if __name__ == "__main__":
    sys.exit(main())
