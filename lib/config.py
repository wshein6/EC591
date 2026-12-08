"""Global settings shared by every page (Naehal's 'Global settings')."""
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"
RAW = DATA / "raw"            # files downloaded by hand or by pipeline scripts
PROCESSED = DATA / "processed"  # tidy files the app reads
MANUAL = DATA / "manual"      # small tables transcribed from cited documents (NSO, WTO, UNCTAD)
SNAPSHOT = DATA / "snapshot"  # last saved copy of live API pulls (fallback)

FOCUS = "VNM"
PEERS = ["THA", "MYS", "IDN"]
OPTIONAL_PEERS = ["PHL", "CHN"]
REGION = "EAS"   # World Bank East Asia & Pacific aggregate = regional average
WORLD = "WLD"

# 11 ASEAN members (Timor-Leste joined in Oct 2025)
ASEAN = ["BRN", "KHM", "IDN", "LAO", "MYS", "MMR", "PHL", "SGP", "THA", "TLS", "VNM"]

COLORS = {
    "VNM": "#C8102E",   # Vietnam red
    "THA": "#1F3A68",   # navy
    "MYS": "#0F8B8D",   # teal
    "IDN": "#E0A100",   # amber
    "CHN": "#8C8C8C",   # gray
    "PHL": "#7B5EA7",   # not set in Global settings; purple chosen so it stays distinct
    "EAS": "#444444",
    "WLD": "#AAAAAA",
    "ASEAN": "#555555",
}

NAMES = {
    "VNM": "Vietnam", "THA": "Thailand", "MYS": "Malaysia", "IDN": "Indonesia",
    "PHL": "Philippines", "CHN": "China", "EAS": "East Asia & Pacific", "WLD": "World",
    "BRN": "Brunei", "KHM": "Cambodia", "LAO": "Lao PDR", "MMR": "Myanmar", "SGP": "Singapore",
    "TLS": "Timor-Leste", "JPN": "Japan", "TWN": "Chinese Taipei", "USA": "United States", "KOR": "Korea, Rep.",
}


def name(iso: str) -> str:
    return NAMES.get(iso, iso)


def color(iso: str) -> str:
    return COLORS.get(iso, "#BBBBBB")
